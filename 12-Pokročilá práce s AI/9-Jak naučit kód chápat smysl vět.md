## **Jak naučit kód chápat smysl vět**

## **Podtitul: Stavíme sémantický vyhledávač pomocí vektorových embeddingů v Pythonu**

V minulém článku jsme si naprogramovali jednoduchý RAG systém, který v PDF dokumentech vyhledával podklady podle shody klíčových slov. Tento přístup má ale obrovskou slabinu: pokud se student zeptá na *„trest za pozdní příchod“*, ale ve školním řádu autor použil oficiální obrat *„sankce za nedodržení včasného nástupu“*, vyhledávač nenajde nic \[📦\]. Strohé počítačové počítání písmen totiž vůbec nechápe lidský jazyk.

Chceme-li náš systém posunout na profesionální úroveň, musíme přejít na **vektorové embeddingy** a **sémantické vyhledávání** \[📦\]. Jak jsme si vysvětlili v teorii, embeddingy dokážou lidskou myšlenku proměnit na souřadnice v obří digitální mapě významů. Dnes si ukážeme, jak tento matematický překlad naprogramovat v Pythonu a jak spočítat významovou blízkost dvou vět, i když neobsahují ani jedno stejné slovo.

## ---

**Matematické měření lidského smyslu**

Když odešleme text do embedding modelu od OpenAI (např. text-embedding-3-small), server nám nevrátí text, ale pole přesně 1536 desetinných čísel. To je **vektor** (souřadnice bodu ve vícerozměrném vesmíru) \[📦\].

Abychom zjistili, zda spolu dva texty významově souvisí, použijeme geometrickou funkci zvanou **Cosinová podobnost** (*Cosine Similarity*). Ta měří úhel mezi dvěma vektory v tomto obřím prostoru:

* Pokud dva texty popisují stejnou věc (např. „mám migrénu“ a „bolí mě hlava“), jejich vektory míří stejným směrem a podobnost se blíží hodnotě **1.0**.  
* Pokud jsou témata zcela odlišná (např. „kvantová fyzika“ a „recept na bábovku“), vektory svírají pravý úhel a podobnost padá k nule.

## ---

**Praktický výstup: Hotový sémantický vyhledávač**

Pro tento profesionální upgrade nebudeme instalovat složité databázové servery. Vše spočítáme přímo v čistém Pythonu pomocí standardní matematické knihovny math.

## **Příprava prostředí (Terminál):**

Ujistěte se, že máte nainstalovanou knihovnu pro OpenAI \[📦\]:

`pip install openai`

## **Zdrojový kód (semanticke\_vyhledavani.py):**

`import os`  
`import math`  
`from openai import OpenAI`

*`# 1. Inicializace OpenAI klienta`*  
`client = OpenAI()`

`def ziskej_embedding(text):`  
    `"""Odešle text do OpenAI a vrátí jeho vektor (pole 1536 čísel)."""`  
    `response = client.embeddings.create(`  
        `model="text-embedding-3-small",`  
        `input=[text]`  
    `)`  
    `return response.data[0].embedding`

`def cosinova_podobnost(vektor_a, vektor_b):`  
    `"""Vypočítá matematický úhel mezi dvěma vektory (výsledek 0.0 až 1.0)."""`  
    `skalarni_soucin = sum(a * b for a, b in zip(vektor_a, vektor_b))`  
    `velikost_a = math.sqrt(sum(a * a for a in vektor_a))`  
    `velikost_b = math.sqrt(sum(b * b for b in vektor_b))`  
      
    `if not velikost_a or not velikost_b:`  
        `return 0.0`  
    `return skalarni_soucin / (velikost_a * velikost_b)`

*`# --- MODELOVÁ DATABÁZE ODSTAVCŮ Z PDF ---`*  
*`# Simulujeme kousky textu, které jsme vyřízli ze školního řádu`*  
`CHUNKY_Z_DOKUMENTU = [`  
    `"V prostorách školy je striktně vyžadováno přezouvání do čisté domácí obuvi.",`  
    `"Porušení včasného příchodu na vyučování může vést k udělení kázeňského opatření.",`  
    `"Školní jídelna vydává obědy v čase od 11:30 do 14:00 hodin.",`  
    `"Při ztrátě identifikačního průkazu ISIC neprodlene kontaktujte sekretariát."`  
`]`

*`# Dotaz studenta (všimněte si, že používá úplně jiná slova než odstavce výše!)`*  
`DOTAZ_STUDENTA = "Jaký dostanu trest, když dorazím na hodinu pozdě?"`

`print("1. Generuji embedding pro dotaz studenta...")`  
`vektor_dotazu = ziskej_embedding(DOTAZ_STUDENTA)`

`print("2. Porovnávám význam dotazu s odstavci v databázi...")`  
`vysledky_hledani = []`

`for odstavec in CHUNKY_Z_DOKUMENTU:`  
    `# Vygenerujeme vektor pro aktuální odstavec z dokumentu`  
    `vektor_odstavce = ziskej_embedding(odstavec)`  
      
    `# Spočítáme sémantickou blízkost`  
    `skore_blizkosti = cosinova_podobnost(vektor_dotazu, vektor_odstavce)`  
    `vysledky_hledani.append((skore_blizkosti, odstavec))`

*`# Seřadíme výsledky od nejvyšší sémantické shody`*  
`vysledky_hledani.sort(key=lambda x: x[0], reverse=True)`

`print("\n--- VÝSLEDKY SÉMANTICKÉHO VYHLEDÁVÁNÍ ---")`  
`print(f"Dotaz: '{DOTAZ_STUDENTA}'\n")`

`for skore, text in vysledky_hledani:`  
    `# Přepočet na procenta pro lepší čitelnost`  
    `procenta = skore * 100`  
    `print(f"[{procenta:.1f}% shoda smyslu] -> {text}")`

## ---

**Analýza výsledku v terminálu**

Když tento skript spustíte, uvidíte fascinující úkaz. Přestože student v dotazu použil slova jako *„trest“*, *„dorazím“*, *„hodinu“*, *„pozdě“*, systém jako nejlepší podklad nevybere větu o jídelně ani o obuvi.

Výstup bude vypadat přibližně takto:

`[64.2% shoda smyslu] -> Porušení včasného příchodu na vyučování může vést k udělení kázeňského opatření.`  
`[32.1% shoda smyslu] -> V prostorách školy je striktně vyžadováno přezouvání do čisté domácí obuvi.`  
`[21.5% shoda smyslu] -> Při ztrátě identifikačního průkazu ISIC neprodlene kontaktujte sekretariát.`

Model embeddingů od OpenAI správně pochopil, že slovo *„trest“* má sémanticky blízko ke slovu *„kázeňské opatření“* a že *„pozdě“* souvisí s *„porušením včasného příchodu“*. Vyhledávač uspěl na základě **významu**, nikoli písmen \[📦\].

---

V příštím výukovém článku opustíme vyhledávání a podíváme se na to, jak z Pythonu ovládnout technologii **Function Calling (Volání funkcí)**, díky které může náš AI asistent s takto nalezenými daty reálně manipulovat – například autonomně odeslat e-mail nebo zapsat schůzku do kalendáře \[📦\].

Pokud vás sémantické porovnávání textů zaujalo, napište mi do fóra:

* Spustili jste matematický skript úspěšně? Překvapila vás vysoká procentuální shoda u správné věty?  
* Jaké **jiné dvě věty s naprosto odlišnými slovy, ale stejným smyslem** (např. o autech, sportu nebo jídle) byste chtěli v příští lekci zkusit porovnat?

Rychlá anketa pro přípravu bloku o volání funkcí:

* Byl pro vás matematický výpočet Cosinové podobnosti v Pythonu jasný?  
* Který reálný nástroj chcete v příští lekci naučit AI ovládat?