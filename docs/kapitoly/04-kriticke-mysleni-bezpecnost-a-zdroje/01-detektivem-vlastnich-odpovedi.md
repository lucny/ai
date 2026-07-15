# Detektivem vlastních odpovědí

**Jak ověřovat fakta vytvořená AI**

![Prezentační snímek: Detektivem vlastních odpovědí](../../assets/slides/04/01.png)

Umělá inteligence píše s absolutní jistotou a elegancí. Problém je, že se stejnou elegancí si dokáže vymyslet historické datum, neexistující zákon nebo vědeckou studii. Tomuto jevu se říká halucinace. Protože velké jazykové modely (LLM) nepracují s pravdou, ale se statistickou pravděpodobností slov, musíte se po každém důležitém výstupu proměnit v přísného detektiva.

Ověřování faktů (fact-checking) není ztráta času, ale základní dovednost v éře AI. V tomto článku si ukážeme jednoduchý šestikrokový postup, jak zkrotit fantazii modelů a zajistit stoprocentní pravdivost textů.

---

**Šest kroků ověřovacího postupu**

Když před sebou máte text vygenerovaný AI, nečtěte ho jako hotové dílo, ale jako seznam stop, které musíte prověřit. Postupujte podle tohoto schématu:

- **Rozdělit odpověď na jednotlivá tvrzení**: Vezměte text a rozkouskujte ho na jednotlivé věty nebo konkrétní faktické body (např. *„Karel IV. založil univerzitu v roce 1348“*).
- **Určit, která tvrzení je nutné ověřit**: Ne vše vyžaduje detektivní práci. Obecné pravdy netřeba prověřovat. Zaměřte se na **jména, data, čísla, citace, statistiky a legislativní tvrzení**.
- **Vyhledat důvěryhodný zdroj**: Zapomeňte na samotnou AI. Pro ověření musíte jít mimo model – do primárních zdrojů, odborných databází, oficiálních statistik nebo na ověřené zpravodajské weby.
- **Porovnat formulace**: Srovnejte to, co tvrdí AI, s tím, co říká nalezený zdroj. Hledejte detaily. Nezkreslil model význam slova? Nepřehnal statistiku z „občas“ na „vždy“?
- **Označit nejistotu**: Pokud pro nějaké tvrzení AI nenajdete externí důkaz, nebo pokud se zdroje rozcházejí, označte toto místo jako pochybné či rizikové.
- **Opravit výsledek**: Přepište text na základě zjištěných faktů. Pokud informaci nelze ověřit, z textu ji nekompromisně vymažte.

---

**Praktický výstup: Ověřovací protokol**

Představme si, že student nechal AI vygenerovat krátký odstavec o **historii internetu v České republice**. AI vyhodila následující text:

*„Oficiální internet v ČR odstartoval 13. února 1992 na ČVUT v Praze, kdy došlo k prvnímu oficiálnímu připojení rychlostí 64 kb/s. První českou webovou stránku pak spustil Seznam.cz v roce 1996.“*

Zde je ukázka **ověřovacího protokolu**, který student použil k revizi tohoto textu před odevzdáním:

| Krok 1: Tvrzení z textu | Krok 2: Typ / Nutno ověřit? | Krok 3: Důvěryhodný zdroj | Krok 4: Výsledek porovnání (Fakta vs. AI) | Krok 5: Stav / Nejistota |
| :---- | :---- | :---- | :---- | :---- |
| Internet v ČR odstartoval 13. února 1992 na ČVUT. | Datum a místo / **ANO** | Archiv CESNET, Národní technické muzeum. | **Správně.** 13. 2. 1992 proběhl v posluchárně č. 256 na ČVUT v Dejvicích oficiální akt připojení. | **OVĚŘENO** |
| Rychlost prvního připojení byla 64 kb/s. | Technický údaj / **ANO** | Historické technické specifikace (Jiří Peterka \- earchiv.cz). | **Chyba.** Rychlost tehdejší linky do Lince byla pouze **9,6 kb/s**. Rychlost 64 kb/s byla zavedena až později. | **CHYBA \- OPRAVIT** |
| První českou webovou stránku spustil Seznam.cz v roce 1996. | Historický milník / **ANO** | Historie českého webu, Lupa.cz. | **Hrubá chyba.** Seznam vznikl v roce 1996, ale nebyl první stránkou. První weby v ČR vznikaly už od roku 1993 na akademické půdě (např. ÚFA AV ČR). | **CHYBA \- OPRAVIT** |

## Krok 6: Výsledný opravený text

Na základě protokolu student text přepsal do finální, historicky stoprocentně přesné podoby:

*„Oficiální internet v ČR odstartoval 13. února 1992 na ČVUT v Praze, kdy došlo k prvnímu oficiálnímu připojení tehdejší rychlostí 9,6 kb/s. První české webové stránky začaly vznikat na akademické půdě již od roku 1993, přičemž známý portál Seznam.cz byl spuštěn až o tři roky později, v roce 1996.“*

Používáním tohoto detektivního přístupu si vybudujete zdravou skepsi vůči technologiím a zajistíte, že vaše práce bude mít vždy neprůstřelnou autoritu.

---

Pokud chcete, dejte mi vědět:

- U jakého **tématu** (např. právo, medicína, historie, technické normy) máte největší strach z halucinací AI?
- Chcete pro váš text společně **vytvořit kontrolní seznam kritických faktů**, na které se při ověřování zaměřit?

Rád vám pomohu postavit detektivní strategii pro jakýkoliv typ textu\!
