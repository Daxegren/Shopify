# BOS: prisjämförelse efter Black Friday (2026-12-02)

Schemalagd kontroll (Davids "Jämföra är bra"). Läsande. **Inga priser är ändrade.** Jämförelsen gäller Shopify-variantpris (BEST OF SPORTS, läst 2026-12-02) mot `product_syncs.shopify_price` per SKU i Velomarket-databasen (och Gymstick-databasen för PRO-, STR- och OB-SKU:erna) för de 660 städade SKU:erna från `bos-priser-shopify-2026-11-23.json`. Tre SKU:er finns inte längre i Shopify (`25TUPLA051`, `25TUPLA049`, `B37RVABL1SHIN48`). 15 SKU:er förekommer på flera varianter.

## Resultat (fakta)
- **Varianter med pris 0 kr: inga.** Löpbandet `24TCFT3000` står på 9 109 kr (databasen 9 109 kr), `16TCFT3000` på 9 039 kr (databasen 8 409 kr, +7 %).
- **Black Friday är slut i Shopify:** 448 av 657 SKU:er har ett annat pris än 2026-11-23, i regel cirka 11 % högre (till exempel `14TUSBO068` 1 637 kr till 1 819 kr, `25TUPLA093` 1 412 kr till 1 569 kr). Det är kampanjrabatten på 10 % som har tagits bort.
- **Gymstick (PRO-, STR-, OB-, 77 SKU:er): 0 avvikelser över 5 %**, och alla finns i databasen.
- **Velomarket-delen:** ungefär 95 av 288 jämförda SKU:er avviker mer än 5 % i första delen och ungefär 55 av de övriga; dessutom saknar ungefär 60 SKU:er rad i Velomarket-databasen (TM-, CT-, `1008xx`-, `1010xx-` och `2004xxxx`-serierna m.fl.; de kommer från annan källa och är inte jämförda).
- **Giant och övriga cyklar ligger fortfarande cirka 13 till 15 % under databasens pris** (till exempel `1096021145` 50 059 kr mot 58 589 kr, `5090000207` 41 609 kr mot 47 749 kr). Mönstret är lika över hela serier och ser ut som en kvarvarande rabatt eller en prisrad som inte återställts; det är inte undersökt.

## De fyra rader du bad om
| SKU | Shopify nu | Databasen | Avvikelse | Bedömning |
|---|---|---|---|---|
| `24TCFT3000` löpband (nyare modell) | 9 109 kr | 9 109 kr | 0 % | Rättad. |
| `1031003247` Giant Defy Advanced 2 (L) | 42 989 kr | 19 589 kr | +119 % | Systervarianten `1031003248` ligger på 37 739 kr i Shopify och 43 299 kr i databasen; databasens 19 589 kr är sannolikt fel, Shopifys pris ser rimligt ut. Kontrollera mot Velomarket. |
| `1082008385` Roam 1 (M) | 18 479 kr | 9 369 kr | +97 % | Systervarianten `1082008384` ligger på 21 059 kr i Shopify och 21 209 kr i databasen; databasens 9 369 kr är sannolikt fel. |
| `5028032107` Trance X Advanced (L) | 80 199 kr | 106 479 kr | -25 % | Alla fyra varianter står på 80 199 kr i Shopify; databasen har 71 929, 72 039, 80 199 och 106 479 kr. Databasen är inkonsekvent mellan varianterna; kontrollera mot Velomarket. |

Slutsats: för de tre cykelraderna är det troligen **databasen** som har fel pris på enskilda varianter, inte Shopify. Det är värt att veta eftersom synken skriver databasens pris (prisspärren stoppar ändringar över 25 %, men en felaktig databasrad ger ändå ett stopp eller en hållen ändring).

## Rader som sticker ut och bör kontrolleras mot Velomarket (över 25 % eller omkastade)
| SKU | Shopify nu | Databasen | Avvikelse |
|---|---|---|---|
| `17360` | 1 929 kr | 409 kr | +372 % |
| `KRV-10` | 1 689 kr | 649 kr | +160 % |
| `KRV-14` / `KRV-16` | 789 kr / 789 kr | 1 569 kr / 1 699 kr | -50 % / -54 % (ser omkastade ut mot KRV-10) |
| `25TUPLA006` | 1 479 kr | 599 kr | +147 % |
| `25TUPLA070` | 679 kr | 299 kr | +127 % |
| `25TUPLA013` / `25TUPLA075` | 139 kr / 679 kr | 339 kr / 1 639 kr | -59 % |
| `25TUPLA046` / `25TUPLA072` / `25TUPLA095` | 399 / 679 / 369 kr | 269 / 509 / 279 kr | +48 % / +33 % / +32 % |
| `25TUPLA004` | 2 159 kr | 1 689 kr | +28 % |
| `490000026` | 79 kr (22 st) | 49 kr | +61 % |
| `105566`, `105567`, `105568` | 729 kr | cirka 2 200 till 2 300 kr | cirka -68 % (systervarianten `105565` står på 2 249 kr) |
| `BOB-A101103` | 749 kr | 1 529 kr | -51 % |
| `TAB26-1370` | 3 569 kr | 5 839 kr | -39 % |
| `1541-801220` / `1525-801113` | 1 569 / 2 319 kr | 2 499 / 3 069 kr | -37 % / -24 % |
| `1017034185` / `1017034184` | 22 079 / 28 969 kr | 29 179 / 22 079 kr | -24 % / +31 % (omkastade mot varandra) |

Flera av dessa (KRV, 25TUPLA, 1017034184/-185, 105565 till -8) ser ut som priser som hamnat på fel variant eller har två rader som bytt plats. Om det stämmer är det en kvarleva från variantstädningen eller från den gamla positionsmatchningen i synken. Jag har inte kontrollerat mot Velomarket vilket pris som är rätt.

## Beslut som behövs
1. **Kontroll mot Velomarket** av raderna ovan (läsande, jag gör det om du säger ja). Alternativ: (a) kontrollera de 30 mest avvikande nu, (b) vänta. Rekommendation: (a). Risk om inget görs: några varianter kan ligga på 2 200 kr eller 800 kr under rätt pris (till exempel 105566 till 105568, KRV-14 och KRV-16), och det syns i butiken. Utan beslut ändras inget.
2. **Giant-serien som ligger 13 % under databasen:** ta reda på om det är en kvarlevande kampanj (och återställ i så fall med prisjobbet) eller avsiktligt. Alternativ: (a) jag kontrollerar prisjobbets tagg `price-change-job-active` på dessa produkter, (b) du kontrollerar i Bulk Price Editor. Rekommendation: (a).
3. **Databasrader med fel pris** (`1031003247`, `1082008385`, `5028032107`): rätta i databasen först, annars riskerar nästa synk att föreslå ett fel pris. Kräver ditt ja och ska göras av synkens ägare (Lovable-projektet BOS - Velomarket).

## Ändrat
Inget ändrades i Shopify eller i databaserna. Läsning: Shopify Admin API (BOS) och `query_database` (bara SELECT) i de två Lovable-projekten.

## Nästa steg
Om du säger ja: kontrollera de 30 mest avvikande SKU:erna mot Velomarket, undersöka Giant-serien, och ta fram ett prisförslag per SKU att godkänna.
