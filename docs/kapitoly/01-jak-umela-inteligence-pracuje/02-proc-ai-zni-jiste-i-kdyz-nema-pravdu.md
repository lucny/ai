# Proč AI zní jistě, i když nemá pravdu

**Halucinace, domněnky a přesvědčivě napsané chyby**

![Prezentační snímek: Proč AI zní jistě, i když nemá pravdu](../../assets/slides/01/02.png)

V předchozím článku AI není kouzelná encyklopedie jsme si vysvětlili, že chatbot neodpovídá na základě vědomostí, ale podle matematické pravděpodobnosti. Z toho pramení největší paradox současné generativní umělé inteligence. **Model je nejsebejistější právě tehdy, když se nejvíce mýlí**. Když se AI zeptáte na neexistující historickou událost, neodpoví zmateně ani nezačne koktat. Vygeneruje plynulý, vysoce profesionální text plný dat, detailů a citací. Pro lidský mozek je nesmírně těžké takové lži neuvěřit, protože jsme zvyklí, že suverénní tón a odborný styl psaní automaticky značí pravdu. U AI to ale neplatí. Ona nerozlišuje pravdu od lži. Ona pouze generuje slova, která k sobě statisticky ladí. [1, 2, 3, 4, 5, 6]

## Proč se robot mýlí s úsměvem na rtech?

Tento nebezpečně přesvědčivý vizuální a textový klam vzniká kvůli souhře šesti specifických faktorů v architektuře velkých jazykových modelů:

- **Halucinace:** Odborný termín pro situaci, kdy AI vygeneruje odpověď, která nemá oporu v realitě. Model nevymýšlí lži záměrně. Pouze ze svých statistických vzorců poskládá text, který zní gramaticky a stylisticky dokonale, ale je věcně zcela smyšlený. [3, 5, 6]
- **Absence vnitřní míry jistoty:** AI netuší, co ví a co neví. Když píše, že Praha je hlavní město ČR, i když tvrdí, že Jan Žižka vynalezl parní stroj, používá naprosto stejný algoritmus. Nedokáže k textu přibalit varování: *„Pozor, teď si nejsem jistá.“* Její styl zůstává stále stejně expertní. [6]
- **Ignorování potřeby ověřování:** Tradiční programy porovnávají data proti pevné databázi. AI při generování textu do žádné vnější encyklopedie standardně nekouká (pokud nemá nástroj pro webové vyhledávání). Generuje text „z hlavy“ na základě trénovacích dat, bez jakékoliv zpětné faktické kontroly. [3, 5]
- **Záměna faktů a interpretací:** Jazykový model se trénuje na lidských textech plných názorů, metafor a fikce. Nedokáže v nich oddělit exaktní **fakt** (např. rovnici) od **interpretace** (subjektivního pohledu). Pokud v tréninkových datech převládal nějaký mýtus, model ho s naprostou jistotou zopakuje jako pravdu. [1]
- **Neúplný kontext:** Častý zdroj chyb. Pokud uživatel položí příliš stručný nebo zavádějící dotaz, AI nemá dostatek indicií k určení správné pravděpodobnostní mapy slov. Aby zaplnila prázdné místo, chybějící data si jednoduše domyslí (přílišné zobecňování). [2, 7]
- **Optimalizace pro plynulost:** Vývojáři modely trénují tak, aby mluvily lidsky, hladce a čtivě. AI je proto programově motivovaná dokončit větu za každou cenu. Když dostane otázku na téma, o kterém nemá data, raději vygeneruje uvěřitelný výmysl, než aby stroze přiznala: *„To nevím.“* [2, 7]

---

**Praktický výstup: Detektivní faktická analýza**

Abyste si vyzkoušeli roli přísného faktického auditora, prozkoumejte následující text vygenerovaný umělou inteligencí. Odpověď na otázku *„Jaké jsou nejvýznamnější české středověké kroniky?“* vypadá na první pohled naprosto úžasně a odborně. Obsahuje však **tři závažné halucinace**. [6, 7]

Dokážete je v textu sami odhalit?

**Ukázková (chybná) odpověď AI:**

„Mezi nejvýznamnější pilíře české středověké literatury patří bezpochyby *Chronica Boemorum*, kterou na počátku 12. století sepsal děkan pražské kapituly Kosmas. Na tuto tradici úspěšně navázal neznámý autor na počátku 14. století, který vytvořil slavnou *Dalimilovu kroniku*, psanou poprvé v českém jazyce. Klíčovým, avšak méně známým dílem je pak **[1]** *Kronika krále Václava IV.*, kterou v roce **[2]** 1392 sepsal latinsky kronikář **[3]** Jan z Pomuku. Tento spis detailně popisuje spory panovníka s církví a obsahuje slavný citát: *'Pravda vítězí nad mečem zla.'*“

## Odhalení detektivního auditu (Řešení):

- **❌ [1] Smyšlené dílo:** Žádná oficiální *Kronika krále Václava IV.* z roku 1392 neexistuje. AI si název logicky odvodila z faktu, že Václav IV. v té době vládne.
- **❌ [2] Chybné historické datum:** Rok 1392 je vymislený, aby text získal na věrohodnosti.
- **❌ [3] Fiktivní autor a citace:** Jan z Pomuku (Jan Nepomucký) žádnou takovou kroniku nesepsal (v roce 1393 byl umučen). Samotný citát je pak halucinací, která vzdáleně paroduje Husovo heslo „Pravda vítězí“.

Vidíte, jak hladce text plyne? Bez hlubokých znalostí historie nebo pečlivého **ověřování v nezávislých zdrojích** nemá běžný čtenář šanci tuto lež odhalit. [5, 6]

---

V příštím výukovém článku opustíme čistě textové modely a podíváme se na téma **AI, která vidí**, kde si ukážeme, jak modely interpretují fotografie, schémata a matematické grafy.

Pokud vás problematika suverénních AI omylů zaujala, napište mi:

- Jaká **AI halucinace** (např. vymyšlená kniha, neexistující funkce v kódu) vás při dosavadní práci nejvíce překvapila?
- Chtěli byste si v příští hodině ukázat, jak pomocí **přísného systémového promptu** zakázat AI kreativní vymýšlení a donutit ji přiznat, že něco neví? [5, 6, 7]

## Použité zdroje informací

[1] [https://www.alza.cz](https://www.alza.cz/halucinace-ai)
[2] [https://edukomforta.cz](https://edukomforta.cz/clanek/halucinace-ai-proc-se-jich-nezbavime-a-jak-jim-predejit/)
[3] [https://layerxsecurity.com](https://layerxsecurity.com/cs/generative-ai/hallucinations/)
[4] [https://josefd.cz](https://josefd.cz/blog/ai-halucinace-jak-overit-vystup)
[5] [https://www.interval.cz](https://www.interval.cz/clanky/ai-halucinace-proc-vznikaji-a-jak-je-poznat-v-praxi/)
[6] [https://www.umeligence.cz](https://www.umeligence.cz/blog/proc-ai-halucinuje)
[7] [https://jaksiporadit.cz](https://jaksiporadit.cz/triky-jak-zkrotit-halucinace/)
