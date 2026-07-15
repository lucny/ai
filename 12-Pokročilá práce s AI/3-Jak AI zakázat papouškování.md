## **Jak AI zakázat papouškování**

## **Podtitul: Jak fungují parametry Presence Penalty a Frequency Penalty**

Stalo se vám někdy, že vám umělá inteligence vygenerovala text, kde v každé druhé větě opakovala stejné slovo? Například v článku o programování použila desetkrát výraz „fascinující“ nebo v každém odstavci opakovala obrat „je důležité si uvědomit“. Jazykové modely mají občas tendenci sklouzávat k textovým stereotypům. Jakmile totiž v pravděpodobnostní tabulce slov jednou vyberou určité slovo, statistická váha tohoto slova pro další věty mírně stoupne. AI začne své vlastní obraty „papouškovat“. Abychom ji přiměli používat bohatší slovní zásobu a synonyma, musíme aktivovat dva penalizační mechanismy: **Presence Penalty** a **Frequency Penalty**.

## ---

**Dva digitální strážci slovní zásoby**

Oba tyto parametry fungují jako přísní editoři, kteří dávají modelu „pokuty“ za opakování. Každý na to ale jde z trochu jiného úhlu:

* **Presence Penalty (Penalizace za přítomnost):** Tento parametr kontroluje, zda se dané slovo (token) už **alespoň jednou** v dosud vygenerovaném textu objevilo. Pokud ano, model dostane pevnou pokutu a pravděpodobnost, že toto slovo vybere znovu, prudce klesne. Je úplně jedno, jestli slovo padlo jednou, nebo stokrát – pokuta je stále stejná. Tento parametr nutí AI **otevírat nová témata** a měnit slovní zásobu.  
* **Frequency Penalty (Penalizace za frekvenci):** Tento strážce počítá, **kolikrát přesně** už model dané slovo použil. Čím častěji se slovo v textu opakuje, tím vyšší pokutu od systému dostává. Pokuta roste lineárně s každým dalším výskytem. Tento parametr se používá k **přímému potlačení textového stereotypu** a nutí AI hledat synonyma pro často používané výrazy.

## ---

**Nastavení hodnot: Škála penalizace**

V nastavení API (např. u OpenAI) se oba parametry vyjadřují na škále **od \-2.0 do 2.0**. Výchozí (defaultní) hodnota je vždy 0.0 (žádná penalizace).

* **Hodnoty 0.1 až 0.5 (Jemné začištění):** Ideální pro běžné texty, esejistiky nebo školní články. AI bude mluvit přirozeně, ale vyhne se otravnému opakování stejných frází.  
* **Hodnoty 1.0 až 1.5 (Vysoká kreativita a pestrost):** Skvělé pro generování básní, vymýšlení příběhů nebo kreativní brainstorming. Model bude aktivně vyhledávat neobvyklá synonyma a měnit strukturu vět.  
* **Hodnoty kolem 2.0 (Extrém):** AI dostane za opakování slov tak obří pokuty, že raději úplně zničí gramatiku nebo začne měnit smysl vět, jen aby nemusela použít stejné slovo dvakrát. Text se stává nečitelným.  
* **Záporné hodnoty (-0.1 až \-2.0):** Fungují přesně obráceně – model za opakování slov odměňují. Využívá se to zřídka, například pokud chcete AI donutit, aby záměrně generovala text s extrémní hustotou konkrétních klíčových slov.

## ---

**Praktický výstup: Jak zapsat penalizaci v API?**

Parametry presence\_penalty a frequency\_penalty vkládáme do stejného konfiguračního balíčku jako Teplotu nebo Top\_P.

## **Příklad v Pythonu (pro OpenAI API):**

`import os`  
`from openai import OpenAI`

`client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))`

`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi kreativní copywriter. Napiš text pro školní web."},`  
        `{"role": "user", "content": "Napiš poutavou pozvánku na den otevřených dveří naší školy."}`  
    `],`  
    `# --- LADÍME PENALIZACI OPAKOVÁNÍ ---`  
    `temperature=0.7,`  
    `presence_penalty=0.6,   # Nutí model přinášet nové nápady a témata`  
    `frequency_penalty=0.4   # Brání opakování stejných slov (např. škola, student) v každé větě`  
`)`

`print(response.choices.message.content)`

---

V příštím výukovém článku opustíme čistě textové konfigurace a podíváme se na to, jak funguje **Token Limit** a jak správně odhadnout náklady na provoz vašich AI aplikací.

Pokud vás penalizace za opakování slov zaujala, napište mi do fóra:

* Všimli jste si už u ChatGPT nebo jiného modelu, že má své **„oblíbené slovo“**, které cpe do každého druhého textu? Které to je?  
* Dokážete odhadnout, proč je u programátorských parťáků, kteří generují kód, nebezpečné nastavovat vysoké penalizace? (Nápověda: klíčová slova jako if, for nebo return se v kódu opakovat prostě musí).