# Prompt není zaklínadlo, ale specifikace

**Jak psát zadání podobně jako návrh programu**

![Prezentační snímek: Prompt není zaklínadlo, ale specifikace](../../assets/slides/02/03.png)

Mnoho lidí přistupuje k velkým jazykovým modelům (LLM) jako ke čtenářům myšlenek. Zkoušejí náhodná slova a doufají, že zafunguje „magie“. Ve skutečnosti má ale promptování mnohem blíže k softwarovému inženýrství než k čarodějnictví.

Pokud chcete od umělé inteligence stabilní a předvídatelné výsledky, přestaňte psát přání. Začněte psát **technickou specifikaci**. Dobře sestavený prompt funguje úplně stejně jako programová funkce: vezme definované vstupy, zpracuje je podle podmínek a vrátí očekávaný výstup.

---

**Jak se pojmy z informatiky propisují do promptu**

Propojením obou světů zjistíte, že struktura úspěšného zadání přesně kopíruje architekturu kódu.

- **Vstup (Input Data)**: Data, která modelu předkládáte ke zpracování. Může jít o hrubý text, tabulku, kus zdrojového kódu nebo odkaz na databázi. Bez jasně odděleného vstupu model neví, na co má svou logiku aplikovat.
- **Výstup (Output Layout)**: Definice formátu, ve kterém chcete výsledek vrátit. Programátor nenechává na náhodě, zda funkce vrátí text, pole nebo objekt. I v promptu musíte přesně určit strukturu (např. JSON, tabulka, markdown).
- **Datový typ (Data Type)**: Určení povahy informací. Chcete, aby model v textu generoval celá čísla (Integer), pravdivostní hodnoty (Boolean \- ANO/NE), textové řetězce (String), nebo seznamy (Array)? Správné pojmenování typu dat zamezí chaosu.
- **Podmínka (Conditional Logic / IF-THEN)**: Pravidla, podle kterých se model rozhoduje. V promptu fungují stejně jako v programování: *„POKUD je tón e-mailu naštvaný, PAK zvol omluvný tón. JINAK odepiš stručně a formálně.“*
- **Validace (Validation Rules)**: Kontrolní mechanismy, které hlídají kvalitu a integritu. Jde o mantinely, přes které „vlak nejede“. Například: *„Výstup nesmí obsahovat odborný žargon a délka nesmí překročit 150 slov.“*
- **Chybový stav (Exception Handling)**: Ošetření situace, kdy zadání nelze splnit. Místo toho, aby si model vymýšlel (halucinoval), definujete mu bezpečný pád (Fail-Safe): *„Pokud v textu nenajdeš finanční údaje, nevymýšlej si je, ale vypiš chybovou hlášku: [DATA NEDOSTUPNÁ].“*

---

**Praktický výstup: Převod běžného promptu na „technickou specifikaci“**

Ukážeme si transformaci na typickém zadání z praxe: analýze zákaznických recenzí.

## ❌ Běžný (vágní) prompt

„Podívej se na tyhle recenze od lidí z e-shopu a napiš mi, co si o nás myslí. Hlavně jestli jsou naštvaní nebo spíš spokojení a co máme zlepšit.“

## Technická specifikace (Přesný prompt)

Tento zápis využívá pseudokód a jasnou logickou strukturu, které moderní LLM rozumí s absolutní přesností.

`### FUNKCE: Analýza_Zpětné_Vazby`

```python
### VSTUPNÍ DATA
[Zde vložte texty recenzí od zákazníků]
```

```python
### DATOVÉ TYPY & STRUKTURA VÝSTUPU
Vrať výsledek výhradně ve formátu JSON s následující strukturou:
{
"emoční_příznak": (Datový typ: String - povolené hodnoty: POZITIVNÍ / NEGATIVNÍ / NEUTRÁLNÍ),
"skóre_spokojenosti": (Datový typ: Integer - hodnocení na škále 1 až 10),
"hlavní_problém": (Datový typ: String - stručné pojmenování potíže),
"návrh_řešení": (Datový typ: Array - seznam 3 konkrétních kroků pro nápravu)
}
```

```python
### PODMÍNKY (LOGIKA)
- POKUD obsahuje recenze slova spojená s dopravou (např. kurýr, zpoždění, balík), vlož do pole "hlavní_problém" hodnotu "Logistika".
- POKUD je "skóre_spokojenosti" menší než 4, automaticky nastav "emoční_příznak" na "NEGATIVNÍ".
```

```python
### VALIDACE & OMEZENÍ
- Hodnota v "skóre_spokojenosti" nesmí být mimo rozsah 1-10.
- Text v "návrh_řešení" musí být psán v infinitivu (např. "Opravit", "Zrychlit").
```

```python
### CHYBOVÝ STAV (EXCEPTION HANDLING)
- POKUD je vložená recenze prázdná nebo nedává smysl, přeruš zpracování a vrať hodnotu: {"error": "Nečitelný nebo chybějící vstup"}.
```

Když model dostane takto strukturovanou specifikaci, odpadá prostor pro kreativní nepochopení. Výstup bude čistý, konzistentní a připravený k okamžitému použití – stejně jako dobře napsaná funkce od seniorního vývojáře.

---

Pokud chcete, dejte mi vědět:

- Který z IT pojmů (**podmínky, datové typy, chybové stavy**) byste nejvíce užili ve vašich každodenních promptech?
- Chcete si tuto technickou specifikaci **vyzkoušet na vašem konkrétním úkolu** (např. generování reportů, psaní kódu, třídění e-mailů)?

Rád vám pomohu převést vaše zadání do této exaktní podoby\!
