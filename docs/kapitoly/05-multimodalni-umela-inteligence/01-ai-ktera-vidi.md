# AI, která vidí

**Jak model interpretuje fotografii, schéma a graf**

![Prezentační snímek: AI, která vidí](../../assets/slides/05/01.png)

Když nahrajete fotku do moderního AI asistentu, můžete mít pocit, že se na ni prostě „podívá“ stejně jako vy. Skutečnost je ale úplně jiná. Mezi lidským zrakem a multimodální analýzou umělé inteligence leží hluboká technologická propast. Zatímco lidské oko a mozek okamžitě vnímají kontext, hloubku ostrosti a skryté emoce, AI neuronová síť obrázek nejprve rozseká na tisíce malých čtverečků (tzv. patche nebo vizuální tokeny). Tyto kousky pak matematicky převede na čísla a hledá v nich vzorce, které odpovídají textovým pojmům, jež se naučila během trénování. AI tedy obrázky nevidí, ale v podstatě je vypočítává. [1, 2, 3, 4, 5]

## Čtyři slepá místa počítačového zraku

Přestože jsou dnešní multimodální modely fascinující, při analýze fotografií, schémat či grafů pravidelně narážejí na specifické překážky: [5, 6]

- **Drobný text a detaily:** Pokud do AI nahrajete komplexní infografiku nebo vyfocenou tabuli z přednášky, model často selže v přesném čtení malých písmen a číslic. Text sice dokáže odhadnout z okolního kontextu, ale snadno zamění nulu za osmičku nebo přehlédne klíčové znaménko. [5]
- **Počítání objektů:** Požádat AI, aby spočítala lidi v davu nebo mince rozházené na stole, je spolehlivá cesta k chybě. Modely mívají problém s přesným ohraničením překrývajících se předmětů a často si chybějící počet prostě „domyslí“ (halucinují) na základě statistické pravděpodobnosti.
- **Prostorové vztahy:** AI analyzuje 2D plochu složenou z pixelů. Pochopit třírozměrný svět, perspektivu nebo vztahy jako „co leží pod čím“, „co je schované za krabicí“ či „který objekt je blíž“, pro ni představuje obrovský oříšek. Často správně pojmenuje objekty na fotce, ale zcela shoří na tom, jak spolu prostorově sousedí. [3, 5, 7, 8]
- **Nejasné detaily a šum:** Pokud je fotografie rozmazaná, špatně osvětlená nebo obsahuje vizuální šum, lidský mozek si chybějící data domyslí díky zkušenostem z reálného světa. AI se však pokusí analyzovat i náhodné shluky pixelů a může v nich vidět věci, které tam vůbec nejsou. [5]

## Praktický výstup: Jak správně „promptovat“ obrázek

Chcete-li od AI získat co nejpřesnější analýzu grafu, schématu nebo složité fotografie, nesmíte se ptát obecně („Co je na obrázku?“). Musíte model navést metodicky a po částech. Vyzkoušejte tuto sadu přesných otázek určených pro analýzu jednoho konkrétního vizuálu:

1. **Kontextové ukotvení:** „Identifikuj typ tohoto obrázku (fotografie, odborné schéma, sloupcový graf, infografika) a definuj jeho hlavní téma.“
2. **Detailní segmentace:** „Rozděli obrázek pomyslně na čtyři kvadranty. Popiš, jaké klíčové objekty nebo textové popisky se nacházejí v každém z nich.“
3. **Izolace textových dat:** „Zaměř se výhradně na textové prvky na obrázku. Přepiš přesně a bez úprav všechny nadpisy, popisky os grafu nebo legendu.“
4. **Ověření vztahů:** „Jaký je vztah mezi objektem A a objektem B na schématu? Popiš směr šipek nebo jejich vzájemnou polohu, ale neprováděj vlastní interpretaci významu.“
5. **Syntéza a interpretace:** „Na základě všech výše extrahovaných faktů a dat navrhni celkové shrnutí a vysvětli, jaké hlavní sdělení se nám obrázek snaží předat.“

Tímto systematickým přístupem eliminujete sklon AI k vymýšlení informací a donutíte ji pracovat výhradně s vizuálními daty, která má skutečně k dispozici. [9, 10]

V dalším výukovém článku se podíváme na to, jak **správně připravit datové podklady** pro analýzu. Pokud vás toto téma zajímá, dejte mi vědět:

- Jaký **konkrétní typ obrázků** (např. chemická schémata, zdrojové kódy ve formě screenshotů, historické mapy) v aplikacích nejčastěji zpracováváte?
- Narazili jste už u AI na nějakou **vtipnou vizuální halucinaci**, kterou byste chtěli s ostatními nasdílet?

## Použité zdroje informací

[1] [https://pub.towardsai.net](https://pub.towardsai.net/the-5-multimodal-model-architectures-how-ai-learned-to-see-read-and-understand-simultaneously-7047041b9e0f)
[2] [https://www.euroamerican.eu](https://www.euroamerican.eu/what-is-multimodal-ai)
[3] [https://arxiv.org](https://arxiv.org/html/2503.01773v2)
[4] [https://www.linkedin.com](https://www.linkedin.com/pulse/evolution-multimodal-model-architectures-journey-ai-fernandes-4ttse)
[5] [https://milvus.io](https://milvus.io/ai-quick-reference/what-are-the-limitations-of-current-multimodal-ai-models)
[6] [https://aimultiple.com](https://aimultiple.com/visual-reasoning)
[7] [https://arxiv.org](https://arxiv.org/html/2503.13111v1)
[8] [https://arxiv.org](https://arxiv.org/html/2505.19015v1)
[9] [https://arxiv.org](https://arxiv.org/html/2410.08145v2)
[10] [https://arxiv.org](https://arxiv.org/html/2503.18071v1)
