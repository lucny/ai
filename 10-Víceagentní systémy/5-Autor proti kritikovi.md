## **Autor proti kritikovi**

## **Podtitul: Agentní souboj, který může zlepšit výsledek**

Když dáte umělé inteligenci úkol, aby napsala výukový text nebo vygenerovala programátorský kód, málokdy získáte dokonalý výsledek na první pokus. Jazykové modely fungují na bázi statistického doplňování slov a chybí jim přirozená sebereflexe – po svém vlastním textu chyby zkrátka nevidí. Pokud ale v multi-agentní architektuře postavíte dva specializované modely proti sobě, situace se dramaticky změní. Vznikne řízený tvůrčí konflikt. Jeden model píše, druhý mu nic nedaruje a nekompromisně mu text vrací k přepracování. Tento napínavý digitální souboj je nejspolehlivější metodou, jak z AI dostat maximum.

## **Když kritik mluví řečí dat, nikoli dojmů**

Základem úspěchu této metody (v IT popsané jako architektura *Actor-Critic*) je přesné vymezení rolí. Pokud by druhý agent pouze obecně konstatoval, že text „není dost dobrý“ nebo že „může být lepší“, autorovi by to nijak nepomohlo. Generativní AI potřebuje exaktní navigaci.

Kritik proto musí pracovat s jasně definovanou **hodnotící rubrikou** a jeho zpětná vazba musí být striktně strukturovaná. Nesmí hodnotit emoce, ale tvrdá fakta:

* **Přesná lokalizace problému:** „V odstavci č. 3, věta druhá...“  
* **Porovnání s rubrikou:** „...porušuješ pravidlo pro maximální délku věty (máš 25 slov, limit je 15).“  
* **Konkrétní požadavek na nápravu:** „Rozděl tuto větu na dvě kratší a odstraň pasivní slovesný tvar.“

Tímto přístupem se eliminují zmatené halucinace a autor přesně ví, jak má v další iteraci svůj text ohýbat a vylepšovat.

## ---

**Praktický výstup: Systém autor–kritik–revize**

Pojďme si tento proces ukázat na reálném schématu školní automatizace. Naším cílem je nechat AI vytvořit **přípravu na test z dějepisu (téma: Husitství)**, která musí splňovat přísná didaktická kritéria.

Níže je popsán třífázový cyklus (Autor ➔ Kritik ➔ Revize) v reálném čase:

## **1\. FÁZE: První návrh (Autor)**

* **Zadání pro Autora:** „Napiš stručný úvod do tématu Husitství pro 8\. třídu. Max 3 odstavce.“  
* **Výstup Autora:** „Husitství bylo hnutí v 15\. století. Lidé byli nespokojení s církví, protože žila v luxusu. Jan Hus byl upálen v Kostnici v roce 1415\. Následně vypukly války. Husité vyhráli mnoho bitev pod vedením Jana Žižky, například bitvu u Sudoměře. Používali vozovou hradbu, což byla skvělá taktika proti rytířům. Skončilo to bitvou u Lipan v roce 1434.“

## **2\. FÁZE: Nekompromisní analýza (Kritik)**

* **Zadání pro Kritika:** „Zkontroluj výstup Autora podle této rubriky: 1\. Musí obsahovat přesné datum upálení Jana Husa (6. července). 2\. Nesmí obsahovat slova jako 'skvělá' (zákaz citového zabarvení). 3\. Věty musí mít pod 15 slov.“  
* **Výstup Kritika (Zpět k Autorovi):**  
  {  
    "status": "REJECTED",  
    "iteration": 1,  
    "critique": \[  
      {  
        "rule\_id": 1,  
        "issue": "Chybí přesný den a měsíc upálení Jana Husa. Máš tam pouze rok 1415.",  
        "fix": "Doplň přesné datum 6\. července 1415."  
      },  
      {  
        "rule\_id": 2,  
        "issue": "Použil jsi zakázané subjektivní slovo 'skvělá' v kontextu vozové hradby.",  
        "fix": "Nahraď výraz neutrálním popisem, např. 'efektivní' nebo 'inovativní'."  
      },  
      {  
        "rule\_id": 3,  
        "issue": "Věta 'Husité vyhráli mnoho bitev pod vedením Jana Žižky, například bitvu u Sudoměře.' má 13 slov, ale následující věta má s nadvazností tendenci bobtnat. Zkontroluj délku všech vět, ať jsou údernější.",  
        "fix": "Udržuj věty krátké a strukturované."  
      }  
    \]  
  }

## **3\. FÁZE: Finální revize (Autor po opravě)**

* **Akce:** Autor vezme JSON s kritikou, přepíše text a posílá ho do druhého kola.  
* **Nový opravený výstup:** „Husitství bylo náboženské a sociální hnutí v 15\. století. Hlavním důvodem byla nespokojenost s církví. Mistr Jan Hus byl upálen 6\. července 1415 v Kostnici. Po jeho smrti vypukly husitské války. Vojska úspěšně vedl Jan Žižka z Trocnova. Významným střetnutím byla bitva u Sudoměře. Husité v ní využili inovativní taktiku vozové hradby. Války skončily roku 1434 bitvou u Lipan.“  
* **Následná kontrola Kritika:** Kritik znovu projde text. Všechna tři pravidla z rubriky jsou splněna. Vypisuje stav APPROVED a text se odesílá do HITL hradla ke schválení učitelem.

Tento automatický dialog mezi dvěma agenty trvá pouhé tři sekundy, ale kvalita textu se díky němu posune o několik tříd výše, než kdybyste se spolehli na jeden izolovaný model.

---

V příštím výukovém článku se podíváme na to, co se stane, když se **autor a kritik nedokážou shodnout** a jak do systému zavést roli nezávislého soudce (Arbitra).

Pokud vás souboj autora s kritikem zaujal, napište mi:

* Napadá vás **konkrétní školní úkol** (např. laboratorní zpráva z chemie, program v Pythonu), kde by tato přísná kontrola podle rubriky ušetřila nejvíce času?  
* Chtěli byste si v příští hodině ukázat, jak pro agenta-kritika **sestavit neprůstřelnou hodnotící šablonu**?