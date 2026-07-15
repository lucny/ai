## **Proč jeden agent někdy nestačí**

## **Podtitul: Specializace, oddělení rolí a rozsáhlý kontext**

Když začínáte stavět systémy s umělou inteligencí, přirozeně tíhnete k vytvoření jednoho „vševědoucího“ superagenta. Chcete po něm, aby uměl programovat, vyhledávat na webu, psát tiskové zprávy, a ještě k tomu kontrolovat účetnictví. Jenže v IT platí stejné pravidlo jako v lidské společnosti: univerzální kutil sice zvládne všechno, ale nic neudělá na špičkové úrovni. Jakmile před jednoho AI agenta postavíte příliš komplexní úkol, jeho efektivita se zhroutí. Začne zapomínat zadání, plést si nástroje a kupit logické chyby. Řešením je přechod na **multi-agentní architekturu** \[2\] – vytvoření týmu specializovaných digitálních pracovníků, kteří spolu komunikují jako kolegové v kanceláři.

## **Šest důvodů, proč práci rozdělit mezi více agentů**

Rozbití jednoho velkého monolitu do sítě menších, spolupracujících agentů přináší zásadní technické výhody:

* **Různé odbornosti:** Každý agent může být poháněn jiným jazykovým modelem a vybaven jinými systémovými instrukcemi. Agent-analytik potřebuje chladnou matematickou logiku, zatímco Agent-copywriter potřebuje kreativnější model s bohatou slovní zásobou.  
* **Různé nástroje (Separation of Tools):** Pokud dáte jednomu agentovi k dispozici 30 různých API nástrojů, zmatete ho. Často vybere nesprávnou funkci s nevhodnými parametry. Když nástroje rozdělíte (např. programátor dostane přístup k databázi, grafik k Midjourney), riziko chybného vyvolání klesne na minimum.  
* **Oddělení tvorby a kontroly (Coder vs. Reviewer):** AI modely mají kvůli své statistické povaze slepá místa a po svém vlastním textu chyby neodhalí. V multi-agentním systému jeden agent text vytvoří a druhý – nezávislý editor – ho nekompromisně zkontroluje podle zadání a vrátí k přepracování.  
* **Paralelní zpracování:** Jeden agent musí postupovat lineárně krok za krokem. Pokud potřebujete zanalyzovat 50 různých školních zpráv, tým padesáti specializovaných agentů se může do práce pustit ve stejnou sekundu a výsledek složit dohromady za zlomek času.  
* **Omezení kontextu (Context Management):** Pokud jeden agent dlouho přemýšlí, vyhledává na webu a čte dokumenty, jeho operační paměť (kontextové okno) přeteče. Rozdělením úkolu si agenti předávají pouze čisté, stručné výstupy. Tím se dramaticky snižuje riziko [halucinací a ztráty nitě](https://www.growly.cz/humanintheloop-hallucinations/).  
* **Přehlednější odpovědnost (Debugging):** Když vám selže monolitický agent, složitě v logu hledáte, která z desítek úvah byla špatná. V týmu agentů okamžitě vidíte viníka: *„Aha, Agent-účetní poslal špatná čísla Agentovi-grafikovi. Problém je v kódu účetního.“*

## ---

**Praktický výstup: Rozdělení rozsáhlého úkolu mezi specialisty**

Ukážeme si multi-agentní souhru v praxi. Naším cílem je **vytvořit kompletní podklady pro školní projektový den o historii kryptografie (šifer)**. Úkol zahrnuje rešerši, tvorbu šifer, sepsání metodiky pro učitele a finální korekturu.

Místo jednoho robota nasadíme do akce sehraný čtyřčlenný digitální tým:

                  `[ 👨‍💼 AGENT 1: Manažer projektu ]`  
                     `│                      ▲`  
                     `▼                      │`  
         `[ 📚 AGENT 2: Historik ]           │ (Vrací zpětnou vazbu)`  
                     `│                      │`  
                     `▼                      │`  
         `[ 🛠️ AGENT 3: Šifrant ]            │`  
                     `│                      │`  
                     `▼                      │`  
         `[ 📝 AGENT 4: Redaktor ] ➔ ➔ ➔ ➔ ─┘ (Pokud projde kontrolou)`  
                     `│`  
                     `▼`  
         `[ 🎉 FINÁLNÍ MATERIÁL ]`

## **1\. Agent: Manažer projektu (Orchestrátor)**

* **Systémová role:** Přijímá zadání od učitele. Koordinuje práci ostatních, předává jim úkoly v přesném pořadí, hlídá časové limity a provádí finální schválení.  
* **Nástroje:** Interní rozcestník, komunikátor.

## **2\. Agent: Historický rešeršista (Historik)**

* **Systémová role:** Má za úkol najít zajímavé historické příběhy o šifrách (např. Caesarova šifra, Enigma). Dodává čistá historická fakta.  
* **Nástroje:** Sémantické vyhledávání nad historickou knihovnou, webový vyhledávač.

## **3\. Agent: Generátor šifer (Šifrant)**

* **Systémová role:** Přebírá fakta od Historika. Jeho úkolem je na základě těchto témat vytvořit reálné praktické úkoly a šifry, které budou studenti v projektovém dni luštit, včetně klíče se správným řešením.  
* **Nástroje:** Python interpret (pro matematicky přesné kódování textů do šifer).

## **4\. Agent: Didaktický redaktor (Korektor a Editor)**

* **Systémová role:** Spojuje historické příběhy od Historika a praktické šifry od Šifranta. Sestavuje z nich přehlednou, čtivou metodickou příručku pro učitele. Kontroluje didaktickou srozumitelnost, gramatiku a formátování.  
* **Nástroje:** Formátovač textu, validátor Markdownu.

**Jak probíhá komunikace:** Manažer probudí Historika a požádá ho o rešerši Enigmy. Historik odevzdá čistý text. Manažer tento text vezme a pošle ho Šifrantovi, aby k němu vymyslel třístupňovou šifrovací hru. Šifrant vygeneruje úkoly. Manažer předá oba výstupy Redaktorovi, který z nich vyleští výsledný dokument. Pokud Redaktor zjistí, že Šifrantova hra je pro středoškoláky příliš těžká, pošle přes Manažera požadavek na zjednodušení. Celý proces proběhne autonomně během několika desítek sekund.

---

V příštím výukovém článku se podíváme na open-source frameworky (jako jsou **CrewAI** nebo **AutoGen**), které nám umožňují tyto týmy agentů velmi snadno naprogramovat v několika řádcích Pythonu.

Pokud vás spolupráce více AI agentů zaujala, napište mi:

* Která z **čtyř rolí** v našem kryptografickém týmu by podle vás dělala lidem při ručním zpracování **největší potíže**?  
* Napadá vás jiný **složitý školní projekt** (např. organizace maturitního plesu), kde by se dal takový specializovaný AI tým úspěšně využít?