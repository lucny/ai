## **Když stůl začne přetékat**

## **Podtitul: Správa stavu, SQLite paměť a technika klouzavého okna v Pythonu**

V minulém článku jsme úspěšně naprogramovali autonomní uvažovací motor – smyčku while, ve které agent sám plánoval kroky a spouštěl nástroje. Celý proces stál na tom, že jsme po každém otočení cyklu přibalili novou myšlenku nebo pozorování do pole konverzace (historie zpráv).

Jenže pokud váš agent řeší komplexní úkol, který vyžaduje desítky kroků, nebo s uživatelem vede dlouhý dialog, toto pole začne nekontrolovaně bobtnat. Jak jsme si vysvětlili v teorii, kontextové okno (pracovní stůl modelu) má své pevné limity. Pokud stůl zasypete tisíci řádky starých logů z kalkulačky, model zčistajasna zhloupne. Přestane vidět přísný System Prompt (ústavu) zapsanou na začátku chatu a celý systém zkolabuje.

Dnes se naučíme, jak paměť agenta profesionálně řídit. Ukážeme si, jak historii trvale ukládat do **SQL databáze** a jak pomocí techniky **klouzavého okna** (*Sliding Window*) udržovat pracovní stůl modelu dokonale čistý.

## ---

**Inženýrské čištění paměti: Technika Sliding Window**

Když pole zpráv odesíláme do API OpenAI, nemusíme pokaždé posílat kompletní historii od stvoření světa. Abychom ušetřili finance za vstupní tokeny a udrželi model v plné kondici, aplikujeme v Pythonu strategii klouzavého okna:

1. **Pevný základ:** První zprávu (index 0), kde leží neprůstřelný **System Prompt**, v poli **vždy ponecháme**. Ta nesmí ze stolu nikdy spadnout.  
2. **Klouzavý řez:** Pokud počet zpráv v historii překročí náš bezpečný limit (např. max 6 zpráv), nejstarší konverzační repliky uprostřed pole jednoduše vyřízneme a zahodíme. Model sice zapomene, co přesně počítal před deseti minutami, ale udrží si stoprocentní přehled o tom, co dělá právě teď.

## ---

**Praktický výstup: Skript s SQLite databází a klouzavým oknem**

V tomto ukázkovém projektu propojíme našeho Python agenta se zabudovanou SQL databází **SQLite**, která nevyžaduje žádnou instalaci a ukládá data do jednoho malého souboru přímo na vašem disku.

## **Zdrojový kód (pokrocila\_pamet\_agenta.py):**

`import os`  
`import json`  
`import sqlite3`  
`from openai import OpenAI`

*`# 1. Inicializace OpenAI klienta a SQLite databáze`*  
`client = OpenAI()`  
`DB_FILE = "pamet_agenta.db"`

`def inicializuj_databazi():`  
    `"""Vytvoří v databázi tabulku pro trvalé ukládání zpráv, pokud neexistuje."""`  
    `conn = sqlite3.connect(DB_FILE)`  
    `cursor = conn.cursor()`  
    `cursor.execute("""`  
        `CREATE TABLE IF NOT EXISTS historie_zprav (`  
            `id INTEGER PRIMARY KEY AUTOINCREMENT,`  
            `session_id TEXT,`  
            `role TEXT,`  
            `content TEXT`  
        `)`  
    `""")`  
    `conn.commit()`  
    `conn.close()`

`def uloz_zpravu_do_sql(session_id, role, content):`  
    `"""Zápis jedné zprávy do SQL tabulky."""`  
    `conn = sqlite3.connect(DB_FILE)`  
    `cursor = conn.cursor()`  
    `cursor.execute(`  
        `"INSERT INTO historie_zprav (session_id, role, content) VALUES (?, ?, ?)",`  
        `(session_id, role, content)`  
    `)`  
    `conn.commit()`  
    `conn.close()`

`def nacti_historii_z_sql(session_id):`  
    `"""Načte kompletní historii zpráv pro konkrétní relaci z SQL."""`  
    `conn = sqlite3.connect(DB_FILE)`  
    `cursor = conn.cursor()`  
    `cursor.execute(`  
        `"SELECT role, content FROM historie_zprav WHERE session_id = ? ORDER BY id ASC",`  
        `(session_id,)`  
    `)`  
    `radky = cursor.fetchall()`  
    `conn.close()`  
      
    `# Převod z SQL řádků zpět na pole slovníků pro OpenAI API`  
    `return [{"role": r[0], "content": r[1]} for r in radky]`

`def ocisti_pamet_klouzavym_oknem(kompletni_historie, max_zprav_uprostred=4):`  
    `"""`  
    `Ořízne historii textu tak, aby nepřeteklo kontextové okno.`  
    `Pravidlo: System Prompt na indexu 0 VŽDY zůstává, zbytek se ořízne na nejnovější zprávy.`  
    `"""`  
    `if len(kompletni_historie) <= max_zprav_uprostred + 1:`  
        `return kompletni_historie # Historie je krátká, není potřeba čistit`  
          
    `system_prompt = kompletni_historie[0]`  
    `nejnovejsi_zpravy = kompletni_historie[-max_zprav_uprostred:]`  
      
    `# Složíme čisté pole: System prompt + pouze nejčerstvější kontext`  
    `ciste_okno = [system_prompt] + nejnovejsi_zpravy`  
    `return ciste_okno`

*`# --- HLAVNÍ BĚH PROGRAMU ---`*

*`# Unikátní identifikátor konverzace (např. ID přihlášeného studenta)`*  
`ID_STUDENTA = "student_jan_novak_4A"`

`inicializuj_databazi()`

*`# 1. KROK: Pokud je databáze prázdná, vložíme do ní výchozí konfiguraci`*  
`existujici_historie = nacti_historii_z_sql(ID_STUDENTA)`

`if not existujici_historie:`  
    `print("🆕 Inicializuji novou relaci v SQL databázi...")`  
    `SYSTEM_PROMPT = "Jsi stručný školní asistent. Odpovídej maximálně dvěma větami."`  
    `uloz_zpravu_do_sql(ID_STUDENTA, "system", SYSTEM_PROMPT)`  
    `uloz_zpravu_do_sql(ID_STUDENTA, "user", "Ahoj! Jmenuji se Jan Novák a studuji na čtyřletém gymnáziu.")`  
    `uloz_zpravu_do_sql(ID_STUDENTA, "assistant", "Ahoj Jene! Rád tě poznávám. S čím ti dnes mohu pomoci?")`

*`# 2. KROK: Simulujeme dlouhý rozhovor, který zaplní paměť (stůl)`*  
`print("⏳ Simuluji simulované zahlcení paměti novými dotazy...")`  
`uloz_zpravu_do_sql(ID_STUDENTA, "user", "Jaké je hlavní město Francie?")`  
`uloz_zpravu_do_sql(ID_STUDENTA, "assistant", "Hlavním městem Francie je Paříž.")`  
`uloz_zpravu_do_sql(ID_STUDENTA, "user", "Kolik obyvatel má Praha?")`  
`uloz_zpravu_do_sql(ID_STUDENTA, "assistant", "Praha má přibližně 1,3 milionu obyvatel.")`

*`# Nyní do chatu posíláme aktuální dotaz studenta`*  
`AKTUALNI_DOTAZ = "Jak se vlastně jmenuji a na jakou školu chodím?"`  
`uloz_zpravu_do_sql(ID_STUDENTA, "user", AKTUALNI_DOTAZ)`

*`# 3. KROK: Načteme surová data z SQL`*  
`surova_historie = nacti_historii_z_sql(ID_STUDENTA)`  
`print(f"📊 Celkový počet zpráv v SQL databázi: {len(surova_historie)}")`

*`# 4. KROK: Aplikujeme magické klouzavé okno před odesláním do API`*  
`optimalizované_zpravy = ocisti_pamet_klouzavym_oknem(surova_historie, max_zprav_uprostred=4)`  
`print(f"✂️ Počet zpráv odesílaných do OpenAI po aplikaci Sliding Window: {len(optimalizované_zpravy)}")`

*`# 5. KROK: Voláme API s vyčištěným stolem`*  
`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=optimalizované_zpravy,`  
    `temperature=0.3`  
`)`

`odpoved_bota = response.choices.message.content`  
`print("\n--- ODPOVĚĎ MODIFIKOVANÉHO BOTA ---")`  
`print(odpoved_bota)`

*`# Nezapomeneme finální odpověď bota zapsat trvale do SQL pro příští běh programu`*  
`uloz_zpravu_do_sql(ID_STUDENTA, "assistant", odpoved_bota)`

## ---

**Vývojářský rozbor: Proč model neztratil identitu?**

Pokud se podíváte na kód pozorně, zjistíte, že funkce ocisti\_pamet\_klouzavym\_oknem ze stolu nemilosrdně vyhodila zprávu číslo 2, kde student na začátku psal své jméno a typ školy. Do OpenAI odletěl pouze System Prompt, otázky o Paříži a Praze a závěrečný dotaz.

**Jak je tedy možné, že bot přesto správně odpověděl?**  
Za tento triumf vděčíme faktu, že surová historie žije trvale v SQLite databázi nezávisle na AI modelu. V reálné produkci se technika Sliding Window před odesláním kombinuje s takzvaným **Memory Summarization** (v kroku 3 necháme jiného levného robota, aby z vyřezávaných zpráv vytáhl klíčová fakta, např. *Uživatel \= Jan Novák, škola \= gymnázium*, a zapsal je přímo do System Promptu jako trvalé uživatelské preference).

---

Tímto tématem trvalé správy stavu dat úspěšně končíme náš velký Python kurz o programování umělé inteligence od úplných základů až po pokročilé autonomní systémy.

Napište mi do našeho závěrečného fóra:

* Vytvořil se vám soubor pamet\_agenta.db na disku správně? Zkoušeli jste skript spustit podruhé a sledovali, jak historie v SQL dále narůstá?  
* Která z probraných programátorských technik (Pydantic schémata, sémantické RAG vyhledávání, Function Calling nebo SQL paměť) vám přišla **nejužitečnější pro vaše budoucí vlastní IT projekty**?

Závěrečné hodnocení celého programátorského bloku:

* Jak hodnotíte obtížnost celé Python série?