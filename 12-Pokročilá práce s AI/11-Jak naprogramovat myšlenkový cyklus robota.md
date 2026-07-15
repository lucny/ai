## **Jak naprogramovat myšlenkový cyklus robota**

## **Podtitul: Stavíme autonomní ReAct smyčku pomocí cyklu while v Pythonu**

V předchozí lekci jsme si ukázali, jak naučit AI ovládat jeden externí nástroj pomocí Function Calling. Model dostal příkaz, vybral funkci, náš Python kód ji spustil a bylo hotovo. Jenže skutečný svět málokdy nabízí takto jednoduché, jednokrokové úkoly. Co když po asistentovi chceme komplexní cíl? Například: *„Zjisti z internetu zítřejší počasí v Opavě, porovnej ho s dnešním a pokud bude pršet, zapiš mi do kalendáře upomínku 'Vzít si deštník'.“*

Aby AI takové zadání zvládla, musí umět plánovat v čase. Jak jsme si vysvětlili v teoretické lekci o smyčce uvažování, agent se musí točit v cyklu **Uvažuj – Jednej – Pozoruj** (ReAct architektura) \[📦\]. Dnes si tento motor autonomního agenta kompletně naprogramujeme v Pythonu pomocí cyklu while. Naučíme stroj uvažovat v krocích, pamatovat si průběžný stav a hlavně – implementujeme přísné bezpečnostní brzdy, aby se nám robot nezacyklil a nepropálil finanční kredit.

## ---

**Mechanika autonomní while smyčky**

Když klasický programátor píše cyklus while, definuje pevnou podmínku (např. while pocet \< 10). U autonomního agenta cyklus běží tak dlouho, dokud si **samotná umělá inteligence uvnitř své myšlenkové smyčky neuvědomí, že cíl byl splněn**, nebo dokud nenarazí na hardwarový limit.

Celý proces v Pythonu vypadá následovně:

1. **Příprava paměti (State):** Vytvoříme pole messages, do kterého na začátku vložíme přísný System Prompt (ústavu agenta) a cíl od uživatele. Tato paměť s námi poletí každým otočením cyklu.  
2. **Start cyklu (while True):** Probudíme model a zeptáme se ho: *„Zde je cíl a zde je historie tvých dosavadních kroků. Co uděláš teď?“* \[📦\]  
3. **Vnitřní monolog (Thought):** Model se zamyslí a vypíše svůj plán. Následně buď vyvolá nástroj (Action), nebo prohlásí, že úkol úspěšně dokončil.  
4. **Exekuce a Pozorování (Observation):** Pokud AI vyvolala nástroj, náš Python kód ho spustí, zachytí výsledek, přibalí ho jako novou zprávu na konec pole messages a cyklus se otočí do dalšího kola.  
5. **Aktivace brzd:** Na každém konci cyklu zvýšíme počítadlo iterací. Pokud robot do určitého počtu kroků cíl nesplní, cyklus násilně utneme, abychom předešli finančnímu krvácení.

## ---

**Praktický výstup: Plně autonomní agent v Pythonu**

V tomto skriptu naprogramujeme agenta, který dostane dva jednoduché nástroje: kalkulačku a vyhledávač známek. Zadáme mu složitý, provázaný úkol a necháme ho, aby si cestu k cíli vymyslel a odřídil úplně sám.

## **Příprava prostředí (Terminál):**

`pip install openai pydantic`

## **Zdrojový kód (autonomni\_agent.py):**

`import os`  
`import json`  
`from openai import OpenAI`  
`from pydantic import BaseModel, Field`

*`# 1. Inicializace OpenAI klienta`*  
`client = OpenAI()`

*`# --- DEFINICE MOCKOVANÝCH NÁSTROJŮ PRO AGENTA ---`*

`def nastroj_vytahni_znamky(jmeno_studenta: str):`  
    `"""Simuluje vytažení známek z databáze Bakaláři."""`  
    `print(f"   [NÁSTROJ EXEKUCE]: Hledám v databázi známky pro: {jmeno_studenta}...")`  
    `if "novak" in jmeno_studenta.lower():`  
        `return {"status": "success", "data":}`  
    `return {"status": "success", "data": []}`

`def nastroj_kalkulacka(matematicky_vyraz: str):`  
    `"""Bezpečně spočítá matematický výraz."""`  
    `print(f"   [NÁSTROJ EXEKUCE]: Počítám matematický výraz: '{matematicky_vyraz}'...")`  
    `try:`  
        `# Použijeme bezpečné vyhodnocení matematiky přes eval v omezeném prostředí`  
        `vysledek = eval(matematicky_vyraz, {"__builtins__": None}, {})`  
        `return {"status": "success", "result": float(vysledek)}`  
    `except Exception as e:`  
        `return {"status": "error", "message": str(e)}`

*`# Schémata pro OpenAI API pomocí Pydantic`*  
`class ZnamkySchema(BaseModel):`  
    `jmeno_studenta: str = Field(description="Celé jméno studenta (např. Jan Novák).")`

`class KalkulackaSchema(BaseModel):`  
    `matematicky_vyraz: str = Field(description="Čistě matematický výraz k vyhodnocení, např. (3+4+2)/3.")`

*`# Seznam nástrojů, které dáváme agentovi k dispozici`*  
`DOSTUPNE_NASTROJE = [`  
    `{`  
        `"type": "function",`  
        `"function": {`  
            `"name": "nastroj_vytahni_znamky",`  
            `"description": "Vytáhne pole historických známek studenta z databáze.",`  
            `"parameters": ZnamkySchema`  
        `}`  
    `},`  
    `{`  
        `"type": "function",`  
        `"function": {`  
            `"name": "nastroj_kalkulacka",`  
            `"description": "Provede přesný matematický výpočet průměru nebo rovnice.",`  
            `"parameters": KalkulackaSchema`  
        `}`  
    `}`  
`]`

*`# --- MOTOR AUTONOMNÍHO AGENTA ---`*

`ZADANI_UZIVATELE = "Zjisti známky studenta Jana Nováka, spočítej z nich přesný průměr a napiš mi výsledek."`

*`# Inicializace paměti agenta (Shared State)`*  
`konverzace = [`  
    `{`  
        `"role": "system",`   
        `"content": (`  
            `"Jsi autonomní školní agent. Tvým úkolem je splnit cíl uživatele. "`  
            `"Uvažuj v krocích. Vždy se nejprve zamysli, jaký krok uděláš, a pokud potřebuješ data, "`  
            `"vyvolej odpovídající nástroj. Jakmile máš všechny podklady pro splnění cíle, "`  
            `"napiš uživateli finální lidskou odpověď."`  
        `)`  
    `},`  
    `{"role": "user", "content": ZADANI_UZIVATELE}`  
`]`

*`# --- NASTAVENÍ BEZPEČNOSTNÍCH BRZD ---`*  
`MAX_KROKU = 5`  
`aktualni_krok = 0`  
`agent_bezi = True`

`print(f"🚀 Spouštím autonomního agenta s cílem: '{ZADANI_UZIVATELE}'\n")`

`while agent_bezi:`  
    `aktualni_krok += 1`  
    `print(f"🎬 --- OTOČENÍ SMYČKY ČÍSLO: {aktualni_krok} / {MAX_KROKU} ---")`  
      
    `# Hlídáme tvrdou stopku, aby se robot nezacyklil`  
    `if aktualni_krok > MAX_KROKU:`  
        `print("🛑 [BRZDA AKTIVOVÁNA]: Agent překročil maximální počet kroků. Násilně ukončuji cyklus.")`  
        `print("🚨 Fallback: Úkol se nepodařilo autonomně vyřešit v limitu.")`  
        `break`  
          
    `# Voláme model a posíláme mu celou historii jeho myšlenek a pozorování`  
    `response = client.chat.completions.create(`  
        `model="gpt-4o",`  
        `messages=konverzace,`  
        `tools=DOSTUPNE_NASTROJE,`  
        `temperature=0.2 # Nízká teplota drží logické uvažování pevně v mantinelech`  
    `)`  
      
    `zprava_modelu = response.choices.message`  
    `# Uložíme myšlenku modelu do naší průběžné paměti`  
    `konverzace.append(zprava_modelu)`  
      
    `# SCÉNÁŘ A: Model se rozhodl použít nástroj`  
    `if zprava_modelu.tool_calls:`  
        `for volani in zprava_modelu.tool_calls:`  
            `jmeno_funkce = volani.function.name`  
            `parametry = json.loads(volani.function.arguments)`  
              
            `print(f"🧠 [MYŠLENKA AI]: Chci spustit nástroj '{jmeno_funkce}' s parametry {parametry}")`  
              
            `# Fyzická exekuce v Pythonu podle výběru AI`  
            `if jmeno_funkce == "nastroj_vytahni_znamky":`  
                `vysledek = nastroj_vytahni_znamky(parametry["jmeno_studenta"])`  
            `elif jmeno_funkce == "nastroj_kalkulacka":`  
                `vysledek = nastroj_kalkulacka(parametry["matematicky_vyraz"])`  
            `else:`  
                `vysledek = {"status": "error", "message": "Neznámý nástroj."}`  
                  
            `print(f"👁️ [POZOROVÁNÍ PRO AI]: Výsledek nástroje je: {vysledek}")`  
              
            `# Zapíšeme výsledek z reálného světa jako pozorování zpět do paměti agenta`  
            `konverzace.append({`  
                `"role": "tool",`  
                `"tool_call_id": volani.id,`  
                `"name": jmeno_funkce,`  
                `"content": json.dumps(vysledek)`  
            `})`  
              
    `# SCÉNÁŘ B: Model nepoužil žádný nástroj = došel k finálnímu závěru`  
    `else:`  
        `print("🏁 [CÍL DOSAŽEN]: Agent ukončil plánování a vystupuje ze smyčky while.")`  
        `print("\n--- FINÁLNÍ VÝSTUP AUTONOMNÍHO AGENTA ---")`  
        `print(zprava_modelu.content)`  
        `agent_bezi = False`

## ---

**Inženýrská pitva běžícího kódu**

Když tento skript spustíte, uvidíte v terminálu úchvatný řetězec logických rozhodnutí. Sledujte, jak se zaplnila paměť a jak se while smyčka reálně otočila:

* **1\. Otočení cyklu:** AI se podívá na prázdnou historii a zadání. Uvědomí si: *„Nemohu spočítat průměr, dokud neznám známky.“* Vyvolá funkci nastroj\_vytahni\_znamky pro Jana Nováka. Python kód ji spustí a vrátí pole \[3, 4, 2, 5, 2\].  
* **2\. Otočení cyklu:** Model má nyní v paměti původní zadání i výsledek prvního kroku. Přemýšlí: *„Už mám známky. Teď musím spočítat jejich průměr. Sečtu je a vydělím pěti.“* Vyvolá funkci nastroj\_kalkulacka s výrazem (3+4+2+5+2)/5. Python kód spočítá a vrátí hodnotu 3.2.  
* **3\. Otočení cyklu:** Model se znovu podívá do pole zpráv. Vidí, že už zná známky i přesný průměr. Vyhodnotí, že cíl byl stoprocentně splněn. Nevyvolá žádný nástroj, vystoupí ze scénáře A a vypíše vám lidský závěr: *„Průměr známek studenta Jana Nováka je přesně 3.2.“* Cyklus se vypne.

Tímto způsobem jste naprogramovali skutečně inteligentní, flexibilní motor, který dokáže řešit provázané úkoly v autonomním čase.

---

V příštím výukovém článku se podíváme na téma **Paměť agenta není lidská paměť**, kde se naučíme, jak pole konverzace (messages) čistit, ukládat do SQL databází a jak zabránit tomu, aby při stotaktovém běhu cyklu while model zčistajasna nezhloupnul kvůli přetečení paměťového okna (pracovního stolu).

Pokud vás stavba vnitřního motoru agenta v Pythonu zaujala, napište mi do fóra:

* Proběhlo vám třífázové otočení cyklu v terminálu v pořádku?  
* Zkusili jste nasadit naši bezpečnostní brzdu Max Kroků na hodnotu 1 a sledovali, jak se program bezpečně zachránil před nedokončeným úkolem?

Rychlá zpětná vazba pro přípravu lekce o pokročilé paměti:

* Byl pro vás princip ukládání historie kroků do pole 'konverzace' srozumitelný?  
* Co v příštím článku o správě stavu a paměti chcete vidět nejvíce?