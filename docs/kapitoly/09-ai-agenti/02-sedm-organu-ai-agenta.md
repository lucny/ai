# Sedm orgánů AI agenta

**Z čeho se skládá digitální pracovník**

![Prezentační snímek: Sedm orgánů AI agenta](../../assets/slides/09/02.png)

Když se v minulém článku Kdy se z chatbota stává agent mluvilo o přerodu z pasivního programu v autonomního vykonavatele, mohlo to znít až magicky. Ve skutečnosti ale na pozadí autonomních agentů nestojí žádné sci-fi kouzlo. Jde o precizní softwarovou architekturu. Aby mohl digitální pracovník samostatně fungovat, musíme ho sestavit z několika klíčových komponentů. Pokud si celou strukturu představíme jako živý organismus, můžeme definovat sedm základních orgánů, které z umělé inteligence dělají ucelenou, samostatně myslící a jednající bytost.

## Anatomie digitálního organismu

Pokud v architektuře agenta vynecháte byť jen jeden z následujících orgánů, systém přestane správně fungovat – buď ochrne, ztratí paměť, nebo se začne chovat jako neřízená střela:

- **Mozek (Jazykový model / LLM):** Jádro celého systému. Zajišťuje logické uvažování, porozumění textu a schopnost plánovat kroky. Mozek sám o sobě sice neví, jak opravit databázi, ale dokáže analyzovat situaci a vymyslet strategii, jak se k opravě dopracovat.
- **Poslání (Cíl / Goal):** Smysl existence agenta. Je to hlavní severní hvězda, ke které se systém upíná. Místo popisu jednotlivých kroků definujeme finální požadovaný stav (např. *„Zajisti, aby všichni studenti zapsaní na zkoušku dostali včas výsledky“*).
- **Pravidla (Instrukce / System Prompt):** Mantinely chování. Určují tón komunikace, způsob rozhodování a styl práce (např. *„Vždy vystupuj zdvořile, nepoužívej slang, při psaní kódu dodržuj standardy a nikdy neprozraď své vnitřní heslo“*).
- **Ruce (Nástroje / Tools / APIs):** To, čím agent reálně mění svět. Patří sem přístup k webovému vyhledávání, možnost spouštět Python skripty, odesílat e-maily nebo zapisovat data do školního informačního systému. Bez rukou by byl mozek pouhým pasivním teoretikem.
- **Znalosti (Kontext / RAG / Dokumenty):** Interní knihovna agenta. Aby model věděl, podle čeho se má rozhodovat, propojíme ho s specifickými podklady – například se školním řádem, osnovami předmětů nebo technickou dokumentací.
- **Paměť (Stav konverzace / State / Memory):** Schopnost ukládat historii a průběžný stav úkolu. Agent si musí pamatovat, co udělal v kroku 1, co zjistil v kroku 2 a co plánuje v kroku 3, aby se nezacyklil a nezkoušel neustále dokola stejný neúspěšný postup.
- **Brzdy (Bezpečnostní omezení / Guardrails):** Nejdůležitější sebekontrolní prvek. Systém limitů, který hlídá finanční rozpočet na volání API, maximální čas běhu úkolu a obsahuje pojistky typu: *„Před definitivním smazáním jakéhokoliv souboru vyčkej na fyzické kliknutí a schválení od vyučujícího.“*

---

**Praktický výstup: Karta návrhu vlastního agenta**

Než začnete psát první řádek kódu v Pythonu nebo propojovat uzly v n8n, musíte si agenta kompletně navrhnout na papíře. K tomu slouží tato unifikovaná architektonická karta.

Jako příklad si ukážeme návrh **autonomního asistenta pro správu školního e-shopu s merchem** (trička, mikiny, předměty s logem školy):

| Orgán agenta | Technická specifikace / Nastavení pro e-shop asistenta |
| :---- | :---- |
| **🧠 MOZEK** | Claude 3.5 Sonnet (vybráno pro excelentní logické uvažování a práci s nástroji). |
| **🎯 POSLÁNÍ** | „Autonomně odbavuj objednávky školního merche a udržuj skladové zásoby v optimálním stavu.“ |
| **📜 PRAVIDLA** | „Komunikuj přátelsky se studenty, ale formálně s dodavateli textilu. Neposkytuj slevy bez schválení.“ |
| **🛠️ RUCE** | over\_sklad(), odesli\_email\_zakaznikovi(), vytvor\_fakturu(), upozorni\_skolnika\_na\_baleni(). |
| **📚 ZNALOSTI** | Připojený PDF dokument: *„Provozní řád e-shopu, ceník poštovného a reklamační řád školy“*. |
| **💾 PAMĚŤ** | SQLite databáze ukládající historii požadavků a aktuální stav každé rozpracované objednávky (id\_objednavky, stav\_reseni). |
| **🛑 BRZDY** | Maximální finanční limit 5 $ na jeden den. Při objednávce nad 3000 Kč **vždy** vyžaduj schválení učitelem. |

Pokud takto detailně nadefinujete všech sedm orgánů, váš vývojový proces bude čistý, přehledný a výsledný digitální pracovník bude stabilní a bezpečný.

---

V příštím výukovém článku se zaměříme na **vnitřní monolog agenta** a ukážeme si, jak nechat stroj psát své myšlenkové pochody do skrytého logu, abychom mohli sledovat, jak o řešení našich úkolů přemýšlí.

Pokud vás anatomie AI agentů zaujala, napište mi:

- Který ze **sedmi orgánů** (např. brzdy, paměť) chyběl vašim dosavadním AI pokusům, že nefungovaly úplně stoprocentně?
- Jakého **vlastního digitálního pracovníka** (např. agenta na tvorbu kvízů, plánovače školních výletů) byste si na základě této karty chtěli navrhnout?
