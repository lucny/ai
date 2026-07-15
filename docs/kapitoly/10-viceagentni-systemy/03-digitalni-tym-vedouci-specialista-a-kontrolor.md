# Digitální tým: vedoucí, specialista a kontrolor

**Nejčastější architektury víceagentních systémů**

![Prezentační snímek: Digitální tým: vedoucí, specialista a kontrolor](../../assets/slides/10/03.png)

Když v multi-agentních systémech (MAS) propojíte více AI modelů dohromady, musíte jim dát jasný řád. Pustit několik autonomních agentů do jednoho sdíleného chatu bez pravidel je recept na digitální chaos – začnou mluvit jeden přes druhého, cyklit se a plýtvat drahými tokeny. Stejně jako v lidské firmě, i ve světě AI musíte nejprve navrhnout organizační strukturu. Způsob, jakým spolu agenti komunikují, komu reportují a jak si předávají data, definují takzvané **multi-agentní architektury**. Správná volba této struktury rozhoduje o tom, zda systém úkol vyřeší s chirurgickou přesností, nebo zcela selže.

## Šest základních struktur pro AI týmy

V závislosti na složitosti úkolu a potřebě kontroly volí softwaroví architekti jednu ze šesti osvědčených komunikačních schémat:

- **Sekvenční řetězec (Sequential Chain):** Nejjednodušší lineární model (pás v továrně). Agent 1 zpracuje surová data a předá výsledek Agentovi 2. Ten na něj naváže a předá ho Agentovi 3. Nedochází zde k žádné diskusi, proces teče striktně jedním směrem.
- **Router (Směrovač):** Architektura postavená na inteligentním třídění. Na vstupu stojí Agent-router, který zanalyzuje dotaz uživatele a jako dispečer ho přepošle pouze jednomu konkrétnímu specialistovi (např. dotaz na kód pošle Vývojáři, dotaz na text Copywriterovi). Ostatní agenti v tu chvíli odpočívají.
- **Vedoucí se specialisty (Hub-and-Spoke / Orchestrator):** Centrálně řízený tým. Uprostřed sedí Agent-manažer (Hub), který jako jediný mluví s uživatelem. Manažer úkol rozseká na podúlohy, zadá je specializovaným agentům (Spokes), přebere od nich výsledky, složí je dohromady a vytvoří finální odpověď. Specialisté spolu navzájem mluvit nesmí.
- **Tvůrce a kritik (Actor-Critic):** Nejsilnější architektura pro zajištění kvality. Jeden agent (Tvůrce) vygeneruje řešení (např. napíše kód nebo esej). Druhý agent (Kritik) výstup nekompromisně oponuje, hledá chyby a vrací ho Tvůrci k přepracování s přesnými pokyny. Tento cyklus běží tak dlouho, dokud není Kritik stoprocentně spokojen.
- **Hierarchický tým (Hierarchical Team):** Struktura pro obří projekty napodobující korporaci. Vrchní ředitel komunikuje s manažery sub-týmů. Každý manažer má pod sebou vlastní síť specialistů a nástrojů. Informace se agregují směrem nahoru, což dramaticky šetří kontextové okno vrchních modelů.
- **Paralelní výzkumní agenti (Broadcast / Parallel Search):** Architektura pro hromadný sběr dat. Jeden dotaz se rozešle deseti agentům současně. Každý z nich prohledává jinou část internetu nebo databáze. Výsledky se následně vtečou do jednoho sběrného uzlu, který z nich vytvoří finální syntézu.

---

**Praktický výstup: Architektonický graf pro systém „Tvůrce a kritik“**

Pro výukové účely si vizualizujeme architekturu **Tvůrce a kritik (Actor-Critic)** rozšířenou o bezpečnostní hradlo lidského schválení (Human-in-the-Loop). Tento systém je ideální pro tvorbu školních materiálů, kde jeden agent píše text, druhý kontroluje věcnou správnost a učitel dává finální razítko.

       [ UŽIVATEL / ZADÁNÍ ]
                 │
                 ▼
 ┌───────► [ 📝 TVŮRCE ] ──────────┐
 │           (Píše text)           │
 │                                 ▼
 │                         [ 🧐 KRITIK ]
 │                     (Hledá věcné chyby)
 │                                 │
 │        [ JE TEXT SPRÁVNĚ? ] ────┘
 ├─ NE ── (Vrací s komentářem)
 │
 └─ ANO ───────────────────────────┐
                                   ▼
                       [ 🛑 HITL SCHVÁLENÍ ]
                     (Fyzické kliknutí učitele)
                                   │
                                   ├─► [ ZAMÍTNUTO ] ── (Zpět na začátek)
                                   │
                                   └─► [ SCHVÁLENO ] ──► [ 🎉 FINÁLNÍ VÝSTUP ]

## Jak tento graf číst v praxi:

1. **Tvůrce** dostane zadání vytvořit kvíz z dějepisu. Vygeneruje otázky.
2. **Kritik** (vybavený RAG přístupem k historické učebnici) zkontroluje data. Zjistí, že jedno datum je špatně. Posílá kvíz zpět Tvůrci s hláškou: *„Oprav otázku č. 3, bitva u Lipan nebyla v roce 1432.“*
3. Tvůrce vygeneruje opravenou verzi. Kritik ji schválí.
4. Proces se zastaví v **HITL hradle**. Učitel na obrazovce vidí hotový, zkontrolovaný kvíz. Klikne na tlačítko „Schválit“ a systém kvíz automaticky publikuje studentům.

---

V příštím výukovém článku se podíváme na to, jak agenty v těchto architekturách správně **synchronizovat**, aby na sebe nemuseli zbytečně čekat (asynchronní programování agentů).

Pokud vás struktury digitálních týmů zaujaly, napište mi:

- Která z **šesti architektur** by se podle vás nejlépe hodila pro správu **školního časopisu**, kde je potřeba rešerše, psaní i korektura?
- Chtěli byste si v příští hodině zkusit v platformě n8n postavit jednoduchý **Router**, který bude automaticky rozřazovat e-maily přicházející do školy?
