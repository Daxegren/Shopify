#!/usr/bin/env python3
"""BOS: SEO-förslag för produkter utan användbar källtext. LÄSER bara (rest_seo.json från bos_las_media_seo.py), skriver csv.
Texterna byggs av produktens EGEN titel + en saklig kategorifras (inga påhittade specifikationer, inga hälso- eller bäst-påståenden).
Kontroller: beskrivning 70-155 tecken, SEO-titel <=60, märke eller modell med, inga ! eller superlativ.
Användning: python3 -I bos_seo_manuell_forslag.py rest_seo.json ut.csv"""
import json, re, sys, csv, collections
P = json.load(open(sys.argv[1]))
PREF = [(r'^Ultralight children\'s (bicycle|bike)', 'Ultralätt barncykel'), (r'^Bicycle helmet', 'Cykelhjälm'), (r'^Bicycle ', 'Cykel '),
        (r'^Women\'s bicycle', 'Damcykel'), (r'^Saddle ', 'Sadel '), (r'^Pedals ', 'Pedaler '), (r'^Handles ', 'Handtag '), (r'^Grips ', 'Handtag '),
        (r'^Platform pedals ', 'Pedaler '), (r'^Front Fender ', 'Framskärm '), (r'^Treadmill ', 'Löpband '), (r'^Rowing ergometer ', 'Roddmaskin '),
        (r'^Rodd-ergometer ', 'Roddmaskin '), (r'^Creatine complex ', 'Kreatinkomplex '), (r'^Snow boots ', 'Snöskor '), (r'^Adjustable dumbbell stand ', 'Hantelställ '),
        (r'^Grease remover ', 'Avfettningsmedel '), (r'^Frame ear ', 'Ramfäste '), (r'^Dog door for ', 'Hundlucka till '), (r'^Ice cats ', 'Broddar '),
        (r'^Spike bomb ', 'Spikboll '), (r'^Tire milk ', 'Däckvätska '), (r'^Trikitõukeratas ', 'Tricksparkcykel '), (r'^Trikssparkcykel ', 'Tricksparkcykel '),
        (r'^Tirr ', 'Frihjul '), (r'^Ljusset ', 'Cykellampor '), (r'^4in1 \(rull\)uisud ', '4-i-1 rullskridskor '), (r'^2in1 \(rull\)skridskor ', '2-i-1 rullskridskor '),
        (r'^Scooter ', 'Sparkcykel '), (r'^SKS VELOFLEXX 65 mudguards', 'Stänkskärmar SKS Veloflexx 65')]
def rensa(t):
    t = t.strip()
    for a, b in PREF: t = re.sub(a, b, t, flags=re.I)
    t = t.replace('GO!', 'GO'); t = re.sub(r'\s+', ' ', t).strip(' ,')
    return t
# (regex på titel+typ, nyttofras som INTE upprepar kategoriordet i titeln)
R = [
 (r'barnhjälm|hjälm för barn|little nutty|lil. gekko|\bhoot\b', 'skyddar barnets huvud på cykel och sparkcykel'),
 (r'hjälm|helmet', 'skyddar huvudet på cykelturen'),
 (r'barncykel|children|ARX|Talon 20|Kona Hula|Academy', 'för barn som växer in i cyklingen'),
 (r'gravel', 'för asfalt, grusväg och skogsstig'),
 (r'landsväg|TCR', 'för träning och långa pass på asfalt'),
 (r'mountainbike|XTC|Talon', 'för skogsstigar och terräng'),
 (r'elcykel', 'med motorstöd i uppförsbackar och på längre sträckor'),
 (r'fixie', 'enkel och stilren stadscykel'),
 (r'damcykel|Rove|Flourish|Swan|Jolene|Pop Art|Orkan 3 D', 'för vardagscykling i stan och på landet'),
 (r'herrcykel|ungdomscykel|Orkan M|Wagant|Rambler', 'för vardagscykling och motion'),
 (r'^cykel|Cracker|Road Cruiser', 'för vardagscykling och motion'),
 (r'däck|tire milk', 'för underhåll och byte av däck'),
 (r'hjul till sparkcykel|hjul för sparkcykel|wheel', 'för dig som byter eller uppgraderar hjulen på tricksparkcykeln'),
 (r'griptape', 'ger fäste under skorna på tricksparkcykelns däck'),
 (r'stuntscooter|stuntsparkcykel|tricksparkcykel|scooter|sparkcykel', 'för tricks, skatepark och street'),
 (r'rullskridsk|skridsk|skates|inline|alpina', 'för skridskoåkning och lek utomhus'),
 (r'melatonin|bcaa|aminosyra|citrulline|creatine|kreatin|cm3|whey|protein|elektrolyt|collagen|koffein|boogieman', 'kosttillskott för dig som tränar'),
 (r'shaker', 'för proteindrycken och sportdrycken'),
 (r'viktskiv|viktplatta|plates?\b|rubber plate', 'till skivstång och hemmagym'),
 (r'collar|spring lock|safe lock|flip-lock', 'håller vikterna på plats under passet'),
 (r'hantel|dumbbell|hantlar', 'för styrketräning hemma eller i gymmet'),
 (r'kettlebell', 'för styrke- och konditionsträning'),
 (r'lyftstång|skivstång|olympic bar|barbell', 'för tunga lyft i hemmagymmet'),
 (r'gymnastikboll|gymball|gymboll|exercise ball', 'för balans, core och rehab'),
 (r'roddmaskin|rodd|rower|rowing|rowflow', 'för konditionsträning hemma'),
 (r'spinning|speed race|motionscykel|träningscykel|climber|centuri|fitrace', 'för konditionsträning hemma'),
 (r'löpband|treadmill|walkingpad|walking pad', 'för gång och löpning inomhus'),
 (r'crosstrainer', 'för skonsam konditionsträning hemma'),
 (r'boxningssäck|boxing', 'för slagträning hemma eller i gymmet'),
 (r'barnhandskar|kindad|mandalorian|minnie', 'för kalla dagar, i populärt motiv'),
 (r'handskar|gloves', 'ger grepp och skydd under träningen'),
 (r'reflective vest|vest', 'gör dig synlig när du tränar utomhus'),
 (r'akupressur', 'för avslappning efter träningen'),
 (r'bänk|station|strength', 'för styrketräning i gym och hemmagym'),
 (r'matta|floor', 'skyddar golvet under träningsmaskiner'),
 (r'parallette|spikboll|plyo|knästöd|stöd|support|walker|spike mat|lubrication|bulgarian|wrist wraps|spike bomb|stand\b', 'för styrka, rörlighet och återhämtning'),
 (r'barnstol|barnsits|fotstöd|armstöd', 'för att cykla tillsammans med barn'),
 (r'korg|basket', 'för inköp och vardagsbestyr på cykeln'),
 (r'pakethållare|carrier', 'för bagage och väskor på cykeln'),
 (r'väska|ramväska|flaska|flaskhållare', 'för vätska och packning på cykelturen'),
 (r'sadel|saddle', 'för bekväm sittställning på cykeln'),
 (r'pedal', 'till cykeln'),
 (r'handtag|grips|stratus|tactal', 'ger bra grepp på styret'),
 (r'u-lås|vajerlås|lås|surelock|resolute|kilda', 'skyddar cykeln mot stöld'),
 (r'lampa|ljus|dwn|volume', 'för att synas i mörker och dåligt väder'),
 (r'stänkskärm|skärm|fender|mudguard|veloflexx|win wing|toetector', 'skyddar mot vatten och smuts'),
 (r'pump', 'för rätt tryck i däcken'),
 (r'växel|bromsskiva|frihjul|tirr|bromsbelägg|vevlager|kedjeskydd|ramfäste|frame ear|fälgskydd|stöd för bakväxel|adapter', 'för underhåll och reparation av cykeln'),
 (r'kedje|wax|grease|smörj|fett|avfett', 'för smörjning och rengöring av cykeln'),
 (r'klocka', 'gör att du hörs i trafiken'),
 (r'reflekt|klistermärk', 'gör cykeln synlig i mörkret'),
 (r'knäskydd|skydd', 'för säkrare åkning'),
 (r'snöskor|snow', 'för snö och kyla'),
 (r'broddar|ice cats', 'ger bättre grepp på hal is'),
 (r'skyddsplåt|pulk', 'till pulka och vinteraktiviteter'),
 (r'telefon|fodral|iphone', 'fäster mobilen på cykeln'),
 (r'cykelskydd|cover', 'skyddar cykeln mot regn och damm'),
 (r'dog door|hundlucka|amladcykler|sittdyna|cargo', 'till lastcykel'),
 (r'väggfäste|krok', 'för smart förvaring av cykel och utrustning'),
 (r'hexnyck|toolshed|nyckel', 'för cykelunderhåll hemma'),
]
NAMN = {'2kg Dumbbell Bar': 'Hantelstång 2 kg', 'Adjustable Dumbbell Set 15kg': 'Justerbart hantelset 15 kg', 'Exercise Ball 65cm': 'Gymboll 65 cm',
 'Premium Parallettes, Large': 'Parallettes Premium, stor', 'Telescopic Fit Walker': 'Teleskopisk gånghjälp Fit Walker', 'Tennis Elbow Support Premium': 'Tennisarmbågsstöd Premium',
 'Treadmill Lubrication': 'Löpbandssmörjning', 'WalkingPad Core': 'WalkingPad Core, hopfällbart gångband', 'Vivid Spike Mat': 'Spikmatta Vivid',
 'Spike bomb SPOKEY 12kg': 'Spikboll SPOKEY 12 kg', 'Giant Doublespring dricksflaska, 750 ml': 'Dricksflaska Giant Doublespring, 750 ml'}
BAD = re.compile(r'!|bäst|billig|bästa|världens|nr 1', re.I)
def marke(p):
    v = p['vendor'].strip()
    return v if v and v.lower() not in ('velomarket', 'velo') else None
def fras(p, namn):
    key = (namn + ' ' + p['productType']).lower()
    for pat, f in R:
        if re.search(pat, key, re.I): return f
    return None
def stor(p, namn): pass
def kort(t, n):
    if len(t) <= n: return t
    c = t[:n]; k = max(c.rfind(', '), c.rfind(' – '))
    if k > 25: return c[:k].strip(' ,')
    return c[:c.rfind(' ')].strip(' ,')
ut = []; fel = collections.Counter(); sett = collections.Counter()
for p in P:
    namn = NAMN.get(p['title'].strip()) or rensa(p['title']); m_ = marke(p)
    if m_ and m_.lower() not in namn.lower(): namn = f'{namn} från {m_}'
    f = fras(p, namn)
    if not f: fel['ingen kategori'] += 1; ut.append([p['id'].split('/')[-1], p['vendor'], p['title'], '', '', 0, 'ingen kategori']); continue
    stitel = kort(namn, 60)
    nm = namn
    best = None
    for variant in (f'{nm} – {f}. Beställ online hos BEST OF SPORTS.', f'{nm} – {f}. Köp hos BEST OF SPORTS.', f'{nm} – {f}.', f'{kort(nm, 85)} – {f}.'):
        if 70 <= len(variant) <= 155: best = variant; break
    if not best:
        v = f'{kort(nm, 155 - len(f) - 4)} – {f}.'
        if 70 <= len(v) <= 155: best = v
    if not best: fel['längd'] += 1; ut.append([p['id'].split('/')[-1], p['vendor'], p['title'], stitel, '', 0, 'längd']); continue
    if BAD.search(best): fel['förbjudet ord'] += 1; continue
    sett[best] += 1
    ut.append([p['id'].split('/')[-1], p['vendor'], p['title'], stitel, best, len(best), 'ok'])
w = csv.writer(open(sys.argv[2], 'w', newline='')); w.writerow(['produkt_id', 'marke', 'titel', 'seo_titel', 'seo_beskrivning', 'tecken', 'status'])
w.writerows(ut)
print('totalt', len(ut), 'ok', sum(1 for r in ut if r[6] == 'ok'), dict(fel), 'dubbletter-beskrivningar', sum(1 for v in sett.values() if v > 1))
