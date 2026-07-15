# Report o zpracování kurzu

## Souhrn inventury

- Nalezené kapitoly: **12**
- Zpracované články: **64**
- Nalezené zdrojové obrázky: **65**
- Přiřazené a zkopírované obrázky: **64**
- Články bez obrázku: **žádné**
- Nepřiřazené obrázky: `4-Kritické myšlení, bezpečnost a zdroje/6b.png`

Pořadí kapitol i článků bylo určeno numericky. Původní materiály zůstaly beze změny ve zdrojových složkách.

## Konflikty názvů a číslování

- U článku `4-Kritické myšlení, bezpečnost a zdroje/6-Kdo je autorem textu vytvořeného AI.md` existují dvě obrazové varianty `6.png` a `6b.png`. Do kurzu byla podle pravidla přesné shody vložena `6.png`; `6b.png` zůstává nepřiřazená a vyžaduje rozhodnutí autora kurzu.
- U článku `6-AI při práci s textem a programováním/2-AI jako programátorský parťák.md` je jedinou přílohou `2b.png`. Obsah snímku jednoznačně odpovídá článku, proto byla použita a v cíli normalizována na `02.png`.
- Nebyly nalezeny duplicitní cílové cesty ani mezery v číslování článků.

## Odkazy a zdroje k ruční kontrole

- Převod zachoval všech **71 externích URL**. Byla ověřena jejich Markdown syntaxe a lokální build, nikoli aktuální dostupnost nebo věcná kvalita cílových webů.
- Články v 12. kapitole používají konkrétní názvy modelů a rozhraní OpenAI (`gpt-4o`, `chat.completions`, `beta.chat.completions.parse`). Před publikací je vhodné ověřit jejich aktuálnost proti dokumentaci poskytovatele.
- Cenový příklad v článku „Jak zkrotit rozpočet za AI“ používá sazby 2,50 USD za milion vstupních tokenů a 10 USD za milion výstupních tokenů pro GPT-4o. Ceny jsou časově proměnlivé a před publikací vyžadují kontrolu.
- Právní a licenční formulace v článku „Kdo je autorem textu vytvořeného AI“ je vhodné ověřit pro cílovou jurisdikci a konkrétní podmínky používaných služeb.

## Odborná tvrzení k revizi

Texty nebyly věcně přepisovány. Následující původní formulace jsou příliš absolutní, ilustrativní bez jasného označení nebo časově citlivé:

### AI není kouzelná encyklopedie

- Původní tvrzení: „AI si z nich neukládá konkrétní věty.“
- Důvod pochybnosti: formulace opomíjí možnost memorování částí trénovacích dat a je příliš kategorická.
- Navržené řešení: po odborném ověření formulaci zmírnit a odlišit běžné učení statistických vzorů od možné memorace.

- Původní tvrzení: příklad přiřazuje pokračováním věty přesné pravděpodobnosti 92 %, 6 % a 0,001 %.
- Důvod pochybnosti: hodnoty působí jako naměřená data, ale v textu nejsou označeny jako ilustrativní ani doloženy.
- Navržené řešení: označit čísla jako zjednodušený příklad nebo je nahradit nečíselným srovnáním.

### Proč AI zní jistě, i když nemá pravdu

- Původní tvrzení: „Model je nejsebejistější právě tehdy, když se nejvíce mýlí.“
- Důvod pochybnosti: jde o rétorickou generalizaci, nikoli obecně platnou vlastnost všech modelů a odpovědí.
- Navržené řešení: formulovat jako riziko přesvědčivého stylu i u chybných odpovědí.

- Původní tvrzení: „AI netuší, co ví a co neví.“
- Důvod pochybnosti: didakticky srozumitelné, ale technicky zjednodušující vzhledem k metodám kalibrace, odhadu nejistoty a využití nástrojů.
- Navržené řešení: doplnit, že běžná plynulá odpověď sama o sobě není spolehlivým ukazatelem faktické jistoty.

### Jak napsat ústavu pro robota v Pythonu

- Původní tvrzení: „Programujeme System Prompt s nejnovějším API od OpenAI“ a komentář „nejnovější model gpt-4o“.
- Důvod pochybnosti: označení „nejnovější“ rychle zastarává; ukázka používá konkrétní stav SDK a API.
- Navržené řešení: před vydáním ověřit kód, odstranit časově absolutní označení nebo uvést datum platnosti.

## Výsledek validace

Příkaz:

```text
python scripts/validate_course.py
```

Výsledek: **úspěch**, 12 kapitol a 64 článků, **0 chyb a 2 varování**. Obě varování popisují výše uvedený konflikt `6.png` / `6b.png` a z něj plynoucí nepřiřazenou přílohu.

Validace zkontrolovala H1 a návaznost nadpisů, obrázky a jejich lokální cesty, cílové názvy, navigaci, prázdné články a sekce, absolutní lokální cesty, nepřiřazené obrázky a konflikty číselných prefixů.

## Výsledek sestavení

Příkaz:

```text
mkdocs build --strict
```

Výsledek: **úspěch**. Kurz byl lokálně sestaven pomocí MkDocs 1.6.1 a Material for MkDocs 9.7.6.

Neplatný kořenový klíč `site_language`, uvedený v zadání jako příklad, nebyl použit, protože MkDocs 1.6 jej ve strict režimu odmítá. Český jazyk rozhraní je platně nastaven pomocí `theme.language: cs`.

## Vytvořené a změněné soubory

- `mkdocs.yml` s explicitní navigací všech kapitol a článků
- `.readthedocs.yaml` pro build na Read the Docs
- `requirements.txt` se závislostmi MkDocs
- `.gitignore` pro lokální virtuální prostředí a výstup buildu
- `docs/index.md`
- 12 souborů `docs/kapitoly/*/index.md`
- 64 normalizovaných článků v `docs/kapitoly/`
- 64 zkopírovaných snímků v `docs/assets/slides/`
- `scripts/build_course.py` pro reprodukovatelný převod
- `scripts/validate_course.py` pro kontrolu kurzu bez změn souborů
- `course-review.md`
