# Proč obrázek vypadá dobře, ale vysvětluje špatně

**Rozdíl mezi dekorací a výukovou vizualizací**

![Prezentační snímek: Proč obrázek vypadá dobře, ale vysvětluje špatně](../../assets/slides/05/03.png)

Zadáte-li generátoru obrázků úkol vytvořit „schéma koloběhu vody v přírodě“, během několika sekund získáte dechberoucí, fotorealistické dílo plné dramatických mraků, třpytivých kapek a slunečních paprsků. Studenti budou na takovou grafiku nadšeně koukat. Jakmile se z ní ale pokusí látku pochopit, pohoří. Obrázek je sice esteticky dokonalý, ale jako učební pomůcka zcela nepoužitelný. Podbízivá krása generativní AI totiž často maskuje zásadní didaktické chyby. Nastává vizuální klam: zaměňujeme estetickou dekoraci za funkční výukovou vizualizaci.

## Estetika vs. didaktika: V čem je rozdíl?

Zatímco účelem uměleckého obrazu je vyvolat emoce a zaujmout oko, didaktický diagram musí redukovat kognitivní zátěž a přenést informaci do mozku co nejkratší cestou. Aby grafika skutečně vzdělávala, musí striktně dodržovat pět konstrukčních pravidel, na která AI modely kvůli chybějícímu kritickému myšlení často zapomínají:

- **Vizuální hierarchie:** Nejdůležitější koncept musí okamžitě upoutat pozornost. Umělecká AI ráda dává všem prvkům stejnou vizuální váhu, nebo zvětší nepodstatný, ale esteticky zajímavý objekt (např. obří detail kapky na úkor celého mraku).
- **Jednoznačnost šipek:** Šipka v diagramu znamená směr procesu, příčinu nebo tok energie. Generátory je však často kreslí jako ozdobné kudrlinky, které vedou odnikud nikam, kroutí se do nesmyslných spirál nebo mají hroty na obou koncích.
- **Čitelnost a umístění popisků:** Text musí být pevně ukotven k objektu. AI má tendenci generovat nečitelné shluky písmen (tzv. lorum ipsum halucinace) a umisťovat je chaoticky tam, kde je zrovna volné místo, bez ohledu na logickou souvislost.
- **Didaktický kontrast:** Barva ve výuce slouží ke kódování informací (např. teplá fronta červeně, studená modře). Umělecké modely ale míchají barvy podle estetické harmonie, takže klidně schovají důležitý prvek do stínu, jen aby zachovaly temnou atmosféru.
- **Prostorové uspořádání:** Chronologické děje musí následovat v logickém směru (v naší kultuře zleva doprava nebo shora dolů). AI klidně uspořádá kroky do náhodného kruhu, čímž uživatele dokonale zmate.

---

**Praktický výstup: Kritické hodnocení tří výukových ilustrací**

Při přípravě materiálů musíte být nekompromisními editory. Zde je ukázka kritického hodnocení tří typických ilustrací vygenerovaných umělou inteligencí pro školní účely:

## 1. Schéma fotosyntézy v listu (Styl: Fantasy 3D ilustrace)

- **Co vypadá dobře:** List svítí jasně zelenou barvou, ze stopek vycházejí magické světelné paprsky a na povrchu se lesknou detailní kapky rosy. Vypadá to jako scéna z moderní videohry.
- **Proč to vysvětluje špatně:** Světelné efekty překrývají buněčnou strukturu. Šipky pro oxid uhličitý ($CO\_2$) a kyslík ($O\_2$) splývají s okolním magickým třpytem. Žáci nedokážou rozlišit, co je reálný plyn a co je pouhý světelný efekt. Grafika selhává v **didaktickém kontrastu**.

## 2. Anatomie lidského srdce (Styl: Lékařský řez)

- **Co vypadá dobře:** Srdce je vykresleno s hlubokými texturami svalových vláken, odlesky na cévách jsou realistické a stínování vytváří dokonalý trojrozměrný dojem.
- **Proč to vysvětluje špatně:** Model halucinoval počet srdečních chlopní (vykreslil tři místo čtyř) a popisy jednotlivých síní a komor jsou napsané zkomoleným písmem, které připomíná latinu, ale nedává smysl. Šipky znázorňující tok okysličené a odkysličené krve se kříží v anatomicky nemožných úhlech. Grafika selhává ve **prostorovém uspořádání** a **čitelnosti popisků**.

## 3. Vývojový diagram softwarového algoritmu (Styl: Plochý vektor)

- **Co vypadá dobře:** Moderní korporátní styl s čistými pastelovými obdélníky a zaoblenými hranami, který perfektně ladí s designem prezentace.
- **Proč to vysvětluje špatně:** Bloky s podmínkou „ANO/NE“ nemají vyznačené větvení. Spojovací čáry se uprostřed diagramu slévají do jednoho tlustého svazku, takže nelze vysledovat, kam proces pokračuje. Rozhodovací kosočtverce byly nahrazeny běžnými čtverci kvůli zachování „vizuální čistoty“. Grafika zcela zničila **vizuální hierarchii** a **jednoznačnost šipek**.

---

V dalším článku probereme, jak pomocí speciálních nástrojů (tzv. **Diagram-as-Code**) přinutit AI generovat matematicky a logicky přesná schémata.

Pokud vás téma zaujalo, napište mi:

- Jakou **nejhorší věcnou chybu** jste zatím v AI grafech nebo schématech objevili?
- Používáte při tvorbě materiálů raději **čisté diagramy bez příkras**, nebo dáváte přednost **poutavější grafice** i za cenu menší přesnosti?
