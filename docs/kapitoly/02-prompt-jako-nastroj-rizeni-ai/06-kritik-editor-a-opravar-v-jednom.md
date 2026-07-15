# Kritik, editor a opravář v jednom

**Jak přimět AI, aby hodnotila vlastní výstup**

![Prezentační snímek: Kritik, editor a opravář v jednom](../../assets/slides/02/06.png)

Většina lidí používá umělou inteligenci pouze jako rychlého spisovatele. Zadáte úkol, AI vygeneruje text a vy výsledek buď přijmete, nebo s povzdechem přepíšete sami. Tím se ale připravujete o tu nejcennější schopnost velkých jazykových modelů (LLM) – o jejich kritické myšlení. AI totiž umí psát skvělé texty, ale ještě lépe umí texty analyzovat a opravovat.

Namísto okamžitého přijetí prvního návrhu můžete model přepnout do role přísného korektora. Když přimějete AI, aby zhodnotila svou vlastní práci, odhalila své chyby a sama je opravila, posunete kvalitu výstupu o několik úrovní výše.

---

**Pět kroků k dokonalému textu přes sebereflexi**

Proces iterativního zlepšování textu (postupného ladění) se opírá o pět klíčových technik. Nemusíte je dělat ručně, stačí jimi model provést v rámci jedné konverzace:

- **Hodnocení podle kritérií**: AI potřebuje jasné měřítko úspěchu. Místo vágního *„zkontroluj to“* jí předložíte konkrétní hodnoticí rubriku nebo kontrolní seznam (např. gramatika, čtivost, pravdivost faktů, dodržení tónu).
- **Označení nedostatků**: Před samotnou opravou musí model nejprve prstem ukázat na slabá místa. Necháte AI vypsat seznam vět, které jsou příliš dlouhé, nudné, nebo odporují zadání.
- **Návrh oprav**: Model nejprve vymyslí strategii. Napíše vám, jak přesně plánuje konkrétní chyby napravit (např. *„V odstavci 2 nahradím pasivní slovesa aktivními pro větší dynamiku“*).
- **Vytvoření nové verze**: Teprve v tomto kroku dochází k samotnému přepsání. AI vezme své vlastní návrhy na zlepšení a zapracuje je do čistého textu.
- **Porovnání verzí**: Aby byl proces transparentní, požádáte model o krátké shrnutí změn. Hned uvidíte, v čem je nová verze lepší než ta předchozí.

---

**Praktický výstup: Prompt „Autor–Kritik–Editor“**

Tato pokročilá technika (tzv. *Self-Correction Prompting*) simuluje práci celého redakčního týmu uvnitř jednoho chatu. Využívá strukturovaný systém, kde model nejprve text napíše, sám sobě zkritizuje a následně zrediguje.

Zkopírujte tento prompt, vložte ho do AI a sledujte magii sebereflexe v praxi:

`Tvým úkolem je vytvořit špičkový text, který projde třífázovým procesem: Autor, Kritik a Editor. Budeme postupovat krok za krokem.`

`ZADÁNÍ PRO TEXT: [Zde popište, co chcete napsat – např. Příspěvek na LinkedIn o vyhoření v práci]`

`---`

```python
## FÁZE 1: AUTOR (První verze)
Napiš první hrubou verzi textu podle zadání výše. Zatím nic nehodnoť, pouze vygeneruj text.
```

`(Počkáte, až AI vyplivne text. Poté do chatu napíšete následující instrukci:)`

```python
## FÁZE 2: KRITIK (Hodnocení a označení nedostatků)
Nyní se přepni do role nekompromisního kritika a šéfredaktora. Přečti si svůj text z Fáze 1 a ohodnoť ho podle těchto tří kritérií (každé na škále 1–10):
1. Čtivost a dynamika (Nudí text? Jsou věty moc dlouhé?)
2. Přesvědčivost a hloubka (Jde text po povrchu, nebo přináší hodnotu?)
3. Jasnost sdělení (Je jasná hlavní myšlenka?)
```

`Vypiš konkrétní nedostatky a pro každý navrhni přesný způsob opravy.`

`(Počkáte na kritickou analýzu od AI. Následně do chatu napíšete:)`

```python
## FÁZE 3: EDITOR (Nová verze a porovnání)
Přepni se do role zkušeného editora. Vezmi kritiku z Fáze 2, kompletně přepiš původní text a vytvoř finální verzi.
```

`Na samotný závěr v bodech stručně porovnej obě verze a uveď, jaká konkrétní vylepšení jsi v textu udělal.`

Když tento proces vyzkoušíte, zjistíte, že verze z Fáze 3 je oproti prvnímu nástřelu nebe a dudy. Přimět AI k sebekritice je nejrychlejší cesta, jak se zbavit nudných a generických textů, které na první pohled křičí: „Mě napsal robot\!“

---

Pokud chcete, dejte mi vědět:

- Jaký **typ textu** (článek, e-mail klientovi, prodejní text) chcete tímto procesem prohnat jako první?
- Chcete do fáze Kritika přidat nějaké **vaše specifické pravidlo** (např. kontrolu na firemní terminologii nebo zákaz vykřičníků)?

Rád vám pomohu interní kontrolu kvality nastavit přesně pro vaše potřeby\!
