## **JSON jako společný jazyk aplikací**

## **Podtitul: Jak si AI předává data s webem, API a databází**

Generativní umělá inteligence už dávno nefunguje jen jako izolovaný chatovací nástroj. Stává se z ní klíčový motor na pozadí firemních i školních systémů. Aby však mohl model spolupracovat s webovými formuláři, posílat data přes programové rozhraní (API) nebo zapisovat informace do databáze, potřebuje univerzální komunikační kanál. Tímto společným jazykem moderního softwaru je JSON.

V tomto článku se podíváme na to, jak umělá inteligence překládá lidský chaos do přísné datové struktury a jak z běžného textu vytvoří perfektně uspořádaný datový balíček.

## ---

**Anatomie formátu JSON: Šest základních stavebních kamenů**

Formát JSON (JavaScript Object Notation) sice vypadá na první pohled technicky, ale jeho logika je velmi prostá. Skládá se z prvků, které přesně definují povahu dat:

* **Klíč (Key)**: Název vlastnosti nebo kolonky (vždy v uvozovkách), za kterým následuje dvojtečka. Funguje jako jmenovka (např. "priority").  
* **Hodnota (Value)**: Samotný obsah schovaný pod daným klíčem (např. "high").  
* **Objekt (Object)**: Složená data uzavřená do složených závorek {}. Objekt seskupuje různé klíče a hodnoty, které patří k jedné věci – například k jednomu nahlášenému problému.  
* **Pole (Array)**: Seznam hodnot uzavřený v hranatých závorkách \[\]. Používá se, když pod jeden klíč potřebujeme uložit více stejných prvků (např. seznam štítků nebo inventární čísla).  
* **Datový typ (Data Type)**: Určuje, jak má systém k hodnotě přistupovat. Může to být textový řetězec ("String" v uvozovkách), celé číslo (Integer bez uvozovek) nebo pravdivostní vyjádření ano/ne (Boolean nabývající hodnot true nebo false).  
* **Vnořená struktura (Nested Structure)**: Situace, kdy je hodnotou uvnitř jednoho objektu další samostatný objekt. Umožňuje to mapovat složité vazby (např. k požadavku vnořit detaily o autorovi).

## ---

**Příklad z praxe: AI jako překladatel pro helpdesk**

Představte si školní nahlížecí systém (helpdesk), kam učitel napíše běžnou lidskou stížnost: *„Sakra, v té trojce zase stávkuje projektor. Za půl hodiny mi tam začíná přednáška a nemám jak promítat prezentaci. Pomoc\!“*

Webový systém tuto zprávu vezme a pošle ji přes API do umělé inteligence. AI text okamžitě zanalyzuje, zbaví ho emocí a přeloží do čistého JSON objektu:

`{`  
  `"category": "technical_problem",`  
  `"priority": "high",`  
  `"summary": "Nefunguje projektor v učebně.",`  
  `"requires_human_approval": true`  
`}`

S tímto výstupem už databáze i automatické skripty umí skvěle pracovat. Systém okamžitě přečte, že prioritou je "high", a automaticky odešle SMS správci sítě, aniž by musel kdokoli zprávu ručně číst a vyhodnocovat.

## ---

**Praktický výstup: Návrh datového schématu pro školní požadavky**

Chcete-li AI integrovat do školního nebo firemního helpdesku, musíte jí v promptu předložit kompletní **datové schéma**. To slouží jako závazný architektonický plán, který kombinuje všechny probrané pojmy (pole, vnořené struktury i různé datové typy).

Zde je pokročilá šablona technické specifikace pro školní požadavky:

`Jsi backendový modul školního informačního systému. Tvým úkolem je analyzovat text nahlášeného požadavku a vygenerovat validní JSON podle níže definovaného schématu.`

`STRIKTNÍ DATA SCHEMA:`  
`{`  
  `"ticket_id": Integer (Vygeneruj náhodné unikátní čtyřmístné číslo),`  
  `"kategorie": String (Povolené hodnoty: "it_podpora" / "udrzba_budovy" / "studijni_oddeleni"),`  
  `"priorita": String (Povolené hodnoty: "nizka" / "stredni" / "vysoka"),`  
  `"strucne_shrnuti": String (Max. 10 slov, věcný popis problému),`  
  `"urgentni": Boolean (true, pokud z textu vyplývá bezprostřední ohrožení výuky, jinak false),`  
  `"dotcene_mistnosti": Array (Seznam nalezených kódů učeben v textu, např. ["U3", "A204"]. Pokud chybí, uveď prázdné pole []),`  
    
  `"hlasatel": {  <-- VNOŘENÁ STRUKTURA`  
    `"jmeno": String (Jméno a příjmení, pokud nelze zjistit, uveď "Neznámý"),`  
    `"role": String (Povolené hodnoty: "ucitel" / "student" / "externista" / "Neznámý")`  
  `}`  
`}`

`---`  
`VSTUPNÍ TEXT K ANALÝZE:`  
`"Dobrý den, tady profesor Jan Malý. V učebně C105 nám upadlo držadlo u okna a nejde pořádně zavřít, hrozně sem táhne. Netlačí to sice na minuty, ale do zítra by to chtělo opravit, než začne pršet. Děkuji."`

`VÝSTUPNÍ JSON:`

## **Očekávaný strukturovaný výstup:**

AI na základě tohoto schématu vrátí perfektně strukturovaný balíček připravený pro zápis do školní databáze:

`{`  
  `"ticket_id": 4852,`  
  `"kategorie": "udrzba_budovy",`  
  `"priorita": "stredni",`  
  `"strucne_shrnuti": "Rozbité držadlo u okna, nelze zavřít.",`  
  `"urgentni": false,`  
  `"dotcene_mistnosti": ["C105"],`  
  `"hlasatel": {`  
    `"jmeno": "Jan Malý",`  
    `"role": "ucitel"`  
  `}`  
`}`

Tímto způsobem se generativní AI stává spolehlivým mostem mezi lidským vyjadřováním a exaktním světem softwarových aplikací.

---

Pokud chcete, dejte mi vědět:

* Do **jaké databáze** nebo **systému** (např. SQL, Airtable, Google Sheets) budete tato školní data ukládat?  
* Potřebujete do schématu přidat nějaké **další specifické klíče** (např. inventární čísla zařízení nebo kontaktní e-maily)?

Rád vám pomohu datové schéma rozšířit a upravit přesně pro vaše programátorské potřeby\!