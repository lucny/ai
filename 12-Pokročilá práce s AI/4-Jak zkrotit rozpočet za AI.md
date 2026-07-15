## **Jak zkrotit rozpočet za AI**

## **Podtitul: Jak funguje Token Limit a jak správně odhadnout náklady na provoz aplikací**

Když začnete vyvíjet vlastní AI aplikace a propojovat agenty přes API, brzy zjistíte, že za každou vteřinu přemýšlení modelů platíte reálné peníze. Na rozdíl od běžného hostingu, kde platíte fixní částku za měsíc, svět generativní AI funguje na principu přísné pay-as-you-go kalkulace. Fakturuje se vám každý jeden token (shluk znaků), který do modelu pošlete, i ten, který model vygeneruje zpět. Pokud v kódu špatně nastavíte **Token Limit** nebo podceníte riziko zacyklení agenta, váš finanční kredit se může vypařit během jediného odpoledne. Pojďme si ukázat, jak těmto finančním šokům předcházet a jak náklady spočítat s přesností na haléře.

## ---

**Jak funguje Token Limit (Max Tokens)?**

Při volání API můžete (a měli byste) nastavit parametr max\_tokens (případně max\_completion\_tokens). Tento parametr funguje jako **tvrdá finanční a rozsahová stopka pro odpověď modelu**.

* **Ochrana před upovídaností:** Pokud parametr max\_tokens nastavíte na hodnotu 150, dáváte AI jasný povel: *„Ať je tvůj myšlenkový proces jakkoliv hluboký, tvoje odpověď nesmí překročit délku 150 tokenů (cca 110 slov).“*  
* **Násilné utnutí textu:** Pokud model limit vyčerpá dřív, než stihne větu dokončit, systém ho nekompromisně utne uprostřed slova. V API odpovědi pak v parametru finish\_reason uvidíte hodnotu length místo standardního stop.  
* **Pozor na záměnu:** max\_tokens omezuje pouze **výstup** (generovaný text). Nechrání vás před obřími náklady na **vstup** (input/context), pokud do modelu posíláte celou pětisetstránkovou učebnici.

## ---

**Anatomie fakturace: Vstupní vs. Výstupní tokeny**

Poskytovatelé modelů (OpenAI, Anthropic, Google) mají v cenících vždy dvě odlišné sazby pro každý model. Ceny se standardně uvádějí za 1 milion tokenů (1M tokens):

1. **Input Tokens (Vstup / Prompt):** Vše, co do AI posíláte (systémová instrukce, historie chatu, aktuální dotaz, nahrané dokumenty přes RAG). **Tato sazba je vždy výrazně levnější.**  
2. **Output Tokens (Výstup / Completion):** Text, který model reálně generuje na obrazovku. **Tato sazba je obvykle 3× až 4× dražší**, protože generování vyžaduje obrovský procesní výkon grafických karet na straně serveru.

## ---

**Praktický výstup: Jak spočítat náklady na provoz?**

Pojďme si udělat reálnou kalkulaci pro školního asistenta technické podpory. Předpokládejme, že používáme špičkový model **GPT-4o**.

Ceny na trhu v roce 2026 se pohybují kolem:

* **Vstup (Input):** 2.50 $ za 1 milion tokenů  
* **Výstup (Output):** 10.00 $ za 1 milion tokenů

## **Modelový příklad jednoho dotazu:**

Uživatel se zeptá na nefunkční tiskárnu. Systém vezme historii chatu, připojí kousky dokumentů z RAG vyhledávání a odešle to do API.

* **Velikost vstupu:** 4 000 tokenů (historie \+ podklady)  
* **Velikost výstupu:** 200 tokenů (stručná vyčištěná odpověď bota)

## **Výpočet ceny za JEDEN takový dotaz:**

* **Cena za vstup:** $4\\,000 \\times (2.50 / 1\\,000\\,000) \= 0.010 \\text{ \\$}$  
* **Cena za výstup:** $200 \\times (10.00 / 1\\,000\\,000) \= 0.002 \\text{ \\$}$  
* **Celkem za jeden dotaz:** **0.012 $** (cca 0,28 Kč)

Pokud na škole asistent obslouží **10 000 dotazů za měsíc**, měsíční faktura bude činit přibližně **120 $** (cca 2 800 Kč). To je pro školní rozpočet naprosto akceptovatelné. Pokud by ale agent kvůli chybě v kódu zacyklil a poslal 10 000 obřích dotazů za jedinou hodinu, zaplatíte stejnou částku během šedesáti minut.

## ---

**Jak zapsat Token Limit v kódu?**

V konfiguračním JSON balíčku stačí přidat řádek max\_tokens (nebo ekvivalent podle verze knihovny).

## **Příklad v Pythonu:**

`import os`  
`from openai import OpenAI`

`client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))`

`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi SMS asistent. Piš extrémně stručně."},`  
        `{"role": "user", "content": "Jaký je hlavní cíl počítačových sítí?"}`  
    `],`  
    `# --- NASTAVUJEME TVRDU STRUKTURÁLNÍ STOPKU ---`  
    `max_completion_tokens=50,  # Odpověď se zaručeně vejde do jedné SMS`  
    `temperature=0.3`  
`)`

`print(response.choices.message.content)`

---

V příštím výukovém článku opustíme finance a podíváme se na to, jak funguje **System Prompt** a jak do něj napsat neprůstřelná pravidla, která model za žádných okolností neporuší.

Pokud vás finanční a kapacitní stránka AI aplikací zaujala, napište mi do fóra:

* Zkoušeli jste už někdy sledovat **v uživatelském rozhraní OpenAI nebo Claude**, kolik kreditu spotřebovaly vaše složitější dotazy?  
* Dokážete odhadnout, proč multi-agentní systémy, kde spolu diskutuje více robotů, dramaticky zvyšují spotřebu vstupních tokenů?