# Jak AI hledá význam, i když nezná přesná slova

**Embeddingy a vektorové vyhledávání**

![Prezentační snímek: Jak AI hledá význam, i když nezná přesná slova](../../assets/slides/07/02.png)

Když do klasického vyhledávače zadáte frázi „bolest hlavy“, systém projde databázi a ukáže vám články, které obsahují přesně tato dvě slova. Pokud ale autor napsal text o „migréně“ nebo „cefaleji“, tradiční vyhledávač jej mine. Umělá inteligence na to jde jinak. Dokáže najít správnou odpověď, i když uživatel a autor textu použili úplně odlišné výrazy. AI totiž nehledá písmena, ale matematicky analyzuje samotný smysl sdělení. Pro tento účel si vytváří neviditelnou, gigantickou mapu lidského vědění. [1, 2, 3, 4, 5]

## Vesmírná mapa lidských významů

Představte si obrovskou mapu, na které neleží města, ale myšlenky, slova a celé věty. Platí zde jediné pravidlo: **texty s podobným významem leží na mapě blízko sebe**, zatímco odlišné koncepty jsou daleko. Slova „pes“ a „štěně“ budou sousedé. Slovo „lednička“ najdete na úplně jiném světadílu. Aby AI mohla s touto mapou pracovat, převádí lidský jazyk do řeči čísel pomocí pěti klíčových konceptů: [5, 6, 7, 8, 9]

- **Embedding:** Proces a výsledek překladu lidského textu do matematického kódu. Speciální AI model vezme slovo nebo odstavec a vygeneruje z něj unikátní digitální otisk, který nese jeho sémantický význam. [6, 8, 9, 10, 11]
- **Vektor:** Samotná souřadnice na mapě významů. V praxi to není dvojice čísel jako GPS, ale dlouhá řada stovek nebo tisíců desetinných čísel (např. vícerozměrný bod). Tato čísla přesně popisují vlastnosti daného konceptu. [2, 5, 6, 9]
- **Podobnost (Similarity):** Matematické měření vzdálenosti mezi dvěma body. Když systém porovnává dva vektory, počítá úhel nebo vzdálenost mezi nimi. Čím blíž u sebe body leží, tím vyšší je významová podobnost. [6, 9, 11, 12]
- **Sémantické vyhledávání:** Hledání založené na pochopení kontextu a záměru uživatele. Uživatel zadá dotaz, systém jej bleskově promění na vektor a v mapě najde nejbližší okolní texty, které situaci popisují, bez ohledu na konkrétní slova. [1, 2, 4, 13]
- **Vektorová databáze:** Specializované digitální skladiště. Klasické databáze ukládají tabulky a texty, vektorová databáze uchovává miliony těchto číselných souřadnic. Umožňuje AI v milisekundách prohledávat obrovské znalostní báze. [8, 14]

---

**Praktický výstup: Porovnání vyhledávání**

Abyste přesně viděli rozdíl v praxi, porovnejme chování obou systémů při zpracování tří různých firemních či školních dotazů: [2, 3]

| Zadaný dotaz uživatele | Klíčové vyhledávání (Lexikální) | Sémantické vyhledávání (AI / Vektory) |
| :---- | :---- | :---- |
| *„Jak ukončit odběr novinek?“* | **Selže**, pokud dokument nese název „Zrušení registrace newsletteru“. Hledá pouze slovo „odběr“. | **Uspěje**. Chápe, že „ukončit odběr“ a „zrušit registraci“ vyjadřují stejný záměr. |
| *„Hledám recept na rychlou večeři“* | Najde pouze články obsahující přesnou frázi „rychlá večeře“. | Nabídne recepty s popisky „příprava do 15 minut“, „snadný teplý pokrm“ nebo „rychlá rychlovka“. |
| *„Postup při ztrátě studentského průkazu“* | **Nenajde nic**, pokud je směrnice pojmenovaná „Zásady při odcizení či poškození ISIC karty“. | **Najde správný dokument**. Propojí význam slov „studentský průkaz“ s „ISIC“ a „ztráta“ s „odcizení“. |

Tento posun od slov k významům je hlavním důvodem, proč jsou moderní AI asistenti schopni odpovídat lidsky a flexibilně. [3, 11]

---

V příštím článku opustíme teorii a podíváme se na **praktické programování**, kde si ukážeme, jak si vytvořit vlastní jednoduchý vyhledávač v Pythonu s využitím bezplatných embedding modelů. [11]

Pokud vás fungování vektorové paměti zaujalo, napište mi:

- Zkoušeli jste už v praxi vyhledávač, který vás **nepochopil kvůli jednomu slovu**, a museli jste dotaz složitě přepisovat?
- Chtěli byste v příští hodině vidět **vizualizaci takové 3D mapy významů** na reálných příkladech slov? [5]

## Použité zdroje informací

[1] [https://www.intersystems.com](https://www.intersystems.com/cz/resources/co-je-vektorove-vyhledavani-vse-co-potrebujete-vedet/)
[2] [https://podstavec.cz](https://podstavec.cz/blog/vyhledavani-vektory-2026/)
[3] [https://www.krcmic.cz](https://www.krcmic.cz/embedding/)
[4] [https://www.intersystems.com](https://www.intersystems.com/cz/resources/co-je-vektorove-vyhledavani-vse-co-potrebujete-vedet/)
[5] [https://www.amicited.com](https://www.amicited.com/cs/glossary/embedding-ai/)
[6] [https://eskom.ai](https://eskom.ai/cs/slownik-ai/embedding/)
[7] [https://www.tritonit.cz](https://www.tritonit.cz/vektorove-databaze-v-ai-co-to-jsou-vektorove-databaze-a-proc-jsou-tak-efektivni/)
[8] [https://learn.microsoft.com](https://learn.microsoft.com/cs-cz/dotnet/ai/conceptual/embeddings)
[9] [https://www.krcmic.cz](https://www.krcmic.cz/embedding/)
[10] [https://www.reddit.com](https://www.reddit.com/r/LocalLLaMA/comments/1csenlc/what_is_an_embedding_model_and_how_is_it/?tl=cs)
[11] [https://core.cz](https://core.cz/know-how/ai-embeddings/)
[12] [https://www.michalrost.cz](https://www.michalrost.cz/co-jsou-vektorove-databaze-a-proc-jsou-vhodne-pro-ai)
[13] [https://svaton.cz](https://svaton.cz/slovnik/vektorove-vyhledavani/)
[14] [https://www.tritonit.cz](https://www.tritonit.cz/vektorove-databaze-v-ai-co-to-jsou-vektorove-databaze-a-proc-jsou-tak-efektivni/)
