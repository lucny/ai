# Od fotografie k videu

**Jak navrhovat obrazové sekvence a animační prompty**

![Prezentační snímek: Od fotografie k videu](../../assets/slides/05/04.png)

Přechod od statického obrazu k pohyblivému videu je největší současnou výzvou v oblasti generativní AI. Zatímco u jednoho obrázku řešíte pouze kompozici v daném okamžiku, u videa musíte ovládnout čas, dynamiku a logickou posloupnost. Filmová AI (jako jsou modely Sora, Runway nebo Luma) vám nedá dobrý výsledek na základě prostého popisu „chci video o vesmíru“. Abyste se vyhnuli chaotickým deformacím a nesmyslným střihům, musíte začít přemýšlet jako režisér, který přesně řídí kameru i herce na scéně.

## Sedm pilířů stabilní AI animace

Úspěšná generace video sekvence stojí na kontrole sedmi klíčových faktorů, které udržují umělou inteligenci v mantinelech reality:

- **Úvodní a závěrečný snímek (Keyframes):** Základní stavební kameny. Moderní AI nástroje umožňují nahrát první a poslední obrázek (tzv. image-to-video) a model dopočítá pohyb mezi nimi. Přesné definování startu a cíle zabraňuje tomu, aby video odbočilo k nesmyslnému vizuálnímu chaosu.
- **Pohyb kamery (Camera Movement):** AI reaguje na přesné režisérské pokyny. Místo popisu pohybu objektu popište práci s kamerou: *„pomalý nájezd (dolly in)“*, *„švenkování doprava (pan right)“* nebo *„plynulé stoupání jeřábu (crane up)“*.
- **Pohyb objektu (Subject Motion):** Definujte, jakou akci hlavní postava či prvek vykonává a s jakou intenzitou. Chcete-li přirozený pohyb, specifikujte rychlost a povahu akce (např. *„list papíru pomalu klesá k zemi a jemně se otáčí ve větru“*).
- **Kontinuita (Consistency):** Největší slabina AI. Udržet stejnou tvář postavy, barvu oblečení nebo architekturu pozadí napříč vteřinami vyžaduje, abyste v promptech neustále opakovali klíčové identifikační znaky a neměnili styl uprostřed záběru.
- **Časování (Timing):** Určení délky a tempa akce. AI musí vědět, zda má animace trvat sekundu a být explozivní, nebo zda jde o čtyřsekundový zpomalený záběr (slow-motion), který slouží k detailnímu prozkoumání děje.
- **Proměna prostředí (Environment Transformation):** Pohyb v čase často znamená změnu okolí. V promptech můžete AI nařídit plynulý přechod, například *„proměna zelené louky v zasněženou krajinu během plynulého průjezdu kamery“*.
- **Vizuální metafora (Visual Metaphor):** Silný didaktický nástroj. Abstraktní pojem (např. tok dat v počítačové síti) přenesete do pohybu pomocí metafory (např. *„světelné pulzy protékající skleněnými kapilárami“*), což pomáhá divákovi lépe pochopit složitý proces.

---

**Praktický výstup: Storyboard krátké výukové animace**

Při plánování výukového videa je nejlepším nástrojem **storyboard** – strukturovaný přehled jednotlivých záběrů. Níže naleznete návrh pro krátkou, 15sekundovou animaci vysvětlující princip **fungování lidského oka při zaostření na dálku a nablízko**.

## Záběr 1: Lidský pohled (Délka: 4 s)

- **Vizuální scéna:** Detailní pohled na lidské oko z profilu, v pozadí je rozmazané městské panorama.
- **Pohyb kamery:** Pomalý boční posun (truck right) směřující k zornici oka.
- **Pohyb objektu:** Oko přirozeně mrkne, zornice se mírně zúží.
- **Animační prompt pro AI:** Extreme close-up macro shot of a human eye from a side profile. The eye blinks naturally. Slow cinematic truck right camera movement. Soft natural lighting. Photo-realistic style, 4k, consistent lighting.

## Záběr 2: Vizuální metafora – Průchod světla (Délka: 5 s)

- **Vizuální scéna:** Plynulý přechod (X-ray styl) do vnitřku oka. Vidíme čočku jako průhledný pružný disk, skrze který procházejí paprsky světla.
- **Pohyb kamery:** Plynulý nájezd (dolly in) skrze zornici dovnitř oka.
- **Pohyb objektu:** Čočka mění svůj tvar – zplošťuje se (zaostření na dálku) a následně se vyklenuje (zaostření na blízko). Světelné paprsky se lámou a protínají přesně na zadní stěně (sítnici).
- **Animační prompt pro AI:** 3D medical animation, interior of a human eye. The transparent crystalline lens changes shape from flat to thick. Glowing light rays pass through the lens and focus precisely on the retina. Smooth dolly in camera movement. High-end scientific visualization style, glassmorphism material.

## Záběr 3: Výsledek vnímání (Délka: 6 s)

- **Vizuální scéna:** Pohled z očí člověka (POV). Ruka držící chytrý telefon je nejprve rozmazaná a krajina v dálce je ostrá. Následně se situace obrací.
- **Pohyb kamery:** Statická kamera, mění se pouze rovina zaostření (rack focus).
- **Proměna prostředí:** Plynulý posun ostrosti z pozadí (stromy v dálce) na detail displeje telefonu v popředí, kde se ostře zobrazí text.
- **Animační prompt pro AI:** First-person POV shot. Cinematic rack focus effect. Initially, distant trees are sharp and a hand holding a smartphone in the foreground is blurry. Plynulý přechod: focus shifts to the smartphone screen, making the text on the screen perfectly sharp while the background becomes softly blurred. 16:9, realistic cinematic grading.

---

V příštím článku si rozebereme, jak fungují **zvukové prompty** a jak k hotovému videu vygenerovat odpovídající ruchy a komentář.

Pokud vás tvorba AI videa láká, napište mi:

- Jaký **animační nástroj** (např. Runway, Luma Dream Machine, Kling) byste chtěli v příští hodině společně vyzkoušet?
- Máte už zkušenost s tím, že vám AI při generování videa **zdeformovala postavu nebo objekt**? Jak se vám to podařilo vyřešit?
