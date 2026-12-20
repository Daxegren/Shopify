#!/usr/bin/env python3
"""Förslag på alt-text och SEO för aktiva BOS-produkter. LÄSER bara indata (jsonl från bos_las_media_seo.py), skriver csv.
Alt-text: första bilden = produkttiteln, övriga = titel + ' – bild N' (ingen påhittad bildbeskrivning).
SEO: saknas beskrivning -> meta 70-155 tecken ur produktens egen beskrivning (hela meningar; annars avkortad vid kommatecken/ord och märkt);
SEO-titel skickas alltid med: befintlig titel behålls, saknas den = produkttiteln (samma som Shopify visar i dag).
Användning: python3 -I bos_alt_seo_forslag.py aktiva.jsonl utkatalog"""
import json, re, sys, csv, os, collections, html
P = [json.loads(l) for l in open(sys.argv[1])]; ut = sys.argv[2]; os.makedirs(ut, exist_ok=True)
def text(h):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', h or '')); t = re.sub(r'\s+', ' ', t).strip()
    return re.sub(r'^(Beskrivning|Produktbeskrivning|Produktinformation)[:\s]+', '', t, flags=re.I)
def alt(p, i):
    t = p['title'].strip(); a = t if i == 0 else f'{t} – bild {i+1}'
    return a[:125]
rader_alt = []
for p in P:
    for i, m in enumerate(m for m in p['media']['nodes'] if m):
        if not (m['alt'] or '').strip():
            rader_alt.append([m['id'], p['id'].split('/')[-1], p['vendor'], p['title'], alt(p, i), 'första' if i == 0 else 'övrig'])
with open(os.path.join(ut, 'alt_forslag.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['media_id', 'produkt_id', 'marke', 'titel', 'foreslagen_alt', 'bild']); w.writerows(rader_alt)
DALIG = re.compile(r'\?|\bOBS\b|\bring\b|\d{3} ?\d{2,4}|https?:|www\.|@|!\s*$|\bklicka\b|\bse nedan\b|\bfrågor\b', re.I)
def bra_mening(s_, p):
    if DALIG.search(s_): return False
    ord_ = [w.lower() for w in re.findall(r'\w{4,}', p['title'])]
    return any(w in s_.lower() for w in ord_[:6]) or p['vendor'].lower() in s_.lower()
def meta(p):
    t = text(p['descriptionHtml'])
    t = ' '.join(x for x in re.split(r'(?<=[.!?])\s+', t) if not DALIG.search(x) or bra_mening(x, p)) or t
    if len(t) < 40: return None, 'saknar källtext'
    ut_ = ''
    for s_ in re.split(r'(?<=[.!?])\s+', t):
        if len(ut_) + len(s_) + (1 if ut_ else 0) > 155: break
        ut_ = (ut_ + ' ' + s_).strip()
        if len(ut_) >= 70: break
    if 70 <= len(ut_) <= 155 and ut_[-1] in '.!?': return ut_, 'hela meningar'
    if len(t) < 70: return None, 'för kort källtext'
    if ut_ and len(ut_) >= 70: return ut_, 'hela meningar'
    s_ = t[:155]
    k = max(s_.rfind(', '), s_.rfind('; '), s_.rfind(' – '))
    s_ = (s_[:k] if k >= 70 else s_[:s_.rfind(' ')]).rstrip(' ,;–-')
    return (s_ + '.' if len(s_) >= 69 else None), ('avkortad' if len(s_) >= 69 else 'för kort källtext')
rader = []; c = collections.Counter()
for p in P:
    sd = (p['seo']['description'] or '').strip(); st = (p['seo']['title'] or '').strip()
    if sd: continue
    m, st_ = meta(p)
    if m and st_ == 'hela meningar' and not bra_mening(m, p): st_ = 'hela meningar, lös koppling till produkten'
    c[st_] += 1
    titel = st or p['title'].strip()
    rader.append([p['id'].split('/')[-1], p['vendor'], p['title'], titel, len(titel), m or '', len(m or ''), st_, 'texter-klara' if 'texter-klara' in p['tags'] else ''])
with open(os.path.join(ut, 'seo_forslag.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['produkt_id', 'marke', 'titel', 'seo_titel', 'seo_titel_tecken', 'seo_beskrivning', 'beskr_tecken', 'kalla', 'textskydd']); w.writerows(rader)
print('alt-rader', len(rader_alt), 'varav första', sum(r[5] == 'första' for r in rader_alt), 'produkter', len({r[1] for r in rader_alt}))
print('seo-rader', len(rader), dict(c), 'seo-titel >60:', sum(r[4] > 60 for r in rader), 'texter-klara:', sum(bool(r[8]) for r in rader))
for r in rader[:6]: print('-', r[2][:50], '|', r[5], f'({r[6]})', '|', r[7])
