#!/usr/bin/env python3
"""Förslag på Shopify-standardkategori för okategoriserade Giant/Liv/TENWAYS-cyklar (BOS).
Endast läsning/förslag: skriver CSV + markdown, ändrar inget i butiken.
Användning: python3 -I bos_kategori_cyklar_forslag.py produkter.json utkatalog"""
import json, sys, re, csv, collections, os
T = "gid://shopify/TaxonomyCategory/"
CAT = {
 "Electric Mountain Bikes": T+"sg-4-4-3-5-3", "Electric City Bikes": T+"sg-4-4-3-5-4",
 "Electric Cargo Bikes": T+"sg-4-4-3-5-1", "Electric Bikes": T+"sg-4-4-3-5",
 "Kids' Bikes": T+"sg-4-4-3-17", "Gravel Bikes": T+"sg-4-4-3-16",
 "Road Bikes": T+"sg-4-4-3-11", "Mountain Bikes": T+"sg-4-4-3-10",
 "Hybrid Bikes": T+"sg-4-4-3-9", "City Bikes": T+"sg-4-4-3-2",
}
def foresla(p):
    t = p["title"].lower(); tags = [x.lower() for x in p["tags"]]
    el = "e+" in t or t.startswith("elcykel") or "elcykel" in tags or "el-lastcykel" in t
    if el:
        if "longtail" in t or "lastcykel" in t: return "Electric Cargo Bikes", "säker"
        if re.search(r"fathom|reign|stance|talon e\+|tempt e\+|intrigue|embolden", t): return "Electric Mountain Bikes", "säker"
        if "compact" in t: return "Electric Bikes", "osäker: kan vara hopfällbar"
        return "Electric City Bikes", "säker" if re.search(r"explore|anytour|newtour|roam|allure|amiti|lurra|stormguard|cgo|\bago\b", t) else "osäker"
    if re.search(r"barncykel|balanscykel|push bike|children|arx|talon 20", t): return "Kids' Bikes", "säker"
    if re.search(r"stp 26", t): return "Mountain Bikes", "osäker: dirt jump/ungdom"
    if re.search(r"revolt|devote|rove", t) or "gravelcykel" in tags: return "Gravel Bikes", "säker"
    if re.search(r"defy|propel|tcr|trinity|contend|avail|enviliv|avow|racer|landsväg", t): return "Road Bikes", "säker"
    if re.search(r"talon|stance|xtc|anthem|tempt|embolden|mountainbike", t): return "Mountain Bikes", "säker"
    if re.search(r"attend cs|allure cs|allure rs", t): return "City Bikes", "säker"
    if re.search(r"roam|anytour|flourish|thrive|hybrid|stadscykel", t): return "Hybrid Bikes", "säker"
    return None, "ingen träff"
P = json.load(open(sys.argv[1])); ut = sys.argv[2]; os.makedirs(ut, exist_ok=True)
rows = []
for p in P:
    if p["vendor"] not in ("Giant","Liv","TENWAYS") or p["productType"] not in ("Cyklar","Damcyklar"): continue
    if p["category"] and "Uncategorized" not in p["category"]["fullName"]: continue
    k, s = foresla(p); rows.append((p, k, s))
with open(os.path.join(ut,"forslag.csv"),"w",newline="") as f:
    w = csv.writer(f); w.writerow(["id","vendor","title","nuvarande","foreslagen","taxonomy_id","säkerhet"])
    for p,k,s in rows: w.writerow([p["id"],p["vendor"],p["title"],p["category"]["fullName"] if p["category"] else "",k or "",CAT.get(k,""),s])
c = collections.Counter(k for _,k,_ in rows)
print(len(rows)); [print(v,k) for k,v in c.most_common()]
print("osäkra/ingen träff:"); [print(" ",p["vendor"],p["title"],"→",k,"|",s) for p,k,s in rows if s!="säker"]
