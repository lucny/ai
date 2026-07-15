# Rozděl a vyřeš

**Jak pomocí AI zvládat složité úlohy po částech**

![Prezentační snímek: Rozděl a vyřeš](../../assets/slides/02/05.png)

Když před umělou inteligenci postavíte obrovský a komplexní úkol zabalený do jedné jediné věty, výsledek vás pravděpodobně zklame. Model se pokusí vyřešit všechno najednou, čímž ztratí pozornost, začne si vymýšlet nebo odbude detaily. Velké jazykové modely (LLM) totiž fungují nejlépe, když mohou svou „mentální kapacitu“ soustředit na jeden malý krok za druhým.

V programování i managementu se tomu říká strategie *„Divide et impera“* (Rozděl a panuj). Pokud chcete od AI špičkový výsledek, musíte velký projekt rozložit na menší etapy a ty řešit postupně v rámci jedné konverzace.

---

**Proč jedna věta nestačí?**

Představte si, že byste lidskému stážistovi řekli: *„Napiš kompletní analýzu trhu s biopotravinami a rovnou ji naformátuj do prezentace.“* Pravděpodobně přinese povrchní dokument. Pokud ho ale povedete krok za krokem, výstup bude nesrovnatelně lepší. U AI to platí dvojnásob – postupné zadávání dramaticky snižuje riziko halucinací (vymýšlení si) a zvyšuje hloubku zpracování.

---

**Příklad: 6 etap pro dokonalý výsledek**

Místo jednoho obřího promptu rozdělte práci s AI do těchto šesti logických fází. Každý krok staví na úspěšném dokončení kroku předchozího:

1. **Analyzuj zadání**: Vložte do AI podklady, zdrojové texty nebo chaotické poznámky. Nechtějte po ní hned psát. Požádejte ji, aby data nejprve zanalyzovala, vytáhla klíčové body a potvrdila, že úkolu rozumí.
2. **Navrhni osnovu**: Jakmile má model přehled o datech, nechte ho sestavit strukturu budoucího výstupu. Tuto osnovu si prohlédněte a upravte ji. Teprve až když schválíte kostru, můžete jít dál.
3. **Vytvoř první verzi**: Řekněte modelu, aby začal psát – ale ideálně po částech (např. nejprve jen první dvě kapitoly z osnovy). Vznikne takzvaný „hrubý draft“, který obsahuje všechen důležitý obsah.
4. **Zkontroluj fakta**: Vyzvěte AI, aby se na svůj vlastní text podívala kritickým okem. Promptujte ji: *„Zkontroluj, zda v textu nejsou logické rozpory, faktické chyby nebo nepodložená tvrzení.“*
5. **Uprav styl**: Obsah už máte perfektní, teď je čas na formu. Přikažte modelu, aby text přeformátoval, upravil tón hlasu (např. na více profesionální či chytlavý), odstranil korporátní vatu nebo zkrátil rozvleklé věty.
6. **Vytvoř finální výstup**: V posledním kroku nechte AI vygenerovat čistou verzi. Požádejte o finální formátování – například o přidání odrážek, zvýraznění klíčových slov tučně nebo vygenerování tabulky pro lepší přehlednost.

---

**Praktický výstup: Rozložení komplexního úkolu na pracovní kroky**

Podívejme se, jak v praxi vypadá konverzační scénář (tzv. *Chaining prompts*), když chcete s AI napsat **odbornou případovou studii (Case Study) pro firemní web**.

Místo jednoho promptu použijete sekvenci šesti na sebe navazujících zadání:

```json
[KROK 1: ANALÝZA ZADÁNÍ]
Vkládám ti sem surové poznámky z našeho posledního úspěšného projektu s klientem XYZ. Tvým úkolem je zatím pouze text analyzovat a vypsat mi 3 hlavní přínosy (benefity), které klientovi naše řešení přineslo. Nic jiného zatím nepiš.
```

`(Počkáte na odpověď AI)`

```json
[KROK 2: NÁVRH OSNOVY]
Skvělé, ty 3 benefity sedí. Teď na základě těchto bodů navrhni podrobnou osnovu případové studie o 4 kapitolách (Úvod, Problém, Řešení, Výsledky).
```

`(Počkáte na odpověď AI, schválíte nebo upravíte osnovu)`

```json
[KROK 3: PRVNÍ VERZE]
Osnova je schválená. Nyní napiš první verzi kapitol "Úvod" a "Problém". Piš přímočaře, zaměř se na fakta z našich podkladů.
```

`(Počkáte na odpověď a následně stejným způsobem necháte dopsat zbytek)`

```json
[KROK 4: KONTROLA FAKTŮ]
Přečti si text, který jsi dosud vygeneroval. Zkontroluj, zda jsou všechny uvedené metriky a výsledky v souladu s původními poznámkami z Kroku 1. Pokud najdeš rozpor, upozorni mě na něj.
```

`(AI potvrdí správnost nebo opraví chybu)`

```json
[KROK 5: ÚPRAVA STYLU]
Text je fakticky správně. Nyní ho stylisticky uprav pro B2B publikum. Zvol profesionální, ale čtivý tón. Odstraň klišé jako "revoluční řešení" nebo "dynamický tým".
```

`(AI vrátí stylisticky vyhlazený text)`

```json
[KROK 6: FINÁLNÍ VÝSTUP]
Výborně. Naformátuj tento finální text pomocí Markdownu. Hlavní kapitoly označ jako H2, důležité statistiky a čísla dej TUČNĚ a na samotný závěr přidej sekci "Shrnutí v 5 odrážkách".
```

Tímto postupem sice strávíte u chatu o pár minut déle, ale ušetříte hodiny času, které byste jinak strávili přepisováním nepovedeného textu vygenerovaného na jeden pokus.

---

Pokud chcete, dejte mi vědět:

- Jaký **největší nebo nejsložitější úkol** aktuálně před sebou máte, se kterým by vám AI mohla pomoci?
- Chcete pro tento úkol společně **navrhnout přesný plán kroků (sekvenci promptů)** na míru?

Rád vám pomohu rozložit jakkoliv komplexní zadání do jednoduchých etap\!
