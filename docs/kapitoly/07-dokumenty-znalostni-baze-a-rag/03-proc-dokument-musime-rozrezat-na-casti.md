# Proč dokument musíme rozřezat na části

**Chunking, překryv a ztracený kontext**

![Prezentační snímek: Proč dokument musíme rozřezat na části](../../assets/slides/07/03.png)

Když stavíte RAG systém (AI asistenta s vlastní učebnicí), nemůžete mu prostě do paměti nahrát celou pětisetstránkovou encyklopedii jako jeden velký blok textu. Jazykové modely mají omezenou kapacitu paměti na jeden dotaz (tzv. kontextové okno) a vyhledávání v obřích textech by bylo pomalé a nepřesné. Celou knihu proto musíme nejprve mechanicky rozřezat na menší odstavce – tomuto procesu se říká **chunking** (porcování). Pokud ale text nasekáte hloupě a bez rozmyslu, AI ztratí nit, začne si plést pojmy a vyhledávač jí místo ucelené odpovědi předhodí jen nesrozumitelné fragmenty vět.

## Šest pastí špatného porcování dat

Při dělení dokumentů na kousky (chunky) nejčastěji narážíme na šest technických problémů, které spolehlivě zničí inteligenci vašeho asistenta:

- **Příliš krátké části:** Pokud text nasekáte po jednotlivých větách nebo slovech, vyhledaný kousek neobsahuje dostatek informací. AI sice najde správné klíčové slovo, ale chybí jí okolní kontext k tomu, aby dokázala na otázku smysluplně odpovědět.
- **Příliš dlouhé části:** Když jsou kousky obří (např. celé kapitoly), sémantický význam se v nich rozmělní. Vektorový vyhledávač pak nedokáže přesně zaměřit konkrétní detail, protože se v jednom bloku míchá deset různých témat najednou.
- **Rozdělení uprostřed myšlenky:** Pokud dokument dělíte striktně podle počtu znaků (např. každých 500 znaků řez), stane se, že větu nebo tabulku roztrhnete v polovině. Abyste tomu zabránili, používá se takzvaný **překryv (overlap)** – konec jednoho kousku se částečně opakuje na začátku druhého, čímž se myšlenková kontinuita zachová.
- **Absence nadpisů:** Když vyjmete odstavec ze středu kapitoly, ztratí své ukotvení. Pokud odstavec obsahuje pouze větu *„V tomto případě hrozí pokuta 5000 Kč,“* AI bez nadpisu kapitoly (např. *Kapitola 3: Jízda načerno*) netuší, k jakému prohřešku se trest vlastně vztahuje.
- **Chybějící metadata:** Každý kousek textu musí mít k sobě přibalený digitální štítek (metadata) – například číslo stránky, název souboru, autora nebo datum aktualizace. Bez toho AI nemůže uživateli zpětně ukázat zdroj, ze kterého informaci čerpala.
- **Duplicitní části:** Pokud se v dokumentech stejná pasáž textu opakuje na deseti různých místech, vyhledávač jimi zaplní celou paměť asistenta. Model pak nedostane žádné jiné související informace, protože mu paměť obsadily identické kopie jednoho odstavce.

---

**Praktický výstup: Rozdělení dokumentu na vhodné bloky**

Ukážeme si správný postup v praxi. Východiskem je souvislý text školního řádu o hodnocení studentů.

**Původní souvislý text před rozdělením:**

*„ŠKOLNÍ ŘÁD – KLASIFIKAČNÍ ŘÁD. Hodnocení výsledků vzdělávání studentů se provádí známkami od 1 do 5. Pokud student v daném pololetí neodevzdá alespoň 80 % povinných seminárních prací, je v daném předmětu klasifikován stupněm 'nehodnocen' a musí podstoupit doplňovací zkoušku v náhradním termínu. Termín určuje ředitel školy.“*

Pokud bychom tento text rozdělili slepě na polovinu po 160 znacích, první kousek by skončil slovy *„alespoň 80 % po...“* a druhý by začínal *„vinných seminárních...“*. Tím bychom myšlenku zcela zničili.

Zde je ukázka **správného rozdělení na 2 bloky** s využitím nadpisů, metadat a rozumného překryvu (overlapu):

## Blok č. 1

- **Metadata:** soubor: skolni\_rad.pdf, kapitola: Klasifikační řád, str: 5
- **Obsah textu:** „ŠKOLNÍ ŘÁD – KLASIFIKAČNÍ ŘÁD. Hodnocení výsledků vzdělávání studentů se provádí známkami od 1 do 5. Pokud student v daném pololetí neodevzdá alespoň 80 % povinných seminárních prací...“

## Blok č. 2

- **Metadata:** soubor: skolni\_rad.pdf, kapitola: Klasifikační řád, str: 5
- **Obsah textu (včetně překryvu):** „...neodevzdá alespoň 80 % povinných seminárních prací, je v daném předmětu klasifikován stupněm 'nehodnocen' a musí podstoupit doplňovací zkoušku v náhradním termínu. Termín určuje ředitel školy.“

*(Všimněte si, že klíčová pasáž o 80 % prací je obsažena v obou blocích. Pokud se student zeptá pouze na doplňovací zkoušku, vyhledávač zvolí Blok č. 2, ale AI díky překryvu stále uvidí i podmínku o 80 % odevzdaných prací.)*

---

V příštím výukovém článku opustíme texty a podíváme se na to, jak funguje **multimodální RAG** – tedy jak naučit AI prohledávat a chápat schémata a obrázky z učebnic.

Pokud vás správa dat pro AI zajímá, napište mi:

- Jak velkou **učebnici nebo skripta** (přibližný počet stran) plánujete pro svého budoucího asistenta zpracovat?
- Chcete si v příští hodině ukázat **vizuální nástroje**, které umí texty rozřezat automaticky samy, bez psaní kódu?
