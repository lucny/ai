# Co do AI raději nevkládat

**Osobní údaje, hesla, školní dokumenty a citlivé informace**

![Prezentační snímek: Co do AI raději nevkládat](../../assets/slides/04/04.png)

Když konverzujete s umělou inteligencí, snadno získáte pocit, že si píšete s diskrétním a soukromým asistentem. Pravda je ale zcela opačná. Každé slovo, dokument, tabulka nebo kousek kódu, který do chatovacího okna vložíte, putuje na servery poskytovatelů AI. Tam mohou být tato data ukládána, analyzována lidskými kontrolory, nebo dokonce použita pro trénování budoucích verzí modelu.

Jakmile jednou citlivá data do AI odešlete, ztrácíte nad nimi kontrolu. V tomto článku si na pěti modelových situacích ukážeme, jaké fatální chyby lidé v praxi nejčastěji dělají.

---

**Pět modelových situací: Když únik dat začíná promptelem**

Bezpečnostní incidenty s AI málokdy vznikají kvůli sofistikovaným útokům hackerů. Nejčastěji jsou důsledkem obyčejné nepozornosti nebo neznalosti uživatelů.

## 1. Student vloží seznam spolužáků

- **Situace:** Student dostane za úkol zorganizovat školní výlet. Vezme tabulku s celými jmény spolužáků, jejich daty narození, rodnými čísly a telefonními čísly a nahraje ji do AI s promptem: *„Rozřaď lidi do trojlůžkových pokojů.“*
- **Problém:** Došlo k masivnímu porušení nařízení GDPR. Student poskytl kompletní osobní údaje třetích osob cizí technologické korporaci, která k tomu nemá žádný právní titul.

## 2. Zaměstnanec nahraje interní dokument

- **Situace:** Finanční analytik nechce ztrácet čas čtením a nahraje do AI kompletní, dosud nepublikované hospodářské výsledky firmy a strategický plán na další dva roky s požadavkem: *„Udělej mi z toho stručné shrnutí pro šéfa.“*
- **Problém:** Porušení obchodního tajemství a interních směrnic. Tato data se mohou v budoucnu objevit jako odpověď jinému uživateli, například konkurenci, která se zeptá na slabá místa dané firmy.

## 3. Programátor vloží přístupový klíč

- **Situace:** Vývojář ladí nefunkční kus skriptu a do chatu zkopíruje celou funkci. Zapomene však, že v kódu má natvrdo zapsané přihlašovací heslo k produkční databázi nebo API klíč (Token) k platební bráně.
- **Problém:** Bezprostřední ohrožení kybernetické bezpečnosti. Pokud poskytovatel AI zaznamená únik dat nebo jsou konverzace přístupné třetím stranám, útočníci mohou tento klíč zneužít k napadení celého systému.

## 4. Uživatel pošle zdravotní údaje

- **Situace:** Člověk dostane výsledky z laboratoře a zkopíruje kompletní lékařskou zprávu včetně svého jména, rodného čísla a diagnózy do AI s dotazem: *„Vysvětli mi tyhle hodnoty lidsky.“*
- **Problém:** Zdravotní údaje patří mezi nejcitlivější osobní data (zvláštní kategorie osobních údajů). Sdílet je s komerčními LLM modely představuje obrovské riziko zneužití v oblasti cílené reklamy nebo budoucího profilování uživatelů.

## 5. Učitel nahraje neanonymizované práce

- **Situace:** Učitel má na stole třicet slohových prací. Aby si ušetřil čas, naskenuje je a nahraje do AI s příkazem: *„Oznámkuj tyto práce studentů 2.B a napiš ke každé krátkou zpětnou vazbu.“* Na papírech přitom zůstala celá jména dětí.
- **Problém:** Učitel hrubě porušil školní řád a legislativu ochrany osobních údajů nezletilých. Navíc přenesl pedagogickou odpovědnost na netransparentní algoritmus, což je eticky nepřípustné.

---

**Praktický výstup: Pravidla bezpečného používání AI ve škole**

Chcete-li ve škole (nebo i v práci) využívat AI efektivně a přitom stoprocentně bezpečně, zaveďte a striktně dodržujte těchto **pět základních pravidel**:

1. **Zlaté pravidlo anonymizace (Pravidlo X)**: Před vložením jakéhokoliv textu odstraňte jména, rodná čísla, adresy, názvy konkrétních institucí či firem. Místo *„Jan Novák ze 3.A má dvojku z chování“* napište *„Student X ze třídy Y má specifický kázeňský problém“*.
2. **Zákaz nahrávání celých souborů**: Nikdy bezmyšlenkovitě nenahrávejte celé PDF brožury, interní směrnice, naskenované písemky nebo excelové tabulky. Vždy zkopírujte pouze tu specifickou část textu, kterou model reálně potřebuje zpracovat.
3. **Vypnutí historie a trénování**: V nastavení vašeho AI nástroje (např. ChatGPT, Claude) explicitně vypněte možnost „Využívat konverzace pro trénování modelů“ (Data Training / Chat History). Tím výrazně snížíte riziko, že vaše data uniknou na veřejnost.
4. **Fiktivní data pro simulace**: Pokud potřebujete, aby AI pracovala s tabulkou nebo databází, nechte ji nejprve vygenerovat fiktivní (smyšlená) data. Úkol odlaďte na těchto umělých datech a na reálná data pak aplikujte až hotový, ověřený postup.
5. **Předpoklad veřejné nástěnky**: Kdykoliv píšete prompt, představte si, že ho píšete na veřejnou nástěnku na chodbě školy. Pokud byste informaci na takovou nástěnku nevyvěsili, **nepatří ani do chatovacího okna AI**.

---

Pokud chcete, dejte mi vědět:

- Používáte AI spíše v roli **studenta**, nebo **učitele/zaměstnance**?
- Chcete si ověřit, zda je **konkrétní typ úkolu**, který s AI plánujete dělat, z hlediska bezpečnosti **v pořádku**?

Rád vám pomohu nastavit bezpečný postup pro vaše zadání\!
