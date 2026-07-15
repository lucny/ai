## **Jak si agenti předávají práci**

## **Podtitul: Handoff, sdílený stav a předávací protokol**

Když v multi-agentním systému přerozdělíte úkol mezi více specialistů, narážíte na kritický moment: předání práce (tzv. **handoff**). V lidském světě nestačí hodit kolegovi na stůl hromadu papírů a křiknout „tady máš, nějak v tom pokračuj“. Kolega potřebuje vědět, co už je hotové a co se od něj přesně čeká. U umělé inteligence to platí dvojnásob. AI nemá intuici. Pokud Agent-historik předá práci Agentovi-šifrantovi pouhým stylem „zde jsou fakta o Enigmě, vytvoř hru“, šifrant ztratí kontext. Může zapomenout původní zadání od učitele, začne si vymýšlet chybné vzpomínky a vygeneruje nesmysl. Předání úkolu musí být matematicky přesné a strukturované.

## **Anatomie dokonalého předávacího balíčku**

Aby si agenti předali štafetu bez ztráty jediné informace, musí si mezi sebou v rámci **sdíleného stavu (Shared State)** posílat kompletní datový balíček. Tento předávací protokol musí striktně obsahovat sedm klíčových prvků:

* **Původní cíl (Global Goal):** Hlavní zadání od uživatele (např. *„Vytvoř 45minutový projektový den pro 8\. třídu“*). Každý agent v řetězci musí neustále vědět, k jakému velkému cíli jeho dílčí práce směřuje, aby nedošlo k odklonění od cíle (goal drifting).  
* **Dokončené kroky (Execution History):** Přehledný seznam toho, co už předchozí agenti reálně stihli udělat. Nový agent díky tomu nezačne zbytečně provádět rešerši, která už byla jednou hotová.  
* **Nalezená fakta (Extracted Facts):** Čistá, strukturovaná data zbavená textové vaty. Jsou to ty nejdůležitější informace, které předchozí agent zjistil (např. jména, historická data, technické parametry).  
* **Použité zdroje (Sources/Metadata):** Odkazy na konkrétní úryvky dokumentů či webové stránky, ze kterých fakta pocházejí. Slouží pro pozdější kontrolu věcné správnosti a citace.  
* **Otevřené otázky (Open Issues):** Problémy nebo nejasnosti, které předchozí agent nedokázal kvůli svým limitům vyřešit a které teď musí nový agent prozkoumat přednostně.  
* **Požadovaný výstup (Next Task Definition):** Naprosto přesný, izolovaný úkol pro nastupujícího agenta (např. *„Vezmi nalezená fakta ze sekce B a naprogramuj pro ně šifrovací skript v Pythonu“*).  
* **Míra jistoty (Confidence Score):** Číselné vyjádření (např. 0 až 100 %), jak moc si je předchozí agent jistý správností svých výsledků. Pokud je jistota nízká, nový agent ví, že si musí data nejprve ověřit.

## ---

**Praktický výstup: Předávací JSON schéma (Handoff Protocol)**

V programování a automatizačních platformách (jako je n8n nebo Flowise) si agenti nepředávají běžný text, ale strukturovaný formát **JSON**. Níže naleznete univerzální technickou šablonu (schéma) takového předávacího balíčku.

Tento konkrétní JSON ukazuje moment, kdy **Agent-historik** splnil svou část práce a předává štafetu **Agentovi-šifrantovi**:

`{`  
  `"handoff_protocol_version": "1.0",`  
  `"metadata": {`  
    `"timestamp": "2026-07-13T20:53:00Z",`  
    `"sender_agent": "historical_researcher_agent",`  
    `"receiver_agent": "cryptographer_game_agent"`  
  `},`  
  `"state_data": {`  
    `"global_goal": "Vytvořit podklady pro školní projektový den o historii šifer pro 8. třídu.",`  
    `"execution_history": [`  
      `"Krok 1: Inicializace projektu manažerem.",`  
      `"Krok 2: Historická rešerše zaměřená na Caesarovu šifru splněna."`  
    `],`  
    `"extracted_facts": {`  
      `"cipher_name": "Caesarova šifra",`  
      `"historical_context": "Používána Gaiem Iuliem Caesarem pro vojenskou korespondenci.",`  
      `"mechanism": "Substituční šifra, posun každého písmene v abecedě o pevný počet pozic.",`  
      `"standard_shift": 3`  
    `},`  
    `"sources": [`  
      `{`  
        `"document": "ucebnice_dejepisu_v2.pdf",`  
        `"page": 42,`  
        `"extracted_snippet": "Caesar posouval písmena o 3 pozice doprava..."`  
      `}`  
    `],`  
    `"open_issues": [`  
      `"Ověřit, zda 8. třída zvládne v čase 10 minut zašifrovat i delší větu, nebo stačí jen jedno slovo."`  
    `],`  
    `"next_task_definition": "Vezmi data z 'extracted_facts' a vytvoř v Pythonu spustitelnou šifrovací hru (šifra + klíč) přizpůsobenou pro středně pokročilé žáky.",`  
    `"confidence_score": 95`  
  `}`  
`}`

Když tento JSON balíček dorazí do „rukou“ Agenta-šifranta, model okamžitě ví, na čem staví, co má dělat, a nemusí ztrácet čas ani paměťové okno analýzou zbytečného textového balastu.

---

V příštím výukovém článku se podíváme na téma **Komunikační protokoly v multi-agentních systémech**, kde si vysvětlíme, jak agenti v týmu dokážou o problémech hlasovat a demokraticky rozhodovat o dalším postupu.

Pokud vás strukturované předávání práce mezi AI modely zaujalo, napište mi:

* Který ze **sedmi prvků předávacího balíčku** by podle vás při vynechání způsobil nastupujícímu agentovi **největší zmatek**?  
* Chcete si v příští hodině zkusit naprogramovat jednoduchý skript, který takový JSON **automaticky validuje a kontroluje**, zda v něm předchozí robot na nic nezapomněl?