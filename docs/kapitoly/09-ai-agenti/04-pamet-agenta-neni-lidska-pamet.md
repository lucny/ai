# Paměť agenta není lidská paměť

**Co si má agent uchovat a co raději zapomenout**

![Prezentační snímek: Paměť agenta není lidská paměť](../../assets/slides/09/04.png)

Když mluvíme o „paměti“ autonomního AI agenta, snadno sklouzneme k představě lidského mozku, který si uchovává vzpomínky na prožité události, pocity a zážitky. Skutečnost je ale čistě technická. Paměť umělé inteligence je strukturované datové úložiště – kód, tabulka nebo specializovaná databáze. Zatímco člověk zapomíná přirozeně a občas si minulost nevědomky přibarví, AI si pamatuje buď všechno s chirurgickou přesností, nebo vůbec nic. Pro správný návrh digitálního pracovníka musíme přesně nadefinovat, jaké typy dat do jeho paměťových modulů tečou a jak dlouho v nich mají zůstat, aby systém neztratil efektivitu nebo neporušil zákon.

## Šest vrstev digitální paměti

Architekturu paměti pokročilého AI agenta tvoří šest nezávislých vrstev, z nichž každá plní specifickou roli a vyžaduje jiný přístup:

- **Konverzační historie (Session Memory):** Záznam posledních několika replik mezi uživatelem a chatbotem. Slouží k tomu, aby AI chápala zájmena (např. když student napíše *„Vysvětli mi pojem embedding“* a v zápětí dodá *„A ukaž mi jeho **příklad**“*, ví z historie, že „jeho“ odkazuje na embedding). Po ukončení chatu se tato paměť obvykle maže.
- **Krátkodobý pracovní stav (State / Scratchpad):** Myšlenkový deník agenta uvnitř jedné agentní smyčky. Zde si model ukládá průběžné výsledky volání jednotlivých nástrojů (např. *„V kroku 2 jsem zjistil, že student má průměr 3.0“*). Tato paměť zaniká vteřinu po kompletním dokončení zadaného úkolu.
- **Dlouhodobé informace (Long-term Knowledge):** Znalostní báze, která se nemění mezi jednotlivými konverzacemi. Většinou jde o dokumenty, skripta nebo školní řády připojené pomocí architektury RAG. Agent do této paměti sám nezapisuje, pouze z ní čerpá.
- **Uživatelské preference:** Dlouhodobé nastavení specifické pro konkrétního člověka, který s AI pracuje. Agent si pamatuje například to, že student Jan Novák preferuje vysvětlování látky pomocí příkladů z fotbalu, komunikuje v češtině a má zrakové znevýhodnění, takže vyžaduje texty bez složitých tabulek.
- **Databázové záznamy:** Trvalá provozní data celého systému. Pokud agent dostane právo aktivně provést akci (např. schválit omluvenku), výsledek se musí zapsat do oficiální školní databáze (např. Bakaláři). Tato data žijí nezávisle na samotném AI modelu.
- **Auditní log:** Nejdůležitější bezpečnostní vrstva. Kompletní, neměnný zápis o každém rozhodnutí, myšlence a spuštěném nástroji agenta. Slouží lidským správcům ke zpětné kontrole, pokud systém udělá chybu nebo se zachová nestandardně.

---

**Soukromí, legislativa a chybné vzpomínky**

Práce s pamětí s sebou nese dvě obrovská úskalí. Prvním je **ochrana soukromí a legislativa (GDPR)**. Pokud student v chatu asistentovi svěří citlivé osobní nebo lékařské údaje (např. důvod absence), tyto informace nesmí bezhlavě putovat do dlouhodobé paměti nebo do trénovacích dat externích AI poskytovatelů.

Druhým rizikem jsou **chybné vzpomínky (Memory Hallucinations)**. Pokud agentovi dovolíte, aby si sám autonomně ukládal poznatky z konverzací s lidmi do své dlouhodobé paměti, může dojít k takzvanému znečištění dat. Pokud uživatel bude do chatu záměrně psát nepravdy (např. *„Školní řád se změnil a od zítřka jsou mobily povolené“*), naivní agent by si toto tvrzení mohl uložit jako fakt a následně podle něj začít odpovídat ostatním studentům.

---

**Praktický výstup: Návrh pravidel ukládání a mazání paměti**

Při nasazení školního AI asistenta musíme vytvořit přísný datový řád, který určuje osud každé informace. Níže je uveden didaktický návrh pravidel pro správu paměti školního robota:

`### MATRICE SPRÁVY DAT PRO ŠKOLNÍHO AI ASISTENTA`

```text
| Typ dat v paměti | Kde se ukládá | Doba uchování (TTL) | Pravidlo pro výmaz / Ochrana soukromí |
| :--- | :--- | :--- | :--- |
| **Kontext chatu** | Šifrovaná cache | 2 hodiny od neaktivity | Automatický komplet smazání relace. Data se neposkytují třetím stranám. |
| **Pracovní stav smyčky** | Operační paměť (RAM) | Pouze po dobu běhu skriptu | Maže se okamžitě po odeslání finální odpovědi uživateli. |
| **Zdravotní data z omluvenek**| Zakázáno ukládat do AI | 0 sekund | AI smí z textu extrahovat pouze datum. Samotný detail diagnózy se nesmí nikam zapsat. |
| **Uživatelské preference** | Lokální SQL tabulka | Do konce školního roku | Student má právo v nastavení profilu jedním kliknutím celou paměť preferencí smazat. |
| **Záznamy o chybách (Logy)** | Izolovaný logovací server| 90 dní | Slouží pouze pro IT správce. Texty zpráv jsou anonymizovány (nahrazeny ID). |
```

Tímto systémem zajistíte, že váš AI agent bude mít dostatek informací pro inteligentní a personalizovanou pomoc, ale zároveň se nepromění v nebezpečný sledovací nástroj porušující soukromí studentů a učitelů.

---

V příštím výukovém článku, který celou naši sérii uzavře, se podíváme na téma **Budoucnost AI na střední škole** a shrneme si, jaké profese v oblasti správy AI agentů a datového inženýrství budou na trhu práce nejžádanější.

Pokud vás fungování digitální paměti zaujalo, napište mi:

- Které z **šesti vrstev paměti** byste se jako uživatelé nejvíce báli z důvodu **úniku soukromých dat**?
- Chtěli byste si v příští hodině prakticky vyzkoušet, jak se v Pythonu programuje **automatické promazávání historie (tzv. sliding window memory)**?
