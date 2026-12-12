# Gorilla Sports: åtgärdsplan för David (utkast 2026-12-12)

**Syfte:** öka Gorillas andel av varumärkessökningarna (SE primärt, DK), enligt `gorilla-share-of-search-plan-2026-12-09.md`. Den här filen är underlaget David följer själv, utan byrå: varje åtgärd har hypotes, utförande, mätning och uppföljning.

**Status:** utkast. Inget är utfört och inget är ändrat i butiker, konton eller annonser. Siffror som ännu inte finns står som "saknas, hämtas i fas 0".

**Öppen fråga att avgöra först:** planen 2026-12-10 byggde på att byrån utför paid och köper länkar. Översikt har skickat vidare ett besked om att ingen byrå anlitas och att David gör allt själv. Båda går inte ihop. Den här planen utgår från att **David utför allt**; paid och inköpta länkar (A12) är markerade som beslut. Se sist i filen.

**Fasta regler:** kontrollgruppen (skivstänger, hopprep, kabelhandtag, dipshandtag, bröstträning) rörs inte före 2026-12-19. Skrivningar i Shopify, Search Console, GA4, GTM och Ads görs av David, en åtgärd i taget, med skärmbild eller kopia av läget före.

## Fas 0: underlag (läsande, vecka 1)

### F0.1 Search Console: märkesklick per marknad
- **Hypotes:** vi vet inte hur stora märkessökningarna är. Utan siffran går inget att följa.
- **Utförande:** David kör två exporter i Cloud Shell (kommandon skickas på begäran): `sc-domain:gorillasports.se` och `sc-domain:gorillasports.dk`, 16 månader. Jag filtrerar fram märkesfrågor ("gorilla sports", "gorillasports", stavningsvarianter).
- **Mätning:** märkesklick, märkesvisningar och position per månad; källa Search Console; nuläge saknas.
- **Uppföljning:** månadsvis. Lyckat: märkesklick per månad över baslinjen två månader i rad.

### F0.2 Keyword Planner: Share of Search
- **Hypotes:** Gorilla har cirka 6,7 % (oktober 2026) av de sju märkenas sökvolym i Gymkompaniets graf. Egen mätning behövs för SE och för DK.
- **Utförande:** Google Ads (Gorillas konto) → Verktyg → Keyword Planner → "Hämta sökvolym och prognoser" → klistra in termerna (jag skickar listan) → ladda ner historiska mått som CSV. För DK behövs en lista på 5 till 7 danska konkurrenter (David anger).
- **Mätning:** Gorillas andel av summan, per månad; källa Keyword Planner (avrundade volymer); nuläge SE cirka 6,7 % (graf), DK saknas.
- **Uppföljning:** varje månad, med 60 dagars eftersläpning. Lyckat: andelen över nuläget i tre av fyra månader efter åtgärderna.

### F0.3 GA4: rätta köpmätningen
- **Hypotes (Översikts genomsökning 2026-12-08):** GA4 räknar köp dubbelt (samma transaktions-id), Ads är länkat både till "All sites" och SE/DK, server-GTM för DK tappar cirka 25 % av köpen. Utan rätt köpdata går effekten av åtgärderna inte att se.
- **Utförande (felsökning, inget är verifierat):** (1) GA4 → Admin → DebugView, lägg en testorder och se hur många `purchase`-händelser som kommer; (2) i GTM Preview: vilka taggar skickar `purchase`; (3) vanlig orsak är att både Shopifys kanalinställning (Google & YouTube) och en GTM-tagg skickar köpet; stäng av den ena; (4) Ads → Verktyg → Länkade konton: ta bort länkningen till "All sites" och behåll SE/DK. Kontrollera efteråt.
- **Mätning:** antal `purchase` i GA4 per dag mot antal ordrar i Shopify (Analys); nuläge: dubbelräkning (förhållande cirka 2 till 1, ej uppmätt).
- **Uppföljning:** vecka 2. Lyckat: GA4-köp ligger inom 5 % av Shopifys ordrar sju dagar i rad.

### F0.4 Leveransen
- **Hypotes:** 46 betalda ordrar är oskickade i över 3 dagar och leveranstiden i SE har ökat 358 % (Översikt, 2026-12-08). Trustpilot visar blandade omdömen om leverans och obesvarade klagomål. Sena leveranser sänker förtroendet för märket, och förtroende är vad som får folk att söka på märket.
- **Utförande:** Shopify admin → Ordrar → filter "Ej levererade" och "Betalda" → sortera äldst först; skicka eller kontakta kund; skriv ner orsak (lager, plock, bud). Orsaken avgör nästa steg.
- **Mätning:** antal betalda ordrar äldre än 3 dagar utan leverans; källa Shopify (Ordrar); nuläge 46.
- **Uppföljning:** vecka 1 och därefter varje måndag. Lyckat: noll ordrar äldre än 3 dagar.

## Fas 1: det David gör på sajten (vecka 1 till 8)

### A1. Ett märkesnamn i all strukturerad data
- **Hypotes:** märkesnamnet står som tre olika värden ("Gorilla Sports Nordics" i Organization, "Gorilla Sports Norden" som brand på 777 produkter, "Gorilla Sports" på andra ställen, genomlysning 2026-11-04). Google och AI-sökmotorer får osäker bild av vem som är märket.
- **Utförande:** (1) Shopify admin → Produkter → filter "Leverantör = Gorilla Sports Norden" → markera alla → redigera i bulk → byt Leverantör till "Gorilla Sports" (kontrollera först att inga kollektionsregler eller flöden använder leverantörsvärdet; kolla Kollektioner med villkor "Leverantör" och produktflödet till Google Merchant Center); (2) i temat: sök `Gorilla Sports Nordics` i `snippets` och `layout/theme.liquid` och bestäm ett enda värde; (3) kontrollera med Googles "Rich Results Test" på en produktsida.
- **Mätning:** antal produkter med fel leverantörsvärde (777 nu, källa Shopify), och märkesnamnet i schema (Rich Results Test).
- **Uppföljning:** vecka 3. Lyckat: noll produkter med "Norden" och ett enda märkesnamn i Rich Results Test.

### A2. Ett Product-schema per produktsida
- **Hypotes:** två `Product`-block på 120 av 120 granskade produktsidor (ett från temat eller en app med betyg, ett med gtin och returpolicy). Det ger motsägande poster och ogiltiga produktutdrag: 31 på .se och 3 på .dk (Översikt).
- **Utförande:** (1) öppna en produktsida, Ctrl+U, sök `"@type":"Product"` och se vilka två skript som finns och varifrån de kommer (tema eller app); (2) stäng av ett av dem i appens inställningar eller i temakoden (`sections/main-product.liquid` eller `snippets/`), behåll det som har gtin och returpolicy; (3) kontrollera med Rich Results Test.
- **Mätning:** ogiltiga produktutdrag i Search Console → Förbättringar → Produktutdrag; nuläge 31 (.se) och 3 (.dk).
- **Uppföljning:** 4 veckor efter åtgärden (Google behöver läsa om sidorna). Lyckat: noll ogiltiga utdrag och ett Product-block per sida.

### A3. Sitemap och 404 (SE och DK)
- **Hypotes:** .se saknar skickad sitemap, .dk har trasiga sitemaps från 2016; 147 404:or på .se och 122 på .dk (Översikt).
- **Utförande:** (1) Search Console → Sitemaps → ta bort gamla poster → skicka in `https://gorillasports.se/sitemap.xml` och motsvarande för .dk (Shopify skapar filen automatiskt); (2) Search Console → Sidindexering → "Hittades inte (404)" → exportera listan → för varje URL med trafik eller länkar skapa omdirigering i Shopify admin → Onlinebutik → Navigering → URL-omdirigeringar (CSV-import går).
- **Mätning:** sitemapstatus ("Lyckades") och antal indexerade sidor; antal 404 i Search Console; nuläge saknas respektive 147 och 122.
- **Uppföljning:** vecka 2 för sitemap, vecka 6 för 404. Lyckat: sitemap lyckades på båda, 404 under 30 per marknad.

### A4. Titlar och märkesnamn i startsidans title
- **Hypotes:** startsidan visar märkesnamnet två gånger ("Gorilla Sports - … – Gorilla Sports Nordics") och produkttitlarna får radbrytning och suffix; 38 av 120 produkttitlar är över 60 tecken (genomlysning). Det trunkerar titlarna i sökresultatet och försvagar klickandet på märkessökningen.
- **Utförande:** Shopify admin → Onlinebutik → Inställningar → startsidans titel och beskrivning; kort titel med märket en gång. Produkttitlar: ändra mallen för title-taggen i temat (se `layout/theme.liquid`) så att suffixet är en rad.
- **Mätning:** CTR på märkesfrågor (Search Console, från F0.1); titellängd (sidgranskare).
- **Uppföljning:** 4 veckor. Lyckat: märkes-CTR högre än baslinjen och startsidans title utan dubblering.

### A5. Märkessida och struktur
- **Hypotes:** `gorilla-sports` och `kontakta-oss` saknar H1; tre kollektioner (parallettes, hantelset, foam-roller-massageboll) saknar H1; startsidan saknar WebSite-schema. Det är de sidor Google använder för att förstå märket.
- **Utförande:** lägg H1 på sidorna (Shopify admin → Sidor), och ett `WebSite`-block i temat (jag skickar färdig JSON-LD om du vill).
- **Mätning:** Rich Results Test; antal sidor utan H1 (webbplatsgranskning); nuläge 5.
- **Uppföljning:** vecka 4. Lyckat: noll sidor utan H1.

### A6. Trustpilot och omdömen
- **Hypotes:** omdömena är blandade och klagomål är obesvarade (Trustpilot, Gorilla Sports Sverige). Dåliga omdömen syns i märkessökningen och minskar viljan att söka på märket.
- **Utförande:** logga in på Trustpilot Business → svara på alla öppna klagomål med konkret nästa steg (ärendenummer, datum) → starta automatiska omdömesinbjudningar efter leverans.
- **Mätning:** TrustScore, antal omdömen och andel besvarade negativa omdömen; källa Trustpilot; nuläge: 4,5, svarsandel okänd.
- **Uppföljning:** månadsvis. Lyckat: alla negativa omdömen besvarade inom 7 dagar och stigande TrustScore.

### A7. Hur märkessökningen ser ut idag
- **Hypotes:** det vi vill kontrollera är vad en kund ser när hen söker "Gorilla Sports" (sitelinks, stjärnor, kunskapspanel, konkurrentannonser).
- **Utförande:** sök "gorilla sports" i ett privat fönster på svenska och danska Google; skärmbild uppifrån. Anteckna vilka annonser som ligger över er.
- **Mätning:** skärmbild och en lista över egna sitelinks och konkurrentannonser; nuläge saknas.
- **Uppföljning:** varje månad (samma sökning, samma dag).

### A8. Alt-text på produktbilder (valfri, större insats)
- **Hypotes:** alt-text saknas på 8 140 av 8 140 produktbilder (genomlysning). Det försämrar bildsökning och tillgänglighet; effekten på märkessökning är indirekt.
- **Utförande:** kräver en skriptkörning mot Gorillas Admin API med egen app-nyckel (finns inte i miljön än). Annars manuellt per produkt, vilket är orimligt för 8 140.
- **Mätning:** andel bilder med alt-text (Shopify, API); nuläge 0 %.
- **Uppföljning:** efter körning. Lyckat: över 95 %.

## Fas 2: efterfrågan (månad 2 till 12), kräver beslut om medel

### A9. Innehåll och tester
- **Hypotes:** märkessökningar skapas av medvetenhet. Gymkompaniets egen text nämner produkttester, artiklar, forum och kommentarsfält. Största sidorna i Search Console (före ändringarna) är skivstänger, kabelhandtag och hopprep, alltså kontrollgruppen.
- **Utförande:** efter 2026-12-19: en kort guide eller ett test per toppkategori, publicerad som blogginlägg eller kollektionstext, med produktfakta och en tydlig första mening.
- **Mätning:** visningar och klick på sidan (Search Console), märkesklick (F0.1); nuläge per sida finns i `gsc-gorilla-2026-11-21/`.
- **Uppföljning:** 6 till 8 veckor efter publicering.

### A10. AI-synlighet (frågepanel)
- **Hypotes:** märket syns kanske i AI-svar utan klick. Search Consoles AI-rapport finns sedan juni 2026 (visningar sedan 2026-05-18).
- **Utförande:** (1) Search Console → Prestanda → AI-rapporten: notera visningar per sida (och klick om de finns); (2) kör frågepanelen (förslaget i planens avsnitt 7). **Eftersom David gör allt själv föreslår jag en mindre panel:** 12 frågor, 2 körningar, 2 modeller (ChatGPT, Gemini), alltså 48 svar per månad i stället för över 200.
- **Mätning:** andel svar som nämner Gorilla; källa panelen; nuläge saknas.
- **Uppföljning:** månadsvis.

### A11. Reklam för medvetenhet och synliga placeringar
- **Hypotes:** studier (sekundära källor) kopplar högre andel av annonsvolymen till högre Share of Search, och effekten är större för små märken.
- **Utförande:** beror på beslut (se nedan).
- **Mätning:** Share of Search (F0.2) och märkesklick (F0.1).

### A12. Inköpta länkar (BESLUT)
- **Hypotes:** länkar höjer sidors rankning, men de skapar inte märkessökningar. Köpta länkar utan `rel="sponsored"` eller `nofollow` bryter mot Googles spampolicy.
- **Utförande:** avgörs av David: utgår, eller görs i liten skala med märkning.

## Ordning
Vecka 1: F0.1, F0.2, F0.3, F0.4, A7. Vecka 2 till 4: A1, A2, A3, A4, A5. Löpande: A6. Efter 2026-12-19: A9, A10. Beslut om A8, A11, A12.

## Beslut som behövs
1. **Arbetsfördelning:** ingen byrå, eller byrå för paid och länkar? Planen 2026-12-10 och Översikts besked säger olika saker. Utan besked gäller att David utför allt och att A11 och A12 väntar.
2. **Medel för medvetenhet (A11):** vilken månadsbudget, om någon? Utan budget bygger planen på förtroende, sajtstruktur och innehåll, vilket tar längre tid.
3. **Danska konkurrenter** för DK-mätningen.
4. **Klartecken att köra Search Console-exporten** (F0.1) och Keyword Planner-exporten (F0.2).
5. **Gorillas nyckel för API-skrivning** om A8 ska göras (skapas av David i Shopify).
