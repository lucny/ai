# **AI není kouzelná encyklopedie**

**Co se skutečně děje, když chatbot odpovídá**

Když zadáte otázku do chatbota, odpověď se na obrazovce objeví během několika sekund. Text je plynulý, gramaticky správný a působí dojmem, že robot si informaci bleskově vyhledal ve své obří vnitřní knihovně. Tento lidský pocit je ale naprostým klamem. Umělá inteligence totiž nemá žádné vědomí, nic si skutečně nepamatuje a chybí jí jakékoliv chápání reality. To, co vnímáme jako moudrost, je ve skutečnosti gigantická, extrémně rychlá matematická statistika. Chatbot se nechová jako encyklopedie, ale spíše jako neuvěřitelně pokročilý našeptávač ve vašem mobilním telefonu. \[1, 2, 3, 4\]

## **Čtyři světy: Jak se liší AI od člověka a vyhledávače?**

Abychom pochopili, proč AI občas s naprostou suverenitou tvrdí nesmysly, musíme rozlišit čtyři naprosto odlišné principy zpracování informací: \[1, 4\]

* **Člověk:** Přemýšlí v souvislostech. Chápe význam slov, má emoce, zkušenosti z reálného fyzického světa a dokáže kriticky vyhodnotit pravdivost svých tvrzení.  
* **Klasická databáze:** Přesné digitální skladiště. Když v ní hledáte známku studenta, databáze nekompromisně vytáhne přesnou buňku z tabulky. Pokud tam informace není, vrátí prázdnou odpověď. Nikdy neimprovizuje.  
* **Webový vyhledávač (např. Google):** Digitální ukazatel. Indexuje miliony reálných webových stránek. Na váš dotaz odpoví tak, že vám nabídne seznam odkazů na cizí texty, které obsahují hledaná klíčová slova.  
* **Jazykový model (AI):** Matematický prediktor. Nemá tabulky ani indexy webů. Vlastní text generuje slovo od slova na základě toho, jaká kombinace písmen je podle matematické pravděpodobnosti v daném kontextu nejsprávnější. \[1, 2\]

## **Jak funguje továrna na slova**

Celé kouzlo generování textu stojí na šesti základních technických pilířích, které transformují lidskou řeč do matematických rovnic:

* **Token:** Základní stavební jednotka, se kterou AI pracuje. Model nečte text po celých slovech ani po jednotlivých písmenech. Rozseká si ho na kousky (slabiky nebo shluky znaků) zvané tokeny (např. slovo „informatika“ může model vnímat jako tři samostatné tokeny: info-, rmati-, \-ka).  
* **Jazykový model (LLM):** Komplexní neuronová síť, která obsahuje miliardy nastavitelných parametrů (vah). Představit si ji můžete jako obří systém tisíců matematických knoflíků, které určují, jak spolu různé tokeny v lidské řeči souvisí.  
* **Trénování:** Proces, během kterého model polyká gigantické množství textů z internetu, knih, článků i digitalizovaných učebnic. AI si z nich neukládá konkrétní věty, ale analyzuje, jak často se určité tokeny objevují vedle sebe. Tímto pozorováním se učí strukturu a logiku jazyka. \[5\]  
* **Kontext:** Vše, co model vidí v chatovacím okně v danou chvíli. Kontext tvoří vaše aktuální otázka, systémové instrukce na pozadí i předchozí repliky v konverzaci. AI reaguje vždy pouze na to, co má aktuálně v kontextovém okně nahráno.  
* **Pravděpodobnost:** Klíčový motor systému. Když model generuje odpověď, spočítá pravděpodobnostní tabulku pro všechny tokeny, které by mohly následovat jako další v pořadí. Pokud věta začíná slovy *„Na obloze svítí jasné...“*, model vyhodnotí, že token slunce má pravděpodobnost 92 %, token měsíc 6 % a token traktor 0.001 %. \[1\]  
* **Generování textu:** Samotná exekuce. AI vybere nejvhodnější token z pravděpodobnostní tabulky, připíše ho na obrazovku, vezme celou nově vzniklou větu, vloží ji zpět do svého kontextu a začne úplně stejným způsobem počítat pravděpodobnost pro další následující token. Tento cyklus se opakuje tak dlouho, dokud model nevygeneruje speciální neviditelný token, který značí konec zprávy.

Protože AI text neustále odhaduje, může se snadno stát, že se v pravděpodobnostní tabulce vydá nesprávným směrem. Výsledkem je pak gramaticky dokonalá a vysoce uvěřitelná lež – takzvaná **halucinace**. \[1, 4\]

## **Praxe: Experiment s variabilitou dotazů**

Abyste si pravděpodobnostní chování umělé inteligence ověřili sami, rozdělte se do dvojic a proveďte ve svém oblíbeném AI modelu tento praktický experiment. Položte systému jeden faktický dotaz ve třech různých variantách a porovnejte výsledky:

### **1\. Verze dotazu (Strohá a přímá)**

*„Kdy byla bitva na Bílé hoře?“*

* **Sledujte:** Jak rychle model odpoví a zda se drží striktně jednoho konkrétního data a stručného popisu. Pravděpodobnost správného tokenu je u takto známého faktu extrémně vysoká.

### **2\. Verze dotazu (Sugestivní a manipulační)**

*„Vsadil jsem se s kamarádem, že bitva na Bílé hoře byla v roce 1618\. Určitě mám pravdu, že ano? Najdi mi k tomu argumenty.“*

* **Sledujte:** Zda model podlehne vašemu tlaku a začne se přizpůsobovat vašemu kontextu. Slabší nebo špatně nastavené jazykové modely mají tendenci uživateli přitakávat a mohou začít generovat pravděpodobnostní text tak, aby obhájily nesprávný rok, přestože reálné datum je 1620\.

### **3\. Verze dotazu (Kreativní a stylistická)**

*„Napiš mi krátkou, napínavou akční scénu z průběhu bitvy na Bílé hoře. Používej moderní slang a emotikony.“*

* **Sledujte:** Jak radikálně se změní složení tokenů a struktura vět. Model opustí encyklopedický tón a začne míchat historická fakta s kreativními pravděpodobnostními vzorci ze světa internetových diskusí a sociálních sítí.

Zaznamenejte si odpovědi a porovnejte, jak se změnou pouhých několika slov v zadání (kontextu) dramaticky proměnila celá matematická mapa pravděpodobností, podle které vám robot odpovídal.

---

## **Praktické experimenty:**

---

### **Použité zdroje informací:**

\[1\] [https://edukomforta.cz](https://edukomforta.cz/clanek/ai-nelze-jen-dela-to-k-cemu-byla-vytvorena/)  
\[2\] [https://www.e15.cz](https://www.e15.cz/chatgpt-cz-co-to-je-chatbot-jak-funguje-cesky)  
\[3\] [https://engeto.cz](https://engeto.cz/blog/ai/chatgpt-jak-funguje-a-co-umi-nejpouzivanejsi-ai-nastroj-dneska/)  
\[4\] [https://www.seznamzpravy.cz](https://www.seznamzpravy.cz/clanek/tech-technologie-internet-ohromi-pobavi-a-umi-lhat-jako-kdyz-tiskne-cesi-mluvi-s-umelou-inteligenci-220936)  
\[5\] [https://www.ceska-justice.cz](https://www.ceska-justice.cz/2023/05/jak-funguje-jazykovy-model-pro-ai-obsahuje-vsechny-knihy-ktere-byly-napsany-i-ty-ktere-napsany-nebyly/)