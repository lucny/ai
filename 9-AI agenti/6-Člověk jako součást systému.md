## **Člověk jako součást systému**

## **Podtitul: Human-in-the-loop není selhání autonomie**

Když vývojáři staví pokročilé [autonomní agenty](https://diversity-promotion.cz/jak-funguji-ai-agenti-s-human-in-the-loop/), často touží po absolutní automatizaci. Cílem je systém, který bez lidského zásahu vyřeší celý proces od začátku do konce. Tento přístup je ale v praxi nebezpečnou iluzí. Skutečně robustní architektura umělé inteligence se neobejde bez konceptu **Human-in-the-Loop (HITL)**, tedy zapojení člověka do rozhodovací smyčky. Pokud agent v kritickém bodě předloží svou práci lidskému supervizorovi ke schválení, neznamená to, že technologie selhala. Naopak – jde o nejvyšší projev softwarové zralosti, který kombinuje bleskovou rychlost stroje s morální a právní odpovědností člověka. \[1, 2\]

## **Sedm situací, kdy musí mít poslední slovo člověk**

V každém komplexním systému existují hraniční body, kde statistická pravděpodobnost jazykového modelu naráží na etická a bezpečnostní rizika. V těchto sedmi scénářích nesmí agent jednat zcela sám: \[1\]

* **Zveřejnění článku / Veřejný výstup:** AI dokáže bleskově napsat tiskovou zprávu nebo školní aktualitu. Před jejím publikováním na webu ale musí text zkontrolovat lidský editor. Zabrání se tím reputačním škodám způsobeným nevhodným tónem nebo skrytými [halucinacemi modelu](https://www.growly.cz/humanintheloop-hallucinations/). \[2\]  
* **Odeslání zprávy (Masová komunikace):** Vygenerovat e-maily pro stovky studentů či rodičů je otázkou vteřin. Odeslat balík zpráv bez fyzického kliknutí člověka je však hazard – drobná chyba v šabloně může způsobit chaos v celé instituci.  
* **Změna databáze (Kritický zápis):** Pokud se agent rozhodne přepsat strukturu tabulek, smazat staré uživatelské účty nebo hromadně změnit statusy entit, musí se proces zastavit. Člověk musí potvrdit, že systém správně pochopil rozsah změn.  
* **Objednávka / Finanční transakce:** Autonomní nákup materiálu nebo schvalování plateb nad rámec drobných provozních výdajů vyžaduje lidskou autorizaci. AI nemá právní subjektivitu a nemůže nést odpovědnost za špatná finanční rozhodnutí. \[1\]  
* **Hodnocení člověka:** Umělá inteligence může pomoci s opravou testů nebo analýzou studentských esejí. Finální známku, slovní hodnocení nebo rozhodnutí o prospěchu však musí vždy potvrdit pedagog. Stroj postrádá empatii a schopnost vnímat individuální kontext studenta.  
* **Práce s citlivými údaji (GDPR):** Jakákoliv manipulace s lékařskými zprávami, osobními daty nezletilých nebo interními posudky podléhá přísné legislativě. Člověk musí garantovat, že data neopustí bezpečný školní okruh.  
* **Nevratná operace:** Akce, které nelze vzít zpět – jako je definitivní smazání složky, trvalé zablokování přístupu uživateli nebo formální ukončení smluvního vztahu. Zde je lidské schválení absolutní nutností.

## ---

**Praktický výstup: Návrh schvalovacích bodů v agentním workflow**

Při návrhu workflow musíme pro rizikové operace implementovat takzvané **HITL hradlo** (Human-in-the-Loop gate). Níže je uveden praktický návrh schvalovacích bodů pro školního agenta, který automaticky zpracovává **žádosti studentů o individuální vzdělávací plán (IVP)**:

`[ KROK 1: Příjem žádosti v PDF ]`  
               `➔ (Agent přečte text a ověří lékařské potvrzení pomocí RAG)`  
                      `│`  
`[ KROK 2: Výpočet spolehlivosti ]`  
               `➔ AI určí index jistoty (Confidence Score)`  
                      `│`  
                      `▼`  
        `[ ROZCESTNÍK SPOLÉHLIVOSTI ]`   
        `├── Spolehlivost < 70 %   ➔ [ AKCE: Automatické zamítnutí (Chybí podklady) ]`  
        `└── Spolehlivost >= 70 %  ➔ [ AKCE: Spuštění HITL hradla ]`  
                                            `│`  
                                            `▼`  
                        `[ 🛑 HITL HRADLO: Schvalovací bod pro výchovného poradce ]`  
                        `│`  
                        `├─► [ TLAČÍTKO: Opravit ] ➔ Poradce ručně přepíše detaily (např. termíny zkoušek).`  
                        `├─► [ TLAČÍTKO: Zamítnout ] ➔ Agent odešle studentovi šablonu s vysvětlením.`  
                        `└─► [ TLAČÍTKO: Potvrdit ]`   
                                    `│`  
                                    `▼`  
                        `[ KROK 3: Finální exekuce ]`  
                        `➔ Agent zapíše IVP do systému Bakaláři a odešle SMS rodičům.`

## **Pravidla hradla v tomto workflow:**

1. **Zákaz přímého zápisu:** Agent má technicky zablokovaný přístup k zápisu do databáze Bakalářů, dokud v rozhraní n8n / Flowise neproblikne stav approved\_by\_user.  
2. **Transparentní podklady:** Na schvalovací obrazovce vidí výchovný poradce vedle sebe surový text studenta, sken od lékaře a AI shrnutí, ze kterého model vycházel. \[1\]  
3. **Auditní stopa:** Každé kliknutí na tlačítko se zapíše do auditního logu včetně ID schvalujícího učitele. Tím je splněna právní odpovědnost za finální rozhodnutí. \[1\]

Tímto spojením lidského úsudku a strojové rychlosti vytvoříte systém, který je neuvěřitelně efektivní, ale zároveň stoprocentně bezpečný a etický. \[1\]

---

Celá naše série výukových článků o základech AI a agentních systémech je u konce. Pokud vás téma lidského dohledu nad automaty zaujalo, napište mi do našeho fóra:

* U kterých **dalších školních činností** byste trvali na tom, aby měl poslední slovo výhradně člověk?  
* Chtěli byste si v praktickém projektu vyzkoušet, jak do automatizační platformy n8n přidat **uzel pro lidské schválení přes e-mailový odkaz**?

\[1\] [https://www.tarmacview.com](https://www.tarmacview.com/cs/glossary/human-in-the-loop/)  
\[2\] [https://www.growly.cz](https://www.growly.cz/humanintheloop-hallucinations/)