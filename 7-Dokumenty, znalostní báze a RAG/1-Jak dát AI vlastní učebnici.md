## **Jak dát AI vlastní učebnici**

## **Podtitul: Úvod do RAG bez složité matematiky**

Když se velkému jazykovému modelu zeptáte na složitou otázku z kvantové fyziky, odpoví vám s naprostou jistotou. Jakmile se ho však zeptáte, jaké sankce hrozí studentům za pozdní příchod podle vašeho konkrétního školního řádu, AI buď upřímně přizná, že to neví, nebo si začne vymýšlet pravidla z úplně jiné školy. Jazykové modely jsou sice geniální textoví architekti, ale nemají přístup k vašim soukromým souborům. Abychom jim tuto paměť dodali, nemusíme je složitě přetrénovávat. Využívá se k tomu převratná technologie s názvem **RAG** (*Retrieval-Augmented Generation*), což v překladu znamená generování textu rozšířené o vyhledávání. Představte si to jako situaci, kdy AI při testu dovolíte otevřít konkrétní učebnici na správné stránce. \[1, 2, 3, 4, 5\]

## **RAG ve třech jednoduchých krocích**

Celé kouzlo RAG architektury se obejde bez složité matematiky. Když položíte dotaz, systém na pozadí provede bleskovou akci rozdělenou do tří základních fází: \[6\]

1. **Najdi vhodnou část dokumentu (Retrieval):** Vaše nahraná učebnice nebo interní směrnice se v systému nejprve rozkouskují na menší odstavce. Jakmile zadáte otázku (např. *„Můžu o přestávce opustit budovu školy?“*), chytrý vyhledávač okamžitě pročeše tyto odstavce a najde ty, které mají k vaší otázce nejblíže významem, nikoli jen klíčovými slovy. \[7, 8, 9\]  
2. **Přilož ji k otázce (Augmentation):** Systém vezme váš původní dotaz a pod něj natvrdo „přilepí“ textové úryvky, které před malou chvílí vyhledal z dokumentu. Vznikne tak jeden velký, bohatě zásobený prompt plný kontextu. \[10, 11\]  
3. **Vytvoř odpověď (Generation):** Tento obohacený prompt doputuje do samotného jazykového modelu (LLM). Umělá inteligence dostane jasný povel: *„Zde je otázka uživatele a pod ní jsou přesná data z dokumentu. Odpověz výhradně na základě přiloženého textu a nic jiného si nevymýšlej.“* AI pak pouze stylisticky uhladí odpověď. \[7, 9\]

## ---

**Praktický výstup: Návrh asistenta nad školním řádem**

Pojďme si ukázat, jak by takový RAG asistent fungoval v praxi nad reálným školním řádem střední školy. Níže je popsán modelový proces zpracování jednoho specifického studentského dotazu.

## **Vstupní data (Učebnice / Dokument v paměti systému)**

Představme si, že v interní databázi školního řádu máme schované tyto dva odstavce ze sta různých stránek: \[1, 8\]

* **Odstavec \#42:** *„Studenti jsou povinni nosit v prostorách školy čistou domácí obuv. V případě opakovaného porušení (3x a více) může třídní učitel udělit napomenutí třídního učitele.“*  
* **Odstavec \#89:** *„Opuštění budovy školy během vyučování nebo v průběhu velkých přestávek je z bezpečnostních důvodů přísně zakázáno bez písemného souhlasu zákonného zástupce nebo pedagogického dozoru.“*

## **Ukázka průběhu RAG systému v reálném čase**

* **Krok 1: Otázka studenta***„Co mi hrozí, když si zapomenu přezůvky a nachytá mě učitel?“*  
* **Krok 2: Akce vyhledávače (Retrieval)**  
  Systém prozkoumá sémantickou podstatu otázky (řeší se tam „přezůvky“, „nachytání“ a „trest“). Ze všech stovek stránek školního řádu vyhodnotí jako nejrelevantnější **Odstavec \#42**. Odstavec \#89 o opuštění budovy zcela ignoruje, protože s přezouváním nijak nesouvisí. \[7, 9\]  
* **Krok 3: Sestavení skrytého promptu (Augmentation)**  
  RAG systém automaticky vygeneruje pro AI model toto interní zadání, které uživatel nevidí:*„Jsi školní asistent. Odpověz studentovi na otázku: 'Co mi hrozí, když si zapomenu přezůvky a nachytá mě učitel?'. Použij k tomu výhradně tento ověřený výňatek ze školního řádu: (Studenti jsou povinni nosit v prostorách školy čistou domácí obuv. V případě opakovaného porušení (3x a více) může třídní učitel udělit napomenutí třídního učitele.). Pokud v textu odpověď není, řekni, že to nevíš.“*\[10\]  
* **Krok 4: Finální odpověď modelu (Generation)**  
  AI zpracuje data a vypíše studentovi srozumitelnou a pravdivou informaci:*„Ahoj\! Pokud přezůvky zapomeneš jednorázově, školní řád přímý trest nedefinuje. Pokud by se to ale opakovalo třikrát nebo vícekrát, třídní učitel ti za to může udělit oficiální napomenutí.“*\[9\]

Díky tomuto postupu máte stoprocentní jistotu, že robot neodpověděl podle pravidel jiné školy, ale držel se striktně textu, který jste mu sami předhodili. \[3, 12\]

---

V příštím výukovém článku se podíváme na to, co jsou to **vektorové databáze** a jak v nich počítače dokážou bleskově porovnávat významy slov pomocí čísel. \[6, 7\]

Pokud vás možnost dát AI vlastní vědomosti zajímá, napište mi:

* Jaký **konkrétní dokument nebo učebnici** (např. sbírku příkladů z matematiky, stanovy sportovního klubu, pravidla českého pravopisu) byste si chtěli do vlastního asistenta nahrát?  
* Věděli jste, že mnoho moderních nástrojů (jako jsou **Custom GPTs** nebo pracovní prostory v Claude) už mají tento RAG systém zabudovaný a stačí do nich jen nahrát PDF soubor? \[1, 13\]

\[1\] [https://medium.com](https://medium.com/@dminhk/retrieval-augmented-generation-rag-explained-b1dd89979681)  
\[2\] [https://blog.headers.cz](https://blog.headers.cz/blog/rag-klic-k-presnejsi-komunikaci-s-ai)  
\[3\] [https://apertia.ai](https://apertia.ai/blog/co-je-rag-vysvetleni)  
\[4\] [https://www.geeksforgeeks.org](https://www.geeksforgeeks.org/nlp/what-is-retrieval-augmented-generation-rag/)  
\[5\] [https://azure.microsoft.com](https://azure.microsoft.com/cs-cz/resources/cloud-computing-dictionary/what-is-retrieval-augmented-generation-rag)  
\[6\] [https://www.youtube.com](https://www.youtube.com/watch?v=_HQ2H_0Ayy0)  
\[7\] [https://www.meilisearch.com](https://www.meilisearch.com/blog/rag-types)  
\[8\] [https://sider.ai](https://sider.ai/cs/blog/other/what-is-ai-rag-a-clear-no-fluff-guide-to-retrieval-augmented-generation)  
\[9\] [https://cs.wikipedia.org](https://cs.wikipedia.org/wiki/Retrieval-augmented_generation)  
\[10\] [https://www.pinecone.io](https://www.pinecone.io/learn/retrieval-augmented-generation/)  
\[11\] [https://www.databricks.com](https://www.databricks.com/blog/what-is-retrieval-augmented-generation)  
\[12\] [https://www.pavelszabo.cz](https://www.pavelszabo.cz/co-je-rag/)  
\[13\] [https://aws.amazon.com](https://aws.amazon.com/what-is/retrieval-augmented-generation/)