# BOS: förslag på produktkategori, Tunturi och Hammer, 2026-12-16

Läsande förslag, inget skrivet i butiken. 395 okategoriserade produkter (Tunturi 322, Hammer 73 enligt märkesfältet i utdraget från 2026-12-16).

| Säkerhet | Antal |
|---|---|
| Säkra (kategori med tydlig motsvarighet) | 301 (varav 53 spärrade i spärrlistan, hoppas över) |
| Osäkra (föreslagen kategori finns men passar inte entydigt) | 80 |
| Ingen träff (saknar passande standardkategori eller behöver ögon) | 14 |

Säkra, störst: hantlar 40, viktplattor 24, kettlebells 16, yogamattor 15, golvskyddsmattor 14, crosstrainers 13, roddmaskiner 13, skivstänger 12, gymbollar 11, lås 10, motionscyklar 10, bänkar 10. Hela listan: `forslag.csv`.

Osäkra grupper som kräver ditt beslut (80):
- **Kabeltorn, multigym och Platinum-maskiner (21)** → Weight Lifting Machines with Pulleys (samma kategori som 15 produkter redan har). Rekommendation: godkänn som grupp.
- **Smithmaskiner (2)** → Weight Lifting Machines & Racks (övre nivån).
- **Hantelställ (6)**, **skivstångs-/hantelset (6)**, **balansplattor (6)**, **pulsband/pulsbälten (5)**, **boxning (4)**, **viktväskor (3)**, **yogablock, massagebollar, handledsskydd** m.fl. Rekommendation: godkänn hantelställ → Dumbbell Racks, resten väntar eller lämnas utan kategori.
- **Tillbehör till maskiner (16)**: konsoler, hållare, sadel, olja. Ingen bra standardkategori; rekommendation: lämna.
- **Ingen träff (14)**: stepbrädor (5), svettdräkt, kroppsanalysvåg, suspensionsträningsset m.fl.

Skript: `shopify-sync/scripts/bos_kategori_traning_forslag.py`. Samma skrivskript som batch 1 (`bos_kategori_skriv.py`) kan användas efter ditt ja.
