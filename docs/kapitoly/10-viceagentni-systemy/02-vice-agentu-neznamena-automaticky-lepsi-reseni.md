# Více agentů neznamená automaticky lepší řešení

**Kdy je tým digitálních specialistů zbytečný**

![Prezentační snímek: Více agentů neznamená automaticky lepší řešení](../../assets/slides/10/02.png)

V minulém článku Proč jeden agent někdy nestačí jsme si ukázali, jak fascinující může být pohled na sehraný tým specializovaných AI agentů, kteří spolupracují na složitém úkolu. Nadšení z multi-agentních systémů (MAS) ale v IT komunitě často vede k takzvanému over-engineeringu – situaci, kdy vývojáři staví zbytečně monstrózní a komplikovaná řešení pro problémy, které by hravě zvládl jeden chytřejší model s dobrým promptem. Pravda je neúprosná: více agentů automaticky neznamená vyšší kvalitu. Často s sebou přinášejí spíše chaos, finanční průvan a technologickou frustraci.

## Šest stinných stránek digitálního týmu

Než rozbijete svůj stabilní AI projekt do sítě deseti specialistů, musíte zvážit šest zásadních rizik a nevýhod, které multi-agentní architektura přirozeně generuje:

- **Více chybových míst (Cascading Failures):** Každý nový agent a každé další komunikační rozhraní mezi nimi představuje potenciální bod selhání. Pokud Agent 1 udělá drobnou chybu v analýze, Agent 2 na této chybě postaví svou strategii a Agent 3 ji promění v totální nesmysl. Chyby se v týmu sčítají a geometricky rostou.
- **Vysoká cena za provoz:** Multi-agentní systémy doslova požírají tokeny velkých jazykových modelů. Když si mezi sebou agenti neustále posílají zadání, logy, upřesnění a zpětnou vazbu, jedno vyřešení úkolu může spotřebovat desetinásobně více financí než jeden přímý dotaz na výkonný model (např. GPT-4o nebo Claude 3.5 Sonnet).
- **Dlouhá odezva (Latence):** Lineární chat vrátí odpověď za 3 sekundy. Tým agentů, který diskutuje, plánuje své kroky v autonomních smyčkách, vyvolává API nástroje a vzájemně se reviduje, potřebuje na zpracování úkolu často 2 až 5 minut. Pro aplikace vyžadující okamžitou reakci uživatele je to nepoužitelné.
- **Extrémně složité ladění (Debugging):** Najít příčinu špatného chování v multi-agentním systému je programátorské peklo. Musíte rozplétat složité komunikační logy a zjišťovat, zda selhal špatně nastavený systémový prompt jednoho z agentů, nebo zda došlo k chybě při parsování dat mezi dvěma uzly.
- **Nejasná odpovědnost v kódu:** Když monolitický model vygeneruje špatný kód, víte, kde upravit prompt. V komplexním týmu agentů si modely chybu často „přehazují“ jako horký brambor a identifikovat přesné místo v architektuře, které vyžaduje opravu, je nesmírně časově náročné.
- **Ztráta informací při předávání (Tichá pošta):** Jazykové modely provádějí při předávání textů takzvanou kompresi informací. Pokud Agent-manažer shrne výstup od Agentu-historika a předá ho Agentu-grafikovi, cestou se ztratí spousta důležitých detailů a nuancí, podobně jako v lidské hře na tichou poštu.

---

**Praktický výstup: Rozhodovací tabulka „Jeden, nebo více agentů?“**

Abyste při tvorbě školních či osobních AI projektů nespadli do pasti zbytečné složitosti, používejte tuto jednoduchou rozhodovací tabulku. Pomůže vám okamžitě určit, jakou architekturu zvolit:

| Charakteristika úkolu | Volba: JEDEN AGENT 👤 | Volba: VÍCE AGENTŮ (TÝM) 👥 |
| :---- | :---- | :---- |
| **Složitost a struktura** | Úkol je přímý, má jasný cíl a lineární průběh (např. shrnutí textu, překlad, napsání e-mailu). | Úkol vyžaduje různé pohledy na věc, kreativní diskusi nebo nezávislou oponenturu. |
| **Potřebné nástroje** | Model nepotřebuje žádné nástroje, nebo mu stačí 1 až 3 jednoduché pomocné funkce (např. kalkulačka). | K řešení je nutné ovládat 10 a více odlišných API rozhraní s komplexními parametry. |
| **Rychlost (Odezva)** | Uživatel čeká na obrazovce a potřebuje odpověď v řádu několika sekund. | Úkol běží asynchronně na pozadí (např. noční generování reportů), čas nehraje roli. |
| **Finanční rozpočet** | Máte omezený kredit na API a potřebujete co nejlevnější provoz. | Máte dostatečný budget a prioritou je hloubka analýzy bez ohledu na počet volání modelů. |
| **Kombinace dovedností** | Celý úkol vyžaduje konzistentní tón a jednotný styl myšlení. | Je nutné striktně oddělit tvůrčí činnost od kritické kontroly (např. programátor vs. tester). |

**Zlaté inženýrské pravidlo na závěr:** Vždy začínejte s jedním agentem. Teprve ve chvíli, kdy narazíte na tvrdé limity jeho schopností a žádné ladění promptu nepomáhá, začněte úkol opatrně dělit mezi specializované digitální kolegy.

---

V příštím výukovém bloku opustíme architekturu a podíváme se na to, jak **správně monitorovat náklady na AI** pomocí open-source nástrojů, abyste měli spotřebu tokenů vždy pod absolutní kontrolou.

Pokud vás úskalí multi-agentních systémů zaujala, napište mi:

- Stalo se vám už někdy, že jste nějaký problém (např. ve školním projektu) **překombinovali** a výsledkem byl zmatek?
- Dokážete na základě tabulky odhadnout, zda by pro **automatické odpovídání na dotazy uchazečů o studium** na naší škole stačil jeden solidní RAG agent?
