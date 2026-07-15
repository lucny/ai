# Kdy má AI jen odpovědět a kdy má něco udělat

**Rozdíl mezi chatbotem a nástrojem**

![Prezentační snímek: Kdy má AI jen odpovědět a kdy má něco udělat](../../assets/slides/08/03.png)

Když si píšete s běžným chatbotem, pohybujete se v bezpečném světě slov. Můžete model požádat, aby vám vymyslel básničku o programování nebo vysvětlil kvantovou fyziku. Pokud udělá chybu, maximálně se zasmějete nad nesmyslným textem. Jakmile ale umělé inteligenci poskytnete API rozhraní pro komunikaci s okolním světem, opouštíte bezpečné pískoviště. AI se mění z pouhého kecálka na aktivního vykonavatele. Zásadní výzvou pro každého vývojáře a uživatele je proto pochopit, kdy má model pouze generovat text a kdy smí reálně stisknout pomyslné červené tlačítko a změnit realitu.

## Pět stupňů od teorie k akci

Rozdíl mezi pasivním chatbotem a aktivním nástrojem si nejlépe ukážeme na pěti běžných situacích, se kterými se moderní AI asistenti setkávají. Všimněte si, jak s každým krokem stoupá míra zapojení do reálného světa:

- **„Vysvětli mi význam termínu.“ (Čistá odpověď):** Model pracuje výhradně se svými vnitřními znalostmi nebo přiloženým textem. Výstupem je text na obrazovce. Riziko je nulové, jde o klasické chování chatbota.
- **„Najdi volný termín.“ (Pasivní čtení přes nástroj):** AI aktivuje externí funkci (např. API školního kalendáře). Prohledá databázi a zjistí, že pan učitel má čas v pátek ve 14:00. Model data pouze **čte**, nic nemění ani nepřepisuje.
- **„Vytvoř událost.“ (Aktivní zápis přes nástroj):** Tady už dochází ke skutečné akci. AI pošle do kalendáře POST požadavek a zarezervuje časový slot. Pokud se model splete, zapíše schůzku na špatný den a někomu zkomplikuje program.
- **„Napiš návrh e-mailu.“ (Příprava podkladu):** Bezpečná textová operace. AI na základě vašich poznámek sestaví formální omluvenku pro třídního učitele. Výsledek vám ukáže v chatovacím okně, abyste si ho mohli přečíst a upravit.
- **„Odešli e-mail.“ (Autonomní exekuce):** Nejkritičtější fáze. AI se přihlásí k vašemu poštovnímu účtu a zprávu skutečně odešle. Pokud model špatně pochopil kontext, může učiteli poslat nedokončený text plný chyb nebo omylem odeslat soukromá data úplně cizímu člověku.

## Návrh vs. Skutečná akce: Pravidlo lidského dohledu

Hlavní rozdíl spočívá v konceptu, kterému se v IT říká **Human-in-the-Loop** (člověk v rozhodovací smyčce). Dokud AI pouze *navrhuje* (píše text e-mailu, ukazuje volné časy), funguje jako bezpečný kopilot. Jakmile provádí *skutečnou akci* (odesílá e-mail, maže soubory, posílá peníze), přebírá plnou odpovědnost.

Zlaté pravidlo bezpečné AI pro studenty i programátory zní: **AI by nikdy neměla mít autonomní právo provádět nevratné akce bez explicitního kliknutí a schválení živým člověkem.**

---

**Praktický výstup: Rozdělení úloh podle míry rizika**

Při návrhu školního nebo firemního asistenta musíte každé plánované funkci přiřadit úroveň rizika a podle toho nastavit zabezpečení aplikace. Zde je přehledné didaktické rozdělení:

| Úroveň rizika | Typ operace | Příklad úlohy | Vyžaduje schválení člověkem? |
| :---- | :---- | :---- | :---- |
| **NÍZKÁ** 🟩 | Pouze čtení dat / Generování textu | „Vypiš mi seznam povinné četby k maturitě.“ „Zkontroluj, zda mám v rozvrhu volnou hodinu.“ | **NE** (AI může odpovědět okamžitě) |
| **STŘEDNÍ** 🟨 | Vratný zápis dat / Rezervace | „Zarezervuj mi knížku ve školní knihovně.“ „Zapiš mě na zítřejší dobrovolný seminář.“ | **NE / VOLITELNĚ** (Chyba se dá snadno ručně smazat) |
| **VYSOKÁ** 🟥 | Nevratný zápis / Odesílání zpráv / Práce s financemi | „Odešli oficiální omluvenku ze zkoušky.“ „Zaplať školní obědy přes platební bránu.“ „Smaž moji starou seminární práci z disku.“ | **ANO – VŽDY** (Asistent musí zobrazit potvrzovací dialog) |

Tímto rozdělením zajistíte, že vám umělá inteligence bude efektivně pomáhat, ale zároveň nezpůsobí v digitálním životě žádnou katastrofu.

---

V příštím výukovém článku se podíváme na téma **Prompt Injection** – tedy jak se útočníci pokoušejí AI asistenty oklamat textovými triky, aby tyto nebezpečné akce provedli bez vědomí uživatele.

Pokud vás hranice mezi chatováním a reálnými akcemi AI zajímá, napište mi:

- Svěřili byste už dnes AI asistentovi autonomní **posílání e-mailů vašim učitelům**, nebo si text raději vždy kontrolujete sami?
- Jaká **nejhorší chyba** by se podle vás mohla stát, kdyby školní bot dostal neomezený přístup k úpravám studentských známek v systému Bakaláři?
