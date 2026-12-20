#!/usr/bin/env python3
"""LÄSER alla aktiva BOS-produkter med bilder (id, alt), SEO och beskrivning till en jsonl-fil. Skriver inget i butiken.
Användning: python3 -I bos_las_media_seo.py utfil.jsonl"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from shopify_api import ShopifyKlient, verifiera_butik
Q = '''query($c:String){products(first:40,after:$c,query:"status:active"){pageInfo{hasNextPage endCursor}
 nodes{id title handle vendor productType tags totalInventory descriptionHtml seo{title description}
 media(first:30){nodes{... on MediaImage{id alt}}}}}}'''
k = ShopifyKlient(); print('Butik:', verifiera_butik(k))
c = None; n = 0
with open(sys.argv[1], 'w') as f:
    while True:
        d = k.graphql(Q, {'c': c})['products']
        for p in d['nodes']:
            f.write(json.dumps(p, ensure_ascii=False) + '\n'); n += 1
        if not d['pageInfo']['hasNextPage']: break
        c = d['pageInfo']['endCursor']
print(n, 'produkter')
