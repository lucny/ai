# Uč AI pomocí příkladů

**Few-shot prompting v praxi**

![Prezentační snímek: Uč AI pomocí příkladů](../../assets/slides/02/04.png)

Říká se, že jeden příklad vydá za tisíc slov. V komunikaci s umělou inteligencí to platí dvojnásob. Místo dlouhého popisování, jak má výsledek vypadat, je mnohem efektivnější modelu ukázat několik vzorových dvojic vstupu a výstupu. Tento přístup mění AI z hádajícího asistenta na precizního vykonavatele.

V tomto článku se podíváme na to, jak funguje učení pomocí příkladů a jak díky němu zajistíte absolutní kontrolu nad formátem i tónem textu.

---

**Tři úrovně zadávání: Od nuly k příkladům**

V praxi se setkáte se třemi základními metodami podle toho, kolik ukázek modelu poskytnete:

- **Zero-shot (Žádný příklad)**: Modelu dáte pouze instrukci bez jakékoliv ukázky (např. *„Přepiš tento text do spisovné češtiny“*). Spoléháte na obecné znalosti modelu. Výsledek sice může být dobrý, ale málokdy trefí vaši přesnou představu.
- **One-shot (Jeden příklad)**: Do promptu vložíte přesně jednu dvojici ukázkového zadání a správného výsledku. Model okamžitě pochopí kontext, styl i požadovanou délku.
- **Few-shot (Několik příkladů)**: Modelu poskytnete hned několik vzorových ukázek (zpravidla 2 až 5). Tato metoda je nejvhodnější pro složité úkoly, jako je klasifikace e-mailů, hodnocení projektů nebo transformace textu.

---

**Klíčové pojmy pro správnou strukturu**

Aby metoda fungovala bezchybně, musíte v promptu jasně oddělit dvě věci:

- **Vzorový vstup (Input Example)**: Reálná ukázka dat, se kterými se model v praxi potká (např. chaotický, neformální e-mail od klienta).
- **Vzorový výstup (Output Example)**: Ideální, vámi schválený výsledek, který měl z daného vstupu vzniknout (např. profesionálně strukturovaná zpráva).
- **Konzistence (Consistency)**: Hlavní cíl celého snažení. Když model pochopí šablonu z vašich příkladů, začne generovat všechny další odpovědi ve stoprocentně stejném duchu, se stejnou strukturou a identickým tónem hlasu.

---

**Praktický výstup: Prompt se třemi ukázkami**

Ukážeme si to na praktickém úkolu: **převodu neformálních, chaotických poznámek z porad do podoby strukturovaného a profesionálního zápisu (Zápis z jednání)**.

Všimněte si, jak jsou v promptu jasně označeny vzorové vstupy a výstupy, aby model pochopil pravidla hry:

`Jsi profesionální asistentka vedení firmy. Tvým úkolem je převádět neformální a chaotické poznámky z porad do strukturovaného a profesionálního zápisu z jednání.`

`Inspiruj se následujícími třemi ukázkami a striktně dodržuj jejich formát a tón pro dosažení maximální konzistence.`

```python
## UKÁZKA 1
[VZOROVÝ VSTUP]
„Petr říkal, že ten web nestíháme do pátku, prý počkáme na grafiku od Jany, ta bude v úterý. Pak se uvidí.“
[VZOROVÝ VÝSTUP]
- Status projektu: Zpoždění webové prezentace.
- Blokace: Čeká se na grafické podklady (Jana).
- Termín dodání podkladů: Následující úterý.
```

```python
## UKÁZKA 2
[VZOROVÝ VSTUP]
„Hele, musíme vyřešit ty faktury za minulý měsíc, účetní zuří. Alena na to koukne dneska odpoledne a pošle jim to.“
[VZOROVÝ VÝSTUP]
- Status projektu: Urgentní řešení neuhrazených faktur za uplynulé období.
- Odpovědná osoba: Alena.
- Termín splnění: Dnes (odpoledne).
```

```python
## UKÁZKA 3
[VZOROVÝ VSTUP]
„Napadlo mě, že bysme mohli udělat kampaň na Instagramu na ty nový boty. Marek říkal, že na to zkusí nahodit nějakej rozpočet do konce týdne.“
[VZOROVÝ VÝSTUP]
- Status projektu: Příprava marketingové kampaně (Instagram - nová produktová řada).
- Odpovědná osoba: Marek.
- Termín splnění: Do konce aktuálního týdne (návrh rozpočtu).
```

`---`

`Nyní zpracuj následující text podle výše uvedeného vzoru:`

```json
[OSTRÝ VSTUP]
„Šéf chce, aby se hned v pondělí ráno sešel celý tým na poradu ohledně rozpočtu. Tomáš musí přinést ta čísla z prodejů za kvartál, jinak jsme v háji.“
```

`[OSTRÝ VÝSTUP]`

Díky třem jasným ukázkám model přesně ví, jak má výsledný zápis vypadat. Už nemusíte psát pravidla typu „piš v odrážkách“ nebo „vynechej hovorová slova“ – AI to sama vyčetla ze vzorových výstupů a zachová dokonalou konzistenci.

---

Pokud chcete, dejte mi vědět:

- Který z vašich úkolů by si zasloužil nasazení **few-shot promptingu** (např. odpovídání na reklamace, třídění e-mailů, psaní příspěvků na sítě)?
- Chcete pro tento úkol společně **vytvořit sadu tří ideálních ukázek**?

Rád vám pomohu vyladit vzorové vstupy a výstupy na míru vaší praxi\!
