# BOS: streckkoder, kartläggning 2026-12-16

Läsande analys. Inget skrivet i Shopify eller i databaserna.

**Omfattning:** 284 varianter (244 produkter) av 5 027 saknar streckkod (5,6 %). Lista: `saknar_streckkod.csv`.

| Källa | Varianter | Möjlig streckkodskälla |
|---|---|---|
| Velomarket (tagg) | 249 (244 unika SKU, 5 utan SKU) | Velomarkets API, fältet `barcode` (`GET /products/{sku}`, samma uppslag som `gmc-ean-validate`) |
| Gymstick | 12 | Ingen: Gymsticks databas har `gtin` tom för alla 12 |
| Gorilla Sports (egna paket och hantlar) | 23 | Egna produkter/paket utan tillverkarkod; ska ha tomt |
| Totalt | 284 | |

**Velomarkets databas (Lovable) räcker inte:** `velo_ean` finns bara för 2 av de 244 SKU:erna (Tunturi 14TUSFU283 = 8717842026120 och 14TUSFU285 = 8717842026144; båda klarar kontrollsiffran). Fältet fylls från Shopify och är alltså inte en oberoende källa.

**Märkesfördelning (saknas):** Giant 28, BH Fitness 27, TENWAYS 25, Gorilla Sports 22, Toorx 21, Selle Monte Grappa 18, Fiido 14, Bottecchia 13, Gymstick 12, Shimano 11, Leaderfox 11.

**Nästa steg (läsande):** skriptet `shopify-sync/scripts/bos_streckkod_velomarket.py` slår upp de 244 SKU:erna hos Velomarket (ca 4 minuter) och skriver en CSV med streckkod, kontroll av kontrollsiffra och status. Nyckeln `VELOMARKET_API_KEY` finns bara i Lovable-projektets secrets och skrivs av David i Cloud Shell (`read -s`), aldrig i chatten. Inga koder skrivs i butiken förrän David godkänt listan; saknar Velomarket koden förblir fältet tomt.
