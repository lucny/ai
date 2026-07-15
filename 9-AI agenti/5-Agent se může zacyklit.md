## **Agent se může zacyklit**

## **Podtitul: Proč potřebuje limity**

Když se v předchozích článcích Jak agent plánuje další krok popisovala autonomní smyčka uvažování, mohl celý proces působit idylicky. Agent dostane cíl, uvažuje, použije nástroj, zkontroluje výsledek a pokračuje. Co se ale stane, když se svět nezačne chovat podle logických pravidel? Lidé dělají chyby, servery občas neodpovídají a databáze mění strukturu. V ten moment se z autonomního génia může během vteřiny stát digitální stroj na katastrofy. Na rozdíl od člověka, který po třetím neúspěšném pokusu unaveně zakroutí hlavou a jde si uvařit kávu, umělá inteligence únavu nezná. Bez přísných bezpečnostních mantinelů se bude snažit hlavou prorazit zeď klidně celou noc.

## **Šest rizik neřízené agentní smyčky**

Když se autonomní systém dostane do krizové situace, nejčastěji podlehne jednomu ze šesti destruktivních chování:

* **Nekonečné opakování (Infinite Loop):** Agent se zasekne mezi dvěma stavy. Myšlenka vyvolá akci, akce vrátí nečekanou chybu a myšlenka se rozhodne zkusit úplně stejnou akci znovu. Tento cyklus se opakuje milisekundovou rychlostí.  
* **Opakované volání stejného nástroje:** Agent se tvrdohlavě pokouší dotazovat externího systému (např. API kalendáře), který má zrovna výpadek. Neustále posílá stovky požadavků za vteřinu, což může vzdálený server vyhodnotit jako kybernetický DDoS útok a školní aplikaci trvale zablokovat.  
* **Rostoucí cena (Finanční krvácení):** Každá vteřina přemýšlení velkého jazykového modelu a každé odeslané slovo (token) do API (např. OpenAI nebo Anthropic) stojí reálné peníze. Zacyklený agent dokáže během jediné hodiny vyčerpat finanční kredit za tisíce korun, aniž by splnil úkol.  
* **Měnící se cíl (Goal Drifting):** Při dlouhém řetězci úvah může AI model ztratit nit. V kroku 20 začne řešit podružný technický detail natolik intenzivně, že zcela zapomene na původní zadání od uživatele a začne autonomně optimalizovat věci, které po něm nikdo nechtěl.  
* **Ztráta kontextu:** Paměťové okno modelu má své limity. Pokud agent provede 50 kroků, historie jeho vnitřního monologu se natolik nafoukne, že začne z paměti vytlačovat původní zadání. Systém pak doslova zhloupne a začne generovat náhodné nesmysly.  
* **Řetězení chybných závěrů (Cascading Errors):** Agent v kroku 2 špatně interpretuje drobnou chybu v databázi. Na tomto chybném předpokladu postaví plán pro krok 3, ze kterého vzejde ještě větší anomálie v kroku 4\. Výsledkem je sněhová koule halucinací, která může skončit poškozením reálných školních dat.

## ---

**Ochranné mechanismy: Jak postavit digitální brzdy**

Abyste zabránili finančnímu a datovému kolapsu, musíte do zdrojového kódu každého agenta implementovat šest nekompromisních ochranných prvků:

* **Maximální počet kroků (Max Iterations):** Tvrdý stop stav. V kódu určíte, že agent smí v jedné smyčce provést maximálně 10 až 15 kroků (úvah a akcí). Pokud do té doby úkol nevyřeší, smyčka se povinně přeruší.  
* **Časový limit (Timeout):** Omezení celkové doby běhu. Pokud proces trvá déle než např. 30 vteřin, systém ho násilně ukončí. To zabrání zamrznutí aplikace na pozadí.  
* **Finanční limit (Budget Guard):** Každý uživatel nebo celý agent má nastavený denní finanční strop (např. maximálně 2 $ na den). Po jeho překročení API odmítne zpracovat další dotazy.  
* **Detekce opakování (Loop Detection):** Chytrý algoritmus, který porovnává poslední tři myšlenky a akce agenta. Pokud zjistí, že jsou identické, zasáhne a smyčku utne s hlášením o detekci cyklu.  
* **Záchranný plán (Fallback):** Co se má stát, když agent selže nebo vyčerpá limity. Systém nesmí spadnout s kryptickou chybou, ale musí elegantně oznámit: *„Úkol se nepodařilo autonomně vyřešit, předávám věc k ručnímu vyřízení správci.“*  
* **Lidské schválení (Human-in-the-Loop):** Nejvyšší pojistka známá z předchozích článků. Pokud se agent rozhodne provést vysoce rizikovou operaci (např. smazat soubor nebo odeslat hromadnou zprávu), smyčka se pozastaví a čeká na fyzické kliknutí učitele či studenta.

## ---

**Praktický výstup: Doplnění ochranných pravidel do návrhu agenta**

Vezměme naši rozpracovanou Architektonickou kartu agenta pro školní e-shop s merchem z minulých hodin a doplňme do ní sekci **BRZDY** o přesné technické limity, které ho ochrání před zacyklením:

## **🛑 AKTUALIZOVANÁ SEKCE: BRZDY A BEZPEČNOSTNÍ LIMITACE AGENTA**

`1. LIMIT ITERACÍ:`  
   `` - `max_iterations = 12` ``   
   `- (Pokud agent nevyřeší objednávku do 12 kroků, proces se zastaví a informuje e-shop manažera).`

`2. ČASOVÝ PANT:`  
   `` - `timeout = 45s` ``   
   `- (Žádný autonomní požadavek nesmí běžet déle než tři čtvrtě minuty).`

`3. FINANČNÍ STROP:`  
   ``- `max_cost_per_task = 0.20 $` (Maximální rozpočet na jedno odbavení objednávky).``  
   ``- `daily_budget = 5.00 $` (Celkový denní limit pro celou školu).``

`4. ANTI-CYKLICKÁ DETEKCE:`  
   `- Sledování hashů posledních 3 stavů v paměti (State).`   
   `- Při shodě okamžitý Fallback.`

`5. STRATEGIE FALLBACKU:`  
   `- Při jakémkoliv selhání limitů agent zapíše do auditního logu stav 'CHYBA_SYSTEMU'`   
   `- a automaticky odešle nouzovou zprávu na Discord IT správce: "Agent e-shopu se zacyklil u objednávky ID #4829. Nutný zásah člověka."`

`6. KRITICKÉ BODY SCHVÁLENÍ (Human-in-the-Loop):`  
   ``- Nástroj `odesli_fakturu_dodavateli()` vyžaduje autorizační PIN od vyučujícího.``  
   ``- Nástroj `uprav_skladovou_zasobu_na_nulu()` vyžaduje potvrzení od školníka.``

Díky těmto parametrům můžete nechat svého digitálního pracovníka běžet s klidným svědomím. Víte totiž, že i když narazí na nečekaný problém, nepropálí vaše kapesné a nezpůsobí v databázi chaos.

---

V příštím výukovém článku se podíváme na to, jak agenty testovat v kontrolovaném prostředí, kterému se říká **AI Sandbox** (bezpečné digitální pískoviště).

Pokud vás rizika zacyklení AI zajímají, napište mi:

* Zažili jste už situaci, kdy se nějaký program ve vašem počítači **zasekl v nekonečné smyčce** a museli jste ho vypnout přes Správce úloh?  
* Který z **šesti ochranných mechanismů** považujete za nejdůležitější pro školního robota, který pomáhá s rozvrhem?