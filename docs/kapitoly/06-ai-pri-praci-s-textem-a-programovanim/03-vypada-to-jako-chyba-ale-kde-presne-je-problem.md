# Vypadá to jako chyba, ale kde přesně je problém

**Jak zadat AI kvalitní debugging**

![Prezentační snímek: Vypadá to jako chyba, ale kde přesně je problém](../../assets/slides/06/03.png)

Zkopírovat do chatovacího okna nefunkční skript a připsat k němu strohé „nefunguje to, oprav to“, je nejčastější chyba začínajících programátorů. AI sice dokáže odhadnout zjevné syntaktické překlepy, ale bez širšího kontextu začne střílet naslepo. Výsledkem bývají desítky minut frustrace, kdy vám model nabízí sice validní, ale pro váš konkrétní problém naprosto irelevantní úpravy kódu. Chcete-li, aby AI fungovala jako elitní detektiv, musíte jí dodat správné stopy. Kvalitní debugging (hledání chyb) není o náhodě, ale o strukturovaném předávání informací.

## Sedm informací pro dokonalý debugging prompt

Úspěšná oprava softwarového problému vyžaduje, abyste v promptu zkombinovali sedm klíčových vrstev, které model navedou přesně na místo činu:

- **Zdrojový kód:** Vložte kompletní problematickou funkci nebo soubor. Nezapomeňte uvést i související části, jako jsou importované knihovny nebo ukázka vstupních dat, se kterými kód pracuje.
- **Přesná chybová hláška (Stack Trace):** Nikdy chybu nepřepisujte vlastními slovy. Zkopírujte ji z konzole nebo logu celou, včetně čísel řádků a názvů souborů. Pro AI jsou tyto technické výpisy nejcennějším vodítkem.
- **Očekávané chování:** Jasně popište, co přesně měl kód udělat, pokud by fungoval správně (např. *„Po kliknutí na tlačítko se má v databázi vytvořit nový uživatel a na obrazovce se má zobrazit zelená fajfka“*).
- **Skutečné chování:** Popište realitu. Co se reálně stane, když kód spustíte? (např. *„Tlačítko sice zešedne, ale v databázi se nic neuloží a stránka zamrzne bez jakékoliv reakce“*).
- **Vývojové prostředí:** Upřesněte, kde kód spouštíte. Zda jde o lokální server na Windows, produkční Linux v cloudu, nebo emulátor mobilního telefonu. Chování kódu se v různých prostředích dramaticky liší.
- **Použité verze (Tech Stack):** Uveďte verzi programovacího jazyka a hlavních knihoven (např. *„Python 3.11, Django 5.0“*). AI díky tomu nebude navrhovat zastaralé metody nebo funkce, které vaše verze ještě nepodporuje.
- **Již vyzkoušené postupy:** Ušetřete čas sobě i modelu. Napište, co všechno už jste pro nápravu udělali (např. *„Zkoušel jsem restartovat server, smazat cache i ověřit oprávnění v databázi, ale nic nepomohlo“*). AI tak nebude opakovat slepé uličky.

---

**Praktický výstup: Šablona pro hlášení chyby AI asistentovi**

Chcete-li od AI získat okamžitou a přesnou opravu, používejte při každém debuggingu tuto univerzální markdown šablonu. Stačí ji zkopírovat, vyplnit a odeslat do chatu:

`Ahoj AI, potřebuji pomoci s debuggingem mého kódu. Níže posílám všechny potřebné technické detaily:`

```python
### 1. MŮJ KÓD:
[Sem vložte kód - ideálně uzavřený do trojitých zpětných uvozovek pro zachování formátování]
```

```python
### 2. CHYBOVÁ HLÁŠKA:
[Sem zkopírujte kompletní výpis chyby z konzole]
```

```python
### 3. OČEKÁVANÉ VS. SKUTEČNÉ CHOVÁNÍ:
- **Co to má dělat:** [Např. Vypočítat cenu košíku včetně slevy 10 %]
- **Co to dělá reálně:** [Např. Hodnota slevy se přičte jako text, takže místo 100 Kč to vypíše 10010]
```

```python
### 4. PROSTŘEDÍ A VERZE:
- **Operační systém / Běhové prostředí:** [Např. Windows 11, prohlížeč Google Chrome]
- **Technologie a verze:** [Např. Node.js v20.11.0, React v18.2]
```

```python
### 5. CO UŽ JSEM VYZKOUŠEL(A):
- [Např. Zkoušel(a) jsem změnit datový typ proměnné pomocí parseInt(), ale kód stále padá na jiné chybě.]
```

```text
Na základě těchto informací:
1. Analyzuj, kde přesně je logická nebo syntaktická chyba.
2. Vysvětli mi stručně, proč k tomuto problému dochází.
3. Navrhni opravený kód, který splňuje očekávané chování.
```

Tímto systematickým zadáním eliminujete zmatené odpovědi umělé inteligence a donutíte ji analyzovat problém s chirurgickou přesností.

---

V příštím výukovém článku se podíváme na to, jak využít AI pro **profilování kódu** a vyhledávání úzkých hrdel (bottlenecks), která zpomalují běh vašich aplikací.

Pokud vás debugging s AI zajímá, napište mi:

- Jaký **typ chyb** (např. syntaktické překlepy, asynchronní operace, špatné SQL dotazy) se vám s AI daří odhalovat nejrychleji?
- Používáte pro hledání chyb raději **klasické vypisování do konzole (tzv. print debugging)**, nebo už se učíte pracovat s **profesionálními debuggery** ve vašem vývojovém prostředí?
