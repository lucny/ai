## **AI jako programátorský parťák**

## **Podtitul: Co jí svěřit a co po ní vždy kontrolovat**

Nástup umělé inteligence do světa vývoje softwaru radikálně mění každodenní práci programátorů. Nástroje jako GitHub Copilot, ChatGPT nebo Claude už dávno neslouží jen k automatickému doplňování závorek. Pokud ale k AI přistupujete jako k „automatickému spisovateli kódu“, kterému bezmyšlenkovitě zadáte úkol a výsledek rovnou nahrajete na produkční server, koledujete si o obrovský průšvih. Umělá inteligence totiž neumí uvažovat v kontextu celé vaší architektury, nezná reálné dopady na výkon a často s naprostou jistotou generuje nesmysly. Správná cesta je přijmout ji jako juniorního parťáka na párové programování – vy jste senior, který udává směr a vše po ní kontroluje.

## **Šest rozumných scénářů pro spolupráci**

AI exceluje v úlohách, které jsou izolované, dobře popsané nebo časově úmorné pro lidského vývojáře:

* **Vysvětlení kódu:** Narazili jste v cizím projektu na nepřehledný regulární výraz nebo optimalizovanou matematickou funkci? AI vám kód bleskově rozklíčuje a vysvětlí krok za krokem.  
* **Návrh algoritmu:** Potřebujete vyřešit specifický problém (např. seřadit pole podle komplexních pravidel)? AI dokáže navrhnout efektivní postup a nabídnout několik variant řešení.  
* **Vytvoření testů:** Psaní unit testů bývá pro programátory nudná rutina. Pokud AI předložíte hotovou funkci, vygeneruje pro ni sadu testovacích případů (včetně hraničních hodnot), což vám ušetří desítky minut práce.  
* **Refaktoring:** Vložte do chatu funkční, ale chaotický kód a požádejte o jeho vyčištění, rozdělení do menších metod nebo optimalizaci pro lepší čitelnost.  
* **Dokumentace:** AI dokáže z kódu automaticky vygenerovat přehledné komentáře, dokumentaci ve formátu JSDoc/Docstring nebo strukturovaný soubor README pro váš repozitář.  
* **Hledání chyby:** Když vám konzole vypíše kryptickou chybovou hlášku (tzv. stack trace), zkopírujte ji do AI společně s vaším kódem. Často okamžitě odhalí chybějící středník, překlep v proměnné nebo nesprávný datový typ.

## **Temná strana AI kódování: Na co si dát pozor**

Slepá důvěra v AI přináší nová bezpečnostní a architektonická rizika, která dříve neexistovala:

* **Slepé kopírování (Vibe Coding):** Fenomén, kdy vývojář bezmyšlenkovitě vkládá vygenerovaný kód, kterému sám nerozumí. Takový kód sice může na první pohled „fungovat“, ale často obsahuje skryté logické chyby, které se projeví až při vysoké zátěži.  
* **Neexistující knihovny (Package Hallucination / Slopsquatting):** Jazykové modely se učí ze statistických vzorců a občas si vymyslí balíček, který neexistuje (např. import financial\_analytics). Útočníci tyto vymyšlené názvy záměrně sledují, zaregistrují je v oficiálních registrech (jako je npm nebo PyPI) a nahrají do nich malware. Pokud pak takovou knihovnu naslepo nainstalujete, infikujete celý svůj systém.  
* **Bezpečnostní zranitelnosti:** Výzkumy ukazují, že značná část AI kódů obsahuje klasické bezpečnostní chyby typu SQL injection, Cross-Site Scripting (XSS) nebo natvrdo zapsaná hesla (hardcoded secrets). AI totiž opakuje chyby z textů, na kterých se trénovala.

## ---

**Praktický výstup: Oprava chybné funkce a doplnění testů**

Ukážeme si spolupráci s AI redaktorem v praxi. Máme surovou, chybnou funkci v JavaScriptu, která má vypočítat průměrnou známku studenta z pole objektů, ale padá, pokud je pole prázdné nebo obsahuje neplatná data.

## **Původní chybný kód:**

`function spocitejPrumer(znamky) {`  
    `let suma = 0;`  
    `for (let i = 0; i <= znamky.length; i++) { // CHYBA: <= způsobí index out of bounds`  
        `suma += znamky[i].hodnota; // CHYBA: spadne, pokud znamky[i] je undefined nebo chybí 'hodnota'`  
    `}`  
    `return suma / znamky.length; // CHYBA: dělení nulou, pokud je pole prázdné`  
`}`

## **Kód po opravě a refaktoringu pomocí AI:**

AI opravila chybu v cyklu (změna na for...of nebo reduce), přidala ochranu proti prázdnému poli a validaci dat.

*`/**`*  
 *`* Vypočítá průměrnou známku z pole objektů.`*  
 *`* @param {Array} znamky - Pole objektů reprezentujících známky (např. [{ hodnota: 1 }, { hodnota: 2 }])`*  
 *`* @returns {number} Průměrná známka nebo 0 při neplatném vstupu.`*  
 *`*/`*  
`function spocitejPrumer(znamky) {`  
    `if (!Array.isArray(znamky) || znamky.length === 0) {`  
        `return 0;`  
    `}`

    `let validniSuma = 0;`  
    `let pocetValidnich = 0;`

    `for (const z of znamky) {`  
        `if (z && typeof z.hodnota === 'number' && !isNaN(z.hodnota)) {`  
            `validniSuma += z.hodnota;`  
            `pocetValidnich++;`  
        `}`  
    `}`

    `return pocetValidnich > 0 ? validniSuma / pocetValidnich : 0;`  
`}`

## **Vygenerované unit testy (pomocí frameworku Jest):**

AI na požádání vygenerovala testy pokrývající standardní i kritické stavy aplikace.

`describe('Testování funkce spocitejPrumer', () => {`  
    `test('Správně spočítá průměr pro standardní pole', () => {`  
        `const data = [{ hodnota: 1 }, { hodnota: 2 }, { hodnota: 3 }];`  
        `expect(spocitejPrumer(data)).toBe(2);`  
    `});`

    `test('Ošetří prázdné pole a vrátí 0', () => {`  
        `expect(spocitejPrumer([])).toBe(0);`  
    `});`

    `test('Ignoruje neplatné nebo poškozené objekty v poli', () => {`  
        `const data = [{ hodnota: 1 }, null, { text: 'chyba' }, { hodnota: 3 }];`  
        `expect(spocitejPrumer(data)).toBe(2); // (1 + 3) / 2 = 2`  
    `});`

    `test('Bezpečně vrátí 0, pokud vstup vůbec není pole', () => {`  
        `expect(spocitejPrumer(null)).toBe(0);`  
        `expect(spocitejPrumer(undefined)).toBe(0);`  
    `});`  
`});`

---

V příštím článku si ukážeme, jak správně nastavit **lokální vývojové prostředí v Dockeru**, abychom mohli AI kód spouštět bezpečně v izolovaném sandboxu.

Pokud vás programování s AI zajímá, napište mi:

* Jaký **editor nebo AI plugin** (např. VS Code \+ Copilot, Cursor, Tabnine) aktuálně ve svých projektech používáte?  
* Stalo se vám už, že vám AI doporučila **knihovnu, kterou jste nikde na internetu nemohli dohledat**?