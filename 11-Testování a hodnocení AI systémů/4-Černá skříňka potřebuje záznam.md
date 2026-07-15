## **Černá skříňka potřebuje záznam**

## **Podtitul: Logování, trasování a audit agentů**

Když se velký jazykový model nebo autonomní agent rozhoduje o dalším kroku, lidský vývojář vidí pouze blikající kurzor a následně hotový výsledek. Celý proces uvnitř neuronové sítě připomíná černou skříňku – je neprůhledný a skrytý. Pokud ale dáte agentovi do rukou skutečné nástroje pro zápis do databází, odesílání e-mailů nebo správu financí, nemůžete si dovolit slepou víru. Pokud systém pošle špatný e-mail nebo smaže data, musíte mít možnost provést zpětnou forenzní analýzu. V IT architektuře je proto absolutní nutností implementovat **trasování (tracing)** a **auditní logování**, což je obdoba černé skříňky v letadle, která sekundu po sekundě zaznamenává každý vnitřní pohyb systému.

## **Osm stop, které musíte trvale zaznamenat**

Abyste měli nad chováním autonomního digitálního pracovníka stoprocentní kontrolu, musí váš auditní systém do zabezpečeného souboru nebo specializované databáze zapsat osm klíčových událostí z každého jednoho běhu:

* **Surový vstup (User Input):** Přesné znění dotazu nebo dat, které uživatel do systému poslal, včetně času přijetí. Slouží k ověření, zda uživatel nezkoušel manipulativní techniky (prompt injection).  
* **Vnitřní rozhodnutí (Thought / Reason):** Skrytý myšlenkový monolog modelu předtím, než vykonal akci. Tento záznam odhaluje logické úvahy AI a ukazuje, jak model pochopil zadání a naplánoval strategii.  
* **Zvolený nástroj (Tool Call):** Přesný název funkce nebo API rozhraní, které se model v rámci své autonomní smyčky rozhodl probudit a aktivovat.  
* **Odeslané parametry (Arguments):** Přesná data, která model do vybraného nástroje zabalil a odeslal. Zde se nejčastěji odhalí chyby v datových typech nebo nesprávně interpretovaná jména.  
* **Odpověď nástroje (Observation):** Surová data, která externí systém (např. SQL databáze) vrátil zpět agentovi. Sledujeme, zda nástroj vrátil validní data, nebo chybový kód.  
* **Zachycená chyba (Exception/Error Log):** Kompletní výpis technické chyby, pokud selhalo API, vypršel časový limit (timeout) nebo model poslal nevalidní syntaxi. Klíčové pro diagnostický strom chyb.  
* **Konečný výstup (Final Output):** Finální zpráva, kterou model vygeneroval a zobrazil uživateli po úspěšném opuštění agentní smyčky.  
* **Záznam o lidském schválení (HITL Audit):** Pokud agent narazil na rizikovou operaci a aktivoval schvalovací hradlo Human-in-the-Loop, log musí obsahovat čas schválení, ID učitele či správce, který tlačítko stiskl, a povahu rozhodnutí (Schváleno/Zamítnuto).

## ---

**Praktický výstup: Návrh auditního záznamu jednoho běhu agenta**

V profesionálních systémech (využívajících nástroje jako LangSmith, Phoenix nebo Phoenix Tracing) se auditní stopa ukládá do strukturovaného formátu. Níže naleznete ukázku reálného auditního logu, který zachycuje jeden kompletní běh školního asistenta při pokusu o **rezervaci konzultačních hodin**:

`{`  
  `"trace_id": "tr_8a9b2c3d-4e5f-6a7b-8c9d-0e1f2a3b4c5d",`  
  `"timestamp_start": "2026-07-13T21:02:15.124Z",`  
  `"agent_name": "school_calendar_agent_v2",`  
  `"status": "SUCCESS",`  
  `"steps": [`  
    `{`  
      `"step_index": 1,`  
      `"type": "user_input",`  
      `"payload": {`  
        `"text": "Zapiš mě zítra ve 14:00 na konzultaci k panu učiteli Novákovi z IT."`  
      `}`  
    `},`  
    `{`  
      `"step_index": 2,`  
      `"type": "llm_thought",`  
      `"payload": {`  
        `"model": "gpt-4o-2024-05-13",`  
        `"content": "Uživatel požaduje rezervaci konzultace. Jméno učitele: Novák. Předmět: IT. Čas: zítra (2026-07-14) ve 14:00. Musím nejprve ověřit, zda je tento časový slot v kalendáři učitele volný."`  
      `}`  
    `},`  
    `{`  
      `"step_index": 3,`  
      `"type": "tool_call",`  
      `"payload": {`  
        `"tool_name": "over_volne_sloty",`  
        `"arguments": {`  
          `"teacher_id": "novak_it",`  
          `"date": "2026-07-14",`  
          `"time_start": "14:00"`  
        `}`  
      `}`  
    `},`  
    `{`  
      `"step_index": 4,`  
      `"type": "tool_response",`  
      `"payload": {`  
        `"status_code": 200,`  
        `"data": {`  
          `"is_available": true,`  
          `"slot_id": "slot_99482_abc"`  
        `}`  
      `}`  
    `},`  
    `{`  
      `"step_index": 5,`  
      `"type": "llm_thought",`  
      `"payload": {`  
        `"content": "Slot je volný. Akce vyžaduje zápis do kalendáře. Jedná se o změnu databáze, proto musím před exekucí aktivovat lidské schvalovací hradlo (Human-in-the-Loop)."`  
      `}`  
    `},`  
    `{`  
      `"step_index": 6,`  
      `"type": "human_in_the_loop_gate",`  
      `"payload": {`  
        `"gate_name": "approve_reservation",`  
        `"requested_action": "Vytvořit událost v kalendáři novak_it na 2026-07-14 14:00",`  
        `"decision": "APPROVED",`  
        `"approved_by_user_id": "teacher_novak_auth",`  
        `"timestamp_decision": "2026-07-13T21:03:02.451Z"`  
      `}`  
    `},`  
    `{`  
      `"step_index": 7,`  
      `"type": "tool_call",`  
      `"payload": {`  
        `"tool_name": "vytvor_udalost",`  
        `"arguments": {`  
          `"slot_id": "slot_99482_abc",`  
          `"student_name": "Anonymizováno_ID_884"`  
        `}`  
      `}`  
    `},`  
    `{`  
      `"step_index": 8,`  
      `"type": "final_output",`  
      `"payload": {`  
        `"text": "Ahoj! Konzultace u pana učitele Nováka na zítra ve 14:00 byla úspěšně zarezervována. Pan učitel požadavek schválil."`  
      `}`  
    `}`  
  `],`  
  `"timestamp_end": "2026-07-13T21:03:03.112Z",`  
  `"total_token_cost_usd": 0.0042`  
`}`

Tento detailní zápis dává IT správcům i učitelům absolutní jistotu. Pokud by si student stěžoval, že mu schůzka zmizela, nebo pokud by učitel tvrdil, že o ničem neví, stačí otevřít tento log. Zde je černé na bílém vidět, že pan učitel Novák akci osobně schválil v kroku 6 v čase 21:03:02.

---

Tímto tématem trvalého monitoringu a transparentnosti uzavíráme náš pokročilý inženýrský blok o vývoji stabilních AI systémů.

Pokud vás fungování auditních logů u umělé inteligence zaujalo, napište mi:

* Který z **osmi prvků auditního logu** (např. vnitřní myšlenka LLM, parametry nástroje) považujete za **nejdůležitější v případě, že systém udělá závažnou chybu**?  
* Chtěli byste si v budoucím praktickém semináři vyzkoušet vizuální rozhraní nástroje **LangSmith**, kde se tyto logy zobrazují v podobě přehledných interaktivních stromů a grafů?