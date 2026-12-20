#!/usr/bin/env python3
"""BOS: skriver SEO-beskrivning (alltid tillsammans med SEO-titel) från en godkänd CSV (produkt_id, seo_titel, seo_beskrivning).
Skriver bara om produkten är aktiv, inte spärrad, inte har taggen texter-klara och fortfarande saknar SEO-beskrivning.
Före-fil (jsonl: tidigare titel/beskrivning) skrivs före varje produkt, varje produkt återläses, stopp vid första avvikelse.
Torrkörning om inte --kor. --max N för prov. Ångra: --aterstall FORE.jsonl [--kor] (bara där SEO är exakt det vi skrev)."""
import argparse, csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shopify_api import ShopifyKlient, verifiera_butik, gid, sifferid
from bos_kategori_skriv import sparrade
LASA = 'query($id:ID!){product(id:$id){id title status tags seo{title description}}}'
SATT = 'mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{id seo{title description}} userErrors{field message}}}'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('csv', nargs='?'); ap.add_argument('--fore-fil', required=True)
    ap.add_argument('--kor', action='store_true'); ap.add_argument('--max', type=int); ap.add_argument('--rot', default='.'); ap.add_argument('--aterstall', action='store_true')
    a = ap.parse_args(); k = ShopifyKlient(); print('Butik:', verifiera_butik(k))
    if a.aterstall:
        n = 0
        for l in open(a.fore_fil):
            r = json.loads(l); p = k.graphql(LASA, {'id': gid(r['id'])})['product']
            if p and (p['seo']['title'] or p['title']) == r['ny_titel'] and (p['seo']['description'] or '') == r['ny_beskr']:
                n += 1
                if a.kor:
                    e = k.graphql(SATT, {'p': {'id': gid(r['id']), 'seo': {'title': r['titel'] or '', 'description': r['beskr'] or ''}}})['productUpdate']['userErrors']
                    if e: sys.exit(f'STOPP {e}')
        print(('ÅTERSTÄLLT' if a.kor else 'TORR'), n); return
    sp = sparrade(a.rot); gjorda = set()
    if os.path.exists(a.fore_fil): gjorda = {json.loads(l)['id'] for l in open(a.fore_fil)}
    skrivna = 0; hopp = {}
    for r in csv.DictReader(open(a.csv)):
        i = sifferid(r['produkt_id'])
        if i in gjorda: continue
        if a.max and skrivna >= a.max: break
        def h(o): hopp[o] = hopp.get(o, 0) + 1
        if i in sp: h('spärrad'); continue
        p = k.graphql(LASA, {'id': gid(i)})['product']
        if not p or p['status'] != 'ACTIVE': h('ej aktiv'); continue
        if 'texter-klara' in p['tags']: h('texter-klara'); continue
        if (p['seo']['description'] or '').strip(): h('har redan beskrivning'); continue
        titel = (p['seo']['title'] or '').strip() or r['seo_titel']; beskr = r['seo_beskrivning'].strip()
        if not (70 <= len(beskr) <= 155): h('längd'); continue
        if a.kor:
            with open(a.fore_fil, 'a') as f:
                f.write(json.dumps({'id': i, 'titel': p['seo']['title'], 'beskr': p['seo']['description'], 'ny_titel': titel, 'ny_beskr': beskr}, ensure_ascii=False) + '\n')
            e = k.graphql(SATT, {'p': {'id': gid(i), 'seo': {'title': titel, 'description': beskr}}})['productUpdate']['userErrors']
            if e: sys.exit(f'STOPP {i}: {e}')
            pe = k.graphql(LASA, {'id': gid(i)})['product']; ef = pe['seo']
            # Shopify lagrar SEO-titel som tom när den är lika med produkttiteln (visas ändå som produkttiteln)
            if (ef['title'] or pe['title']) != titel or (ef['description'] or '') != beskr: sys.exit(f'STOPP återläsning avviker {i}: {ef}')
        skrivna += 1
    print(('SKRIVET' if a.kor else 'TORRKÖRNING'), skrivna, 'hoppade', hopp, 'API-anrop', k.antal_anrop)
if __name__ == '__main__': main()
