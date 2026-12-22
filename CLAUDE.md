# Regler för arbete i det här repot

## Dokumentation: inget skrivs över utan beslut

Gäller alla filer under `shopify-sync/docs/` och `rapporter/`.

1. **Lägga till är tillåtet.** Nya avsnitt, nya rader i tabeller och nya poster i ändringsloggen får skrivas direkt.
2. **Ändra eller ta bort kräver beslut från David.** Det gäller befintlig text, tabellrader, kommandon och slutsatser. Före ändringen ska följande redovisas:
   - **Vad:** exakt vilken text som ändras eller tas bort, med före och efter.
   - **Varför:** till exempel att funktionen har ändrats eller att uppgiften var fel.
   - **Konsekvens:** vad som slutar gälla.
   
   Vänta på ett uttryckligt ja innan ändringen görs.
3. **Varje ändring loggas** i `shopify-sync/docs/ANDRINGSLOGG.md`: datum, fil, vad, varför och vem som beslutade. Loggen fylls bara på. Gamla poster ändras aldrig.
4. **Om innehåll blir inaktuellt** och David inte har beslutat något: lägg till en markering *"Inaktuellt sedan ÅÅÅÅ-MM-DD, se ändringsloggen"* i stället för att skriva om texten.

## Beslutsunderlag efter varje arbetspass

David ska kunna ta ställning utan att följa varje kommando. Varje arbetspass avslutas därför med en fil `rapporter/beslut-ÅÅÅÅ-MM-DD.md` (lägg till `-2`, `-3` om det blir flera samma dag). Filen committas och pushas. Den ska ha exakt dessa rubriker:

1. **Sammanfattning:** högst fem meningar på vanlig svenska om vad som gjordes och varför.
2. **Resultat:** siffror före och efter, och hur resultatet kontrollerades.
3. **Beslut som behövs:** en punkt per beslut, med alternativ, rekommendation, risk och vad som händer om inget beslutas.
4. **Ändrat:** filer, tabeller och tjänster som ändrades. Ange uttryckligen om något ändrades i Shopify (normalt: nej).
5. **Nästa steg:** vad som görs härnäst om David säger ja.

Skriv för en beslutsfattare, inte för en utvecklare: inga kommandon i sammanfattningen, och förklara facktermer första gången de används.

## Lärdomar

Läs `shopify-sync/docs/LARDOMAR.md` innan du rekommenderar en ändring i en butik, ett tema eller en datamodell. Lägg till en ny post där när något har gått fel eller visat sig vara fel (datum, vad som hände, regel). Filen fylls bara på.

## Textutrullning (produkttexter i butiker)

Före varje batch: läs `shopify-sync/regler/regler-v1.md`, `shopify-sync/docs/BESLUTSLOGG.md` och butikens profil i `shopify-sync/config/`. Kör `shopify-sync/scripts/skrivfil_kontroll.py` på varje skrivfil före skrivning (spärrlistan i `shopify-sync/config/sparrlista.json` stoppar spärrade produkter). Läget i utrullningen finns i `shopify-sync/status/`; uppdatera med `shopify-sync/scripts/status_uppdatera.py`. Rutinen: `shopify-sync/docs/textutrullning-rutin.md`.

## Behörighetsnivåer för ändringar i butiker (bekräftad av David 2026-12-22)

Modellen skickades först av sessionen Översikt (2026-12-19) och bekräftades av David direkt till denna session 2026-12-22. Ändring eller upphävande kräver Davids besked direkt, inte via annan session.

- **Nivå 1 – körs utan nytt ja från David:** reversibel produktdata (t.ex. produktkategori, alt-text, SEO-titel och SEO-beskrivning, streckkod från verifierad källa). Kräver alla delar: före-fil, rollback-kommando, prov på 3–5 produkter, återläsning av varje produkt och oberoende återläsning efteråt, loggrad i `shopify-sync/docs/ANDRINGSLOGG.md`, spärrlistan respekterad. Stopp vid första avvikelse.
- **Nivå 2 – teman:** bara via testad kopia (aldrig direkt i publicerat tema). `gorillasports.se` kräver Davids snabba ja till och med 2027-01-16 och i 4 veckor efter varje Shopify Edition.
- **Nivå 3 – kräver alltid Davids ja:** priser, kassa, appar, domäner, radering, Google Ads, publicering, deploy och produktstatus.
- Allt som inte tydligt är nivå 1 behandlas som nivå 3. Nycklar skrivs av David själv i Cloud Shell, aldrig i chatten.
