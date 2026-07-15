## **Vlastní mozek nad PDF soubory**

## **Podtitul: Stavíme funkční RAG asistent v Pythonu**

V minulém článku jsme se naučili, jak z AI dostat dokonale strukturovaný JSON pomocí knihovny Pydantic. Dnes se posuneme k jednomu z nejžádanějších témat současného vývoje: jak naučit umělou inteligenci pracovat s vašimi vlastními rozsáhlými PDF dokumenty.

Když se pokusíte do chatovacího okna vložit celou dvousetstránkovou učebnici nebo školní řád, narazíte na tvrdé limity kontextového okna (pracovního stolu modelu). Text buď vůbec neprojde, nebo model ztratí nit a vyhledávání bude neuvěřitelně drahé a pomalé. Řešením je architektura **RAG** (*Retrieval-Augmented Generation*), kterou jsme si představili v teoretických lekcích. Dnes si tento systém kompletně naprogramujeme v Pythonu.

## ---

**Jak náš RAG asistent funguje uvnitř?**

Místo posílání celého PDF souboru s každým dotazem rozdělíme proces do tří fází:

1. **Rozřezání textu (Chunking):** Soubor PDF načteme a mechanicky ho nasekáme na menší, logické kousky (např. odstavce po 500 znacích) \[📦\].  
2. **Vyhledání kontextu (Retrieval):** Když uživatel položí otázku, prohledáme tyto kousky a pomocí jednoduchého skórování klíčových slov vybereme pouze ty 2–3 odstavce, které na dotaz přímo odpovídají.  
3. **Finální generování (Generation):** Tyto vybrané odstavce přibalíme k dotazu a pošleme je do modelu gpt-4o. Model tak má před sebou vždy jen ty informace, které zrovna potřebuje. Jeho pracovní stůl zůstane čistý \[📦\].

## ---

**Praktický výstup: Hotový RAG skript v Pythonu**

Pro tento ukázkový skript nebudeme potřebovat složité externí vektorové databáze. Vystačíme si s čistým Pythonem a knihovnou pypdf pro čtení PDF dokumentů \[📦\].

## **Příprava prostředí (Terminál):**

Nainstalujte si knihovny pro komunikaci s OpenAI a pro čtení PDF \[📦\]:

`pip install openai pypdf`

## **Zdrojový kód (rag\_pdf\_asistent.py):**

`import os`  
`from pypdf import PdfReader`  
`from openai import OpenAI`

*`# 1. Inicializace OpenAI klienta`*  
`client = OpenAI()`

`def nacti_a_rozkouskuj_pdf(cesta_k_pdf, velikost_chunku=600, prekryv=100):`  
    `"""Načte PDF a rozseká text na menší kousky (chunky) s překryvem."""`  
    `reader = PdfReader(cesta_k_pdf)`  
    `cely_text = ""`  
      
    `# Spojíme text ze všech stránek do jednoho řetězce`  
    `for page in reader.pages:`  
        `text_stranky = page.extract_text()`  
        `if text_stranky:`  
            `cely_text += text_stranky + "\n"`  
              
    `# Rozsekáme text na chunky podle zadané délky a překryvu`  
    `chunky = []`  
    `start = 0`  
    `while start < len(cely_text):`  
        `konec = start + velikost_chunku`  
        `chunky.append(cely_text[start:konec])`  
        `start += (velikost_chunku - prekryv)`  
          
    `return chunky`

`def najdi_nejlepsi_kontext(dotaz, chunky, top_k=2):`  
    `"""Jednoduchý vyhledávač: vybere chunky, které obsahují nejvíce slov z dotazu."""`  
    `slova_dotazu = set(dotaz.lower().split())`  
    `skore_chunku = []`  
      
    `for chunk in chunky:`  
        `slova_chunku = chunk.lower()`  
        `# Spočítáme, kolik slov z dotazu se nachází v tomto chunku`  
        `shoda = sum(1 for slovo in slova_dotazu if slovo in slova_chunku)`  
        `skore_chunku.append((shoda, chunk))`  
          
    `# Seřadíme podle shody sestupně a vybereme TOP K kousků`  
    `skore_chunku.sort(key=lambda x: x[0], reverse=True)`  
    `nejlepsi_chunky = [item[1] for item in skore_chunku[:top_k]]`  
      
    `return "\n--- NOVÝ BLOK DAT ---\n".join(nejlepsi_chunky)`

*`# --- HLAVNÍ BĚH PROGRAMU ---`*

*`# Předpokládejme, že máte v adresáři soubor "skolni_rad.pdf"`*  
`CESTA_PDF = "skolni_rad.pdf"`  
`DOTAZ_UZIVATELE = "Jaké sankce mi hrozí za opakované pozdní příchody?"`

`if not os.path.exists(CESTA_PDF):`  
    `print(f"⚠️ Chyba: Pro spuštění skriptu vytvořte v adresáři soubor '{CESTA_PDF}'!")`  
`else:`  
    `print("1. Čtu a porcuji PDF dokument...")`  
    `vsechny_odstavce = nacti_a_rozkouskuj_pdf(CESTA_PDF)`  
    `print(f"   Vytvořeno {len(vsechny_odstavce)} kousků textu.")`

    `print(f"2. Vyhledávám podklady pro dotaz: '{DOTAZ_UZIVATELE}'...")`  
    `relevantni_podklady = najdi_nejlepsi_kontext(DOTAZ_UZIVATELE, vsechny_odstavce)`

    `print("3. Posílám dotaz s vybraným kontextem do gpt-4o...")`  
      
    `# Sestavíme prompt obohacený o nalezená data`  
    `response = client.chat.completions.create(`  
        `model="gpt-4o",`  
        `messages=[`  
            `{`  
                `"role": "system",`   
                `"content": (`  
                    `"Jsi školní asistent. Odpovídej výhradně na základě přiložených podkladů. "`  
                    `"Pokud v podkladech odpověď není, řekni, že to nevíš a nevymýšlej si."`  
                `)`  
            `},`  
            `{`  
                `"role": "user",`   
                `"content": f"PODKLADY Z DOKUMENTU:\n{relevantni_podklady}\n\nOTÁZKA: {DOTAZ_UZIVATELE}"`  
            `}`  
        `],`  
        `temperature=0.0 # Nulová teplota zabrání vymýšlení odpovědí mimo podklady`  
    `)`

    `print("\n--- ODPOVĚĎ ASISTENTA PODLE PDF ---")`  
    `print(response.choices.message.content)`

## ---

**Inženýrské zhodnocení skriptu**

Proč je tento kód bezpečný pro paměť vašeho programu?

* **Ochrana RAM:** Soubor PDF se po načtení v paměti naseká na pole textových řetězců. Do cloudu OpenAI pak neputují megabajty dat, ale pouze několik stovek znaků vybraného textu.  
* **Přísné ukotvení (Grounding):** Díky kombinaci temperature=0.0 a přísného System Promptu model poslušně odmítne odpovědět, pokud v textu odpověď nenajde. Tím jsme radikálně omezili riziko halucinací.

---

V příštím výukovém článku se podíváme na to, jak tento princip posunout na profesionální úroveň pomocí **Vektorových embeddingů**, které namísto prostého počítání slov dokážou hledat v PDF dokumentech skutečný sémantický význam myšlenek \[📦\].

Pokud vás naprogramování prvního RAG systému v Pythonu zaujalo, napište mi do fóra:

* Podařilo se vám skript spustit s vaším vlastním PDF souborem?  
* Jaký **typ školního dokumentu** (např. vnitřní klasifikační řád, skripta z fyziky, maturitní témata) byste chtěli nechat robota takto prohledávat?

Blesková zpětná vazba pro ladění další lekce:

* Vyhovovala vám jednoduchá vyhledávací funkce (hledání slov) v Pythonu?  
* Chcete v příštím článku o embeddingách vidět: