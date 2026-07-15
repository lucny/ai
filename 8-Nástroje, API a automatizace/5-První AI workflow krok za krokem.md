## **První AI workflow krok za krokem**

## **Podtitul: Od formuláře k automaticky zpracovanému požadavku**

V minulém článku Automatizace není agent jsme si vysvětlili teoretické rozdíly mezi běžným skriptem a pokročilým AI systémem. Dnes se posuneme od teorie do praxe a ukážeme si, jak si postavit své první hybridní AI workflow (3. vývojový stupeň). Propojíme spolehlivou strukturu klasické automatizace s kreativním myšlením velkého jazykového modelu. Vytvoříme inteligentní linku, která dokáže přijmout chaotický lidský podnět, matematicky ho zanalyzovat, roztřídit a okamžitě zalarmovat správného člověka na škole.

## **Anatomie inteligentního zpracování dat**

Naším úkolem bude zautomatizovat **školní systém technické podpory a hlášení závad** (tzv. helpdesk). Když student nebo učitel vyplní formulář, že v učebně něco nefunguje, nechceme, aby IT správce ručně pročítal desítky chaotických zpráv. Celý proces proto rozdělíme do šesti navazujících kroků:

* **1\. Příjem hlášení (Spouštěč / Trigger):** Uživatel vyplní jednoduchý online formulář. Napíše tam své jméno, číslo učebny a volným stylem popíše problém (např. *„Sakra, z té tiskárny v IT2 leze jenom černej hnus a strašně v tom rachtá, za deset minut píšem test\!“*).  
* **2\. Vytvoření shrnutí (AI analýza):** Surový text putuje do AI. Model z něj odstraní emoce a textovou vatu. Vytvoří stručný, profesionální výtah pro technika.  
* **3\. Určení kategorie (AI klasifikace):** AI analyzuje podstatu problému a přiřadí mu jeden z předem definovaných štítků (např. Hardware, Software, Síť/Internet, Budova/Úklid). Technik tak okamžitě ví, o jaký typ závady jde.  
* **4\. Návrh priority (AI skórování):** Model vyhodnotí naléhavost situace podle kontextu. Pokud text zmiňuje blížící se písemku nebo hořící kabely, přiřadí prioritu VYSOKÁ. Pokud jde o chybějící křídu, nastaví prioritu NÍZKÁ.  
* **5\. Uložení výsledku (Databázový zápis):** Vyčištěná a strukturovaná data (jméno, učebna, kategorie, priorita a shrnutí) systém automaticky zapíše do přehledné tabulky (např. Google Sheets, Airtable nebo školní SQL databáze).  
* **6\. Upozornění odpovědné osoby (Notifikace):** Na základě určené kategorie systém pošle cílenou zprávu. Pokud je to porucha sítě, odešle upozornění na Discord nebo Teams přímo síťovému administrátorovi. Pokud jde o prasklou žárovku, zprávu dostane školník.

## ---

**Praktický výstup: Návrh workflow v automatizační platformě n8n**

Pro realizaci tohoto procesu je ideálním nástrojem **n8n** – open-source platforma pro vizuální propojování aplikací, která perfektně podporuje integraci pokročilých AI modelů. Zde je architektonický návrh, jak toto workflow v n8n poskládat pomocí vizuálních uzlů (nodes):

`[ Form Trigger ] ➔ [ OpenAI Chat Model ] ➔ [ Switch Node ] ➔ [ Google Sheets ] ➔ [ Discord Node ]`

## **Přehled a nastavení jednotlivých uzlů (Nodes):**

1. **Uzel: Webhook / Form Trigger**  
   * **Funkce:** Spustí celé workflow ve chvíli, kdy někdo odešle školní formulář.  
   * **Data na výstupu:** Objekt s parametry autor, ucebna a popis\_zavady.  
2. **Uzel: Basic LLM Chain (propojený s uzlem OpenAI / Anthropic Chat Model)**  
   * **Funkce:** Přebírá popis závady a provádí inteligentní analýzu. Abychom z AI dostali data, se kterými může automatizace dál pracovat, využijeme funkci **Structured Output** (strukturovaný výstup ve formátu JSON).  
   * **Systémový prompt pro AI:**  
     `Jsi školní IT dispečer. Analyzuj následující text hlášení závady a vrať výstup striktně v tomto formátu JSON:`  
     `{`  
       `"shrnuti": "Stručný popis problému jednou větou.",`  
       `"kategorie": "Zvol pouze jednu z možností: Hardware, Software, Sit, Ostatni",`  
       `"priorita": "Zvol pouze jednu z možností: Vysoka, Medium, Nizka"`  
     `}`  
     `Následuje text hlášení: {{ $json.popis_zavady }}`

3. **Uzel: Google Sheets (Append Row)**  
   * **Funkce:** Vezme původní data z formuláře a zkombinuje je s JSON výsledkem z AI. Do sdílené tabulky pro techniky zapíše nový řádek:  
     * *Sloupce:* Datum | Učebna | Nahlásil | Kategorie (od AI) | Priorita (od AI) | Shrnutí (od AI).  
4. **Uzel: Switch (Rozcestník podle kategorie)**  
   * **Funkce:** Přečte hodnotu ve sloupci kategorie. Pokud se rovná Sit nebo Hardware, pošle workflow větví A. Pokud se rovná Ostatni, pošle ho větví B.  
5. **Uzel: Discord / MS Teams Notification**  
   * **Funkce:** Větev A odešle technickému týmu na jejich komunikační kanál zprávu:  
     * *„🚨 **Nové hlášení (Priorita: {{ $json.priorita }})** v učebně {{ json.ucebna . Shrnutí: json.shrnuti }}. Detaily v Google tabulce.“*

Tímto způsobem jste během chvíle vytvořili plně funkční, inteligentní systém, který šetří čas lidem a odbavuje rutinní administrativu s neomylnou přesností.

---

V příštím výukovém článku se podíváme na to, jak toto workflow obohatit o **smyčku zpětné vazby** – tedy jak naučit systém, aby po vyřešení problému sám poslal studentovi e-mail s dotazem, zda je vše v pořádku.

Pokud vás stavba prvního AI workflow zajímá, napište mi:

* Kterou **automatizační platformu** (např. n8n, Make, Zapier, Power Automate) byste chtěli pro své projekty na škole prozkoumat nejvíce?  
* Dokážete si představit, jak by se dal tento systém upravit, aby místo hlášení chyb **automaticky opravoval a třídil odevzdané domácí úkoly**?