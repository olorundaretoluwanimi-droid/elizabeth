#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits, ledger) and audio/cues.json.
Works Town Ep. 1, Elizabeth: cold open; the Works Town title ("This is Works Town." starts 1.2 s into the clip, as the tag lands);
then each chapter opens on its year tag being hung (the narrator says the year as the tag lands).
Shot values: a dict (one scene for the line), or cont(...) to keep the previous scene and add items. 'at': seconds after the line starts, or a negative fraction of it."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 1.15
QUIET = {'h05', 'h06b', 'p05', 'q07', 'f09', 'g09', 'k08', 'l06', 'b04', 'd10', 'e05', 'e06', 'n05', 'n07', 'n08'}

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=110, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
NAA = lambda ctl, desc: f'{desc} · NAA: {ctl} (PUBLIC DOMAIN)'
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, **k)
def pair(Lp, Rp, tag, **k): return dict(type='pair', L=Lp, R=Rp, tag=tag, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
FULL = [0, 0, 1920, 1080]
T = {  # source tags
 'c_orcades': 'THE ORCADES SAILS · c. 1948 · DAVID MOORE · AUSTRALIAN NATIONAL MARITIME MUSEUM (NO KNOWN COPYRIGHT RESTRICTIONS)',
 'n8275496': NAA('A12111, 1/1958/10/8', 'DEPT OF IMMIGRATION'), 'n8275498': NAA('A12111, 1/1958/10/10', 'DEPT OF IMMIGRATION'), 'n8275500': NAA('A12111, 1/1958/10/12', 'DEPT OF IMMIGRATION'),
 'n8275505': NAA('A12111, 1/1958/10/1', 'DEPT OF IMMIGRATION'), 'n8275506': NAA('A12111, 1/1958/10/3', 'DEPT OF IMMIGRATION'), 'n8275507': NAA('A12111, 1/1958/10/2', 'DEPT OF IMMIGRATION'),
 'n8275512': NAA('A12111, 1/1958/10/17', 'DEPT OF IMMIGRATION'), 'n8275513': NAA('A12111, 1/1958/10/18', 'DEPT OF IMMIGRATION'), 'n8275514': NAA('A12111, 1/1958/10/19', 'DEPT OF IMMIGRATION'),
 'n7427184': NAA('A12111, 1/1958/21/1', 'DEPT OF IMMIGRATION'), 'n11739423': NAA('A1200, L22554', 'CLIFF BOTTOMLEY, ANIB'), 'n11707556': NAA('A1500, K2536', 'ANIB'),
 'n11165739': NAA('A1200, L35781', 'ANIB'), 'n11707498': NAA('A1200, L50065', 'JOHN CROWTHER, ANIB'), 'n11707528': NAA('A1200, L50068', 'JOHN CROWTHER, ANIB'),
 'n11793180': NAA('A1200, L50069', 'JOHN CROWTHER, ANIB'), 'n11435432': NAA('A1200, L50072', 'JOHN CROWTHER, ANIB'), 'n7478354': NAA('A12111, 1/1966/13/2', 'DEPT OF IMMIGRATION'),
 'n7456528': NAA('A12111, 1/1968/16/20', 'DEPT OF IMMIGRATION'), 'n7456522': NAA('A12111, 1/1968/16/21', 'DEPT OF IMMIGRATION'), 'n7456524': NAA('A12111, 1/1968/16/22', 'DEPT OF IMMIGRATION'),
 'n7456526': NAA('A12111, 1/1968/16/24', 'DEPT OF IMMIGRATION'), 'n7467003': NAA('A12111, 1/1969/16/8', 'DEPT OF IMMIGRATION'), 'n7467005': NAA('A12111, 1/1969/16/10', 'DEPT OF IMMIGRATION'),
 'n7467007': NAA('A12111, 1/1969/16/12', 'DEPT OF IMMIGRATION'), 'n7501052': NAA('A12111, 1/1963/4/34', 'DEPT OF IMMIGRATION'), 'n30730897': NAA('B942, MOTOR INDUSTRY - GMH [2]', 'GMH ELIZABETH'),
 'c_playford': 'THOMAS PLAYFORD · ANIB, 1963 (PUBLIC DOMAIN)', 'c_calwell': 'ARTHUR CALWELL WELCOMES A BRITISH MIGRANT, 1949 · NLA (PUBLIC DOMAIN)', 'c_gillard': 'PHOTO: MICHAEL COGHLAN (CC BY-SA 2.0)',
 'c_hd65': 'PHOTO: NZ CAR FREAK (CC BY 2.0)', 'c_rail64': 'SOUTH AUSTRALIAN RAILWAYS (CC BY-SA 4.0)', 'c_load64': 'SOUTH AUSTRALIAN RAILWAYS PHOTOGRAPHER (CC BY 4.0)',
 'c_rail82': 'NATIONAL RAILWAY MUSEUM, SA (CC BY-SA 4.0)', 'c_barnes': 'PHOTO: EVA RINALDI (CC BY-SA 2.0)', 'c_vz': 'PHOTO: BANGER_430 (CC BY 2.0)', 'c_vf2': 'PHOTO: GPS 56 (CC BY 2.0)',
 'c_plant12': 'PHOTO: ORDERINCHAOS (CC BY-SA 3.0)', 'c_station': 'PHOTO: PERPETUAL-YEARNING (CC BY 4.0)', 'c_playblvd': 'PHOTO: REGIONVISITOR90 (CC0)', 'c_thruxton': 'PHOTO: REGIONVISITOR90 (CC0)',
 'c_eway': 'PHOTO: REGIONVISITOR90 (CC0)', 'c_kaurna': 'PHOTO: LATERTHANYOUTHINK (CC BY 4.0)',
}
P = lambda img, cap, **k: pr(img, T[img], cap, **k)
H = lambda img, cap=None, **k: hero(img, T[img], cap, **k)
side = lambda img, cap, **k: dict(img=img, cap=cap, **k)
CH = {'plains': ('BEFORE', 'The plains', '', 0), 'c55': ('1955', 'A town named for a Queen', '', 1), 'c58': ('1958', 'The £10 passage', '', 2),
      'fac': ('1958', 'The factory next door', '1958 – 1965', 3), 'kids': ('1962', 'The children', '', 4), 'c85': ('1985', 'Last plant standing', '', 5),
      'c05': ('2005', 'The best year', '', 6), 'c13': ('2013', 'The announcement', '', 7), 'c17': ('2017', 'The last shift', '', 8), 'now': ('NOW', 'Parcels', '', 9)}

S = {
 # ── cold open ──
 'h01': P('c_orcades', 'An emigrant liner sails · c. 1948', maxH=760),
 'h02': P('n8275496', 'Elizabeth, SA · 1958', items=[ST('£A4,600', at=-.4, x=1600, y=860, s=60)]),
 'h03': dict(type='ticket', rows=[dict(a='ADULT', b='£10', at=.2)], stampText='£10', stampAt=-.55, img='n7501052'),
 'h04': pair(side('n7427184', 'The Parringtons, from Britain · Elizabeth, 1958'), side('n11793180', 'GMH Elizabeth · 1964', at=-.42), 'NATIONAL ARCHIVES OF AUSTRALIA (PUBLIC DOMAIN)'),
 'h05': H('c_vf2', 'A red VF II Commodore SS-V Redline · photo 2019', box=FULL, noflash=0, items=[ST('20 OCT 2017', at=.3, x=1520, y=170, s=60), CT(945, 'CLOCKED OFF', at=-.4, x=1500, y=820, s=130)]),
 'h06': dict(type='wall', tag='NATIONAL ARCHIVES OF AUSTRALIA (PUBLIC DOMAIN)', photos=[dict(img='n8275512', x=430, y=480, w=520, h=560, r=-2, at=.15, cap='ELIZABETH · 1958'),
        dict(img='n11739423', x=990, y=500, w=600, h=460, r=1.5, at=-.35, cap='ELIZABETH · 1957'), dict(img='n7467007', x=1530, y=480, w=520, h=520, r=-1, at=-.6, cap='GMH ELIZABETH · 1969')],
        cam=[[0, 960, 540, 1.0, 0], [12, 960, 520, 1.05, 0]]),
 'h06b': P('n11707556', 'Elizabeth, SA · 1957', maxW=1300, grade='s'),
 # ── before ──
 'p02': dict(type='plains', kaurna=.3, places=[dict(id='adelaide', at=-.7)], title=''),
 'p03': P('n11707556', 'Farmland near Salisbury · 1957', grade='s', items=[]),
 'p04': dict(type='plains', places=[dict(id='adelaide', at=0), dict(id='salisbury', at=.3), dict(id='gawler', at=.6), dict(id='elizabeth', at=-.55, hl=1)], items=[ST('3,000 ACRES', at=-.5, x=1560, y=780, s=58), ST('1954', at=-.15, x=1560, y=900, s=58, seed=2)]),
 'p05': P('n8275507', 'Elizabeth, Salisbury beyond · 1958'),
 # ── 1955 ──
 'q02': P('c_playford', 'Thomas Playford, Premier · 1963', maxH=700),
 'q03': typ(['16 NOVEMBER 1955', 'ELIZABETH'], s=110, step=.9, hl=0, img='n8275507', at=.3),
 'q04': P('n8275498', 'Typical houses, Elizabeth · 1958', items=[ST('17 NOV 1955', at=.2, x=1560, y=190, s=56), ST('10 BUBNER ST', at=-.45, x=1560, y=880, s=56, seed=2)]),
 'q05': P('n11707528', 'Town centre, Elizabeth · 1964'),
 'q06': P('n8275505', 'The Housing Trust sign, Elizabeth · 1958'),
 'q07': P('n8275500', 'Houses going up, Elizabeth · 1958'),
 # ── 1958 · £10 ──
 'f02': dict(type='ticket', rows=[dict(a='ADULT', b='£10', at=.32), dict(a='THE REST OF THE FARE', b='AUSTRALIA', at=-.62), dict(a='YOUNGER CHILDREN', b='FREE', at=-.3)], stampText='£10', stampAt=.5, img='c_calwell'),
 'f03': pair(side('n8275496', 'One of 48 house styles · 1958'), side('n8275498', 'Typical houses · 1958', at=-.45), 'NATIONAL ARCHIVES OF AUSTRALIA (PUBLIC DOMAIN)'),
 'f04': dict(type='voyage', go=.2, sail=7.0),
 'f05': pair(side('n7501052', 'Migrants at Outer Harbour, Adelaide · 1963'), side('c_gillard', 'The Gillards\' plaque, Pennington', at=-.45), 'NAA: A12111, 1/1963/4/34 · PHOTO: MICHAEL COGHLAN (CC BY-SA 2.0)'),
 'f06': dict(type='houses', img='n8275500', per=.55, tag='HOUSES: HISTORY TRUST OF SOUTH AUSTRALIA'),
 'f07': pair(side('n8275512', 'Jack Bilsborough · Elizabeth, 1958'), side('n8275513', 'Frank Brown · Elizabeth, 1958', at=-.4), 'NAA: A12111, 1/1958/10/17–18 (PUBLIC DOMAIN)'),
 'f08': P('n11165739', 'Elizabeth from the air · 1960', items=[ST('1960', at=-.55, x=1600, y=200, s=70)]),
 'f09': P('n8275514', 'Bricklayers, Elizabeth · 1958'),
 # ── factory ──
 'g02': dict(type='plains', places=[dict(id='adelaide', at=0), dict(id='woodville', at=.2, al='left'), dict(id='elizabeth', at=-.6), dict(id='plant', at=-.4, hl=1, dy=40)], moves=[dict(**{'from': 'woodville'}, to='plant', at=-.5, dur=1.6)]),
 'g03': P('n11793180', 'GMH Elizabeth · 1964', items=[ST('MAY 1958', at=.3, x=1600, y=180, s=56), ST('1959', at=-.5, x=1600, y=300, s=56, seed=2), ST('1962', at=-.22, x=1600, y=420, s=56, seed=3)]),
 'g04': typ(['1963', 'THE QUEEN TOURS THE PLANT'], s=90, step=.8, hl=0, img='n11793180', at=.3),
 'g05': H('c_hd65', 'A 1965 Holden HD Special · photo 2018', box=FULL, z=[1.0, 1.06], items=[ST('JAN 1965', at=.3, x=1560, y=170, s=60)]),
 'g06': pair(side('c_rail64', 'Holdens loaded on to rail, GMH Elizabeth · 1964'), side('c_load64', 'GMH Elizabeth · 1964', at=-.5), 'SOUTH AUSTRALIAN RAILWAYS (CC BY-SA 4.0 / CC BY 4.0)'),
 'g07': P('n7467005', 'Trim shop, GMH Elizabeth · 1969', items=[CT(23914, 'HOLDEN STAFF · 1964', at=-.45, x=1500, y=870, s=110)]),
 'g08': P('n11707498', 'Elizabeth from the air · 1964', items=[CT(40000, 'PEOPLE · 1965', at=.1, x=1500, y=800, s=110), ST('35% ENGLISH', at=-.4, x=1500, y=960, s=50)]),
 'g09': P('n11739423', 'Lunch time, South Primary · 1957'),
 # ── children ──
 'k02': typ(['7 DECEMBER 1961', 'GLASGOW → ELIZABETH', '21 JANUARY 1962'], s=80, step=1.6, hl=0, img='n7501052', at=.2),
 'k03': P('c_barnes', 'Jimmy Barnes · 2014', maxH=760),
 'k04': P('n8275506', 'Elizabeth North school · 1958', items=[CT(290, 'PUPILS, FIRST DAY', at=-.4, x=1560, y=860, s=110)]),
 'k05': P('n11435432', 'The Rose and Crown, Elizabeth · 1965'),
 'k06': P('n7478354', 'Alderman John Jones, from Cheshire · 1966', items=[CT(9, 'BRITISH-BORN COUNCILLORS', at=-.5, x=1560, y=860, s=130)]),
 'k07': dict(type='wall', tag='DEPT OF IMMIGRATION · NAA: A12111, 1/1968/16/20–24 (PUBLIC DOMAIN)', photos=[dict(img='n7456528', x=380, y=500, w=400, h=420, r=-2, at=-.55, cap='COLIN STENTON'),
        dict(img='n7456522', x=800, y=520, w=400, h=420, r=1.5, at=-.67, cap='BASIL THORNTON'), dict(img='n7456524', x=1220, y=500, w=400, h=420, r=-1, at=-.78, cap='LEN HILL'),
        dict(img='n7456526', x=1630, y=520, w=380, h=420, r=2, at=-.88, cap='JACK SLATER')], cam=[[0, 960, 540, 1.0, 0], [12, 1000, 540, 1.04, 0]], items=[ST('GMH ELIZABETH · 1968', at=.3, x=960, y=150, s=50)]),
 'k08': P('n7467007', 'Body line, GMH Elizabeth · 1969'),
 # ── 1985 ──
 'l02': dict(type='board', from_=220, title='GMH ELIZABETH · 1985', items=[ST('123 HECTARES', at=-.45, x=1180, y=120, s=40), ST('200+ VEHICLES A DAY', at=-.2, x=1600, y=120, s=40, seed=2)]),
 'l03': dict(type='plants', off={'PAGEWOOD': -.25, 'ACACIA RIDGE': -.47, 'WOODVILLE': -.62, 'DANDENONG': -.85}, years={'PAGEWOOD': '1980', 'ACACIA RIDGE': 'MID-1980s', 'WOODVILLE': 'MID-1980s'}),
 'l04': cont(),
 'l05': typ(['WHYALLA SHIPYARD', 'CLOSED 1978'], s=90, step=.9, hl=1, img='c_rail82', at=.2),
 'l06': H('c_rail82', 'Railcars at GMH Elizabeth · 1982', box=[180, 60, 1560, 860]),
 # ── 2005 ──
 'b02': P('c_vz', 'A Holden VZ Commodore · WA, 2008', items=[CT(153026, 'VZ COMMODORES · 2005', at=-.45, x=1440, y=880, s=110)]),
 'b03': P('n30730897', 'Holdens on the line, GMH Elizabeth · 1972', items=[CT(60518, 'EXPORTED · 2005', at=.15, x=1440, y=880, s=110)]),
 'b04': H('c_plant12', 'Holden Elizabeth plant · 2012', box=FULL, z=[1.0, 1.08]),
 # ── 2013 ──
 'd02': dict(type='ledger', img='c_plant12'), 'd03': cont(), 'd04': cont(), 'd05': cont(), 'd06': cont(), 'd07': cont(), 'd08': cont(),
 'd09': typ(['THE GOVERNMENT', 'THE COMPANY', 'THE UNIONS'], s=80, step=.9, img='c_plant12', at=-.12),
 'd10': P('n11793180', 'GMH Elizabeth · 1964'),
 # ── 2017 ──
 'e02': H('c_plant12', 'Holden Elizabeth plant · 2012', box=FULL, z=[1.04, 1.1], items=[CT(98, 'RIGHT FIRST TIME · AUG 2017', post='%', at=.35, x=1460, y=820, s=140)]),
 'e03': H('c_vf2', 'A red VF II Commodore SS-V Redline · photo 2019', box=FULL, z=[1.02, 1.1], items=[ST('FRI 20 OCT 2017', at=.3, x=1500, y=170, s=60)]),
 'e04': dict(type='board', from_=80, to=47, fromW=1600, toW=945, at=.4, dur=2.4, label='WORKERS ON THE LAST DAY', title='20 OCTOBER 2017'),
 'e05': typ(['1948 – 2017', '69 YEARS OF HOLDENS'], s=96, step=.8, hl=0, img='n7467003', at=.1),
 'e06': P('n11793180', 'GMH Elizabeth · 1964'),
 # ── now ──
 'n02': H('c_plant12', 'The plant site · 2012', box=FULL, z=[1.06, 1.12], items=[ST('LIONSGATE BUSINESS PARK', at=.6, x=1350, y=180, s=46)]),
 'n03': dict(type='plains', places=[dict(id='adelaide', at=0), dict(id='salisbury', at=0), dict(id='elizabeth', at=0), dict(id='plant', at=.2, hl=1, dy=40)], items=[ST('OCT 2025', at=.4, x=1560, y=760, s=56), ST('JULY 2026', at=-.3, x=1560, y=880, s=56, seed=2)]),
 'n04': typ([], img='c_plant12', items=[CT(500, 'MILLION DOLLARS', pre='$', at=.1, x=480, y=520, s=130), CT(83000, 'SQUARE METRES', at=-.42, x=960, y=520, s=110),
        CT(400000, 'PARCELS A DAY', at=-.6, x=1440, y=520, s=110), ST('LATE 2028', at=-.25, x=960, y=760, s=70)]),
 'n05': H('c_station', 'Elizabeth station · 2026', box=FULL, grade='m'),
 'n06': H('c_playblvd', 'Playford Boulevard, Elizabeth · 2023', box=FULL, grade='m', items=[CT(9.6, 'UNEMPLOYMENT, CITY OF PLAYFORD · JUNE 2026', post='%', d=1, at=-.55, x=960, y=500, s=170), ST('A YEAR EARLIER: 8.2%', at=-.2, x=960, y=700, s=50)]),
 'n07': dict(type='ticket', list=1, head='WHAT £10 BOUGHT', sub='ELIZABETH, SOUTH AUSTRALIA', stub='1955–2028', img='c_thruxton',
        rows=[dict(a='A passage', at=.1), dict(a='A brick house with a garden', at=.22), dict(a='A job next door, for sixty years', at=.35), dict(a='A town that\'s still theirs', at=.6)]),
 'n08': P('n7427184', 'The Parringtons, from Britain · Elizabeth, 1958'),
 'n09': typ(['NEXT TIME ON WORKS TOWN', 'WITTENOOM'], s=90, step=.9, hl=1),
}
LEDGER = {'d02': ('MAY 2013', 'Ford says it will stop making cars in Australia', ''), 'd03': ('11 DEC 2013', 'GM: Holden to end manufacturing by 2017', '2,900 JOBS'),
          'd03b': ('', 'Of those jobs, at Elizabeth', '1,600'), 'd05': ('2002–2013', 'Federal assistance to Holden', '≈ $1.8 BILLION'),
          'd06': ('GM’S REASONS', 'Strong dollar · high costs · small home market', ''), 'd07': ('20 DEC 2013', 'Productivity Commission interim report due', ''),
          'd08': ('FEB 2014', 'Toyota says it will close too', '')}

# ── timeline ──
scenes, subs, voice, cues, ledger = [], [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.4; prev_ch = None; title_t = None
CARDS = {l['id']: l.get('card') for l in L}
for l in L:
    lid, ch = l['id'], l['chapter']
    if CARDS.get(lid):   # a silent quote card
        c = CARDS[lid]; add(dict(type='card', q=c['q'], who=c['who'], role=c['role'], src=c['src'], img='n8275507'), t); cues.append(dict(k='paper', t=round(t, 3)))
        t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch in CH:   # the chapter's year tag carries its first line
        t += PRE_CARD; yr, title, yrs, idx = CH[ch]
        add(dict(type='tag', year=yr, title=title, years=yrs, idx=idx, line=lid), t); cues.append(dict(k='tag', t=round(t + .45, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=' · '.join(l['subs'])))
        t = max(vt + d + .9, t + 3.8); prev_ch = ch; continue
    prev_ch = ch; vt = t
    if lid == 'h07':   # "This is Works Town." — the title clip starts TAG_IN s before the line, so the words land as the tag catches
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0)); t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
        if last['type'] == 'plants' and lid == 'l04': last['off']['FISHERMANS BEND'] = round(vt - last['t0'] + .3, 3); last['last'] = round(vt - last['t0'] + d * .5, 3)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d
        if 'from_' in sc: sc['from'] = sc.pop('from_')
        add(sc, max(0.0, vt - .25))
    if lid in LEDGER: ledger.append(dict(t=round(vt + .2, 3), d=LEDGER[lid][0], a=LEDGER[lid][1], b=LEDGER[lid][2]))
    if lid == 'd03': ledger.append(dict(t=round(vt + d * .7, 3), d='', a=LEDGER['d03b'][1], b=LEDGER['d03b'][2]))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP)
end = add(dict(type='end', img='c_eway', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['What Happened to Elizabeth? The £10 Town Holden Built',
           'PHOTOGRAPHS · NATIONAL ARCHIVES OF AUSTRALIA: DEPARTMENT OF IMMIGRATION, AUSTRALIAN NEWS AND INFORMATION BUREAU (PUBLIC DOMAIN)',
           'SOUTH AUSTRALIAN RAILWAYS · NATIONAL RAILWAY MUSEUM, SA · AUSTRALIAN NATIONAL MARITIME MUSEUM · NATIONAL LIBRARY OF AUSTRALIA',
           'ORDERINCHAOS · REGIONVISITOR90 · PERPETUAL-YEARNING · MICHAEL COGHLAN · EVA RINALDI · NZ CAR FREAK · GPS 56 · BANGER_430',
           '(CC BY / CC BY-SA / CC0 / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAPS · NATURAL EARTH (PUBLIC DOMAIN)',
           'FIGURES · HISTORY TRUST OF SOUTH AUSTRALIA · SA MEMORY · GOAUTO · CARSALES · CAREXPERT · AP · JOBS AND SKILLS AUSTRALIA',
           'MUSIC · ORIGINAL SCORE']
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, ledger=ledger)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'ticket' and s.get('stampText'): a = s.get('stampAt', -.45); cues.append(dict(k='stamp', t=round(s['t0'] + (a if a >= 0 else -a * s['vd']), 3)))
    if s['type'] == 'voyage': cues.append(dict(k='horn', t=round(s['t0'] + .2, 3)))
for r in ledger: cues.append(dict(k='paper', t=r['t']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['year']} · {s['title']}")
