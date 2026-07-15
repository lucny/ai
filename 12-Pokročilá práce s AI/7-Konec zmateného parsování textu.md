## **Konec zmateného parsování textu**

## **Podtitul: Využíváme Structured Outputs a knihovnu Pydantic v Pythonu**

Když necháte umělou inteligenci vygenerovat data pro vaši aplikaci (například seznam slovíček nebo hlášení o chybách), standardně vám vrátí běžný text \[📦\]. Vy jako programátoři ale potřebujete strukturovaný formát – nejčastěji **JSON**. Můžete sice v promptu model prosit, aby psal pouze čistý JSON, ale AI občas neposlechne \[📦\]. Přidá před něj větu *„Zde je tvůj JSON:“*, zabalí ho do zpětných uvozovek nebo v něm udělá překlep a chybějící čárka vám následně shodí celý navazující program.

S příchodem funkce **Structured Outputs** (Strukturované výstupy) od OpenAI a v kombinaci s knihovnou **Pydantic** v Pythonu je tento problém nadobro vyřešen. Modelu už neposkytujeme jen textový popis, ale rovnou technické schéma. AI je pak na úrovni samotné neuronové sítě stoprocentně nucena toto schéma dodržet.

## ---

**Co je to knihovna Pydantic?**

**Pydantic** je nejoblíbenější knihovna v Pythonu pro validaci dat. Umožňuje nám vytvořit třídu (Class), ve které přesně definujeme, jaké vlastnosti a jaké datové typy musí výsledný objekt mít. Moderní API od OpenAI dokáže tuto Python třídu přečíst, přeložit si ji do schématu a donutit model, aby svá slova poskládal přesně do těchto připravených chlívečků \[📦\].

## ---

**Praktický výstup: Generátor školních slovníčků**

Pojďme si ukázat integraci v praxi. Naším úkolem je vytvořit skript, který z libovolného textu vytáhne cizí slovíčka, přeloží je do češtiny, určí jejich slovní druh a ohodnotí jejich náročnost. Chceme, aby výstupem byl dokonale čistý Python objekt, se kterým můžeme v kódu okamžitě dál pracovat (např. ho uložit do SQL databáze).

## **Příprava prostředí (Terminál):**

Kromě knihovny openai si musíme nainstalovat také pydantic \[📦\]:

`pip install openai pydantic`

## **Zdrojový kód (generator\_slovnicek.py):**

`import os`  
`from typing import List`  
`from openai import OpenAI`  
`from pydantic import BaseModel, Field`

*`# 1. Inicializace klienta`*  
`client = OpenAI()`

*`# 2. Definujeme strukturu JEDNOHO slovíčka pomocí Pydantic`*  
`class Slovicko(BaseModel):`  
    `original: str = Field(description="Původní anglické slovo.")`  
    `preklad: str = Field(description="Přesný český překlad.")`  
    `slovni_druh: str = Field(description="Zvol pouze: podstatne jmeno, sloveso, pridavne jmeno, prislovce.")`  
    `narocnost: int = Field(description="Obtížnost slova na škále od 1 (nejlehčí) do 5 (nejtěžší).")`

*`# 3. Definujeme FINÁLNÍ strukturu odpovědi (seznam slovíček)`*  
`class SlovnicekVystup(BaseModel):`  
    `tema: str = Field(description="Hlavní téma, kterého se text týká.")`  
    `pocet_slov: int = Field(description="Celkový počet úspěšně vytažených slov.")`  
    `seznam_slov: List[Slovicko] = Field(description="Seznam všech nalezených slovíček.")`

*`# Surový text, ze kterého chceme data vytáhnout`*  
`TEXT_Z_UCEBNICE = """`  
`Artificial intelligence is a fascinating branch of computer science.`   
`Engineers build complex networks to simulate human thinking.`   
`However, development is very expensive and requires massive data.`  
`"""`

`print("Posílám dotaz do OpenAI a vyžaduji strukturovaný výstup...")`

*`# 4. Voláme API s parametrem response_format`*  
`response = client.beta.chat.completions.parse(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi precizní jazykový analytik. Vytáhni z textu klíčová anglická slovíčka."},`  
        `{"role": "user", "content": TEXT_Z_UCEBNICE}`  
    `],`  
    `# --- TADY AKTIVUJEME STRUKTUROVANÝ VÝSTUP ---`  
    `response_format=SlovnicekVystup,`  
    `temperature=0.2`  
`)`

*`# 5. API automaticky naparsovalo výstup do naší Pydantic třídy`*  
`data: SlovnicekVystup = response.choices.message.parsed`

*`# 6. S daty pracujeme jako s běžným Python objektem (žádné json.loads() není potřeba!)`*  
`print("\n--- DATA BYLA ÚSPĚŠNĚ VYTAŽENA ---")`  
`print(f"Téma textu: {data.tema.upper()}")`  
`print(f"Počet nalezených slovíček: {data.pocet_slov}")`  
`print("-" * 40)`

`for s in data.seznam_slov:`  
    `print(f"🇬🇧 {s.original} -> 🇨🇿 {s.preklad}")`  
    `print(f"   [Druh: {s.slovni_druh} | Obtížnost: {s.narocnost}/5]")`  
    `print("-" * 40)`

## ---

**Proč je tento přístup revoluční?**

Pokud tento skript spustíte, na obrazovce neuvidíte žádné textové povídání ani zbytečné uvozovky. Získáte čistě strukturovaný výpis.

Hlavní výhody této programátorské metody jsou:

* **Typová bezpečnost (Type Safety):** Pokud jste definovali, že narocnost je celé číslo (int), model má matematicky zakázáno do této kolonky vrátit text (např. "těžké"). Vrátí vždy číslo \[📦\].  
* **Žádné selhání parsování:** Tradiční parsování pomocí json.loads(response\_text) občas vyhodilo chybu JSONDecodeError. S funkcí Structured Outputs tato chyba stoprocentně mizí.  
* **Autodokumentace:** Popisky, které napíšete do parametru Field(description="..."), slouží přímo jako instrukce pro model. AI z nich pochopí, co má do dané proměnné zapsat.

---

V příštím výukovém článku opustíme jednoduché struktury a podíváme se na to, jak z Pythonu vytvořit **Asistenta s dokumenty (RAG systém)**, který dokáže prohledávat rozsáhlé PDF soubory, aniž by mu přetekla operační paměť \[📦\].

Pokud vás propojování Pydantic a OpenAI zaujalo, napište mi do fóra:

* Spustili jste skript úspěšně? Jaké **téma textu** vám model pro ukázkový úryvek vyhodnotil?  
* Pro jaká **jiná strukturovaná data** (např. předpověď počasí, sportovní tabulka, rozvrh hodin) byste chtěli Pydantic schéma navrhnout v příští lekci?

Rychlé hodnocení pro přípravu další lekce:

* Byl pro vás koncept Pydantic schémat srozumitelný?  
* Co chcete v příštím článku o RAG systémech vidět nejvíce?