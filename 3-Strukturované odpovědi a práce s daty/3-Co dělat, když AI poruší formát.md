## **Co dělat, když AI poruší formát**

## **Podtitul: Validace, opravy a odolnější prompty**

Při propojování umělé inteligence s aplikacemi dříve či později narazíte na tvrdou realitu: velký jazykový model (LLM) je stále jen statistický generátor textu. I když mu v promptu přikážete, aby vrátil dokonalý a čistý JSON, občas se „utrhne ze řetězu“. Stačí jeden chybějící znak a váš program, který na výstup čeká, okamžitě zkolabuje.

Spoléhat na stoprocentní disciplínu AI je riskantní. Profesionální integrace vyžaduje přípravu na situaci, kdy model formát poruší, a nasazení mechanismů, které chybu automaticky zachytí a napraví.

## ---

**Pět nejčastějších chyb, kterými AI ničí formát**

Když model generuje strukturovaná data, nejčastěji chybuje v těchto pěti oblastech:

* **Chybějící položka**: Model zapomene vygenerovat některý z povinných klíčů, které jste definovali v zadání, protože ho vyhodnotil jako irelevantní pro daný kontext.  
* **Nesprávný datový typ**: Místo požadovaného čísla (např. 25000\) vypíše textový řetězec s měnou ("25 000 Kč"), nebo místo logické hodnoty (true) napíše textovou variantu ("ano").  
* **Komentář mimo JSON**: AI má přirozenou tendenci lidsky komunikovat. Často před samotný kód nebo za něj přidá větu: *„Zde je váš požadovaný JSON:“*. Pro programový parser je takový text fatální chybou.  
* **Smyšlené hodnoty**: Pokud vstupní data neobsahují informaci pro povinné pole, model si ji v záchvatu kreativity vymyslí (halucinuje), místo aby bezpečně vrátil prázdnou hodnotu null.  
* **Porušené uvozovky**: Syntaktická noční můra. AI zapomene uzavřít uvozovky u textového řetězce, použije neplatné „chytré“ uvozovky („ “) namísto rovných (" "), nebo zapomene na oddělovací čárku mezi řádky.

## ---

**Jak se bránit: Validační a opravný proces**

V produkčním prostředí se ochrana před těmito chybami řeší takzvaným **dvoukrokovým obranným mechanismem**:

1. **Automatická validace v kódu**: Váš program se pokusí výstup z AI zpracovat. Pokud narazí na chybu (např. nevalidní syntaxi), zachytí ji pomocí bloku try-catch.  
2. **Opravný prompt (Self-Healing)**: Namísto toho, aby systém nahlásil chybu uživateli, vezme poškozený výstup, chybovou hlášku parseru a pošle je obratem zpět do AI s žádostí o okamžitou opravu.

## ---

**Praktický výstup: Navržení validačního a opravného kroku**

Představme si modelovou situaci: AI měla zpracovat profil uživatele, ale poslala zpět **poškozený kód**, ve kterém chybí uvozovka u klíče "role", chybí oddělovací čárka a navíc přibyl lidský komentář:

`Zde je opravený profil:`  
`{`  
  `"id": 1054,`  
  `role: "administrator"`  
  `"aktivni": "ano"`  
`}`

Váš automatizovaný systém tuto chybu detekuje a okamžitě spustí **opravný prompt**, který AI donutí k bleskové nápravě.

## **Šablona opravného promptu (Self-Healing Prompt):**

`Jsi automatizovaný skript pro opravu syntaktických chyb. Tvůj předchozí výstup neprošel validací a shodil aplikaci.`

`ZDE JE CHYBOVÁ HLÁŠKA PARSERU:`  
`"SyntaxError: Unexpected token r in JSON at position ... Expected string or boolean value for property 'aktivni'."`

`ZDE JE TVŮJ CHYBNÝ VÝSTUP, KTERÝ MUSÍŠ OPRAVIT:`  
`---`  
`Zde je opravený profil:`  
`{`  
  `"id": 1054,`  
  `role: "administrator"`  
  `"aktivni": "ano"`  
`}`  
`---`

`STRIKTNÍ INSTRUKCE PRO OPRAVU:`  
`1. Odstraň veškerý text a komentáře okolo JSONu (včetně věty "Zde je opravený profil:"). Výstup musí začínat výhradně znakem { a končit znakem }.`  
`2. Oprav syntaxi u klíče "role" (přidej uvozovky a chybějící čárku na konci řádku).`  
`3. Oprav datový typ u klíče "aktivni". V zadání byl požadován Boolean (true/false), nikoliv textový řetězec "ano".`

`VÝSLEDNÝ OPRAVENÝ JSON:`

## **Výsledek po opravném kroku:**

AI v naprosté většině případů pod tlakem přesné chybové hlášky okamžitě pochopí své selhání a vrátí stoprocentně čistý, validní kód:

`{`  
  `"id": 1054,`  
  `"role": "administrator",`  
  `"aktivni": true`  
`}`

Nasazením tohoto automatického validačního a opravného kolečka (tzv. *LLM self-healing loop*) zajistíte, že vaše aplikace zůstane stabilní a odolná, i když má umělá inteligence zrovna slabší chvilku.

---

Pokud chcete, dejte mi vědět:

* V jakém **programovacím jazyce** nebo **integračním nástroji** (např. Python, JavaScript, Make) stavíte svou aplikaci?  
* Která z pěti chyb (**chybějící uvozovky, špatné datové typy atd.**) vám při testování AI zatím způsobila největší potíže?

I can help you build a robust validator tailored to your development stack\!