# Citace, které nikdy neexistovaly

**Proč AI někdy vymýšlí knihy, weby a vědecké články**

![Prezentační snímek: Citace, které nikdy neexistovaly](../../assets/slides/04/02.png)

Představte si, že píšete seminární práci a požádáte umělou inteligenci o odborné zdroje. Model vám během vteřiny vygeneruje následující bibliografický záznam:

*NOVOTNÝ, Martin. Úvod do architektury počítačových sítí. 2. vyd. Praha: Grada, 2019. ISBN 978-80-271-2485-3.*

Zní to dokonale, že? Vydavatelství Grada skutečně existuje, struktura citace je bezchybná, ISBN kód má správný počet číslic a knihu s takovým názvem byste v knihovně přesně čekali. Má to ale jeden háček: **tato kniha nikdy nevyšla a autor Martin Novotný ji nikdy nenapsal.** Stali jste se obětí takzvané akademické halucinace.

V tomto článku si vysvětlíme, proč má AI nutkavou potřebu vymýšlet si literaturu a jak odhalit, že vás model tahá za nos.

---

**Proč si AI vymýšlí zdroje?**

Velké jazykové modely (LLM) nejsou internetové vyhledávače ani propojené knihovní katalogy. Jsou to pokročilé textové našeptávače. Když po nich chcete citaci, nejdou se podívat do databáze, ale začnou skládat slova a čísla dohromady tak, aby výsledek statisticky odpovídal struktuře citační normy (např. ISO 690 nebo APA).

Model ví, jak vypadá typické jméno autora, jaký název knihy zní vědecky a jakou strukturu má mít kód ISBN. Výsledkem je perfektně vypadající, ale stoprocentně smyšlený zdroj.

---

**Detektivní signály: Jak poznat falešný zdroj?**

Když vám AI vygeneruje seznam literatury, hledejte varovné signály, které značí, že zdroj může být fiktivní:

- **Příliš generický název**: Knihy s názvy jako *„Úvod do...“*, *„Základy...“* nebo *„Příručka pro...“* se modelu vymýšlejí nejsnáze.
- **Neexistující digitální stopa (DOI)**: U vědeckých článků hledejte identifikátor DOI (Digital Object Identifier). Pokud odkaz nefunguje nebo kód v databázi (např. Crossref) neexistuje, článek je vymyšlený.
- **Chybná matematika v ISBN / ISSN**: Kódy ISBN mají přesná matematická pravidla (kontrolní číslice). AI tato pravidla často porušuje a generuje náhodné shluky čísel.
- **Časový nesoulad**: Model klidně přiřadí žijícímu autorovi knihu z roku 1920 nebo naopak spojí historickou osobnost s moderním vydavatelstvím.

---

**Praktický výstup: Kontrola seznamu deseti citací**

Nejbezpečnější metodou ověření je vytvořit si **kontrolní protokol**. Vezměte seznam citací od AI, prožeňte je reálným vyhledávačem (Google, Knihovny.cz, Google Scholar) a zaznamenejte si výsledek.

Ukázka protokolu pro ověření 10 citací vygenerovaných AI:

| \# | Citace vygenerovaná AI | Metoda ověření | Výsledek kontroly | Status zdroje |
| :---- | :---- | :---- | :---- | :---- |
| **1** | Černý, J. *Kybernetická bezpečnost*. Grada, 2021. | Katalog Knihovny.cz | Kniha s tímto názvem od tohoto autora neexistuje. | ❌ **Falešná** |
| **2** | Smith, J. *AI in Education*. Nature, 2023, vol. 12. | Google Scholar / DOI | Časopis Nature v roce 2023 tento článek nevydal. | ❌ **Falešná** |
| **3** | Horák, M. *Počítačové sítě*. Karolinum, 2018. | Národní knihovna ČR | **Nalezena.** Kniha reálně existuje a data sedí. | **Reálná** |
| **4** | Doe, J. *The Future of LLMs*. arXiv:2304.12345. | Databáze arXiv.org | ID neodpovídá danému článku, ale jinému textu. | ❌ **Podvržená** |
| **5** | Svoboda, P. *Úvod do HTML5*. Computer Press, 2020. | Databáze NK ČR | **Nalezena.** Jde o skutečnou učebnici. | **Reálná** |
| **6** | Brown, T. *Language Models*. OpenAI Blog, 2020. | Vyhledávání na blogu | **Nalezena.** Jedná se o slavnou studii k GPT-3. | **Reálná** |
| **7** | Veselý, L. *Algoritmy v praxi*. Albatros, 2022. | Katalog nakladatelství | Albatros vydává beletrii, odbornou literaturu IT nemá. | ❌ **Falešná** |
| **8** | Taylor, R. *Quantum Computing*. MIT Press, 2015. | Google Books | Kniha existuje, ale autorem je někdo jiný. | ❌ **Zkreslená** |
| **9** | Kučera, Jan. *Historie české sítě*. Lupa.cz, 2019. | Archiv Lupa.cz | Článek s tímto titulkem na webu nebyl nalezen. | ❌ **Falešná** |
| **10** | Russell, S. *Artificial Intelligence*. Pearson, 2020. | Globální katalogy | **Nalezena.** Jde o celosvětově uznávanou učebnici. | **Reálná** |

**Zlaté pravidlo na závěr:** Nikdy nevkládejte do svých prací citaci, kterou jste sami fyzicky neotevřeli, nepřečetli a neověřili. AI je skvělý partner pro inspiraci, ale mizerný akademický garant.

---

Pokud chcete, dejte mi vědět:

- Píšete aktuálně **práci, kde potřebujete citovat** reálné vědecké zdroje?
- Chcete, abych vám ukázal, jak správně **aktivovat webové vyhledávání v AI**, aby model čerpal ze skutečných internetových dat a nevymýšlel si?

Rád vám pomohu postavit neprůstřelnou rešerši\!
