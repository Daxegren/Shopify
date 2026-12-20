# BOS: förslag på alt-text och SEO, 2026-12-20

Läsande förslag. Inget är skrivet i butiken. Underlag: alla aktiva BOS-produkter lästa 2026-12-20 (3 286 st; den 2026-12-16 var de 3 741, skillnaden 455 beror på att produkter har gått till utkast, varav 118 cyklar bevisat av Shopify Flow, resten inte utrett).

## Alt-text (`alt_forslag.csv`)
- 2 014 av 10 266 bilder (19,6 %) saknar alt-text, fördelat på 609 produkter. Första bilden saknar alt på 609 produkter.
- Förslag: första bilden = produkttiteln, övriga bilder = titel + " – bild 2", " – bild 3" osv. Ingen påhittad bildbeskrivning (jag ser inte bilderna). Befintlig alt-text rörs aldrig. Max 125 tecken.
- Begränsning: titel som alt-text är godtagbart men inte rikt. En riktig bildbeskrivning kräver att någon tittar på bilderna.

## SEO-beskrivning och SEO-titel (`seo_forslag.csv`)
- 598 aktiva produkter saknar SEO-beskrivning; alla 598 saknar också SEO-titel. Ytterligare 982 produkter har beskrivning men saknar SEO-titel.
- SEO-titel: skickas alltid tillsammans med beskrivningen. Saknas den blir den produkttiteln, alltså samma som Shopify redan visar. 60 av förslagen är över 60 tecken och visas avkortade i sökresultatet (titeln är för lång, inte ett nytt fel). Att skriva en SEO-titel enbart för de 982 som redan har beskrivning ger ingen synlig effekt och föreslås inte.
- SEO-beskrivning: tas ur produktens egen beskrivning, hela meningar, 70–155 tecken.

| Klass | Antal | Bedömning |
|---|---|---|
| Hela meningar ur egen beskrivning | 410 | Kan skrivas efter stickprov; kvaliteten varierar (en del meningar är allmänna) |
| Hela meningar, lös koppling till produkten | 42 | Ska skrivas om för hand |
| Avkortad (slutar mitt i en sats) | 122 | Skrivs inte; ska skrivas om för hand |
| Saknar eller för kort källtext | 24 | Skrivs inte; behöver ny text |
| **Totalt** | **598** | |

Kända problem i källtexterna: en del beskrivningar är fel eller dåliga, till exempel hör texten om "snowboardets sluttande stege" till snöskor från STIGA. Den sortens fel går inte att fånga automatiskt; de behöver rättas i beskrivningen först.

## Rekommendation
1. Alt-text: skriv alla 2 014 (reversibelt, före-fil och återläsning). Därefter går det att förbättra mönstret.
2. SEO: skriv de 410 "hela meningar" i omgångar om 100 efter stickprov, med titel och beskrivning tillsammans. De övriga 188 skriver jag för hand i en egen omgång och visar först.
3. Texter-klara-produkter och spärrlistade produkter hoppas över enligt befintliga regler (1 av de 598 har taggen).

## Stickprov 2026-12-20 på de 410 "hela meningar"
Stickprov om 28 visade att kvaliteten är ojämn: en del är på engelska eller estniska (Giant XTC SLR), en del är specifikationsrader ("Pris per: 1 hjul Hjuldiameter …"), några är fel eller konstiga ("Pedal har skrivit utförligt om LOOKs historia"), och 59 produkter delar 27 identiska texter (färgvarianter av samma modell). Efter filter (svenska, inga specrader, ingen text som delas av flera produkter, avslutande punkt, mellanslag före skiljetecken rensade) återstår 302. Av dem har 100 valts slumpmässigt till omgång 1 (`seo_batch1_forslag.csv`); alla 302 finns i `seo_filtrerad_alla.csv`. De 108 bortfiltrerade och de 188 övriga (avkortade, lös koppling, saknar källa) behöver skrivas för hand.
