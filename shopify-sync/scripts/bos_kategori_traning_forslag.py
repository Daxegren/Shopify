#!/usr/bin/env python3
"""Förslag på standardkategori för okategoriserade Tunturi/Hammer-produkter (BOS). Läser bara; skriver csv.
Användning: python3 -I bos_kategori_traning_forslag.py produkter.json utkatalog"""
import json, sys, re, csv, collections, os
T = "gid://shopify/TaxonomyCategory/"
# (regex, kategorinamn, id, säkerhet) – första träff gäller
R = [
 (r"konsol|cykelsadel|pedaler|tabletthållare|surfplattehållare|ryggstöd|pulssensorhandtag|reservfjädrar|luftnålar|löpbandsolja|räckesförlängning", "Tillbehör, osäker", "", "osäker"),
 (r"pulsband|pulsbälte|armband.*led", "Heart Rate Monitors", "hb-1-4-13", "osäker"),
 (r"golvmatta|golvskydd|skyddsmatta|puzzlemat|pusselmatta|floor protection|floor mat|matta för träningsmaskiner|träningsmatta", "Floor Protection Mats", "sg-2-8-3", "säker"),
 (r"crosstrainer", "Elliptical Trainers", "sg-2-4-2-1", "säker"),
 (r"löpband", "Treadmills", "sg-2-4-2-5", "säker"),
 (r"roddmaskin", "Rowing Machines", "sg-2-4-2-3", "säker"),
 (r"skiergometer", "Rowing Machines", "sg-2-4-2-3", "osäker"),
 (r"spinningcykel", "Spin Exercise Bikes", "sg-2-4-2-2-3", "säker"),
 (r"minicykel|mini bike", "Mini Exercise Bikes", "sg-2-4-2-2-1", "säker"),
 (r"motionscykel|träningscykel", "Exercise Bikes", "sg-2-4-2-2", "säker"),
 (r"vibrationsplatta", "Vibration Exercise Machines", "sg-2-23", "säker"),
 (r"smithmaskin|full smith", "Weight Lifting Machines & Racks", "sg-2-24-6", "osäker"),
 (r"kabeltorn|multigym|multipress|styrketräningsstation|platinum - |viktmagasin|latsdrag|benspark|träningsmaskin|powerstation", "Weight Lifting Machines with Pulleys", "sg-2-24-6-3", "osäker"),
 (r"skivstångsställning|knäböjsställ|halvställ", "Power Racks", "sg-2-24-6-1", "säker"),
 (r"power tower|träningsställning", "Power Towers", "sg-2-16", "säker"),
 (r"hantelställ|dumbbell stand|dumbbell tower|hyllplan", "Dumbbell Racks", "sg-2-24-1-2-5", "osäker"),
 (r"träningsbänk|powerbänk", "Exercise Benches", "sg-2-7", "säker"),
 (r"kettlebellhandtag|kettlebell.*handtag", "Kettlebells", "sg-2-24-2-2", "osäker"),
 (r"kettlebell", "Kettlebells", "sg-2-24-2-2", "säker"),
 (r"hantellås|fjäderlås|fjäderklämmor|skruvlås|skivstångslås|leverlås|snabblås|quick locks|olympic lock", "Weight Bar Collars", "sg-2-24-1-3", "säker"),
 (r"skivstångsskydd|skivstångsdyna|barpad", "Barbell Pads", "sg-2-24-1-5", "säker"),
 (r"hantel- och skivstångsset|skivstångsset|lyftstångsset|styrketräningsset|tilläggskit|extra vikter", "Weight sets", "", "osäker"),
 (r"hantelstång", "Dumbbells", "sg-2-24-2-1", "osäker"),
 (r"hantel|hantlar|justerbar hantel", "Dumbbells", "sg-2-24-2-1", "säker"),
 (r"skivstång|lyftstång|curlbar|sz-skivstång", "Barbells & Weightlifting Bars", "sg-2-24-1-1", "säker"),
 (r"viktplatta|viktskiv", "Weight Plates", "sg-2-24-2-4", "säker"),
 (r"viktväst", "Weighted Vests", "sg-2-25-3", "säker"),
 (r"ben- och armvikter|vikter tunturi wrist|handleds- och fotvikter|fot- och handledsvikter|ankelrem", "Ankle Weights", "sg-2-25-1", "säker"),
 (r"wrist wraps|handledsskydd", "Wrist wraps", "", "osäker"),
 (r"viktbälte|dipping belt|lyftbälte|eva dipping", "Weight Lifting Belts", "sg-2-24-3", "säker"),
 (r"träningshandskar|fitness gloves|handskar tunturi", "Weight Lifting Gloves & Hand Supports", "sg-2-24-4", "säker"),
 (r"viktväska|bulgarian", "Sandbags", "", "osäker"),
 (r"yogamatta|gymnastikmatta|gymmatta|fitnessmat|träningsmatta tunturi nbr|2in1|cork tpe yoga", "Yoga & Pilates Mats", "sg-2-26-3", "säker"),
 (r"yogablock", "Yoga blocks", "", "osäker"),
 (r"gymbollöverdrag", "Tillbehör, osäker", "", "osäker"),
 (r"slam ball|stoppad boll", "Slam Balls", "sg-2-15-2", "säker"),
 (r"medicinboll|wall ball|väggboll", "Medicine Balls", "sg-2-15", "säker"),
 (r"gymnastikboll|träningsboll.*gymball|träningsboll tunturi gymball|fitnessboll", "Exercise Balls", "sg-2-5", "säker"),
 (r"balansplatta|balansbräda|balance trainer|balance pad", "Balance Trainers", "sg-2-3", "osäker"),
 (r"stretchband|motståndsband|gymnastikband|träningsband|stretchgummi|tubing|power band|resistance", "Exercise Bands & Loops", "sg-2-6", "säker"),
 (r"pilatesring", "Yoga & Pilates Rings", "sg-2-26-6", "säker"),
 (r"hopprep|jump rope|jumprope", "Jump Ropes", "sg-2-4-3", "säker"),
 (r"battle rope|träningsrep", "Battle Ropes", "sg-2-28", "säker"),
 (r"väggfäste|markankare|förvaringskrok|tricepsrep|bicepsfäste|handles", "Tillbehör, osäker", "", "osäker"),
 (r"massagepistol-tillbehör", "Tillbehör, osäker", "", "osäker"),
 (r"massagepistol", "Massage Guns", "hb-3-11-8-1-2", "säker"),
 (r"massagerulle|foam roller", "Foam Rollers", "sg-2-12", "säker"),
 (r"akupressur", "Acupressure Mats & Cushions", "hb-3-11-8-2-1", "säker"),
 (r"massagebollar", "Massage balls", "", "osäker"),
 (r"hula hoop", "Hula Hoops", "tg-5-23-8-2", "säker"),
 (r"trampolin", "Fitness Trampolines & Rebounders", "sg-2-4-4", "säker"),
 (r"boxningshandskar", "Fight Gloves", "sg-1-4-1-4-2", "säker"),
 (r"boxningssäck|speedball|head guard", "Boxing", "sg-1-4-2-4-3", "osäker"),
 (r"pull-up|pull up|dörrstång|chinning", "Pull Up Bars", "sg-2-17-3", "säker"),
 (r"armhävningsstöd|push-up", "Push Up & Pull Up Bars", "sg-2-17", "säker"),
 (r"magträningshjul", "Ab Wheels", "sg-2-1-2", "säker"),
 (r"inversionsstövlar", "Inversion Boots", "sg-2-14-5", "säker"),
 (r"träningsbox|plyo", "Plyometric Boxes", "sg-2-31", "säker"),
]
def foresla(p):
    t = p["title"].lower()
    for rx, namn, i, s in R:
        if re.search(rx, t): return namn, (T+i if i else ""), (s if i else "osäker")
    return "", "", "ingen träff"
P = json.load(open(sys.argv[1])); ut = sys.argv[2]; os.makedirs(ut, exist_ok=True)
rows = [(p,)+foresla(p) for p in P if p["vendor"] in ("Tunturi","Hammer") and (not p["category"] or "Uncategorized" in p["category"]["fullName"])]
with open(os.path.join(ut,"forslag.csv"),"w",newline="") as f:
    w = csv.writer(f); w.writerow(["id","vendor","title","nuvarande","foreslagen","taxonomy_id","säkerhet"])
    for p,n,i,s in rows: w.writerow([p["id"],p["vendor"],p["title"],p["category"]["fullName"] if p["category"] else "",n,i,s])
print(len(rows), collections.Counter(s for *_,s in rows))
c = collections.Counter(n for _,n,i,s in rows if s=="säker")
for n,v in c.most_common(): print(v,n)
print("--- osäkra/ingen träff")
for p,n,i,s in rows:
    if s!="säker": print(p["vendor"][:2],"|",p["title"][:70],"→",n,"|",s)
