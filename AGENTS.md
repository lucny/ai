# AGENTS.md

## Úloha projektu

Zpracuj všechny připravené výukové materiály v tomto repozitáři do uceleného českého online kurzu publikovatelného pomocí **Read the Docs**.

Kurz je tvořen složkami kapitol. Název každé složky začíná pořadovým číslem kapitoly, například:

```text
1-Jak umělá inteligence pracuje
2-Prompt jako nástroj řízení AI
3-Strukturované odpovědi a práce s daty
...
12-Pokročilá práce s AI
```

Uvnitř složek jsou:

- články ve formátu Markdown, jejichž název začíná pořadovým číslem článku;
- obrazové přílohy, zpravidla prezentační snímky ve formátu PNG, JPG, JPEG nebo WEBP;
- obrazová příloha se stejným číslem patří ke stejně očíslovanému článku.

Příklad:

```text
1-Jak umělá inteligence pracuje/
├── 1-AI není kouzelná encyklopedie.md
├── 1.png
├── 2-Proč AI zní jistě, i když nemá pravdu.md
├── 2.png
├── 3-Co si AI pamatuje a co už zapomněla.md
└── 3.png
```

Referenčním vzorem struktury a stylu článků je soubor:

```text
1-AI není kouzelná encyklopedie.md
```

Před úpravou ostatních článků tento soubor nejprve prostuduj. Nepřepisuj ostatní texty mechanicky podle jeho obsahu; použij jej jako vzor hierarchie, členění, formátování a didaktického stylu.

---

## Hlavní cíle

1. Zachovat věcný obsah připravených článků.
2. Sjednotit jejich Markdown strukturu.
3. Připojit ke každému článku odpovídající prezentační snímek.
4. Vytvořit přehlednou navigaci podle pořadí kapitol a článků.
5. Připravit funkční projekt pro Read the Docs.
6. Zkontrolovat odkazy, obrázky, Markdown a výsledný build.
7. Neprovádět nezdůvodněné obsahové změny ani nevymýšlet chybějící fakta a zdroje.

---

## Technologické řešení

Použij **MkDocs** s tématem **Material for MkDocs**, protože zdrojové materiály jsou v Markdownu.

Pokud již repozitář obsahuje funkční konfiguraci Sphinx nebo MkDocs, nejprve ji analyzuj a zachovej, pokud nebrání splnění zadání. Nevytvářej vedle existující dokumentace druhý konkurenční systém.

Pokud dokumentační projekt dosud neexistuje, vytvoř minimálně:

```text
.
├── AGENTS.md
├── mkdocs.yml
├── .readthedocs.yaml
├── requirements.txt
├── docs/
│   ├── index.md
│   ├── assets/
│   │   └── slides/
│   └── kapitoly/
└── scripts/
    └── validate_course.py
```

Doporučený `requirements.txt`:

```text
mkdocs
mkdocs-material
pymdown-extensions
```

Soubor `.readthedocs.yaml` nastav tak, aby Read the Docs instaloval závislosti z `requirements.txt` a sestavil MkDocs projekt.

---

## Pracovní postup

### 1. Proveď inventuru

Než začneš upravovat soubory:

1. rekurzivně projdi všechny složky;
2. identifikuj složky kapitol podle číselného prefixu;
3. identifikuj články `.md`;
4. identifikuj obrazové přílohy;
5. vytvoř interní mapu:

```text
kapitola → článek → odpovídající obrázek
```

Číselné prefixy interpretuj numericky, nikoli lexikograficky. Pořadí má být:

```text
1, 2, 3, ..., 9, 10, 11, 12
```

nikoli:

```text
1, 10, 11, 12, 2, 3...
```

Stejně postupuj u článků uvnitř kapitol.

### 2. Zkontroluj párování článků a obrázků

Pro každý článek například:

```text
2-Proč AI zní jistě, i když nemá pravdu.md
```

hledej přednostně obrázek:

```text
2.png
2.jpg
2.jpeg
2.webp
```

Případně přijmi i obrázek, jehož název začíná stejným číslem:

```text
2-halucinace-ai.png
```

Pokud existuje více kandidátů, nevybírej náhodně. Zaznamenej konflikt do validačního reportu a použij pouze kandidáta, který je z názvu nebo kontextu jednoznačně přiřaditelný.

Pokud obrázek chybí, článek přesto zpracuj, ale:

- nevytvářej falešný obrázek;
- nevkládej nefunkční odkaz;
- uveď chybějící přílohu ve validačním reportu.

Pokud existuje obrázek bez článku, zaznamenej jej jako nepřiřazenou přílohu.

---

## Cílová struktura článku

Každý článek sjednoť podle následujícího schématu.

```markdown
# Název článku

**Podtitul článku**

![Prezentační snímek k tématu](relativní/cesta/k/obrázku.png)

Úvodní odstavec, který čtenáře vtáhne do tématu a vysvětlí jeho význam.

## První tematická část

Souvislý výklad...

## Druhá tematická část

Souvislý výklad...

### Dílčí podtéma

Podrobnější vysvětlení...

## Praxe: Název aktivity

Instrukce pro studenty...

### 1. krok nebo varianta

Konkrétní zadání...

### 2. krok nebo varianta

Konkrétní zadání...

---

## Praktické experimenty

Doplňující úkoly, pokud jsou v původním článku přítomny.

---

## Použité zdroje informací

[1] [Název nebo doména zdroje](https://...)
```

Toto je cílový rámec, nikoli povinnost uměle vytvářet všechny oddíly. Nevymýšlej oddíly bez obsahu. Prázdné nadpisy odstraň nebo označ pouze tehdy, pokud jsou zjevně zamýšlenou šablonou a mají být později doplněny.

---

## Pravidla pro nadpisy

Dodržuj následující hierarchii:

- právě jeden nadpis úrovně H1 (`#`) na článek;
- hlavní části článku jako H2 (`##`);
- dílčí části jako H3 (`###`);
- H4 používej pouze výjimečně;
- nepřeskakuj úrovně nadpisů;
- nepoužívej tučný text uvnitř syntaxe nadpisu.

Správně:

```markdown
# AI není kouzelná encyklopedie

## Jak funguje továrna na slova

### Tokeny
```

Nevhodně:

```markdown
# **AI není kouzelná encyklopedie**

### Jak funguje továrna na slova
```

Z názvu souboru odstraň pouze číselný prefix a oddělovací pomlčku. Název článku v H1 musí odpovídat skutečnému názvu, nikoli technickému názvu souboru.

---

## Pravidla pro podtitul

Podtitul umísti bezprostředně pod H1 jako samostatný tučný odstavec:

```markdown
# Název článku

**Podtitul článku**
```

Pokud podtitul v článku existuje, zachovej jej.

Pokud je z textu jednoznačně patrný, ale pouze není správně formátován, uprav jeho formát.

Pokud podtitul chybí a nelze jej bezpečně odvodit, nevymýšlej jej. V takovém případě pokračuj rovnou obrázkem nebo úvodním odstavcem.

---

## Vkládání prezentačních snímků

Ke každému článku vlož odpovídající snímek:

- bezprostředně za podtitul;
- pokud podtitul chybí, bezprostředně za H1;
- před hlavní text článku.

Použij standardní Markdown:

```markdown
![Prezentační snímek: AI není kouzelná encyklopedie](../../assets/slides/01/01.png)
```

Alternativní text musí stručně a smysluplně popisovat obsah nebo téma snímku. Nepoužívej pouze `obrázek`, `slide` nebo název souboru.

Všechny obrázky zkopíruj do jednotné struktury, například:

```text
docs/assets/slides/01/01.png
docs/assets/slides/01/02.png
docs/assets/slides/02/01.png
```

Používej relativní odkazy platné z umístění výsledného článku.

Názvy cílových souborů normalizuj na stabilní ASCII formát bez mezer a diakritiky, například:

```text
01-ai-neni-kouzelna-encyklopedie.md
02-proc-ai-zni-jiste.md
```

Původní zdrojové soubory nemaž, dokud není build úspěšný. Preferuj kopírování do `docs/` před destruktivním přesouváním.

---

## Úpravy Markdownu

Při převodu:

1. zachovej český text;
2. oprav pouze zjevné Markdown chyby a nekonzistence;
3. odstraň zbytečné escapování, například `\[1\]` změň na `[1]`, pokud nejde o syntakticky nutný escape;
4. odstraň escapování teček v běžném textu, například `1\.` změň na `1.`, pokud tím nevznikne nesprávný seznam;
5. sjednoť odrážky na `-`;
6. zachovej číslované seznamy;
7. kód uzavírej do trojitých backticků a doplň jazyk, pokud je znám;
8. dlouhé ukázky promptů nebo citací odděluj blokovou citací nebo kódovým blokem podle jejich významu;
9. nepřeváděj běžný text na HTML, pokud to není nutné;
10. zachovej zvýraznění důležitých pojmů;
11. neopravuj odborné tvrzení pouze na základě domněnky.

Nevkládej do článků automaticky generované fráze typu „V této kapitole se dozvíte“, pokud v původním textu nejsou a nepřinášejí konkrétní hodnotu.

---

## Zachování obsahu a faktická opatrnost

Při úpravách rozlišuj:

### Povolené změny

- oprava struktury nadpisů;
- oprava Markdown syntaxe;
- rozdělení příliš dlouhého oddílu vhodným existujícím podnadpisem;
- sjednocení seznamů;
- oprava zjevných překlepů;
- doplnění obrázku;
- oprava relativních cest;
- úprava formátu citací;
- technická úprava pro správné vykreslení.

### Změny vyžadující zvláštní opatrnost

- přeformulování vět;
- změna odborného termínu;
- změna data, čísla nebo jména;
- odstranění části výkladu;
- sloučení různých tvrzení;
- doplnění nového faktu;
- doplnění nebo nahrazení zdroje.

Nevymýšlej fakta, citace, odkazy, experimenty ani příklady. Pokud narazíš na zjevně problematické tvrzení, neprováděj tichou opravu bez záznamu. Uveď jej do reportu `course-review.md` s:

- názvem článku;
- původním tvrzením;
- důvodem pochybnosti;
- navrženým řešením.

---

## Zdroje a odkazy

Sekci se zdroji ponech na konci článku.

Sjednoť ji na nadpis:

```markdown
## Použité zdroje informací
```

Zachovej číslování zdrojů, pokud na ně text odkazuje.

Preferovaný formát:

```markdown
[1] [Název zdroje nebo doména](https://example.com)
```

Nevytvářej nový název publikace, autora ani datum, pokud nejsou ve zdroji uvedeny.

Zkontroluj:

- zda Markdown odkaz syntakticky funguje;
- zda interní relativní odkazy míří na existující soubory;
- zda obrázky existují;
- zda není URL omylem rozdělená;
- zda odkazy nejsou převáděny na lokální absolutní cesty.

Automatickou dostupnost externích webů nekontroluj destruktivně ani ve velkém množství. Pokud síť není dostupná, pouze ověř syntaxi URL.

---

## Struktura výsledné dokumentace

Výsledné články ukládej například takto:

```text
docs/
├── index.md
├── assets/
│   └── slides/
│       ├── 01/
│       ├── 02/
│       └── ...
└── kapitoly/
    ├── 01-jak-ai-pracuje/
    │   ├── index.md
    │   ├── 01-ai-neni-kouzelna-encyklopedie.md
    │   ├── 02-proc-ai-zni-jiste.md
    │   └── 03-co-si-ai-pamatuje.md
    ├── 02-prompt-jako-nastroj-rizeni-ai/
    │   ├── index.md
    │   └── ...
    └── ...
```

Každá kapitola musí mít vlastní `index.md` obsahující:

- název kapitoly;
- krátký neutrální úvod, pouze pokud jej lze bezpečně odvodit;
- seznam článků v dané kapitole.

Hlavní `docs/index.md` musí obsahovat:

- název kurzu;
- stručný popis;
- seznam všech kapitol v pořadí;
- informaci, že kurz postupuje od principů generativní AI přes prompting a práci s daty až k agentním systémům.

Nevkládej do úvodů marketingová tvrzení ani neověřené sliby.

---

## Navigace v `mkdocs.yml`

Vytvoř explicitní navigaci `nav`, aby pořadí nebylo závislé na abecedním řazení.

Příklad:

```yaml
nav:
  - Úvod: index.md
  - 1. Jak umělá inteligence pracuje:
      - Přehled kapitoly: kapitoly/01-jak-ai-pracuje/index.md
      - AI není kouzelná encyklopedie: kapitoly/01-jak-ai-pracuje/01-ai-neni-kouzelna-encyklopedie.md
      - Proč AI zní jistě, i když nemá pravdu: kapitoly/01-jak-ai-pracuje/02-proc-ai-zni-jiste.md
```

Do `mkdocs.yml` nastav minimálně:

```yaml
site_name: Praktické využití umělé inteligence
site_description: Výukový kurz od pokročilého promptování po agentní systémy
site_language: cs

theme:
  name: material
  language: cs

markdown_extensions:
  - admonition
  - attr_list
  - md_in_html
  - pymdownx.details
  - pymdownx.superfences
  - pymdownx.highlight
  - pymdownx.tabbed:
      alternate_style: true
```

Navigaci generuj podle skutečně nalezených kapitol a článků, nikoli podle příkladu v tomto souboru.

---

## Read the Docs

Pokud `.readthedocs.yaml` chybí, vytvoř jej.

Použij konfiguraci kompatibilní s MkDocs a instalací závislostí z `requirements.txt`. Po vytvoření ji ověř proti aktuálně dostupnému lokálnímu buildu. Nevkládej přístupové tokeny, hesla ani jiné tajné údaje.

Projekt musí být sestavitelný příkazem:

```bash
mkdocs build --strict
```

Pokud `--strict` selže kvůli skutečnému problému v materiálech, problém oprav. Pokud selže kvůli záměrně ponechané neověřitelné externí informaci, popiš to v reportu; build však musí být technicky úspěšný.

---

## Validace

Vytvoř skript:

```text
scripts/validate_course.py
```

Skript musí minimálně zkontrolovat:

- existenci právě jednoho H1 v každém článku;
- správnou návaznost úrovní nadpisů;
- existenci odpovídajícího obrázku;
- platnost lokálních obrazových cest;
- duplicitní cílové názvy souborů;
- články bez navigace;
- navigační položky bez souboru;
- nepřiřazené obrázky;
- konflikty více obrázků pro jedno číslo;
- prázdné články;
- prázdné sekce na konci článků;
- absolutní lokální cesty typu `C:\...` nebo `/home/...`.

Skript nesmí měnit soubory; pouze vytváří přehledný report a vrací nenulový návratový kód při závažné chybě.

Spusť:

```bash
python scripts/validate_course.py
mkdocs build --strict
```

---

## Report o provedených změnách

Po dokončení vytvoř soubor:

```text
course-review.md
```

Report musí obsahovat:

1. počet nalezených kapitol;
2. počet zpracovaných článků;
3. počet přiřazených obrázků;
4. seznam článků bez obrázku;
5. seznam nepřiřazených obrázků;
6. konflikty názvů nebo číslování;
7. odkazy nebo zdroje vyžadující ruční kontrolu;
8. odborná tvrzení, která vypadají problematicky;
9. výsledek validačního skriptu;
10. výsledek `mkdocs build --strict`;
11. stručný seznam vytvořených a změněných souborů.

Do reportu nevkládej celé články ani dlouhé výpisy buildu. Uváděj pouze podstatné chyby a varování.

---

## Bezpečnost a práce se soubory

- Neodstraňuj původní materiály, dokud není nový kurz úspěšně sestaven.
- Nepřepisuj binární obrázky.
- Neprováděj kompresi, změnu rozměrů ani ořez snímků bez výslovného požadavku.
- Nepoužívej absolutní cesty závislé na konkrétním počítači.
- Nevkládej API klíče ani tajné údaje.
- Nevytvářej odkazy na soubory mimo repozitář.
- Při kolizi názvů použij číselný prefix kapitoly a článku.
- Zachovej UTF-8.
- Používej LF jako konce řádků v nových textových souborech.

---

## Kritéria dokončení

Úloha je dokončena pouze tehdy, když:

- všechny nalezené články byly zpracovány;
- pořadí kapitol a článků odpovídá číslování;
- každý článek má právě jeden H1;
- podtituly a další nadpisy mají konzistentní strukturu;
- dostupné prezentační snímky jsou vloženy do správných článků;
- všechny lokální odkazy na obrázky fungují;
- `mkdocs.yml` obsahuje úplnou navigaci;
- `.readthedocs.yaml` a `requirements.txt` jsou přítomny;
- validační skript proběhne bez závažných chyb;
- `mkdocs build --strict` skončí úspěšně;
- `course-review.md` popisuje výsledek a případné položky k ruční kontrole.

---

## Způsob práce Codexu

Postupuj po menších, kontrolovatelných krocích:

1. inventura;
2. návrh cílové mapy souborů;
3. vytvoření konfigurace;
4. převod jedné kapitoly jako pilotního vzorku;
5. validace pilotního vzorku;
6. převod zbývajících kapitol;
7. sestavení navigace;
8. úplná validace;
9. build;
10. report.

Před hromadnou úpravou ověř pravidla na první kapitole. Pokud referenční článek obsahuje nejednoznačnost, preferuj standardní Markdown a konzistenci celého kurzu.

Na konci stručně shrň:

- co bylo vytvořeno;
- kolik článků bylo zpracováno;
- zda build prošel;
- které položky vyžadují ruční rozhodnutí.
