# Kdy se z chatbota stává agent

**Rozhodování, nástroje, paměť a cíl**

![Prezentační snímek: Kdy se z chatbota stává agent](../../assets/slides/09/01.png)

Sledujeme-li evoluci umělé inteligence, snadno se ztratíme v záplavě odborných pojmů. Ještě nedávno byl vrcholem technologie chatbot, se kterým jsme si mohli povídat o historii. Dnes se mluví o autonomních agentech, kteří mají změnit způsob, jakým lidstvo pracuje. Přerod z obyčejného komunikačního programu v samostatného agenta však není otázkou marketingu, ale zásadní technologickou transformací. Skutečný AI agent se rodí v momentě, kdy systém přestane být pouhým zrcadlem našich otázek a získá čtyři klíčové vlastnosti: **samostatné rozhodování, sadu externích nástrojů, dlouhodobou paměť a jasně definovaný cíl.**

## Čtyři stupně evoluce AI systémů

Abychom přesně porozuměli tomu, kde leží hranice mezi pasivní odpovědí a aktivním jednáním, porovnejme si čtyři vývojové generace AI aplikací:

- **1. Chatbot (Generátor odpovědí):** Klasický diskusní model (např. základní ChatGPT). Funguje v režimu akce–reakce. Vy položíte otázku, on na základě svých vnitřních statistických znalostí vygeneruje text. Nemá přístup k internetu, neumí pracovat s vašimi soubory a po zavření okna prohlížeče zapomene, o čem byla řeč.
- **2. Asistent s dokumenty (RAG systém):** Chatbot vylepšený o externí znalostní bázi. Dokáže [prohledat nahranou učebnici či směrnici](https://www.ibm.com/think/topics/retrieval-augmented-generation), vybrat z ní správný odstavec a na jeho základě odpovědět. Je to skvělá paměťová nadstavba, ale systém stále pouze pasivně odpovídá na to, na co se ho přímo zeptáte. Sám od sebe žádnou akci neiniciuje.
- **3. Workflow s AI krokem (Chytrá automatizace):** Pevně nalinkovaný proces (např. v Make nebo n8n), kde umělá inteligence plní jeden konkrétní úkol – například vytáhne z doručeného e-mailu jméno studenta a předá ho dál. Cesta dokumentu je rigidní, vymyslel ji programátor a AI v ní nemá žádné právo měnit směr nebo improvizovat.
- **4. Autonomní agent (Plánovač a exekutor):** Vrcholná úroveň. Agent nedostane instrukce typu „udělej krok A, pak B“. Dostane pouze cíl (*„Zkontroluj docházku a vyřeš neomluvené absence“*) a sadu nástrojů (přístup k e-mailu, databázi, kalendáři). Agent se zamyslí, sestaví si vlastní plán kroků, začne nástroje samostatně používat, a pokud narazí na chybu, sám svůj plán za běhu upraví.

---

**Praktický výstup: Klasifikace modelových systémů**

Abyste dokázali v praxi okamžitě rozpoznat, s jakým typem systému pracujete, podívejme se na klasifikaci pěti reálných školních řešení. Zjistíme, do jaké kategorie spadají a proč:

## Systém A: Generátor slohových prací

- **Popis:** Webová aplikace, kam student zadá téma (např. „Charakteristika postavy z Hamleta“) a model mu během minuty napíše pětiodstavcovou esej.
- **Klasifikace:** **1. Chatbot** ➔ Model pouze generuje text ze své hlavy na základě statistické pravděpodobnosti. Nemá žádné externí nástroje ani specifickou paměť.

## Systém B: Školní FAQ bot nad školním řádem

- **Popis:** Okénko na webu školy. Když se uchazeč zeptá: „Do kdy musím odevzdat přihlášku?“, systém prohledá nahrané PDF soubory s instrukcemi k přijímacímu řízení a vypíše přesné datum i s citací strany.
- **Klasifikace:** **2. Asistent s dokumenty (RAG)** ➔ Systém úspěšně propojuje dotaz s externí databází znalostí, ale jeho role končí zobrazením textu. Nedokáže přihlášku reálně podat nebo zpracovat.

## Systém C: Automatický opravář testů z Google Forms

- **Popis:** Jakmile student odešle kvíz, automatizační skript pošle jeho textové odpovědi do AI. Model zkontroluje gramatiku, přidělí body, zapíše výsledek do tabulky a odešle studentovi e-mail se známkou.
- **Klasifikace:** **3. Workflow s AI krokem** ➔ Celý proces je pevně naprogramován od začátku do konce. AI zde funguje pouze jako pokročilý procesor (hodnotitel textu) uvnitř neměnné digitální tovární linky.

## Systém D: Autonomní suplující rozvrhář

- **Popis:** Ráno v 7:00 systém zjistí, že onemocněli tři učitelé. AI dostane cíl: „Zajisti suplování pro dnešní den s ohledem na aprobaci učitelů a volné učebny.“ Model se podívá do rozvrhu, zjistí volné kapacity, osloví dostupné učitele přes interní chat, počká na jejich reakci, upraví rozvrh v systému Bakaláři a rozešle notifikace studentům.
- **Klasifikace:** **4. Autonomní agent** ➔ Systém dostal pouze cíl a volnost v rozhodování. Sám kombinuje různé nástroje (čtení rozvrhu, posílání zpráv, zápis do databáze) a operuje v autonomní smyčce, dokud úkol kompletně nevyřeší.

---

V příštím výukovém článku se detailně podíváme na **bezpečnostní rizika agentních systémů** a vysvětlíme si, proč může autonomní agent omylem zacyklit sám sebe a vyčerpat váš finanční kredit za API během několika minut.

Pokud vás svět autonomních agentů láká, napište mi:

- Kterou z **čtyř klíčových vlastností agenta** (rozhodování, nástroje, paměť, cíl) považujete za nejsložitější na naprogramování?
- Chtěli byste si v příští hodině ukázat **jednoduchého agenta přímo v akci**, abychom viděli, jak si v reálném čase píše „myšlenkový deník“ při řešení úkolu?
