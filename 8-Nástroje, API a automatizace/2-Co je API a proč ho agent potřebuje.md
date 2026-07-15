## **Co je API a proč ho agent potřebuje**

## **Podtitul: Jak spolu komunikují aplikace**

Když v minulém článku Jak dát AI kalkulačku, databázi a přístup k webu padlo, že umělá inteligence dokáže rezervovat schůzku v kalendáři nebo vytáhnout rozvrh hodin ze školní databáze, možná vás napadlo: jak to ten robot reálně udělá? AI nemá prsty, kterými by klikala na webové stránky, ani lidské oči, aby luštila grafické rozhraní aplikací. Programy spolu potřebují komunikovat přímo, bez klikátek a barevných obrázků. K tomuto účelu slouží **API** (*Application Programming Interface*). Bez API by byl autonomní AI agent jako génius zavřený v temné místnosti bez oken a dveří – věděl by sice všechno na světě, ale nedokázal by ovlivnit nic v reálném digitálním prostoru.

## **API jako číšník v restauraci**

Pochopit fungování API je překvapivě jednoduché, pokud si představíte běžnou návštěvu restaurace. Celý proces komunikace se skládá ze čtyř fází:

\[ Klient / Uživatel \]  \---\> ( Číšník / API ) \---\> \[ Kuchyně / Server \]  
\[ (Zadá objednávku) \]                            \[ (Připraví jídlo) \]  
                                                        |  
\[ Klient / Uživatel \]  \<--- ( Číšník / API ) \<-----------+  
\[ (Dostane jídlo)   \]   (Přinese odpověď)

1. **Klient zadá objednávku:** Vy (klient / aplikace) sedíte u stolu. Před sebou máte jídelní lístek, ze kterého si vyberete konkrétní jídlo. Víte, co chcete, ale nemůžete jít sami do kuchyně a uvařit to.  
2. **Číšník ji předá kuchyni:** Zavoláte číšníka (to je samotné **API**). Předáte mu svou objednávku a on ji odnese do kuchyně. Číšník je prostředník, který přesně rozumí tomu, jak si o jídlo požádat.  
3. **Kuchyně připraví výsledek:** Kuchyně (server / databáze) přijme objednávku od číšníka, zpracuje suroviny, uvaří jídlo a položí hotový talíř na pult.  
4. **Číšník přinese odpověď:** Číšník vezme talíř z kuchyně, donese ho zpět k vašemu stolu a vy se můžete pustit do jídla.

V digitálním světě AI agent (klient) požádá API (číšníka), aby z meteorologického serveru (kuchyně) přineslo aktuální teplotu. Celá akce trvá zlomek sekundy.

## ---

**Sedm pilířů programátorské objednávky**

Aby číšník v restauraci přinesl správné jídlo, musíte mluvit stejným jazykem a dodržet určitá pravidla. V programování tato pravidla popisujeme pomocí sedmi základních pojmů:

* **Požadavek (Request):** Digitální zpráva, kterou vaše aplikace nebo AI agent posílá do světa. Obsahuje informaci o tom, co přesně od vzdáleného systému požadujete.  
* **Endpoint (Koncový bod):** Konkrétní webová adresa (URL), na které daná služba „poslouchá“. Je to jako kolonka v jídelním lístku. Například adresa https://skola.cz je endpoint pro získání rozvrhu.  
* **Metoda (HTTP Method):** Sloveso, které vyjadřuje povahu akce. Nejčastěji se používá GET (přines mi data / chci jídelní lístek) nebo POST (vytvoř nová data / posílám objednávku do kuchyně).  
* **Parametr (Parameter):** Upřesnění požadavku. Pokud chcete rozvrh, musíte v parametru specifikovat, pro jakou třídu a den ho chcete (např. ?trida=4.A\&den=patek).  
* **Hlavička (Header):** Skryté technické informace přibalené k požadavku. V hlavičce se systému oznamuje například to, v jakém formátu data posíláte nebo jaký prohlížeč používáte.  
* **Autentizace (Authentication):** Ověření identity. Do luxusní restaurace vás nepustí bez rezervace, do API vás nepustí bez tajného hesla (tzv. **API Key**). Tento klíč dáváte do hlavičky, aby server věděl, že máte k datům oprávněný přístup.  
* **Odpověď (Response):** Balíček dat, který server pošle zpět. Nejčastěji má formát **JSON** – což je čistě textový, přehledně strukturovaný formát, kterému perfektně rozumí jak programovací jazyky, tak umělá inteligence.

## ---

**Praktický výstup: Načtení dat z jednoduchého veřejného API**

Abyste viděli, že na komunikaci s API není potřeba žádné magické kouzlo, ukážeme si reálný skript v jazyce **Python**. Tento kód funguje jako klient, který pošle GET požadavek na bezplatné a veřejné API. Zjistí z něj, kde se v tuto sekundu na oběžné dráze nachází Mezinárodní vesmírná stanice (ISS).

import requests

*\# 1\. Definujeme endpoint (koncový bod pro polohu ISS)*  
url \= "http://open-notify.org"

print("Posílám požadavek číšníkovi (API)...")

*\# 2\. Spustíme HTTP metodu GET (přines data)*  
response \= requests.get(url)

*\# 3\. Zkontrolujeme, zda server odpověděl úspěšně (kód 200 znamená OK)*  
if response.status\_code \== 200:  
    *\# 4\. Převádíme JSON odpověď z kuchyně do čitelného formátu*  
    data \= response.json()  
      
    *\# 5\. Vytahujeme konkrétní parametry z odpovědi*  
    sirka \= data\["iss\_position"\]\["latitude"\]  
    delka \= data\["iss\_position"\]\["longitude"\]  
    cas \= data\["timestamp"\]  
      
    *\# 6\. Prezentujeme výsledek uživateli*  
    print("\\n--- ODPOVĚĎ Z VESMÍRU \---")  
    print(f"Mezinárodní vesmírná stanice ISS se aktuálně nachází na:")  
    print(f"Zeměpisná šířka: {sirka}")  
    print(f"Zeměpisná délka: {delka}")  
    print(f"Unixový čas měření: {cas}")  
else:  
    print(f"Chyba komunikace\! Server vrátil kód: {response.status\_code}")

Když tento skript předložíte AI agentovi, model okamžitě pochopí, jak data získat. Sám spustí tento kód, přečte si zeměpisné souřadnice a do chatu vám lidsky napíše: *„Ahoj\! Právě jsem zkontroloval polohu ISS přes API a stanice zrovna přelétá nad Atlantským oceánem.“*

---

V příštím výukovém článku propojíme vše, co jsme se dosud naučili, a podíváme se na to, jak **zabezpečit API klíče**, aby je od vašeho AI asistenta nikdo nemohl zneužít nebo ukrást.

Pokud vás svět programových rozhraní zaujal, napište mi:

* Napadá vás nějaká **zajímavá webová služba** (např. Spotify, Mapy.cz, Instagram), jejíž API by mohl váš školní bot využívat?  
* Už jste se někdy při programování setkali s **chybovým kódem 404** (Nenalezeno) nebo **403** (Zakázáno)? Co to podle naší restaurační metafory znamenalo?