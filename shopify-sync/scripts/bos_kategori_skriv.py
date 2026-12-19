#!/usr/bin/env python3
"""BOS: skriver Shopify-standardkategori från godkänt förslag (forslag.csv). Bara rader med säkerhet=säker.
Hoppar över spärrade produkter, ej aktiva och produkter som redan fått en riktig kategori. Före-fil sparas,
varje rad återläses, stopp vid första avvikelse. Torrkörning om inte --kor. --max N för kanariefall.
Rör inget annat än fältet category."""
import argparse, csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shopify_api import ShopifyKlient, verifiera_butik, gid, sifferid, ShopifyFel

LASA = 'query($ids:[ID!]!){nodes(ids:$ids){... on Product{id status vendor category{id fullName}}}}'
SATT = 'mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{id category{id}} userErrors{field message}}}'

def sparrade(rot):
    d = json.load(open(os.path.join(rot, 'shopify-sync/config/sparrlista.json')))
    ids, undantag = set(), set()
    for s in d['sparrar']:
        if not s.get('aktiv'): continue
        for r in csv.DictReader(open(os.path.join(rot, s['idfil']), encoding='utf-8-sig')):
            (undantag if s.get('typ') == 'undantag' else ids).add(sifferid(r[s['idkolumn']]))
    return ids - undantag  # undantag frisläpper id ur andra spärrar (samma regel som skrivfil_kontroll.py)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('forslag'); ap.add_argument('--fore-fil', required=True)
    ap.add_argument('--kor', action='store_true'); ap.add_argument('--max', type=int); ap.add_argument('--rot', default='.')
    a = ap.parse_args()
    k = ShopifyKlient(); print('Butik:', verifiera_butik(k))
    sp = sparrade(a.rot)
    rader = [r for r in csv.DictReader(open(a.forslag)) if r['säkerhet'] == 'säker' and r['taxonomy_id']]
    fore = json.load(open(a.fore_fil)) if os.path.exists(a.fore_fil) else []
    gjorda = {f['id'] for f in fore}
    klara = hopp = 0
    for r in rader:
        i = sifferid(r['id'])
        if i in gjorda: continue
        if a.max and klara >= a.max: break
        if i in sp: print('spärrad, hoppar', i); hopp += 1; continue
        n = k.graphql(LASA, {'ids': [gid(i)]})['nodes'][0]
        if not n or n['status'] != 'ACTIVE': print('ej aktiv, hoppar', i); hopp += 1; continue
        nu = (n.get('category') or {}).get('id')
        if nu and not nu.endswith('/na'): print('har redan kategori, hoppar', i, nu); hopp += 1; continue
        fore.append({'id': i, 'tidigare': nu, 'ny': r['taxonomy_id']})
        if a.kor:
            json.dump(fore, open(a.fore_fil, 'w'), indent=1)
            fel = k.graphql(SATT, {'p': {'id': gid(i), 'category': r['taxonomy_id']}})['productUpdate']['userErrors']
            if fel: sys.exit(f'STOPP {i}: {fel}')
            e = k.graphql(LASA, {'ids': [gid(i)]})['nodes'][0]['category']
            if not e or e['id'] != r['taxonomy_id']: sys.exit(f'STOPP återläsning avviker {i}: {e}')
        klara += 1
    print(('SKRIVET' if a.kor else 'TORRKÖRNING'), klara, 'hoppade', hopp, 'API-anrop', k.antal_anrop)

if __name__ == '__main__':
    main()
