#!/usr/bin/env python3
"""LÄSER streckkod (EAN) från Velomarkets API för varianter som saknar streckkod i BOS. Skriver inget i Shopify.
Nyckeln läses ur miljövariabeln VELOMARKET_API_KEY (skrivs av David i terminalen med read -s, aldrig i chatten).
Användning: python3 bos_streckkod_velomarket.py saknar_streckkod.csv utfil.csv
Rader med kalla=Velomarket och sku slås upp mot GET /products/{sku}. Max ~1 anrop/s. EAN kontrolleras (8/12/13/14 siffror, kontrollsiffra)."""
import csv, json, os, sys, time, urllib.parse, urllib.request, urllib.error
BASE = 'https://b2b.velomarket.ee/api/v1/reseller'

def gtin_ok(s):
    if not s.isdigit() or len(s) not in (8, 12, 13, 14): return False
    d = [int(c) for c in s]; kontroll = d.pop()
    summa = sum(x * (3 if i % 2 == 0 else 1) for i, x in enumerate(reversed(d)))
    return (10 - summa % 10) % 10 == kontroll

def hamta(sku, nyckel):
    req = urllib.request.Request(f'{BASE}/products/{urllib.parse.quote(sku, safe="")}',
                                 headers={'Authorization': f'Bearer {nyckel}', 'Accept': 'application/json',
                                          'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.load(r)
    except urllib.error.HTTPError as e:
        kropp = e.read().decode('utf-8', 'replace')[:120].replace('\n', ' ').replace(nyckel, '***')
        return '', f'HTTP {e.code}: {kropp}'
    except Exception as e:
        return '', type(e).__name__
    p = j.get('data') or j
    return str(p.get('barcode') or '').strip(), ''

def main():
    nyckel = os.environ.get('VELOMARKET_API_KEY')
    if not nyckel: sys.exit('Sätt VELOMARKET_API_KEY (read -s VELOMARKET_API_KEY; export VELOMARKET_API_KEY)')
    rader = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['kalla'] == 'Velomarket' and r['sku']]
    ut = csv.writer(open(sys.argv[2], 'w', newline='', encoding='utf-8'))
    ut.writerow(['produkt_id', 'variant_id', 'sku', 'titel', 'velomarket_barcode', 'giltig_gtin', 'status'])
    antal = tre = 0
    for r in rader:
        bc, fel = hamta(r['sku'], nyckel)
        status = fel or ('ok' if bc else 'saknar streckkod hos Velomarket')
        if fel.startswith('HTTP 403'):
            tre += 1
            if tre >= 3: print('STOPP: 3 x HTTP 403 i rad:', fel); break
        else: tre = 0
        ut.writerow([r['produkt_id'], r['variant_id'], r['sku'], r['titel'], bc, 'ja' if gtin_ok(bc) else ('nej' if bc else ''), status])
        antal += bool(bc); time.sleep(1.0)
    print(f'{len(rader)} uppslag, {antal} med streckkod')

if __name__ == '__main__':
    main()
