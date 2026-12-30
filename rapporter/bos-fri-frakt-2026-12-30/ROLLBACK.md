# Återställning (BOS, 17 kollektioner)
Butik: bestofsports.se. För varje post i `fore.json`:

    mutation($c: CollectionInput!) { collectionUpdate(collection: $c) { userErrors { message } } }

med variabeln `c` = `{"id": <id>, "seo": <seo>}`. Skicka alltid både titel och beskrivning.
