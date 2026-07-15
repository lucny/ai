# Když odpověď AI musí přečíst program

**Od běžného textu k JSON**

![Prezentační snímek: Když odpověď AI musí přečíst program](../../assets/slides/03/01.png)

Pokud používáte umělou inteligenci přes chatovací rozhraní, oceníte, když odpovídá jako člověk – s trochou kreativity, zdvořilostními frázemi a osobitým stylem. Jakmile ale chcete AI propojit s jiným softwarem, aplikací nebo databází, lidská nepředvídatelnost se stává největší noční můrou. Programy neumí „číst mezi řádky“. Potřebují stabilní, exaktní a standardizovanou strukturu, kde je každá informace vždy na svém pevně daném místě.

Když odpověď z AI putuje do dalšího automatizovaného systému, musí jít veškerá literární kreativita stranou. Nastupuje svět strukturovaných datových formátů.

---

**Cesta od lidského textu ke strojovému formátu**

Podle toho, jak složitý systém stavíte a jaké nástroje používáte, můžete od AI vyžadovat různé typy strukturovaných výstupů:

- **Markdown**: Skvělý formát na pomezí lidské čitelnosti a stroje. Používá jednoduché značky pro nadpisy, tučné písmo či odrážky. Hodí se, pokud výstup z AI rovnou publikujete na web nebo do interní wiki (Notion, Obsidian).
- **Tabulka**: Textové uspořádání dat do řádků a sloupců oddělených znakem svislice (|). Pro člověka je dokonale přehledná, ale pro programové zpracování bývá těžkopádná.
- **CSV (Comma-Separated Values)**: Nejjednodušší datový formát, kde jsou hodnoty oddělené čárkou nebo středníkem. Ideální volba, pokud potřebujete z AI hromadně vyexportovat data, která následně na jeden klik naimportujete do Excelu nebo Google Tabulek.
- **XML (eXtensible Markup Language)**: Starší, ale stále velmi rozšířený formát využívající značky (tagy) jako \<kniha\>\<nazev\>...\</nazev\>\</kniha\>. Často se s ním setkáte při integraci do bankovních, účetních nebo starších podnikových systémů.
- **Seznam objektů (Array of Objects)**: Obecný programátorský koncept, kdy jsou data uspořádána do pole, kde každý prvek nese sadu vlastností. Je to základní stavební kámen moderní práce s daty.
- **JSON (JavaScript Object Notation)**: Král moderního webu a nejdůležitější formát pro automatizaci. Zapisuje data do přehledných dvojic „klíč: hodnota“. Je lehký, srozumitelný pro člověka a naprosto nativní pro jakýkoliv programovací jazyk.

---

**Proč automatizované systémy potřebují JSON?**

Představte si, že AI analyzuje e-maily od zákazníků a vygenerovaná data má automaticky propsat do vašeho CRM systému. Pokud model v jedné odpovědi napíše *„Zákazník spěchá“*, ve druhé *„Priorita: vysoká“* a ve třetí začne omluvou *„Omlouvám se za zpoždění, ale tenhle klient docela tlačí na termín...“*, automatický skript selže a nahlásí chybu.

V JSONu bude výstup vypadat pro každý e-mail identicky: {"priorita": "vysoka"}. Program pak během milisekundy přesně ví, kam se podívat a jakou akci v CRM spustit.

---

**Praktický výstup: Prompt vracející validní JSON**

Chcete-li od moderních modelů (jako je GPT-4o nebo Claude 3.5 Sonnet) získat bezchybný JSON, nestačí jen napsat „vytvoř JSON“. Musíte model uzamknout do striktních mantinelů, zakázat mu jakýkoliv doprovodný text a přesně definovat strukturu (schéma).

Zde je univerzální šablona promptu, která zaručí, že výstup bude strojově zpracovatelný:

Jsi specializovaný datový analyzátor. Tvým úkolem je extrahovat klíčové informace z textu a vrátit je výhradně jako validní JSON objekt.

STRIKTNÍ PRAVIDLA PRO VÝSTUP:
1. Vrať POUZE čistý JSON.
2. Nepřidávej ŽÁDNÝ doprovodný text, žádné zdvořilostní fráze ani vysvětlení.
3. Výstup neobaluj do markdownových značek (jako \`\`\`json ). Začni přímo znakem { a skonči znakem }.
4. Všechny klíče a textové hodnoty musí být v uvozovkách.

STRUKTURA JSON SCHÉMATU:
{
  "jmeno\_klienta": "String (Celé jméno, pokud chybí, uveď null)",
  "objednane\_zbozi": "Array (Seznam položek, které klient poptává)",
  "celkova\_cena\_czk": "Integer (Číslo bez textu a měny, pokud chybí, uveď null)",
  "urgentni\_zpracovani": "Boolean (true, pokud klient spěchá nebo požaduje rychlé dodání, jinak false)"
}

\---
ZDROJOVÝ TEXT KE ZPRACOVÁNÍ:
"Ahoj, tady Jan Novák z firmy Albatros. Potřeboval bych u vás objednat 5x kancelářskou židli Ergo a k tomu 2x pracovní stůl. Spěchá to, ideálně kdyby to tu bylo do pátku. Celkově jsme na to vyčlenili rozpočet 25000 Kč. Díky\!"

## Očekávaný strojový výstup z AI:

{
  "jmeno\_klienta": "Jan Novák",
  "objednane\_zbozi": ["kancelářská židle Ergo", "pracovní stůl"],
  "celkova\_cena\_czk": 25000,
  "urgentni\_zpracovani": true
}

Takový výstup můžete okamžitě vzít a bez jakýchkoliv dodatečných úprav jej poslat dál do vašeho firemního systému, e-shopu nebo databáze.

---

Pokud chcete, dejte mi vědět:

- Do **jakého programu, aplikace nebo nástroje** (např. Make, Zapier, Excel, vlastní Python skript) plánujete data z AI posílat?
- Jaká **konkrétní data** potřebujete z textů vytahovat?

Rád vám pomohu navrhnout přesné JSON schéma na míru vaší automatizaci\!
