#!/usr/bin/env python3
"""BOS: skriver SEO-titel (<=60 tecken) där produkten redan har SEO-beskrivning men saknar SEO-titel. Beskrivningen skickas med oförändrad (regel R13).
CSV: produkt_id, seo_titel. Skriver bara om produkten är aktiv, inte spärrad, inte texter-klara och fortfarande saknar SEO-titel.
Före-fil (jsonl) före varje produkt, återläsning per produkt, stopp vid avvikelse. Torrkörning om inte --kor. Ångra: --aterstall FORE --kor."""
import argparse, csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shopify_api import ShopifyKlient, verifiera_butik, gid
from bos_kategori_skriv import sparrade
LASA = 'query($id:ID!){product(id:$id){id title status tags seo{title description}}}'
SATT = 'mutation($p:ProductUpdateInput!){productUpdate(product:$p){product{id seo{title description}} userErrors{field message}}}'
ap = argparse.ArgumentParser(); ap.add_argument('csv', nargs='?'); ap.add_argument('--fore-fil', required=True)
ap.add_argument('--kor', action='store_true'); ap.add_argument('--rot', default='.'); ap.add_argument('--aterstall', action='store_true')
a = ap.parse_args(); k = ShopifyKlient(); print('Butik:', verifiera_butik(k))
if a.aterstall:
    n = 0
    for l in open(a.fore_fil):
        r = json.loads(l); p = k.graphql(LASA, {'id': gid(r['id'])})['product']
        if p and (p['seo']['title'] or '') == r['ny_titel']:
            n += 1
            if a.kor:
                e = k.graphql(SATT, {'p': {'id': gid(r['id']), 'seo': {'title': '', 'description': p['seo']['description'] or ''}}})['productUpdate']['userErrors']
                if e: sys.exit(f'STOPP {e}')
    print(('ÅTERSTÄLLT' if a.kor else 'TORR'), n); sys.exit()
sp = sparrade(a.rot); gjorda = set()
if os.path.exists(a.fore_fil): gjorda = {json.loads(l)['id'] for l in open(a.fore_fil)}
n = 0; hopp = {}
for r in csv.DictReader(open(a.csv)):
    i = r['produkt_id']; t = r['seo_titel'].strip()
    def h(skal): hopp[skal] = hopp.get(skal, 0) + 1
    if i in gjorda: h('redan gjord'); continue
    if i in sp: h('spärrad'); continue
    if not (0 < len(t) <= 60): h('titel-längd'); continue
    p = k.graphql(LASA, {'id': gid(i)})['product']
    if not p or p['status'] != 'ACTIVE': h('ej aktiv'); continue
    if 'texter-klara' in p['tags']: h('texter-klara'); continue
    if (p['seo']['title'] or '').strip(): h('har titel'); continue
    d = (p['seo']['description'] or '').strip()
    if not d: h('saknar beskrivning'); continue
    n += 1
    if not a.kor: continue
    with open(a.fore_fil, 'a') as f: f.write(json.dumps({'id': i, 'titel': p['seo']['title'], 'beskr': d, 'ny_titel': t}, ensure_ascii=False) + '\n')
    e = k.graphql(SATT, {'p': {'id': gid(i), 'seo': {'title': t, 'description': d}}})['productUpdate']['userErrors']
    if e: sys.exit(f'STOPP {e}')
    ef = k.graphql(LASA, {'id': gid(i)})['product']['seo']
    if (ef['title'] or '') != t or (ef['description'] or '') != d: sys.exit(f'STOPP återläsning avviker {i}: {ef}')
print(('SKRIVET' if a.kor else 'TORRKÖRNING'), n, 'hoppade', hopp)
