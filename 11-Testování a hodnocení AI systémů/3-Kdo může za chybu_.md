## **Kdo může za chybu?**

## **Podtitul: Jak hledat problém v agentním workflow**

Když vám selže jednoduchý lineární program, stačí se podívat do konzole na číslo řádku, kde kód havaroval, a chybu opravit. V pokročilých multi-agentních systémech nebo komplexních AI workflows je ale situace dramaticky složitější. Agent sice na konci své dlouhé úvahy vyplivne naprostý nesmysl, ale v konzoli nesvítí žádné červené chybové hlášení. Celá aplikace technicky proběhla úspěšně. Nastává detektivní rébus. Protože se v systému míchají lidské prompty, statistické odhady velkých jazykových modelů, externí databáze a předávací JSON balíčky, viníkem může být kdokoliv. Úspěšný debugging (hledání chyb) vyžaduje systematické rozpletení celého řetězce.

## **Deset podezřelých na místě softwarového činu**

Když AI workflow nedodá očekávaný výsledek, chyba se s největší pravděpodobností schovává v jednom z těchto deseti článků řetězu:

* **Zadání uživatele (User Input):** První článek. Dotaz byl příliš chaotický, neurčitý, obsahoval protichůdné požadavky nebo překlepy, které zmátly hned prvního směrovacího agenta (routeru).  
* **Systémová instrukce (System Prompt):** Mantinely pro model byly napsané vágně. AI přesně nepochopila svou roli, chyběla jí pevná hodnoticí rubrika nebo v instrukci došlo k logickému konfliktu pravidel.  
* **Samotný AI model (LLM):** Model sice dostal skvělý prompt, ale kvůli své statistické povaze prostě neměl svůj den – zvolil méně pravděpodobné slovo, [začal halucinovat](https://www.growly.cz/humanintheloop-hallucinations/) nebo nedokázal logicky uvažovat v dostatečné hloubce.  
* **Zdrojový dokument (Knowledge Base):** Problém v podkladech pro [RAG architekturu](https://medium.com/@mshikalwadi/rag-explained-teaching-ai-to-answer-questions-using-your-own-data-483c3ccb0539). Informace v nahraném PDF souboru (např. školním řádu) byla zastaralá, nepravdivá, chyběla v ní klíčová fakta nebo byl text špatně naformátován.  
* **Sémantické vyhledávání (Retrieval):** Datový inženýr zpackal strategii porcování textu (chunking). Vyhledávač sice prohledal databázi, ale kvůli špatně nastaveným ořezům vybral irelevantní odstavce a ty správné informace k modelu vůbec nedorazily.  
* **Spouštěný nástroj (Tool Definition):** Popis funkce pro AI byl nejasný. Agent sice věděl, co chce udělat, ale vybral nesprávný nástroj nebo do něj poslal logicky nesmyslné parametry.  
* **Externí API rozhraní:** Technické selhání vnějšího světa. Vzdálený server (např. školní systém Bakaláři) měl zrovna výpadek, změnil svou strukturu nebo odmítl požadavek kvůli vypršení platnosti bezpečnostního certifikátu.  
* **Předávání dat (State / Handoff):** Chyba při tiché poště mezi agenty. Během komprese dat v JSON balíčku se klíčová informace vytratila, přepsala nebo se poškodil datový typ proměnné (např. číslo se změnilo na text).  
* **Rozhodovací logika (Agentic Loop):** Agent ztratil nit a odklonil se od původního cíle (goal drifting). Začal opakovaně volat stejný nástroj, zacyklil se nebo nedokázal správně vyhodnotit stav, kdy je úkol hotový.  
* **Finální formátování:** Výsledek byl sice uvnitř systému správně vypočítán, ale model v posledním kroku selhal v transformaci dat – zapomněl vygenerovat čistou Markdown tabulku nebo poškodil strukturu výsledného JSON výstupu, což shodilo navazující aplikaci.

## ---

**Praktický výstup: Diagnostický strom pro hledání chyb**

Abyste nemuseli při každém selhání AI workflow propadat panice a přepisovat celý kód od nuly, postupujte metodicky podle tohoto **diagnostického stromu**. Pomůže vám vylučovací metodou bleskově lokalizovat viníka:

                          `[ STRIKTNÍ ANALÝZA LOGU ]`  
                                     `│`  
                    `Je odpověď modelu prázdná/chybová?`  
                     `├── ANO ➔ [ Zkontroluj API klíče, síťové připojení a stav serveru ]`  
                     `└── NE`  
                          `│`  
            `Obsahuje výstup halucinace nebo věcné nesmysly?`  
             `├── ANO ➔ [ Zkontroluj data, která RAG vyhledávač poslal do promptu ]`  
             `│           │`  
             `│           Byla správná data v promptu přítomna?`  
             `│            ├── ANO ➔ Chyba je v instrukci / modelu (Zpřísni systémový prompt)`  
             `│            └── NE  ➔ Chyba je ve vyhledávání (Oprav chunking, embeddingy a metadata)`  
             `│`  
             `└── NE`  
                  `│`  
        `Aktivoval agent správné nástroje s platnými parametry?`  
         `├── NE  ➔ [ Oprav popis funkce (tool description) v kódu agenta ]`  
         `└── ANO`  
              `│`  
    `Selhal proces při transformaci nebo zápisu dat do tabulky/systému?`  
     `├── ANO ➔ [ Zkontroluj validitu JSON handoff schématu a datové typy proměnných ]`  
     `└── NE  ➔ [ Všechny technické vrstvy jsou v pořádku. Problém hledej v samotném zadání uživatele ]`

Tímto inženýrským přístupem přestanete s umělou inteligencí bojovat na základě pocitů. Každý problém rozeberete na komponenty a vaše agentní systémy budou dlouhodobě stabilní, transparentní a snadno udržovatelné.

---

V příštím výukovém bloku opustíme oblast hledání chyb a podíváme se na to, jak **verzovat AI prompty** pomocí Git repozitářů, abyste se mohli kdykoliv vrátit ke starší funkční verzi svého digitálního asistenta.

Pokud vás diagnostika chyb v komplexních AI systémech zaujala, napište mi do fóra:

* Který z **deseti podezřelých** (např. tichá pošta mezi agenty, špatný chunking) vám při dosavadních pokusech s AI **zatápěl nejvíce**?  
* Chcete si v příští lekci ukázat, jak v platformě n8n zapnout **pokročilý auditní log (Execution Data)**, kde vidíte stav každé proměnné v každé milisekundě běhu workflow?