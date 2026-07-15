# Automatizace není agent

**Workflow, skript a agentní rozhodování**

![Prezentační snímek: Automatizace není agent](../../assets/slides/08/04.png)

V médiích se dnes slova jako „automatizace“, „AI asistent“ a „autonomní agent“ často hází do jednoho pytle. Možná máte pocit, že když na svém počítači spustíte skript pro hromadné přejmenování souborů nebo propojíte dvě aplikace přes Make či Zapier, vytvořili jste umělou inteligenci. Skutečnost je ale jiná. Klasická automatizace a skutečné agentní systémy představují dva naprosto odlišné technologické světy. Hlavní rozdíl nespočívá v tom, jak složitý úkol systém řeší, ale v tom, kdo drží v rukou rozhodování a flexibilitu, když se věci přestanou vyvíjet podle ideálního plánu.

## Čtyři úrovně digitální práce

Abychom pochopili evoluci od jednoduchého programu k plnohodnotné umělé inteligenci, můžeme technologie rozdělit do čtyř vývojových stupňů:

1. **Pevně daný postup (Lineární skript):** Nejjednodušší forma. Jde o slepou sekvenci kroků (A ➔ B ➔ C). Program mechanicky vykoná instrukce, neumí se přizpůsobit a jakákoliv nečekaná změna na vstupu (např. chybějící soubor) ho okamžitě shodí.
2. **Workflow s podmínkami (Podmíněná logika):** Klasické programování typu „když–pak“ (If–Then–Else). Systém se dokáže na křižovatce rozhodnout na základě předem definovaných rigidních pravidel (např. *„Pokud má student průměr do 1.5, pošli pochvalu, jinak pošli běžný výpis“*). Všechny cesty ale musel programátor předem vymyslet a ručně napsat do kódu.
3. **AI krok uvnitř workflow (Chytrý proces):** Hybridní přístup. Struktura celého procesu je stále pevně nalinkovaná programátorem, ale v jednom specifickém kroku se využije síla velkého jazykového modelu. AI zde slouží jako pokročilý procesor nestrukturovaných dat (např. skript stáhne e-mail a AI z něj vytáhne jméno studenta a důvod absence). Co se stane s výsledkem poté, už ale určuje tradiční kód.
4. **Agent, který volí další krok (Autonomní agent):** Vrcholná úroveň. Programátor nedefinuje cestu, ale pouze **cíl, pravidla hry a sadu nástrojů**. Agent dostane zadání a sám v autonomní smyčce (čtení ➔ uvažování ➔ akce) rozhoduje, jaký krok udělá jako první, který nástroj použije a jak zareaguje, když se objeví chyba. Cestu k cíli si v reálném čase projektuje sám.

---

**Praktický výstup: Převod školního procesu do čtyř variant**

Rozdíl mezi jednotlivými úrovněmi si nejlépe ukážeme na konkrétním příkladu z každodenního školního života: **Zpracování omluvenek studentů od lékaře**.

## 1. Pevně daný postup (Lineární skript)

- **Jak to funguje:** Každý pátek ve 12:00 skript vezme soubor omluvenky.txt ze školního disku, zkopíruje jeho obsah do těla e-mailu a odešle ho třídnímu učiteli.
- **Kde narazí:** Pokud sekretářka zapomene soubor vytvořit nebo ho pojmenuje omluvenky\_nove.txt, skript okamžitě havaruje s chybovou hláškou, protože nemá přesně to, co striktně vyžaduje na řádku 1.

## 2. Workflow s podmínkami

- **Jak to funguje:** Programátor vytvoří formulář v Google Forms. Pokud student zaškrtne políčko „Nemoc“, systém automaticky vygeneruje předpřipravený e-mail pro třídního učitele. Pokud zaškrtne políčko „Rodinné důvody“, systém pošle e-mail řediteli školy.
- **Kde narazí:** Pokud student do textového pole napíše: *„Včera mi trhali zub, tak jsem nepřišel, ale odpoledne už jsem byl na tréninku,“* systém nedokáže text zanalyzovat a zařadit. Pokud student zapomene zaškrtnout správnou kolonku, proces se zastaví v mrtvém bodě.

## 3. AI krok uvnitř workflow

- **Jak to funguje:** Automatizovaný systém pravidelně stahuje naskenované lékařské omluvenky z e-mailu. V kroku č. 3 pošle obrázek omluvenky do AI s promptem: *„Přečti z tohoto potvrzení jméno studenta a datum, kdy byl nemocný.“* Vytažená data (např. *Jan Novák, 12. března*) pak běžný kód vezme a automaticky je zapíše do předem připravené tabulky v Excelu.
- **Kde narazí:** Pokud AI zjistí, že na omluvenence chybí razítko lékaře, samotný AI krok skončí s upozorněním. Celé workflow však nemá naprogramovanou logiku, jak s takovou specifickou výjimkou naložit, takže proces skončí chybou pro lidského správce.

## 4. Autonomní agent

- **Jak to funguje:** Agent dostane cíl: *„Udržuj školní docházku v systému Bakaláři aktuální a ověřenou podle příchozích omluvenek.“* K dispozici dostane nástroje: čtečku e-mailů, přístup do Bakalářů a možnost poslat SMS rodičům.
- **Průběh akce:** Agent si přečte e-mail od lékaře, zjistí, že písmo je nečitelné. Místo kolapsu se rozhodne použít jiný postup: najde v databázi kontakt na rodiče daného studenta a autonomně jim odešle SMS s textem: *„Dobrý den, systém nedokázal přečíst datum na omluvenence od lékaře pro vašeho syna Jana. Potvrďte prosím SMS zprávou, zda byl 12. 3. nemocný.“* Jakmile přijde odpověď „Ano“, agent se sám vrátí k původnímu cíli a absenci v Bakalářích úspěšně potvrdí.

---

V příštím výukovém článku se podíváme na to, jak funguje vnitřní smyčka uvažování takového agenta, kterou popisujeme zkratkou **ReAct** (Reason and Act).

Pokud vás rozdíl mezi skripty a agenty zaujal, napište mi:

- Jaký **rutinní proces ve škole** (např. kontrola úkolů, sčítání bodů z písemek) by podle vás nejvíce profitoval z nasazení autonomního agenta 4. úrovně?
- Používáte už pro zjednodušení své práce nějaké **základní automatizační nástroje** (např. klávesové zkratky, makra, pravidla v e-mailové schránce)?
