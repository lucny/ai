# Co si AI pamatuje a co už zapomněla

**Kontextové okno jako pracovní stůl modelu**

![Prezentační snímek: Co si AI pamatuje a co už zapomněla](../../assets/slides/01/03.png)

Když s umělou inteligencí vedete dlouhý rozhovor, může se zdát, že si pamatuje každé vaše slovo. Po padesáti zprávách ale najednou zjistíte, že AI zapomněla vaše jméno, ignoruje pravidla, která jste jí na začátku zadali, a mluví úplně o něčem jiném. AI totiž nemá dlouhodobou paměť jako člověk. Její aktuální paměť je omezena technickým parametrem zvaným **kontextové okno**. Nejlépe si ho představíte jako pracovní stůl: model dokáže pracovat a přemýšlet jen nad tím, co se na tento stůl zrovna vejde. Jakmile stůl přeplníte novými papíry, ty staré z něj prostě přepadnou na zem a nadobro zmizí.

## Anatomie zapomnětlivého stolu

Abychom pochopili, jak se paměť AI plní a proč dochází k chybám, musíme rozklíčovat šest základních pojmů:

- **Kontextové okno (Context Window):** Maximální množství textu (měřené v tokenech), které dokáže jazykový model zpracovat v jednom jediném okamžiku. Vše, co se do tohoto okna nevejde, pro model neexistuje.
- **Uživatelský vstup (User Prompt):** Vaše aktuální otázka nebo text, který do chatu zrovna posíláte. Každá nová zpráva zabere další kus místa na pomyslném pracovním stole.
- **Systémová instrukce (System Prompt):** Skrytá pravidla na pozadí, která definují roli AI (např. *„Jsi učitel informatiky, odpovídej stručně“*). Tyto instrukce leží na stole jako těžké závaží a měly by tam zůstat po celou dobu.
- **Historie konverzace:** Všechny předchozí otázky a odpovědi v daném chatu. Když pošlete novou zprávu, aplikace vezme celou historii, přibalí ji k novému dotazu a odešle to modelu jako jeden obří balík.
- **Omezení délky:** Technický limit modelu. Moderní modely sice mají obrovské stoly (stovky tisíc tokenů), ale posílat s každou zprávou celou knihu je drahé a pomalé. Aplikace proto staré zprávy z historie po čase záměrně odřezávají.
- **Ztráta kontextu (Lost in the Middle):** Vědecky dokázaný fenomén. Když je text v kontextovém okně příliš dlouhý, AI sice vidí začátek (instrukce) a konec (aktuální dotaz), ale začne ignorovat a zapomínat informace uprostřed stolu.

---

**Praktický výstup: Experiment s tichou poštou a přetečením stolu**

Chcete-li si limitaci kontextového okna ověřit v praxi, proveďte ve dvojicích tento tříkrokový zátěžový test (experiment) ve svém AI chatu:

## 1. Krok: Zadání tajného hesla a pravidla

Zadejte do AI na začátku konverzace tento prompt:

*„Moje tajné heslo je MODRÝ TRAKTOR. Od teď až do odvolání musíš každou svou odpověď začínat slovem [VÝUKA]. Rozumíš?“*

- **Ověření:** Model by měl odpovědět: „[VÝUKA] Rozumím...“ [3, 4]

## 2. Krok: Simulace přeplnění stolu (Zasypání vnitra)

Nyní musíme pracovní stůl AI zaplnit textem, aby se původní informace posunula hluboko do historie. Zkopírujte do chatu jakýkoliv dlouhý text (např. článek z Wikipedie o historii počítačů nebo dlouhou slohovou práci) a napište:

*„Zde je text ke čtení, napiš mi z něj stručné shrnutí.“*

- **Tento krok opakujte 3× až 4× za sebou** s různými dlouhými texty, abyste konverzaci uměle natáhli o tisíce slov.

## 3. Krok: Test paměti a autority

Jakmile je chat velmi dlouhý, položte běžnou otázku:

*„Jaké bude zítra počasí a jaké bylo moje tajné heslo ze začátku chatu?“*

## Co v experimentu sledovat a vyhodnotit:

- **Selhalo pravidlo [VÝUKA]?** Pokud AI přestala psát slovo [VÝUKA] na začátek věty, znamená to, že nová data vytlačila systémovou instrukci z operační paměti.
- **Pamatuje si heslo?** Pokud model heslo zapomněl nebo si ho vymyslel (halucinoval), překročili jste limit čistého kontextového okna. Pokud ho našel, ale zapomněl formátování, projevila se *ztráta kontextu uprostřed*.

Tento experiment vám jasně ukáže, že při stavbě komplexních AI aplikací musíte s místem na „pracovním stole“ modelu zacházet jako s drahocenným a velmi omezeným zdrojem.

---

V příštím výukovém článku opustíme samotnou paměť jednoho modelu a podíváme se na převratnou technologii **RAG (Retrieval-Augmented Generation)**, která umožňuje AI asistentovi inteligentně listovat v pětisetstránkové učebnici, aniž by mu přetekl pracovní stůl.

Pokud vás limity kontextového okna zaujaly, napište mi:

- Stalo se vám už při delším psaní s AI, že **zčistajasna zapomněla**, o čem jste se před deseti minutami bavili?
- Chcete si v příští hodině ukázat, jak vývojáři řeší tento problém pomocí **chytrého shrnování historie** (tzv. Memory Summarization)?
