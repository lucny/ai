## **Jak agent plánuje další krok**

## **Podtitul: Smyčka pozoruj–rozhodni–proveď–zkontroluj**

Když dáte běžné kalkulačce za úkol spočítat rovnici, provede výpočet okamžitě. Když zadáte chatbotovi otázku, bleskově vám vygeneruje text. Oba systémy reagují v jediném momentu. Autonomní AI agent se však chová úplně jinak. Pracuje v čase. Poté, co mu zadáte složitý úkol, se na několik desítek sekund odmlčí. Na pozadí totiž nespustil jeden rychlý výpočet, ale zahájil vnitřní monolog a sérii po sobě jdoucích akcí. Aby agent dokázal vyřešit komplexní zadání, neustále se točí v cyklu, který nápadně připomíná lidské uvažování při řešení problémů: **pozoruje svět, rozhoduje se, provede akci a zkontroluje výsledek**.

## **Sedm fází autonomního uvažování**

Tento opakující se proces na pozadí kódu popisujeme jako takzvanou **agentní smyčku** (Agentic Loop). Nejznámějším vědeckým vzorcem pro toto chování je architektura **ReAct** (*Reason and Act* – Uvažuj a jednej). Smyčka se skládá ze sedmi fází:

* **1\. Přijetí úkolu:** Uživatel definuje cíl (např. *„Zjisti, zda má pan učitel Novák zítra čas na konzultaci, a zapiš mě k němu“*).  
* **2\. Vyhodnocení situace (Myšlenka / Thought):** Agent analyzuje, co ví a co mu naopak chybí. Přemýšlí: *„Vím, o jakého učitele jde, ale neznám jeho zítřejší rozvrh ani volné sloty. Musím se podívat do kalendáře.“*  
* **3\. Výběr nástroje:** Ze své sady sedmi orgánů (nástrojů) vybere ten nejvhodnější pro daný krok (např. funkci ziskej\_kalendar\_ucitele).  
* **4\. Provedení akce (Akce / Action):** Agent vygeneruje API požadavek s přesnými parametry a spustí vybraný nástroj (např. zavolá kalendář pro jméno „Novák“ a datum „zítra“).  
* **5\. Přečtení výsledku (Pozorování / Observation):** Agent přijme data, která mu nástroj vrátil (např. systém odpoví: *„Učitel má volno pouze ve 14:00“*). Tento výsledek si zapíše do své průběžné paměti.  
* **6\. Rozhodnutí o dokončení úkolu:** Agent porovná aktuální stav s finálním cílem. Zjistí, že úkol ještě není kompletní – sice už zná čas, ale ještě studenta nezapsal.  
* **7\. Pokračování nebo konec:** Pokud úkol trvá, agent skočí zpět na krok 2, vyhodnotí novou situaci a v druhé smyčce použije nástroj vytvor\_udalost na čas 14:00. Pokud je hotovo, smyčku opustí a vypíše uživateli lidské shrnutí.

## ---

**Praktický výstup: Ruční simulace agentní smyčky ve skupinách**

Nejlepším způsobem, jak pochopit logiku AI agenta, je vyzkoušet si jeho chování na vlastní kůži. Rozdělte se ve třídě do **tříčlenných skupin**, kde si každý vyzkouší roli jednoho ze subsystémů agenta.

## **Role v týmu:**

1. **Uživatel / Cíl (Zadává úkol a kontroluje výsledek):** Představuje finální zadání a lidský dohled.  
2. **Mozeček / Plánovač (Myšlenka a Výběr nástroje):** Jazykový model, který smí pouze přemýšlet, psát své úvahy na papír a říkat, jaký nástroj chce použít. Nesmí sám nic zjišťovat.  
3. **Prováděcí modul (Akce a Pozorování):** Představuje vnější svět, databáze a nástroje. Má u sebe tajné podklady (např. rozvrh učitele) a smí odpovídat pouze tehdy, když ho Mozeček správně vyvolá s přesnými parametry.

## **Modelový scénář ke hře:**

* **Zadání od Uživatele:** „Zjisti průměr známek studenta Jana Nováka a pokud je horší než 2.5, pošli mu varovný e-mail.“  
* **Tajný podklad pro Prováděcí modul:**  
  * Databáze známek: Jan Novák má známky 3, 4, 2\.  
  * E-mailový adresář: jan.novak@skola.cz.

## **Ukázkový průběh hry (Jak zapisovat na papír):**

* **1\. SMYČKA:**  
  * **Mozeček (Myšlenka):** *„Musím nejprve zjistit známky studenta Jan Novák. Použiji nástroj vytahni\_znamky s parametrem jmeno: Jan Novák.“*  
  * **Prováděcí modul (Akce / Pozorování):** Spustí simulovanou funkci a odpoví Mozečkovi: *„Nástroj vrátil známky: 3, 4, 2.“*  
* **2\. SMYČKA:**  
  * **Mozeček (Myšlenka):** *„Mám známky 3, 4, 2\. Teď musím spočítat průměr. Použiji matematický modul kalkulacka s výrazem (3+4+2)/3.“*  
  * **Prováděcí modul (Akce / Pozorování):** Spočítá na reálné kalkulačce a vrátí: *„Výsledek je 3.0.“*  
* **3\. SMYČKA:**  
  * **Mozeček (Myšlenka):** *„Průměr je 3.0, což je horší než 2.5. Musím poslat varovný e-mail. Nejdřív ale potřebuji jeho e-mailovou adresu. Použiji nástroj najdi\_email pro jmeno: Jan Novák.“*  
  * **Prováděcí modul (Akce / Pozorování):** Vrátí text: *„jan.novak@skola.cz“*.  
* **4\. SMYČKA:**  
  * **Mozeček (Myšlenka):** *„Mám e-mail i průměr. Spouštím finální akci: nástroj odesli\_email na adresu jan.novak@skola.cz s textem 'Tvůj průměr je 3.0, dbej na nápravu\!'.“*  
  * **Prováděcí modul (Akce / Pozorování):** Vrátí potvrzení: *„E-mail byl úspěšně odeslán.“*  
* **5\. SMYČKA:**  
  * **Mozeček (Myšlenka):** *„Všechny kroky byly úspěšně splněny. Končím smyčku a předávám zprávu Uživateli.“*  
  * **Mozeček mluví k Uživateli:** „Úkol hotov. Zjistil jsem, že Jan Novák má průměr 3.0, a odeslal jsem mu varovný e-mail na adresu jan.novak@skola.cz.“

Tímto cvičením přesně uvidíte, jak rigidní a zároveň neuvěřitelně logický celý proces agentního plánování je.

---

V příštím výukovém článku se podíváme na téma **Multi-Agentní systémy** – tedy co se stane, když v jedné aplikaci propojíme více takových agentů dohromady a necháme je spolu vzájemně diskutovat a spolupracovat na jednom projektu.

Pokud vás vnitřní plánování AI agentů zaujalo, napište mi:

* Která část agentní smyčky vám při ruční simulaci **přišla pro Mozeček nejobtížnější**?  
* Co by se stalo, kdyby Prováděcí modul v kroku 3 vrátil chybu (např. *„Student Jan Novák v databázi neexistuje“*)? Jak by měl Mozeček **v další smyčce zareagovat**?