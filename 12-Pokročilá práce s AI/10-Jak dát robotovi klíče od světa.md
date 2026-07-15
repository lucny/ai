## **Jak dát robotovi klíče od světa**

## **Podtitul: Programujeme Function Calling (volání funkcí) s OpenAI v Pythonu**

V předchozích článcích jsme si ukázali, jak z AI dostat strukturovaný JSON a jak ji naučit sémanticky vyhledávat v PDF souborech. Naše umělá inteligence už tedy umí skvěle číst a analyzovat. Stále je to ale jen pasivní poradce. Pokud jí napíšete: *„Domluv mi konzultaci na zítra ve 14:00,“* model vám sice zdvořile odpoví, že to zkusí, ale sám do kalendáře nic nezapíše. Nemá ruce.

Chceme-li z chatbota vytvořit skutečného autonomního agenta, musíme ovládnout technologii **Function Calling** (volání funkcí) \[📦\]. Jak jsme si vysvětlili v úvodu do nástrojů, tato funkce neumožňuje AI, aby kód sama spustila, ale dává jí schopnost **vytáhnout z lidské řeči přesné parametry a vybrat správný program**, který máme na svém počítači spustit my.

## ---

**Jak funguje smyčka volání funkcí?**

Celý proces probíhá ve čtyřech rychlých krocích:

1. **Představení nástrojů:** Při volání API pošleme do OpenAI nejen dotaz uživatele, ale i technický popis funkcí, které máme v Pythonu připravené (např. jméno funkce, popis a očekávané parametry) \[📦\].  
2. **Rozhodnutí AI:** Model dotaz zanalyzuje. Pokud uživatel chce jen povídat, odpoví textem. Pokud ale uživatel napíše *„Pošli e-mail učiteli“*, AI se rozhodne zavolat nástroj. Vrátí nám instrukci: *„Spusť funkci posli\_email s parametry adresa='...' a text='...'“* \[📦\].  
3. **Fyzická exekuce v Pythonu:** Náš Python skript tuto instrukci zachytí, vezme parametry od AI a **reálně spustí** náš lokální kód (např. odešle e-mail přes SMTP server) \[📦\].  
4. **Interpretace výsledku:** Výsledek spuštění (např. *„E-mail úspěšně odeslán“*) pošleme zpět do AI. Model si zprávu přečte a uživateli lidsky odpoví: *„Hotovo, odeslal jsem to.“*

## ---

**Praktický výstup: Školní asistent, který odesílá e-maily**

V tomto ukázkovém skriptu si naprogramujeme bezpečný modelový systém, který dokáže zanalyzovat lidský příkaz a převést ho na exaktní Python operaci.

## **Příprava prostředí (Terminál):**

Ujistěte se, že máte nainstalovanou knihovnu pro OpenAI a Pydantic \[📦\]:

`pip install openai pydantic`

## **Zdrojový kód (function\_calling\_agent.py):**

`import os`  
`import json`  
`from openai import OpenAI`  
`from pydantic import BaseModel, Field`

*`# 1. Inicializace klienta`*  
`client = OpenAI()`

*`# --- DEFINICE REÁLNÉHO PYTHON NÁSTROJE ---`*  
`def posli_email_uciteli(komu: str, predmet: str, telo_zpravy: str):`  
    `"""Tato funkce simuluje reálné odeslání e-mailu přes poštovní server."""`  
    `print("\n⚡ [PYTHON EXEKUCE]: Spouštím reálný kód pro odeslání e-mailu...")`  
    `print(f"   Adresát: {komu}")`  
    `print(f"   Předmět: {predmet}")`  
    `print(f"   Text: {telo_zpravy}")`  
    `print("⚡ [PYTHON EXEKUCE]: E-mail byl úspěšně doručen do schránky.")`  
    `return {"status": "success", "message": "Email was successfully sent via SMTP."}`

*`# 2. Definujeme schéma parametrů funkce pomocí Pydantic`*  
`class PosliEmailSchema(BaseModel):`  
    `komu: str = Field(description="E-mailová adresa vyučujícího (např. novak@skola.cz).")`  
    `predmet: str = Field(description="Stručný a výstižný předmět e-mailu.")`  
    `telo_zpravy: str = Field(description="Formální a slušné tělo e-mailu v češtině, podepsané jménem studenta.")`

*`# Surový příkaz od studenta v chatu`*  
`PRIKAZ_STUDENTA = "Napiš panu učiteli Novákovi na novak@skola.cz, že zítra nepřijdu na informatiku kvůli autoškole. Jsem Jan Novák."`

`print(f"Uživatel píše: '{PRIKAZ_STUDENTA}'")`  
`print("1. Posílám dotaz do OpenAI a nabízím nástroj 'posli_email_uciteli'...")`

*`# 3. První volání API - předáváme seznam dostupných nástrojů (tools)`*  
`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi užitečný školní asistent. K dispozici máš nástroje pro odesílání zpráv."},`  
        `{"role": "user", "content": PRIKAZ_STUDENTA}`  
    `],`  
    `# --- TADY MODELU UKAZUJEME NAŠE RUCE (NÁSTROJE) ---`  
    `tools=[`  
        `{`  
            `"type": "function",`  
            `"function": {`  
                `"name": "posli_email_uciteli",`  
                `"description": "Automaticky sestaví a odešle formální e-mail vyučujícímu.",`  
                `"parameters": PosliEmailSchema  # OpenAI automaticky přeloží Pydantic třídu na JSON schéma`  
            `}`  
        `}`  
    `],`  
    `temperature=0.2`  
`)`

`zprava_modelu = response.choices[0].message`

*`# 4. Kontrolujeme, zda se model rozhodl vyvolat naši funkci`*  
`if zprava_modelu.tool_calls:`  
    `volani_funkce = zprava_modelu.tool_calls[0]`  
    `jmeno_funkce = volani_funkce.function.name`  
      
    `print(f"2. AI model se rozhodl aktivovat nástroj: '{jmeno_funkce}'")`  
      
    `if jmeno_funkce == "posli_email_uciteli":`  
        `# AI vrátila parametry v textovém formátu JSON, naparsujeme je`  
        `parametry = json.loads(volani_funkce.function.arguments)`  
          
        `# 3. KROK: Náš Python kód fyzicky spustí lokální funkci s daty od AI`  
        `vysledek_nastroje = posli_email_uciteli(`  
            `komu=parametry["komu"],`  
            `predmet=parametry["predmet"],`  
            `telo_zpravy=parametry["telo_zpravy"]`  
        `)`  
          
        `# 4. KROK: Pošleme výsledek z exekuce zpět do AI, aby dokončila konverzaci`  
        `print("4. Posílám výsledek exekuce zpět do AI pro finální interpretaci...")`  
        `finalni_response = client.chat.completions.create(`  
            `model="gpt-4o",`  
            `messages=[`  
                `{"role": "system", "content": "Jsi školní asistent. Informuj studenta o výsledku akce."},`  
                `{"role": "user", "content": PRIKAZ_STUDENTA},`  
                `zprava_modelu, # Musíme poslat i původní rozhodnutí modelu o volání funkce`  
                `{`  
                    `"role": "tool",`  
                    `"tool_call_id": volani_funkce.id,`  
                    `"name": jmeno_funkce,`  
                    `"content": json.dumps(vysledek_nastroje) # Textový výstup z naší Python funkce`  
                `}`  
            `]`  
        `)`  
          
        `print("\n--- FINÁLNÍ REAKCE BOTA PRO STUDENTAV CHATU ---")`  
        `print(finalni_response.choices[0].message.content)`  
`else:`  
    `print("\n--- REAKCE BOTA (Model nevyužil žádný nástroj) ---")`  
    `print(zprava_modelu.content)`

## ---

**Proč je tento přístup revoluční a bezpečný?**

* **Lidský dohled pod kontrolou:** Všimněte si, že AI model nespouští funkci posli\_email\_uciteli sám. Pouze vygeneruje parametry \[📦\]. Vy jako programátoři držíte otěže pevně v rukou. Mezi Krok 2 a Krok 3 můžete vložit schvalovací hradlo Human-in-the-Loop (např. zobrazit tlačítko *„Opravdu odeslat?“*), a zabránit tak nechtěným akcím.  
* **Strukturovaná extrakce:** AI dokázala z chaotické věty automaticky vyřadit textovou vatu, pochopila, kdo e-mail posílá, komu patří adresa, a stylizovala text do bezchybné formální češtiny, aniž byste museli psát složité regulární výrazy.

---

V příštím výukovém článku propojíme vše, co jsme se v programátorském bloku naučili, a podíváme se na téma **Automatizace není agent (Stavíme ReAct smyčku v Pythonu)**, kde naučíme našeho bota používat více těchto nástrojů opakovaně za sebou, dokud složitý cíl autonomně nesplní \[📦\].

Pokud vás volání Python funkcí pomocí umělé inteligence zaujalo, napište mi do fóra:

* Vyzkoušeli jste skript úspěšně? Sestavil model dostatečně slušné tělo e-mailu pro pana učitele?  
* Jakou **další užitečnou funkci** (např. zapis\_do\_souboru, spocitej\_prumer, over\_volne\_mistnosti) byste chtěli svého asistenta naučit ovládat v příští lekci?

Rychlá zpětná vazba pro ladění další lekce o autonomních agentech:

* Byl pro vás dvoukrokový proces komunikace s API (posílání výsledků zpět do AI) srozumitelný?  
* Chcete v příští lekci o stavbě autonomního agenta vidět: