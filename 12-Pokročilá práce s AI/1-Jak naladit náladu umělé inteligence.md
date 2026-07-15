## **Jak naladit náladu umělé inteligence**

## **Podtitul: Parametr Temperature a horká hlava generativních modelů**

Když zadáte umělé inteligenci úkol, aby vám napsala básničku, a hned v zápětí ji požádáte o napsání kódu v Pythonu, model pokaždé přepne do úplně jiného režimu uvažování. Při generování textu AI nepřemýšlí jako člověk, ale bleskově přepočítává pravděpodobnostní tabulky slov. Vy jako vývojáři máte v rukou jeden klíčový ovládací prvek, kterým můžete určit, jak moc bude model při výběru slov riskovat. Tímto magickým knoflíkem v konfiguraci API je parametr **Temperature** (Teplota).

## ---

**Co je to parametr Temperature?**

Představte si, že AI model zrovna doplňuje větu: *„Na obloze svítí jasné...“* a jeho vnitřní statistika mu vygeneruje tuto tabulku pravděpodobností pro další slovo (token):

1. **slunce** (pravděpodobnost 85 %)  
2. **měsíc** (pravděpodobnost 12 %)  
3. **hvězdy** (pravděpodobnost 2.9 %)  
4. **traktor** (pravděpodobnost 0.1 %)

A právě v tento moment vstupuje do hry nastavení Teploty:

* **Nízká teplota (blízká 0):** Model se chová jako přísný, chladný matematik. Vždy nekompromisně vybere tu nejvyšší pravděpodobnost (v našem případě slovo *slunce*). Pokud mu položíte stejný dotaz desetkrát za sebou, dostanete desetkrát navlas stejnou odpověď.  
* **Vysoká teplota (blízká 1 nebo vyšší):** Model začne „horečnatě riskovat“. Do hry se pustí náhoda. Systém schválně občas sáhne po méně pravděpodobných slovech (např. *měsíc* nebo dokonce *hvězdy*). Odpovědi budou pokaždé jiné, kreativnější, barvitější, ale také náchylnější k \[halucinacím a výmyslům\].

## ---

**Jakou hodnotu zvolit? (Škála Teploty)**

Teplota se standardně nastavuje v rozmezí **od 0 do 2** (u starších modelů od 0 do 1), přičemž výchozí (defaultní) nastavení bývá kolem hodnoty 0.7.

* **Teplota 0.0 až 0.2 (Přísně logická / Deterministická):** Ideální pro programování, matematické výpočty, analýzu dat a \[RAG systémy nad školním řádem\]. Chceme stoprocentní přesnost a nulovou kreativitu.  
* **Teplota 0.5 až 0.7 (Vyvážená / Profesionální):** Nejlepší pro běžné psaní e-mailů, shrnutí článků nebo strukturované odpovědi. Text má pěknou lidskou stylistiku, ale stále se drží faktů.  
* **Teplota 1.0 až 1.5 (Kreativní / Neotřelá):** Perfektní pro brainstorming, vymýšlení zápletek do příběhů, generování marketingových sloganů nebo psaní básniček.  
* **Teplota 1.5 a více (Chaos / Šum):** Model riskuje natolik, že začne míchat slova bez logického smyslu. Text často nedává smysl a AI začne vymýšlet nová, neexistující slova.

## ---

**Praktická ukázka: Jak to zapsat v kódu?**

Když vyvíjíte vlastní AI aplikaci a voláte modely přes API (například od OpenAI nebo Anthropic), parametr temperature vkládáte přímo do konfiguračního balíčku (JSON požadavku) \[📦\].

## **Příklad v Pythonu (pro OpenAI API):**

`import os`  
`from openai import OpenAI`

*`# Inicializace klienta`*  
`client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))`

`response = client.chat.completions.create(`  
    `model="gpt-4o",`  
    `messages=[`  
        `{"role": "system", "content": "Jsi programátorský parťák. Piš pouze čistý kód bez keců."},`  
        `{"role": "user", "content": "Napiš funkci v Pythonu na výpočet faktoriálu."}`  
    `],`  
    `# --- ZDE NASTAVUJEME TEPLOTU ---`  
    `temperature=0.0  # Chceme matematicky přesný kód, žádnou kreativitu`  
`)`

`print(response.choices[0].message.content)`

## **Příklad v Node.js / JavaScriptu:**

`import OpenAI from "openai";`  
`const openai = new OpenAI();`

`async function main() {`  
  `const completion = await openai.chat.completions.create({`  
    `model: "gpt-4o",`  
    `messages: [`  
      `{ role: "system", content: "Jsi kreativní spisovatel fantasy románů." },`  
      `{ role: "user", content: "Vymysli tři neotřelá jména pro magický meč." }`  
    `],`  
    `// --- ZDE NASTAVUJEME TEPLOTU ---`  
    `temperature: 1.2 // Chceme originální, divoká a magická jména`  
  `});`

  `console.log(completion.choices[0].message.content);`  
`}`  
`main();`

## ---

**Kde si to vyzkoušet bez psaní kódu?**

Pokud si chcete vliv teploty osahat hned teď a nechce se vám psát skript, navštivte takzvaný **AI Playground** (vývojářské hřiště), které nabízí většina poskytovatelů:

* [OpenAI Platform Playground](https://platform.openai.com/playground)  
* [Anthropic Console](https://console.anthropic.com/)

V pravém bočním panelu těchto nástrojů najdete posuvník s nápisem **Temperature**. Zkus tam zadat stejný kreativní prompt (např. *„Napiš básničku o informatice“*) s teplotou nastavenou na 0.0 a poté na 1.5 a sleduj ten obrovský rozdíl v dynamice slov\!

---

V příštím výukovém článku se podíváme na dalšího sourozence teploty – parametr **Top\_P** (tzv. nucleus sampling), kterým můžeme pravděpodobnostní tabulku slov ořezávat ještě rafinovaněji.

Pokud vás ladění parametrů modelů baví, dejte mi vědět v našem fóru:

* Zkoušíte si hrát s nastavením API pro **vlastní projekt**, nebo vás to zajímá z pohledu **optimalizace promptů**?  
* Chcete v příští hodině ukázat, jak vysoká teplota dokáže kompletně rozbít \[strukturovaný JSON formát odpovědi\], se kterým pak automatizační skripty nedokážou pracovat?