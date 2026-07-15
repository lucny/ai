## **AI čte tabulku**

## **Podtitul: Jak z čísel získat informace, nikoli domněnky**

Dát umělé inteligenci tabulku s čísly a rovnou se zeptat: *„Co z toho vyplývá?“* je nejrychlejší cesta k průšvihu. Velké jazykové modely mají tendenci vidět trendy i tam, kde žádné nejsou, a místo přesné matematiky rády nabízí líbivé domněnky. AI sice umí excelentně pracovat s daty, ale musíte jí nastavit přísný analytický řád.

Chcete-li z čísel dostat nezkreslené informace, musíte model naučit postupovat jako skutečný datový vědec: nejprve data objektivně popsat, poté provést exaktní výpočty a teprve na samotném konci formulovat závěry.

## ---

**Šest pilířů bezpečné datové analýzy s AI**

Aby model v grafech a tabulkách nehalucinoval, musíte v promptu explicitně vyžadovat analýzu těchto šesti klíčových statistických oblastí:

* **Průměr**: Základní ukazatel střední hodnoty. AI ho spočítá snadno, ale sama od sebe často zapomíná, že průměr může být silně zkreslený extrémy.  
* **Medián**: Skutečný střed datového souboru. Rozděluje hodnoty na dvě stejné poloviny. Vždy chtějte po AI průměr i medián zároveň – jejich rozdíl odhalí, jak moc jsou data asymetrická.  
* **Trend**: Směr, kterým se data v čase pohybují (např. růst, pokles, stagnace). Model musí trend popsat na základě konkrétních bodů, ne pocitů.  
* **Odlehlá hodnota (Outlier)**: Výrazně neobvyklý údaj, který vybočuje ze zbytku řady (např. extrémní nárůst prodejů v jeden konkrétní den). AI musí tyto anomálie identifikovat a izolovat, aby nezkreslily zbytek výpočtů.  
* **Korelace**: Statistická závislost mezi dvěma veličinami. Znamená to, že když roste hodnota A, mění se i hodnota B (např. s rostoucí teplotou roste prodej zmrzliny).  
* **Příčina versus souvislost (Korelace vs. Kauzalita)**: Nejdůležitější pravidlo analýzy. To, že se dvě věci mění současně, neznamená, že jedna způsobuje druhou. AI často chybuje v tom, že pouhou časovou souvislost označí za přímou příčinu. (Např. prodej zmrzliny a počet utonutí spolu korelují, ale příčinou obojího je horké počasí, nikoli zmrzlina sama).

## ---

**Praktický výstup: Krátká datová zpráva s grafem a omezeními**

Ukážeme si, jak vypadá správně strukturovaný výstup z AI. Model dostal surovou tabulku s daty o **vztahu mezi počtem hodin strávených na mobilu a průměrnými známkami studentů** za poslední pololetí.

Zde je finální datová zpráva, kterou AI vygenerovala na základě striktního zadání:

VÝSLEDEK DATOVÉ ANALÝZY: Používání smartphonů a prospěch studentů

1\. POPIS A POPISNÁ STATISTIKA DATASETU  
\- Analyzovaný soubor obsahuje data od 150 studentů 2\. ročníku.  
\- Průměrný čas na mobilu: 4,2 hodiny denně.  
\- Medián času na mobilu: 3,5 hodiny denně.   
\- Zjištěná odlehlá hodnota (Outlier): ID studenta \#42 vykazuje 12 hodin denně na mobilu při průměru známek 1.0. Tato hodnota byla pro výpočet hlavního trendu izolována.

2\. VÝPOČTY A STATISTICKÉ REPRODUKCE  
\- Rozdíl mezi průměrem (4,2) a mediánem (3,5) ukazuje, že dataset je zkreslen menší skupinou studentů s extrémně vysokým časem na obrazovce.  
\- Výpočet korelačního koeficientu (r \= \-0.65) potvrzuje silnou negativní korelaci. S rostoucím časem na mobilu statisticky klesá průměrný prospěch.

3\. VIZUALIZACE (Návrh textového grafu pro rychlý přehled)  
Prospěch (1 \= nejlepší, 5 \= nejhorší)  
5 |                                 \* (9 hod)  
4 |                         \* (6 hod)  
3 |                 \* (4 hod)  
2 |         \* (2 hod)  
1 | \* (0.5 hod)  
  \+--------------------------------------------  
    0       2       4       6       8       10  Hodin na mobilu denně

4\. INTERPRETACE A OMEZENÍ ANALÝZY (Korelace vs. Kauzalita)  
\- Hlavní závěr: Data jasně ukazují souvislost (korelaci) mezi vysokým časem na telefonu a horšími známkami.  
\- Zásadní omezení: Z těchto dat NELZE vyvodit přímou příčinu (kauzalitu). Mobilní telefon nemusí být přímým důvodem horšího prospěchu. Je dost možné, že studenti s horším prospěchem tráví čas na mobilu z důvodu prokrastinace nebo demotivace školou. Pro určení příčiny by bylo nutné provést hloubkovou behaviorální studii.

Díky tomu, že jsme v promptu donutili AI projít všechny fáze a popsat omezení, nezískali jsme bombastický titulek „Mobily hloupnou děti“, ale exaktní, střízlivou a vědecky podloženou datovou zprávu.

---

Pokud chcete, dejte mi vědět:

* Jaká **data nebo tabulky** (např. školní docházku, prodeje, výsledky testů) se chystáte s AI analyzovat?  
* Chcete pro váš úkol sestavit **přesný tříkrokový prompt**, který model nepustí k předčasným závěrům?

I can help you design a watertight data-analysis workflow\!