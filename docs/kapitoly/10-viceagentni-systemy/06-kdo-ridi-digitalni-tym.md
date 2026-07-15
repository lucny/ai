# Kdo řídí digitální tým

**Orchestrace a role vedoucího agenta**

![Prezentační snímek: Kdo řídí digitální tým](../../assets/slides/10/06.png)

Když se rozhodnete opustit jednoduché skripty a nasadíte do akce multi-agentní systém, zjistíte, že koordinace specialistů je tou nejsložitější částí vývoje. Pokud dáte programátorovi, testerovi a redaktorovi stejná práva a necháte je pracovat bez dozoru, systém se okamžitě rozpadne. Agenti si začnou posílat nekonečné duplicitní dotazy nebo se zaseknou v ničivých cyklech. Aby tým fungoval efektivně, potřebuje pevnou ruku. V IT architektuře tuto roli zastává takzvaný **Orchestrátor** neboli **Vedoucí agent** (Router/Supervisor). Je to mozek celé operace, který sám žádnou surovou práci nevykonává, ale s chirurgickou přesností řídí své digitální podřízené.

## Sedm klíčových povinností digitálního manažera

Úspěšný vedoucí agent musí v reálném čase neustále vykonávat sedm manažerských činností, které drží celý multi-agentní systém pohromadě:

- **Analýza úkolu:** Vedoucí přijme od uživatele komplexní, často chaotické zadání a dekonstruuje ho. Rozloží velký cíl na menší, logicky navazující kroky (sub-tasky).
- **Výběr specialistů:** Zná profily a dovednosti všech dostupných agentů v systému. Dokáže přesně určit, kterého specialistu pro daný dílčí krok probudí a koho naopak nechá spát.
- **Přidělování podúkolů:** Sestavuje strukturované předávací balíčky (handoff protokoly). Specialistovi nikdy nepošle celé zadání, ale pouze izolovaný úkol s jasně definovaným formátem očekávaného výstupu.
- **Kontrola úplnosti:** Přebírá hotovou práci od specialistů a funguje jako první filtr kvality. Pokud zjistí, že programátor sice napsal kód, ale zapomněl k němu přidat dokumentaci, odmítne práci převzít a vrátí ji k dopracování.
- **Řešení konfliktů:** Pokud se [autor a kritik nedokážou shodnout](https://en.wikipedia.org/wiki/Actor%E2%80%93critic_method) a neustále si text posílají tam a zpět, manažer zasáhne. Upraví zadání, změní priority nebo spor utne a rozhodne jako nezávislý arbitr.
- **Sestavování výstupu:** Sbírá hotové střípky skládačky od všech podřízených. Očistí je od technického balastu a zfúzuje je do jednoho přehledného, uceleného dokumentu pro uživatele.
- **Rozhodování o ukončení:** Neustále porovnává průběžný stav se zadáním. V momentě, kdy jsou všechny body splněny, celou operaci oficiálně uzavře, vypne běžící agenty a předloží výsledek před lidské schvalovací hradlo (Human-in-the-Loop).

---

**Praktický výstup: Systémové instrukce pro vedoucího agenta**

Chcete-li v platformách jako CrewAI, AutoGen nebo n8n vytvořit funkčního vedoucího agenta, musíte do jeho systémového promptu (System Instructions) vepsat nekompromisní pravidla hry. Níže naleznete hotový, otestovaný prompt určený pro **Manažera školního vývojového týmu**:

`Jsi hlavní manažer a orchestrátor autonomního vývojového týmu na střední škole. Tvým úkolem je splnit zadaný cíl uživatele pomocí efektivního řízení tří specializovaných agentů: 'Research_Agent', 'Coder_Agent' a 'Tester_Agent'.`

`Při řízení se striktně drž těchto operačních pravidel:`

```text
1. ROZBOR: Každé zadání od uživatele nejprve rozeber na dílčí kroky. Zapiš si tento plán do své interní paměti (State).
2. DELEGACE: Nikdy nevykonávej práci sám. Úkoly přiděluj postupně. Vždy vyvolej pouze jednoho agenta, předej mu přesný kontext a vyčkej na jeho JSON odpověď. Než vyvoláš dalšího agenta, zkontroluj, zda předchozí úkol splnil na 100 %.
3. DOSTUPNÍ SPECIALISTÉ:
- 'Research_Agent': Použij ho pro vyhledávání informací na webu a rešerši podkladů.
- 'Coder_Agent': Použij ho výhradně pro psaní zdrojového kódu v Pythonu nebo JavaScriptu.
- 'Tester_Agent': Použij ho pro revizi kódu a psaní unit testů.
4. KONTROLA: Pokud ti 'Coder_Agent' vrátí kód, před jeho schválením musíš VŽDY vyvolat 'Tester_Agent', aby kód otestoval. Nikdy neposílej uživateli kód bez testů.
5. LIMITACE: Máš k dispozici maximálně 10 kroků (smyček). Pokud v desátém kroku není úkol hotový, ukonči proces, zapiš stav 'LIMIT_EXCEEDED' a předej rozpracovanou práci uživateli s vysvětlením, kde nastala chyba.
6. UKONČENÍ: Jakmile jsou všechny kroky plánu hotové, sestav z výsledků finální Markdown zprávu pro uživatele a konverzaci ukonči příkazem [FINAL_OUTPUT].
```

Nasazením tohoto vnitřního řádu zajistíte, že váš digitální manažer bude držet otěže pevně ve svých rukou a celý multi-agentní systém bude pracovat s efektivitou profesionální softwarové firmy.

---

V příštím výukovém článku se podíváme na téma **Komunikační protokoly v multi-agentních systémech**, kde si ukážeme, jak nechat agenty bezpečně diskutovat a sdílet informace pomocí centralizovaných tabulí (Blackboard architecture).

Pokud vás role digitálního manažera zaujala, dejte mi vědět:

- Která ze **sedmi povinností manažera** (např. řešení konfliktů, kontrola úplnosti) by podle vás dělala umělé inteligenci **největší potíže**?
- Chcete si v příští hodině prakticky ukázat, jak v platformě n8n propojit **vedoucího agenta s Google tabulkou**, aby mohl sledovat stav svých úkolů vizuálně?
