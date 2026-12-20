#!/usr/bin/env python3
"""BOS: skriver alt-text från alt_forslag.csv på bilder som fortfarande saknar alt. Rör inget annat.
Hoppar över ej aktiva produkter och spärrade produkter (samma logik som bos_kategori_skriv.py). Före-fil (jsonl) skrivs före varje grupp,
varje grupp återläses, stopp vid första avvikelse. Torrkörning om inte --kor. --max-produkter N för prov.
Ångra: --aterstall FORE.jsonl [--kor] sätter alt tillbaka till tomt, bara där alt fortfarande är exakt det vi skrev."""
import argparse, csv, json, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from shopify_api import ShopifyKlient, verifiera_butik, gid, sifferid
from bos_kategori_skriv import sparrade
LASA = 'query($ids:[ID!]!){nodes(ids:$ids){... on MediaImage{id alt}}}'
PROD = 'query($ids:[ID!]!){nodes(ids:$ids){... on Product{id status}}}'
SKRIV = 'mutation($f:[FileUpdateInput!]!){fileUpdate(files:$f){files{id alt} userErrors{field message code}}}'
GRUPP = 15

def skriv_grupp(k, par, kor, fore_fil):
    ids = [m for m, _ in par]
    nu = {n['id']: n['alt'] or '' for n in k.graphql(LASA, {'ids': ids})['nodes'] if n}
    att = [(m, a) for m, a in par if m in nu and not nu[m].strip()]
    if not att: return 0, len(par)
    if kor:
        with open(fore_fil, 'a') as f:
            for m, a in att: f.write(json.dumps({'media_id': m, 'tidigare': nu[m], 'ny': a}, ensure_ascii=False) + '\n')
        r = k.graphql(SKRIV, {'f': [{'id': m, 'alt': a} for m, a in att]})['fileUpdate']
        if r['userErrors']: sys.exit(f"STOPP userErrors: {r['userErrors']}")
        ef = {n['id']: n['alt'] or '' for n in k.graphql(LASA, {'ids': [m for m, _ in att]})['nodes'] if n}
        fel = [(m, ef.get(m)) for m, a in att if ef.get(m) != a]
        if fel: sys.exit(f'STOPP återläsning avviker: {fel[:3]}')
    return len(att), len(par) - len(att)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('forslag', nargs='?'); ap.add_argument('--fore-fil'); ap.add_argument('--kor', action='store_true')
    ap.add_argument('--max-produkter', type=int); ap.add_argument('--rot', default='.'); ap.add_argument('--aterstall')
    a = ap.parse_args(); k = ShopifyKlient(); print('Butik:', verifiera_butik(k))
    if a.aterstall:
        rader = [json.loads(l) for l in open(a.aterstall)]; n = 0
        for i in range(0, len(rader), GRUPP):
            g = rader[i:i+GRUPP]
            nu = {x['id']: x['alt'] or '' for x in k.graphql(LASA, {'ids': [r['media_id'] for r in g]})['nodes'] if x}
            ang = [r for r in g if nu.get(r['media_id']) == r['ny']]
            if a.kor and ang: k.graphql(SKRIV, {'f': [{'id': r['media_id'], 'alt': r['tidigare']} for r in ang]}); n += len(ang)
            elif ang: n += len(ang)
        print(('ÅTERSTÄLLT' if a.kor else 'TORR'), n, 'av', len(rader)); return
    sp = sparrade(a.rot)
    rader = collections.OrderedDict()
    for r in csv.DictReader(open(a.forslag)): rader.setdefault(r['produkt_id'], []).append((r['media_id'], r['foreslagen_alt']))
    done = set()
    if a.kor and os.path.exists(a.fore_fil): done = {json.loads(l)['media_id'] for l in open(a.fore_fil)}
    pids = [p for p in rader if p not in sp]; print('produkter i förslag', len(rader), 'spärrade', len(rader) - len(pids))
    akt = {}
    for i in range(0, len(pids), 50):
        for n in k.graphql(PROD, {'ids': [gid(p) for p in pids[i:i+50]]})['nodes']:
            if n: akt[sifferid(n['id'])] = n['status']
    pids = [p for p in pids if akt.get(p) == 'ACTIVE']; print('aktiva', len(pids))
    if a.max_produkter: pids = pids[:a.max_produkter]
    skrivna = hopp = 0; buf = []
    for p in pids:
        buf += [x for x in rader[p] if x[0] not in done]
        if len(buf) >= GRUPP:
            s, h = skriv_grupp(k, buf, a.kor, a.fore_fil); skrivna += s; hopp += h; buf = []
    if buf: s, h = skriv_grupp(k, buf, a.kor, a.fore_fil); skrivna += s; hopp += h
    print(('SKRIVET' if a.kor else 'TORRKÖRNING'), 'bilder', skrivna, 'hoppade (redan alt)', hopp, 'produkter', len(pids), 'API-anrop', k.antal_anrop)
if __name__ == '__main__': main()
