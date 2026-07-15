## **Od otázky k přesnému zadání**

## **Podtitul: Proč „napiš něco o internetu“ není dobrý prompt**

Když zadáte generativní AI strohý příkaz „napiš něco o internetu“, model vám během chvilky vygeneruje text. Bude sice gramaticky správný, ale s největší pravděpodobností naprosto k ničemu. Bude příliš obecný, nudný a netrefí se do toho, co jste reálně potřebovali. Vy jste možná chtěli stručný přehled pro žáky páté třídy o kyberbezpečnosti, ale model vám naservíroval suchopárný historický výklad o protokolu TCP/IP \[📦\]. Umělá inteligence neumí číst myšlenky. Funguje na bázi statistické pravděpodobnosti. Pokud jí nedáte jasné mantinely, musí chybějící data odhadnout. Psaní promptů (promptování) není chatování s kamarádem. Je to zadávání úkolu, které se podoba delegování práce lidskému kolegovi.

## **Sedm stavebních kamenů profesionálního promptu**

Chcete-li od AI získat perfektní výsledek na první pokus, musíte opustit jednověté otázky a začít prompt sestavovat jako strukturované zadání složené ze sedmi klíčových prvků:

* **Role (Persona):** Definujte identitu, ze které má model k úkolu přistupovat (např. *„Jsi zkušený učitel informatiky na střední škole“*). Tím okamžitě zúžíte slovní zásobu a styl uvažování AI \[📦\].  
* **Cíl (Goal):** Jasně popište, co má být výsledkem vaší práce (např. *„Vytvoř podklady pro výukový článek o historii internetu“*).  
* **Kontext (Context):** Doplňte podrobnosti o situaci a cílové skupině (např. *„Materiál poslouží jako úvodní čtení pro studenty 1\. ročníku, kteří o sítích ještě nic neví“*).  
* **Vstupní data (Input Data):** Pokud má AI pracovat s konkrétními informacemi, vložte je přímo do promptu (např. *„Při psaní vycházej z těchto tří bodů: ARPANET, WWW, optické kabely“*).  
* **Omezení (Constraints):** Striktně definujte, co model naopak dělat **nesmí** (např. *„Nepoužívej složitou technickou terminologii, vynechej programování a nepřekroč délku 300 slov“*).  
* **Formát výstupu (Output Format):** Určete grafickou podobu textu (např. *„Výstup strukturuj do tří odstavců, kde každý bude mít svůj tučný nadpis, a na konec přidej shrnutí v odrážkách“*).  
* **Kritéria kvality (Evaluation Criteria):** Zadejte modelové pravidlo pro sebekontrolu (např. *„Text musí být čtivý, motivační a každé historické tvrzení musí obsahovat přesný rok“*).

## ---

**Praktický výstup: Přepracování pěti vágních promptů**

Abyste viděli rozdíl v praxi, podívejme se, jak lze chaotické studentské otázky přetavit do profesionálních inženýrských zadání:

## **1\. Oblast: Programování**

* **Vágní prompt:** *„Napiš kód na kalkulačku v Pythonu.“*  
* **Přesné zadání:** „Jsi seniorní Python programátor. Vytvoř jednoduchou konzolovou kalkulačku v Pythonu 3.11. Program musí umět sčítat, odčítat, násobit a dělit. Ošetři ošetření dělení nulou pomocí bloku try-except. Kód doplň o stručné komentáře na každém řádku a výstup vrať v čistém bloku kódu (Markdown).“

## **2\. Oblast: Literatura**

* **Vágní prompt:** *„Udělej mi výtah z Romea a Julie.“*  
* **Přesné zadání:** „Jsi literární kritik a pedagog. Sestav strukturovaný výtah ze hry Romeo a Julie od Williama Shakespeara pro žáky 9\. třídy ZŠ. Zaměř se výhradně na hlavní dějovou linii a motivaci postav. Formát: 1\. Stručný děj (max 100 slov), 2\. Seznam 4 hlavních postav s popisem jejich charakteru (v odrážkách), 3\. Hlavní myšlenka díla. Vynechej podružné vedlejší postavy.“

## **3\. Oblast: Matematika**

* **Vágní prompt:** *„Vysvětli mi, co je to Pythagorova věta.“*  
* **Přesné zadání:** „Jsi trpělivý doučovatel matematiky. Vysvětli princip Pythagorovy věty někomu, kdo v matematice plave. Nepoužívej složité akademické definice. Kontext: Použij srozumitelnou metaforu z reálného světa (např. stavbu žebříku nebo stěhování skříně). Formát výstupu: Slovní vysvětlení, zápis vzorce v Markdownu a jeden praktický vyřešený příklad krok za krokem.“

## **4\. Oblast: Cizí jazyky**

* **Vágní prompt:** *„Oprav mi chyby v tomhle anglickým textu: I am go to school yesterday.“*  
* **Přesné zadání:** „Jsi rodilý mluvčí a korektor anglického jazyka. Zkontroluj následující větu: 'I am go to school yesterday.'. Tvým úkolem je: 1\. Vypsat opravenou gramaticky správnou verzi. 2\. Jasně a stručně vysvětlit v češtině, jakou gramatickou chybu (čas) uživatel udělal a proč je opravená verze správná. Odpověz profesionálním, povzbuzujícím tónem.“

## **5\. Oblast: Historie / Chemie**

* **Vágní prompt:** *„Napiš referát o periodické tabulce prvků.“*  
* **Přesné zadání:** „Jsi vědecký žurnalista. Napiš poutavý popularizačně-naučný článek o historii vzniku periodické soustavy prvků a roli Dmitrije Mendělejeva. Cílová skupina jsou čtenáři školního časopisu (věk 15-18 let). Omezení: Text nesmí překročit 400 slov, musí obsahovat příběh o tom, jak se Mendělejevovi o tabulce údajně zdálo. Formát: Nadpis, podnadpis, 3 hlavní odstavce a závěrečný zajímavý fakt (Fun Fact).“

---

V příštím výukovém článku se podíváme na to, jak fungují **negativní prompty** a jak pomocí speciálních příkazů AI striktně zakázat kreslení či psaní prvků, které v projektu nechceme.

Pokud vás inženýrství promptů zaujalo, napište mi do našeho fóra:

* Který ze **sedmi stavebních kamenů** (např. Role, Omezení, Formát) jste ve svých dosavadních dotazech nejčastěji vynechávali?  
* Chcete si v příští lekci prakticky vyzkoušet, jak pomocí jednoho **univerzálního master-promptu** donutit AI, aby se vás sama vyptala na všechny potřebné detaily předtím, než začne plnit úkol?