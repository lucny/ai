## **Jak ořezat slova s chirurgickou přesností**

## **Podtitul: Co je parametr Top\_P a jak funguje Nucleus Sampling**

V minulém článku o parametru Temperature (Teplota) jsme si ukázali, jak můžeme umělé inteligenci nařídit, aby buď chladně kalkulovala, nebo horečnatě riskovala. Teplota funguje tak, že mění váhu (ostrost) celé pravděpodobnostní tabulky slov. Dnes se podíváme na jejího nejbližšího sourozence – parametr **Top\_P**, kterému se v počítačové vědě říká *Nucleus Sampling* (jádrové vzorkování). Zatímco Teplota mění náladu modelu, Top\_P funguje jako nekompromisní cenzor, který z tabulky slov s chirurgickou přesností odřízne vše, co zavání přílišným rizikem.

## ---

**Princip parametru Top\_P**

Představme si opět situaci, kdy model doplňuje větu: *„Na obloze svítí jasné...“*. Jeho vnitřní síť vygeneruje dlouhý seznam možných slov, kde každé má svou matematickou pravděpodobnost. Seřadíme si je od nejčastějšího po nejméně pravděpodobné:

1. **slunce** (pravděpodobnost 70 % / 0.70)  
2. **měsíc** (pravděpodobnost 15 % / 0.15)  
3. **hvězdy** (pravděpodobnost 10 % / 0.10)  
4. **světlo** (pravděpodobnost 4 % / 0.04)  
5. **traktor** (pravděpodobnost 1 % / 0.01)

Parametr Top\_P určuje, **jak velký kumulativní (vzájemně sečtený) podíl pravděpodobnosti** smí model vzít vůbec v potaz. AI začne sčítat procenta od prvního místa směrem dolů a jakmile dosáhne vámi nastaveného limitu, zbytek tabulky okamžitě vyhodí do koše.

* **Top\_P \= 1.0 (Výchozí stav):** Model bere v úvahu celých 100 % tabulky. Může vybrat cokoliv, klidně i ten jedno-procentní *traktor*, pokud má zrovna vysokou Teplotu.  
* **Top\_P \= 0.85:** AI začne sčítat: *slunce* (70 %) \+ *měsíc* (15 %) \= přesně 85 %. Limit byl dosažen. Slova *hvězdy*, *světlo* a *traktor* jsou okamžitě smazána z vesmíru. Model smí vybírat **pouze** mezi sluncem a měsícem.  
* **Top\_P \= 0.70:** Model se podívá na první slovo *slunce* (70 %). Limit je okamžitě vyčerpán. Všechna ostatní slova jsou smazána. Model nemá na výběr a musí zvolit slovo *slunce*. Chová se zcela deterministicky.

## ---

**Teplota vs. Top\_P: Jaký je v tom rozdíl?**

Pro začátečníky je snadné si tyto dva pojmy splést, protože oba ovlivňují kreativitu textu. Používají ale úplně jinou mechaniku:

* **Teplota (Temperature):** Ovlivňuje **všechna** slova v tabulce. Vysoká teplota způsobí, že i absurdní slova dostanou o něco vyšší šanci na výhru. Je to jako zvětšit chaos v celém osudí s losy.  
* **Top\_P:** Nemění šance jednotlivých slov, ale **fyzicky zmenšuje velikost osudí**. Říká: „Losuj si jakkoliv divoce, ale smíš losovat jen z těchto top tří nejlepších možností.“

⚠️ **Zlaté inženýrské pravidlo:** Nikdy neměňte oba parametry najednou. Pokud ladíte temperature, nechte top\_p na hodnotě 1.0. Pokud chcete ořezávat pomocí top\_p, nechte temperature na hodnotě 1.0 (případně 0.7). Kombinace obou vede k nepředvídatelnému chování modelu.

## ---

**Praktický výstup: Jak nastavit Top\_P v API?**

Stejně jako u teploty, i Top\_P vkládáme do konfiguračního balíčku při volání API. Hodnota se vyjadřuje jako desetinné číslo od 0.0 do 1.0.

## **Příklad v Pythonu (pro OpenAI / Anthropic API):**

`import os`  
`from openai import OpenAI`

`client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))`

`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi přísný historický korektor. Piš pouze ověřená fakta."},`  
        `{"role": "user", "content": "Popiš jedním odstavcem příčiny třicetileté války."}`  
    `],`  
    `# --- LADÍME PARAMETR TOP_P ---`  
    `temperature=1.0,  # Necháme standardní dynamiku slov`  
    `top_p=0.4         # Ale model smí vybírat jen z TOP 40 % nejpravděpodobnějších slov. Nulové riziko výmyslů.`  
`)`

`print(response.choices.message.content)`

---

V příštím výukovém bloku opustíme vnitřní konfiguraci API a podíváme se na to, jak **zabránit AI v opakování stejných slov dokola** pomocí parametrů **Presence Penalty** a **Frequency Penalty**.

Pokud vás matematické ořezávání slov zaujalo, napište mi do fóra:

* Dokážete odhadnout, proč je pro \[RAG asistenty, kteří odpovídají podle školního řádu\], bezpečnější nastavit nízké top\_p (např. 0.2)?  
* Chcete si v příští lekci prakticky ukázat, jak tyto parametry nastavit vizuálně v open-source platformách typu **n8n** nebo **Flowise**?