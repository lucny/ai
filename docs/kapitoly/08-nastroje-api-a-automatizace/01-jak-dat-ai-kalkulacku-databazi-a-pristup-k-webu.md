# Jak dát AI kalkulačku, databázi a přístup k webu

**Úvod do používání nástrojů**

![Prezentační snímek: Jak dát AI kalkulačku, databázi a přístup k webu](../../assets/slides/08/01.png)

Když po velkém jazykovém modelu (LLM) chcete, aby vynásobil dvě velká osmiciferná čísla, často se splete. Ne proto, že by byl hloupý, ale protože ze své podstaty textového generátoru pouze odhaduje další nejsprávnější slovo či číslici na základě statistické pravděpodobnosti. Nedokáže v hlavě reálně provádět matematické operace. Stejně tak bez pomoci nezjistí, jaké je dnes venku počasí nebo kolik volných míst zbývá v učebně chemie. Moderní AI však už nemusí dělat všechno sama. Díky technologii zvané **Function Calling** (volání funkcí) nebo **Tool Use** (používání nástrojů) může ve správnou chvíli otevřít externí program, nechat ho provést výpočet a výsledek vám lidsky interpretovat.

## Když AI funguje jako dispečer

Představte si umělou inteligenci jako manažera v kanceláři. Sám neumí programovat účetní systémy ani opravit kapající kohoutek, ale sedí u stolu a má k dispozici telefonní seznam na specialisty. Když mu zadáte úkol, manažer pochopí, co je potřeba udělat, vybere vhodný externí nástroj, předá mu přesné parametry, počká na výsledek a ten vám přehledně odprezentuje.

AI modely dnes dokážou ovládat pestrou paletu těchto digitálních pomocníků:

- **Kalkulačka / Python interpret:** Místo aby AI odhadovala výsledek rovnice 4829 × 329, vygeneruje kód, který spustí reálnou kalkulačku. Ta provede matematicky stoprocentně přesný výpočet a vrátí výsledek zpět do chatu.
- **Webové vyhledávání:** Umožňuje AI opustit své statické trénovací nahrávky a prozkoumat aktuální internet. Zjistí tak dnešní zprávy, sportovní výsledky nebo nejnovější technologické trendy.
- **Databáze:** Propojení se školním nebo firemním systémem (např. SQL databází). AI dokáže lidský dotaz přeložit do programovacího jazyka databází, vytáhnout potřebný záznam a bezpečně ho zobrazit.
- **Kalendář:** Nástroj pro plánování schůzek. AI zkontroluje, kdy máte volno, a dokáže vám do kalendáře přímo zapsat konzultační hodiny nebo termín zkoušky.
- **E-mail:** Integrace s poštovním klientem. AI dokáže na základě textového příkazu sestavit koncept e-mailu pro vyučujícího a po vašem schválení ho rovnou odeslat.
- **Souborový systém:** Schopnost vytvářet, číst a zapisovat textové či datové soubory (např. exportovat tabulku výsledků testu do souboru .csv).
- **Vlastní funkce (Custom API):** Jakýkoliv program, který pro AI napíšete. Může jít o ovládání chytré žárovky ve třídě, spuštění školního zvonění nebo vygenerování PDF certifikátu.

---

**Praktický výstup: Návrh pěti nástrojů pro školního asistenta**

Pojďme navrhnout pět konkrétních nástrojů, které bychom mohli naprogramovat a poskytnout AI asistentovi na naší střední škole. Pro každý nástroj musíme popsat jeho účel a parametry, které mu AI musí poslat.

## 1. ziskej_rozvrh_tridy

- **K čemu slouží:** Vytáhne z databáze aktuální rozvrh konkrétní třídy pro daný den, včetně případných suplování.
- **Parametry, které AI předává:** trida (např. "4.A"), datum (např. "2026-03-12").
- **Příklad použití:** Student se zeptá: „Co má zítra 4.A první hodinu?“ AI nezmatkuje, zavolá tento nástroj s parametry pro zítřejší den a vypíše: „Zítra máte první hodinu Matematiku v učebně 204, supluje pan učitel Novák.“

## 2. rezervuj_konzultaci

- **K čemu slouží:** Zapíše studenta na volný časový slot v kalendáři vybraného učitele.
- **Parametry, které AI předává:** jmeno\_ucitele, jmeno\_studenta, cas\_od, cas\_do.
- **Příklad použití:** „Zapiš mě v pátek ve 14:00 na konzultaci z informatiky.“ AI zkontroluje volné sloty a přes API rozhraní kalendáře schůzku závazně zarezervuje.

## 3. spocitej_skolni_prumer

- **K čemu slouží:** Předá pole známek matematickému modulu, který spočítá přesný vážený průměr (zohledňuje různé váhy známek u testů a pětiminutovek).
- **Parametry, které AI předává:** pole\_znamek (např. [{"znamka": 1, "vaha": 10}, {"znamka": 3, "vaha": 2}]).
- **Příklad použití:** „Mám jedničku z velké písemky s váhou 10 a trojku z malé s váhou 2, jaký mám průměr?“ Nástroj vrátí matematicky přesnou hodnotu 1.16.

## 4. posli_omluvenku_rodicum

- **K čemu slouží:** Automaticky odešle e-mail nebo notifikaci v systému Bakaláři rodičům studenta s žádostí o potvrzení absence.
- **Parametry, které AI předává:** id\_studenta, datum\_absence, duvod.
- **Příklad použití:** „Potřebuju omluvit včerejší absenci kvůli návštěvě lékaře.“ AI ověří identitu studenta, sestaví oficiální zprávu a odešle ji rodičům ke schválení.

## 5. over_volne_pocitace

- **K čemu slouží:** Propojí se se síťovým hardwarem a zjistí, kolik počítačů v učebně IT je aktuálně zapnutých a kolik stanic je volných pro volnou práci.
- **Parametry, které AI předává:** cislo\_ucebny (např. "učebna\_2").
- **Příklad použití:** „Je teď volno v počítačové učebně?“ AI spustí skript monitorující síť a odpoví: „V učebně 2 je aktuálně obsazeno 12 z 20 počítačů, můžete tam jít pracovat.“

---

V příštím výukovém článku se podíváme na to, jak fungují **AI agenti** (AI Agents), což jsou systémy, které dokážou tyto nástroje používat opakovaně za sebou v autonomních smyčkách, dokud složitý úkol kompletně nevyřeší.

Pokud vás propojování AI s reálným světem zajímá, napište mi:

- Jaký **další užitečný nástroj** by podle vás měl mít školní asistent k dispozici (např. přístup k menu ve školní jídelně)?
- Zkoušeli jste už v pokročilých AI aplikacích (jako je ChatGPT s pokročilou analýzou dat) nechat model **vygenerovat a rovnou spustit Python kód**?
