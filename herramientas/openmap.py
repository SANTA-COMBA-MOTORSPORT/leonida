"""Integra los datos del «Open GTA 6 Map» (fbritoferreira/gta6, CC BY 4.0).

Cambios hechos sobre los datos originales: coordenadas convertidas a metros del juego,
nombres de categorías traducidos al español, entradas emparejadas con las listas de la app
y agrupadas por tipo. Fuente: https://github.com/fbritoferreira/gta6
"""
import json, re, unicodedata, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(HERE, 'openmap', 'locations.json')))


def norm(s):
    s = str(s).replace('’', "'").replace('–', '-')
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def gxy(u):
    return [round(u['x'] * 32 - 16384), round(16384 - u['y'] * 32)]


def dedupe(src):
    # la comunidad a veces sube el mismo punto dos veces (mismo tipo y nombre a menos de 40 m): se deja uno
    keep, seen = [], {}
    for u in sorted(src, key=lambda u: u['id']):
        k = (u['kind'], norm(re.sub(r'\s*\((Standard|Rare|Legendary)\)', '', u['name'], flags=re.I)) if u['kind'] != 'card' else norm(u['name']))
        x, y = gxy(u)
        if any(abs(x - a) < 40 and abs(y - b) < 40 for a, b in seen.get(k, [])):
            continue
        seen.setdefault(k, []).append((x, y)); keep.append(u)
    return keep


SRC = dedupe(SRC)


def oid(u):
    # id estable y corto (<= 32): tipo + crc del id original
    import zlib
    return 'om_' + re.sub(r'[^a-z]', '', u['kind'])[:6] + '_' + format(zlib.crc32(u['id'].encode()), '08x')


def kind(k, t=None):
    return [u for u in SRC if u['kind'] == k and (t is None or u['type'] == t)]


AREA_ES = {None: '', 'None': ''}


# fotos revisadas a mano: «malas» = de noche, tapadas por una persona o sin el coche a la vista; «estudio» = foto limpia del vehículo
REV = json.load(open(os.path.join(HERE, 'fotos_revisadas.json'))) if os.path.exists(os.path.join(HERE, 'fotos_revisadas.json')) else {'malas': [], 'estudio': []}
MALAS, ESTUDIO, SITIO = set(REV['malas']), set(REV['estudio']), set(REV.get('sitio', []))
ZONAS = [(n, v[0], v[1]) for n, v in json.load(open(os.path.join(HERE, 'zonas.json'))).items()]


def where(u):
    a = u.get('area')
    if a not in (None, 'None', ''):
        return a
    # sin barrio en los datos: el barrio conocido más cercano, para distinguir puntos con el mismo nombre
    x, y = gxy(u)
    n, d = min(((z, (zx - x) ** 2 + (zy - y) ** 2) for z, zx, zy in ZONAS), key=lambda t: t[1])
    return 'cerca de ' + n if d < 1800 ** 2 else ''


def integrate(sections, reqs, it, grp):
    POS = {}          # id de la app -> [x, y, 'o']
    global ALT
    ALT = {}          # títulos con varias copias: todas las posiciones
    used = set()
    G = {g['id']: g for s in sections for g in s['groups']}
    S = {s['id']: s for s in sections}

    def place(item_id, u):
        POS[item_id] = gxy(u) + ['o']
        used.add(u['id'])

    def match_group(gid, cands, key=lambda it_: it_['n'], prefer=None):
        """Empareja por nombre normalizado; con nombres repetidos usa `prefer(item, cand)` para elegir."""
        pool = list(cands)
        for item in G[gid]['items']:
            n = norm(key(item))
            opts = [u for u in pool if norm(re.sub(r'^[^:]+: ', '', u['name'])) == n or norm(u['name']) == n]
            if not opts:
                continue
            if prefer and len(opts) > 1:
                opts.sort(key=lambda u: prefer(item, u))
            u = opts[0]
            place(item['i'], u)
            pool.remove(u)
        return pool

    # ---- Bancos y cámaras: el nombre se repite en Ocean Beach; las cámaras son los «Large bank»
    banks = kind('bank')
    big = lambda u: 'Large bank' in (u.get('description') or '')
    left = match_group('camaras', banks, key=lambda i: i['n'].replace(' (cámara)', '').replace(' (2ª)', ''), prefer=lambda i, u: 0 if big(u) else 1)
    match_group('bancos', left, prefer=lambda i, u: 1 if big(u) else 0)
    match_group('prestamos', kind('payday'))
    ALIAS = {'Akoya Jewelers': 'Ayoka Jewelers', 'White Sands Jewelry Pawn': 'White Sand Jewelry Pawn'}
    match_group('alunizaje', kind('smash'), key=lambda i: ALIAS.get(i['n'], i['n']))

    # ---- Bandas: nombres directos y las «Robbery Opportunity» identificadas por banda y descripción
    gangs = kind('gang')
    alias = {
        'Stash House': 'gang-operation-008', 'M7 Compound': 'gang-operation-010', 'Weed Grow': 'gang-operation-009',
        'Biker Hideout': 'gang-operation-013', 'Illegal Sneaker Trade': 'gang-operation-017', 'Parlor Apartments': 'gang-operation-019',
        'Saber Shipping Facility': 'gang-operation-024', 'Saber Shipping Yard': 'gang-operation-022',
    }
    byid = {u['id']: u for u in gangs}
    for item in G['bandas']['items']:
        if item['n'] in alias:
            place(item['i'], byid[alias[item['n']]])
    rest = [u for u in gangs if u['id'] not in used]
    for item in G['bandas']['items']:
        if item['i'] in POS:
            continue
        n = norm(item['n'].replace('Sound4Sond', 'Sound4Sound'))
        for u in rest:
            if norm(re.sub(r'^[^:]+: ', '', u['name'])) == n:
                place(item['i'], u); rest.remove(u); break
    for item in G['bandas']['items']:
        if item['n'] == 'Sound4Sond Studio':
            item['n'] = 'Sound4Sound Studio'

    # ---- Tesoros de Kenton
    tre = {norm(u['name']).replace(' treasure', '').replace(' 1 7', ''): u for u in kind('treasure')}
    for item in G['kenton']['items']:
        u = tre.get(norm(item['n']))
        if u:
            place(item['i'], u)

    # ---- Meditación: los 10 sitios (cada uno vale para Jason y para Lucia)
    med = {norm(u['name']).replace(' meditation', '').replace('jason s house', 'casa de jason').replace('ascent', 'ascent mountain'): u for u in kind('meditation')}
    for item in G['meditacion']['items']:
        base = norm(re.sub(r' · (Jason|Lucia)$', '', item['n']).replace(' (balcón)', ''))
        u = med.get(base)
        if u:
            place(item['i'], u)

    # ---- WAiNK: las 91 con nombre sustituyen a las listas parciales
    for gid, t, title in (('waink_m', 'WAiNK landmark', 'Monumentos'), ('waink_c', 'WAiNK curiosity', 'Curiosidades'), ('waink_s', 'WAiNK sculpture', 'Esculturas')):
        us = sorted(kind('waink', t), key=lambda u: u['name'])
        G[gid]['items'] = [it(oid(u), u['name'], where(u)) for u in us]
        G[gid]['t'] = f"WAiNK · {title} ({len(us)})"
        G[gid].pop('note', None)
        for u in us:
            place(oid(u), u)
    G['waink_m']['note'] = 'Los 91 sitios con nombre del mapa abierto. Si escaneas alguno que no esté, súmalo en «Otros escaneos».'
    for item in G['waink_o']['items']:
        item['m'] = 21

    # ---- Lecturas: una posición por título (la primera copia); se añaden los títulos que faltaban
    mags = [u for u in kind('magazine') if not re.match(r'(Styling|Tattoo) Magazine', u['name'])]
    def title_of(u):
        n = re.sub(r'\s+\d+$', '', u['name'])
        n = re.sub(r'^Book: ', '', n).replace(' (Book)', '')
        return n
    titles, copies = {}, {}
    for u in sorted(mags, key=lambda u: u['name']):
        titles.setdefault(norm(title_of(u)), u)
        copies.setdefault(norm(title_of(u)), []).append(gxy(u))
    syn = {'dicked down deep in space': 'dicked down in deep space', 'the cowboy s prayer is to die young': 'the cowboy s prayer',
           'wizard wang': 'children of wizard wang', '11 59 survivalist culture': '11 59', 'peche 69': 'peche', 'bombazo 2342': 'bombazo',
           'high rollerz 37': 'high rollerz'}
    got = set()
    for item in G['lecturas']['items']:
        n = norm(re.sub(r' #\d+$', '', item['n']))
        n = syn.get(n, n)
        if n in titles:
            place(item['i'], titles[n]); got.add(n)
            if len(copies[n]) > 1: ALT[item['i']] = copies[n]
    extra = [u for k, u in titles.items() if k not in got]
    slots = [i for i in G['lecturas']['items'] if i['n'].startswith('Lectura sin identificar')]
    for item, u in zip(slots, extra):
        item['n'] = title_of(u); item['s'] = where(u); place(item['i'], u)
    for u in extra[len(slots):]:
        nid = oid(u)
        G['lecturas']['items'].insert(len(G['lecturas']['items']) - 7, it(nid, title_of(u), where(u)))
        place(nid, u)
    G['lecturas']['t'] = f"Revistas, libros y cómics ({len(G['lecturas']['items'])})"
    G['lecturas']['note'] = 'Las guías hablaban de 27 + 7 intercambios; el mapa de IGN marca 29 revistas. Cada título cuenta una vez: en el mapa sale una de sus copias.'
    swaps = {re.search(r'(\d+)$', u['name']).group(1): u for u in kind('bookswap') if re.search(r'Swap \d+$', u['name'])}
    for item in G['lecturas']['items']:
        m = re.match(r'Intercambio de libros (\d)', item['n'])
        if m and m.group(1) in swaps:
            u = swaps[m.group(1)]; place(item['i'], u)
            item['s'] = where(u) or 'Intercambio de libros'

    # ---- Grupos nuevos con nombre y posición
    def newgroup(gid, title, us, sub=None, note=None, cl=True, name=None):
        items = []
        for u in us:
            i = it(oid(u), name(u) if name else u['name'], sub(u) if sub else where(u))
            f = re.sub(r'^screenshots/', '', u.get('screenshot') or '')
            if re.fullmatch(r'[\w.-]+\.(webp|jpe?g|png)', f, re.I) and f not in MALAS: i['img'] = f
            if i.get('img') in SITIO: i['fs'] = 1  # captura en el sitio (sirve para encontrarlo), no foto de estudio
            items.append(i); place(i['i'], u)
        g = grp(gid, f"{title} ({len(items)})", items, note)
        if cl: g['cl'] = 1
        return g

    num = lambda u: [int(x) for x in re.findall(r'\d+', u['name'])] or [0]
    golpes = S['golpes']['groups']
    gi = [g['id'] for g in golpes].index('atracos')
    at_t = newgroup('at_tiendas_g', 'Atracos · Tiendas 24h', sorted(kind('store', 'Convenience store'), key=lambda u: u['name']), cl=False,
                    note='Para el 100% cuentan 50 atracos entre tiendas, licorerías y comida rápida (91 en total según el juego).')
    at_l = newgroup('at_licor_g', 'Atracos · Licorerías', sorted(kind('store', 'Liquor store'), key=lambda u: u['name']))
    at_c = grp('at_comida_g', 'Atracos · Comida rápida', [it('at_comida', 'Locales de comida rápida atracados', 'Aún sin posiciones publicadas', m=21)])
    towatm = newgroup('cajeros_g', 'Cajeros remolcables', sorted(kind('towatm'), key=lambda u: (where(u), u['id'])), name=lambda u: 'Cajero remolcable',
                      note='Te los llevas con grúa. No cuentan para el 100%, pero dan dinero.')
    safes = newgroup('cajas_g', 'Cajas fuertes', sorted(kind('safe'), key=lambda u: u['name']))
    golpes[gi:gi + 1] = [at_t, at_l, at_c]
    golpes[:] = [g for g in golpes if g['id'] != 'otros_golpes'] + [towatm, safes]
    # vehículos de encargo y especiales
    req_v = kind('vehicle', 'Vehicle request')
    enc = G['encargos_veh']
    enc['items'] = [i for i in enc['items'] if i['i'] != 'destacados']
    golpes.append(newgroup('pedidos_g', 'Coches que piden Moses y Randy', req_v, cl=False,
                           name=lambda u: re.sub(r" \((Moses|Randy)'s request\)", '', u['name']),
                           sub=lambda u: ('Encargo de Moses' if 'Moses' in u['name'] else 'Encargo de Randy') + (' · ' + where(u) if where(u) else '')))

    esp = sorted(kind('vehicle', 'Standout vehicle') + kind('vehicle', 'Vehicle spawn'), key=lambda u: u['name'])
    SETS = {'Leonida Man': 'Leonida Man', 'Ultra-Luxe': 'Ultralujo', 'Girlypop': 'Girlypop', 'Blinged Up': 'Con bling', 'Retro': 'Retro',
            'Street Racer': 'Carreras callejeras', 'Swamp Style': 'Estilo pantano', 'Stock Car': 'Stock car', 'Clout Chaser': 'Clout Chaser',
            'Patriot': 'Patriota', 'Fine Art': 'Arte', 'Demolition Derby': 'Derbi de demolición', 'DriveShaft Famous': 'DriveShaft Famous',
            'Hot Rods': 'Hot rods', 'All-Terrain': 'Todoterreno', 'Chopper': 'Choppers', 'Ripped & Shredded': 'Ripped & Shredded', 'Throwback': 'Clásicos',
            'Mudder': 'Barro', 'Race Bikes': 'Motos de carreras', 'Lowriders': 'Lowriders', 'Pedal Power': 'Bicis', 'Donks': 'Donks', 'Topper': 'Topper',
            'Law & Order': 'Ley y orden'}
    def vset(u):
        m = re.match(r'Set: ([^;]+);', u.get('description') or '')
        return m.group(1).strip() if m else ''
    def vtxt(u): return u['name'] + ' ' + (u.get('description') or '')
    def is_drift(u): return re.search(r'drift', vtxt(u), re.I) is not None
    VAN = r'youga|burrito|rumpo|boxville|journey|moocher|speedo|pony|bison|walton|bobcat|slamvan|sovereign|nightblade|bobber|caddy|boomazoom'
    def is_race(u):
        if re.search(VAN, u['name'], re.I): return False  # furgonetas, autocaravanas y choppers de la serie DriveShaft no son de carreras
        d = re.sub(r'(near|at|by|behind|outside|found|discovered|parked)[^.;]*(raceway|speedway)', '', vtxt(u), flags=re.I)  # «cerca del circuito» no cuenta
        return vset(u) in ('Stock Car', 'Street Racer', 'Race Bikes', 'Demolition Derby', 'DriveShaft Famous') or \
            re.search(r'racing|race car|rally|derby|track[- ]ready|track racing|track livery|dirt track', d, re.I) is not None
    OFF = r'off.?road|4x4|lifted|monster truck|mudder|all.terrain|buggy|big wheels|large tires|\b(rancher|bison|sandking|kamacho|mesa|rebel|caracara|verus|hellion|walton|yosemite|terminus|liberator|reclaimer|dubsta|mammoth patriot|patriot \'92|bf injection|dune|blazer|outlaw|winky|crusader|riata|everon|brawler|trophy truck|sandstorm|marshall)\b'
    NOCAR = r'boomazoom|airboat|boat|sea sparrow|squalo|jet ?ski|seashark|plane|heli|phantom|bobber|fcr|sanchez|manchez|esskey|bati|double-t|alvino|enduro|hakuchou|daemon|faggio|pcj|ruffian|akuma|hexer|chopper|scooter|bmx|bicycle|bike|caddy'
    def is_off(u):
        if re.search(NOCAR, u['name'], re.I): return False
        return vset(u) in ('All-Terrain', 'Mudder') or re.search(OFF, vtxt(u), re.I) is not None
    def vinfo(u):
        d = (u.get('description') or '').lower(); t = []
        if 'no tracker' in d or 'without a tracker' in d: t.append('sin localizador')
        elif 'advanced tracker' in d: t.append('localizador avanzado')
        elif 'standard tracker' in d or 'has a tracker' in d: t.append('con localizador')
        if 'key cloner' in d: t.append('necesita clonador de llaves')
        if 'cutter' in d or 'scoop container' in d: t.append('dentro de un contenedor SCOOP (cortador)')
        if 'barn' in d: t.append('en un granero')
        elif 'garage' in d: t.append('en un garaje')
        if 'gta+' in d: t.append('solo GTA+')
        if vset(u): t.insert(0, 'colección ' + SETS.get(vset(u), vset(u)))
        w = where(u)
        return ' · '.join(([w] if w else []) + t) or 'Vehículo especial'
    TUNER = [('Karin Futo \'85', 'RWD', 'Toyota AE86', 1), ('Übermacht Sentinel \'85', 'RWD', 'BMW E30 M3', 1), ('Fathom FR36', 'RWD', 'Infiniti G35', 1),
             ('Übermacht Apoc', 'RWD', 'BMW M6', 0), ('Übermacht Cypher', 'RWD', 'BMW M2', 0), ('Emperor Vectre', 'RWD', 'Lexus RC F', 0),
             ('Karin Feroci \'98', 'RWD', 'Lexus GS 300', 0), ('Karin Intruder', 'RWD', 'Infiniti Q45', 0), ('Benefactor Schafter S', 'RWD', 'Mercedes Clase C', 0),
             ('Benefactor Schafter V12', 'RWD', 'Brabus E V12', 0), ('Albany V-STR', 'RWD', 'Cadillac CTS-V', 0), ('Bravado Buffalo \'07', 'RWD', 'Dodge Charger', 0),
             ('Bravado Buffalo \'19', 'RWD', 'Dodge Charger 2015', 0), ('Obey Tailgater S', 'RWD', 'Audi RS3 Sedán', 0), ('Annis Elegy \'90', 'AWD', 'Nissan Skyline GT-R', 0),
             ('Annis Drifter Elegy', 'AWD', 'Skyline preparado para drift', 1), ('Emperor Sultan', 'AWD', 'Lexus IS / Evo / Impreza', 0), ('Obey 8F Drafter', 'AWD', 'Audi RS5', 0),
             ('Vapid Lowline', 'AWD', 'Ford Taurus', 0), ('Benefactor Dubsta', 'AWD', 'Mercedes Clase G (SUV)', 0), ('Dundreary Landstalker XL', 'AWD', 'Lincoln Navigator (SUV)', 0),
             ('Übermacht Rebla GTS', 'AWD', 'BMW X5 (SUV)', 0), ('Vapid Montagne', '', 'Ford Explorer (SUV)', 0), ('Maibatsu Penumbra FF \'97', 'FWD', 'Mitsubishi Eclipse', 0),
             ('Maibatsu Penumbra (homenaje a Paul Walker)', 'FWD', 'Eclipse de Fast & Furious', 0), ('Maibatsu Penumbra', 'FWD', 'Mitsubishi Eclipse / Audi TT', 0),
             ('Dinka Blista \'85', 'FWD', 'Honda CR-X', 0), ('Dinka Sugoi', 'FWD', 'Honda Civic Type R', 0), ('BF Greta', 'FWD', 'Volkswagen Jetta', 0),
             ('Declasse Akane', 'FWD', 'Chevrolet Sonic', 0), ('Obey Animus', '', 'Audi A7 Sportback', 0), ('Bravado Bogan', '', 'Chrysler Sebring', 0),
             ('Declasse Impaler \'80', '', '', 0), ('Pfister Comet \'88', '', '', 0), ('Karin Allander', '', 'SUV', 0), ('Gallivanter Baller', '', 'SUV', 0),
             ('Declasse Granger 3600LX', '', 'Chevrolet Suburban (SUV)', 0)]
    TR = {'RWD': 'tracción trasera', 'AWD': 'tracción total', 'FWD': 'tracción delantera'}
    TK = r'\b(futo|sentinel|fr36|apoc|cypher|vectre|feroci|intruder|schafter|v-str|buffalo|tailgater|elegy|sultan|drafter|lowline|penumbra|blista|sugoi|greta|akane|animus|bogan|impaler|comet \'88|landstalker|rebla|montagne|allander|baller|granger)\b'
    SUV = r'\b(dubsta|landstalker|rebla|montagne|allander|baller|granger)\b'
    def is_tuner(u): return re.search(TK, u['name'], re.I) is not None and not re.search(NOCAR, u['name'], re.I)
    _vinfo = vinfo
    def vinfo(u):
        t = _vinfo(u)
        if is_tuner(u) or is_drift(u) or re.search(r'\bdubsta\b', u['name'], re.I): t += ' · admite ruedas de drift (Tuner)'
        return t
    tun = grp('tuner_g', f'Modelos que admiten el kit de drift ({len(TUNER)})',
              [it('tn_' + re.sub(r'[^a-z0-9]', '', norm(n))[:26], n, ' · '.join(x for x in ((TR.get(d, '') + (' · el mejor para drift' if best else '')), ('se parece a ' + b) if b else '') if x) or 'Tuner')
               for n, d, b, best in TUNER],
              'Son los coches de especialidad Tuner: en Vice Auto Customs (Vice-Dale, zona de Balsero, junto a Rockridge) les puedes poner ruedas de drift, suspensión y el Drift Setup Kit. Los mejores son los de tracción trasera. Si es robado y tiene localizador, regístralo antes en un Pay \'n\' Spray. Para saber si un coche es Tuner: escanéalo con WAiNK o mira la especialidad abajo a la derecha al conducirlo.')
    v_drift = [u for u in esp if is_drift(u) or (is_tuner(u) and not re.search(SUV, u['name'], re.I))]
    v_race = [u for u in esp if u not in v_drift and is_race(u)]
    v_off = [u for u in esp if u not in v_drift and u not in v_race and is_off(u)]
    v_rest = [u for u in esp if u not in v_drift + v_race + v_off]
    dsc = S['descubrimiento']['groups']
    dsc[0:0] = [
        newgroup('veh_4x4_g', 'Para robar · Todoterrenos y 4x4', v_off, sub=vinfo, cl=False,
                 note='4x4, pickups preparadas, buggies y coches de barro con su sitio exacto. En cada uno pone si lleva localizador o necesita el clonador de llaves.'),
        newgroup('veh_carr_g', 'Para robar · De carreras', v_race, sub=vinfo, cl=False,
                 note='Stock cars, coches de circuito, derbi de demolición y motos de carreras. Las piezas de carreras (ruedas de rally, drag y circuito) se ponen en Whisler Motorsport, en Kelly.'),
        newgroup('veh_drift_g', 'Para robar · Para drift', v_drift, sub=vinfo, cl=False,
                 note='Coches especiales con sitio que admiten ruedas de drift en Vice Auto Customs (Tuner). El Annis Drifter Elegy ya viene preparado y está en un garaje del circuito de Gellhorn.'),
        tun,
        newgroup('especiales_g', 'Para robar · Resto de vehículos especiales', v_rest, sub=vinfo,
                 note='Coches y motos únicos o difíciles de encontrar, con su sitio. Escanéalos para la base de datos.')]

    # ---- Coleccionables
    col = S['coleccionables']['groups']
    cardset = {norm(i['n']).replace('the ', ''): i['i'] for i in G['cromos']['items']}
    def card_link(u):
        for raw in (u['type'], u['name'].split(' card')[0] if ' card' in u['name'].lower() else ''):
            t = norm(raw.replace(' card', '').replace('card-', '').replace('-', ' '))
            if not t or t == 'collectible': continue
            t = re.sub(r'^americas', 'america s', t).replace('right wing america s hero', 'right wing').replace('right wing', 'right wing america s hero').replace('ed comics universe', 'ed comics').replace('ed comics', 'ed comics universe')
            for k, v in cardset.items():
                if t == k or t in k or k in t:
                    return v
        return None
    cards = sorted([u for u in kind('card') if not re.search(r'loot box', u['name'], re.I)], key=lambda u: (u['type'], u['name']))
    cg = newgroup('cromos_mapa', 'Cromos en el mapa', cards, sub=lambda u: re.sub(r' card$', '', u['type']).replace('card-', '').replace('-', ' ').title() + (' · ' + where(u) if where(u) else ''),
                  note='Al marcar uno en el mapa se suma solo al contador de su set.')
    for i, u in zip(cg['items'], cards):
        lk = card_link(u)
        if lk: i['lk'] = lk
    col.insert([g['id'] for g in col].index('cromos') + 1, cg)
    G['murales']['items'] = []
    for u in sorted(kind('mural'), key=lambda u: u['name']):
        i = it(oid(u), u['name'].replace('1010 Mural: ', ''), where(u)); G['murales']['items'].append(i); place(i['i'], u)
    G['murales']['t'] = 'Murales 1010 (5)'
    pl = sorted(kind('playlist'), key=lambda u: u['name'])
    G['expl']['items'] = [i for i in G['expl']['items'] if i['i'] != 'playlists']
    col.append(newgroup('playlists_g', 'Listas de reproducción: partes', pl, cl=False, note='Son 2 listas (The Sniper of La Perle y The Vault Radio) repartidas en 7 partes.'))
    isfl = lambda u: re.search(r'cocaine flamingo|flamenco', u['name'], re.I) is not None
    col.append(newgroup('paquetes_g', 'Paquetes ocultos', sorted([u for u in kind('package') if not isfl(u)], key=lambda u: u['name']), note='Extras: no cuentan para el 100%.'))
    col.append(newgroup('meteoritos_g', 'Meteoritos', kind('meteorite'), sub=lambda u: where(u) or 'Fragmento de meteorito', note='Extras: no cuentan para el 100%.'))
    col.append(newgroup('botellas_g', 'Mensajes en botella', sorted(kind('bottle'), key=lambda u: num(u))))
    col.append(newgroup('sucesos_g', 'Sucesos aleatorios', sorted(kind('event'), key=lambda u: u['name'])))
    col.append(newgroup('armas_g2', 'Armas especiales', sorted(kind('weapon'), key=lambda u: u['name'])))
    # flamencos con sitio: cada uno suma al contador de flamencos
    fls = kind('flamingo')
    for u in [u for u in kind('package') if isfl(u)]:
        x, y = gxy(u)
        if all((x - a) ** 2 + (y - b) ** 2 > 60 ** 2 for a, b in map(gxy, fls)): fls.append(u)
    fl = newgroup('flamencos_mapa', 'Flamencos de cocaína en el mapa', sorted(fls, key=lambda u: (where(u), u['name'])),
                  name=lambda u: u['name'].replace('Cocaine Flamingo', 'Flamenco').replace('Flamenco: ', 'Flamenco · '),
                  note='Al marcar uno se suma solo al contador de flamencos.')
    for i in fl['items']: i['lk'] = 'flamencos'
    col.insert([g['id'] for g in col].index('flamencos') + 1, fl)
    col.append(newgroup('arte_g', 'Arte urbano de Ahol', sorted(kind('streetart'), key=lambda u: u['name']),
                        name=lambda u: u['name'].replace('Ahol Street Art', 'Arte de Ahol'), note='Extras del mapa de la comunidad.'))
    rl = newgroup('relojes_g', 'Relojes de lujo', sorted(kind('other', 'Luxury Watch'), key=lambda u: u['name']), note='Cuentan como estilos descubiertos: al marcar uno se suma a ese contador.')
    for i in rl['items']: i['lk'] = 'estilos'
    col.append(rl)
    est = [u for u in SRC if u['kind'] == 'magazine' and (u['type'] == 'Style Magazine' or re.match(r'(Styling|Tattoo) Magazine', u['name']))]
    eg = newgroup('estilo_g', 'Revistas de estilo y tatuajes', sorted(est, key=lambda u: u['name']),
                  name=lambda u: re.sub(r'^Styling Magazine: ', 'Estilo: ', re.sub(r'^Tattoo Magazine: ', 'Tatuaje: ', u['name'])).replace('Styling Magazine', 'Revista de estilo').replace('Tattoo Magazine', 'Revista de tatuajes'),
                  note='Cada una desbloquea un estilo: al marcarla se suma al contador de estilos descubiertos.')
    for i in eg['items']: i['lk'] = 'estilos'
    col.append(eg)
    nf = kind('other', 'Waink Noflusher')
    if nf: col.insert([g['id'] for g in col].index('waink_s') + 1, newgroup('waink_nf', 'WAiNK · Pintadas No Flusher', sorted(nf, key=lambda u: num(u))))
    col.append(newgroup('secretos_g', 'Secretos y easter eggs', sorted(kind('other', 'Easter Egg'), key=lambda u: u['name'])))
    tnames = {norm(i['n']) for i in G['kenton']['items']}
    piezas = [u for u in kind('treasure') if norm(u['name']).replace(' treasure', '').replace(' 1 7', '') not in tnames]
    col.insert([g['id'] for g in col].index('kenton') + 1, newgroup('piezas_g', 'Piezas de tesoro sueltas', sorted(piezas, key=lambda u: u['name']),
               note='Piezas que se sacan buceando o con el detector de metales y se le venden a Kenton.'))
    S['descubrimiento']['groups'].insert(4, newgroup('wyman_g', 'Piezas de coches para restaurar (Wyman)', sorted(kind('other', 'Wyman Car'), key=lambda u: u['name']), name=lambda u: u['name'].replace(' part ', ' · pieza '),
        note='Cada coche de proyecto tiene sus piezas repartidas por el mapa. Cuando las juntas, el coche se restaura.'))
    golpes.append(newgroup('labs_g', 'Laboratorios Kitty Litter (Dook)', sorted(kind('other', 'Kitty Litter Lab'), key=lambda u: u['name']),
                           name=lambda u: u['name'].replace('Kitty Litter Lab: ', 'Laboratorio · '), note='Los laboratorios que te manda Dook tras «Here, Kitty Kitty».'))
    golpes.append(newgroup('scoop_g', 'Contenedores SCOOP', sorted(kind('other', 'Scoop Container'), key=lambda u: (where(u), u['id'])),
                           name=lambda u: 'Contenedor SCOOP', note='Se abren con el cortador; algunos esconden vehículos especiales.'))
    golpes.append(newgroup('botin_g', 'Cajas amarillas de botín', sorted(kind('other', 'Yellow Loot Box'), key=lambda u: (where(u), u['id'])),
                           name=lambda u: 'Caja de botín', note='Dinero y objetos sueltos. Ocultas en el mapa por defecto: actívalas en los filtros.'))

    # ---- Actividades: carreras con nombre, desafíos, drones, canastas y acrobacias
    act = S['actividades']['groups']
    races = kind('race')
    trial = lambda u: re.search(r'Trial|Stunt Run', u['name']) is not None
    rc = newgroup('carreras_g', 'Carreras', sorted([u for u in races if not trial(u)], key=lambda u: u['name']), cl=False,
                  note='Necesitas ganar 30 distintas. 20 = trofeo Gana pasta, no kudos.')
    rt = newgroup('desafios_carr_g', 'Desafíos de carreras', sorted([u for u in races if trial(u)], key=lambda u: u['name']), note='Necesitas oro en 10 de 13.')
    dr = newgroup('drones_g', 'Carreras de drones (Top Fun)', sorted(kind('drone'), key=lambda u: u['name']), name=lambda u: u['name'].replace('Top Fun Drones - ', ''))
    ho = newgroup('canastas_g', 'Canastas de baloncesto', sorted(kind('hoop'), key=lambda u: num(u)))
    sj = newgroup('saltos_g', 'Acrobacias · Saltos', sorted(kind('stunt'), key=lambda u: u['name']))
    br = newgroup('puentes_g', 'Acrobacias · Bajo puentes', sorted(kind('bridge'), key=lambda u: u['name']), name=lambda u: u['name'].replace('Under the Bridge: ', ''))
    kf = newgroup('cuchillo_g', 'Acrobacias · Vuelos a cuchillo', sorted(kind('knife'), key=lambda u: u['name']))
    bj = newgroup('base_g', 'Acrobacias · Saltos base', sorted(kind('basejump', 'BASE jump'), key=lambda u: u['name']))
    pc = newgroup('paracaidas_g', 'Paracaídas para coger', sorted(kind('basejump', 'Parachuting'), key=lambda u: u['name']), name=lambda u: u['name'].replace('Parachutes', 'Paracaídas').replace('Parachute', 'Paracaídas'))
    rg = newgroup('galerias_g', 'Galerías de tiro', sorted(kind('range'), key=lambda u: u['name']), note='Hacen falta los 42 oros: apúntalos en el contador de Actividades.')
    ar = newgroup('arcades_g', 'Máquinas arcade', sorted(kind('arcade', 'Arcade'), key=lambda u: u['name']))
    po = newgroup('billar_g', 'Mesas de billar', sorted(kind('arcade', 'Pool'), key=lambda u: u['name']))
    mg = kind('arcade', 'Mini golf')
    fi = newgroup('pesca_g', 'Puntos de pesca', sorted(kind('fishing'), key=lambda u: u['name']), name=lambda u: u['name'].replace('Hotspot - ', 'Pesca: '))
    G['minigolf']['items'] = []
    for u in mg:
        i = it(oid(u), u['name'], where(u)); G['minigolf']['items'].append(i); place(i['i'], u)
    G['minigolf']['note'] = 'Necesitas 2 de 3.'
    G['actividades']['items'] = [i for i in G['actividades']['items'] if i['i'] not in ('oroscarr', 'drones', 'canastas')]
    act[:] = [rc, rt, G['actividades'], dr, ho, G['minigolf'], sj, br, kf, bj, pc, rg, ar, po, fi]
    act[0]['note'] += ' Las series: Animal Crackers, Thrillbilly Mud Club, Hit \'N\' Run VC, Gellhorn Raceway, Ambrosia Raceway y Boone Speedway.'

    # ---- Extraños: la lista de Randy y la caza
    S['extranos']['groups'] = [g for g in S['extranos']['groups'] if g['id'] != 'x_randy']
    S['extranos']['groups'].append(newgroup('caza_g', 'Puntos de caza (revista de caza)', kind('hunting'), cl=False))

    # ---- Garajes con precio (trofeo Colección a resguardo)
    gar = [u for u in kind('safehouse', 'Garage') if 'Price' in (u.get('description') or '')]
    lug = S['lugares']['groups']
    gg = newgroup('garajes_g', 'Garajes en venta', gar, cl=False, sub=lambda u: (where(u) + ' · ' if where(u) else '') + re.sub(r';.*', '', u['description']).replace('Price: ', '').replace(',', '.') + ' $',
                  note='Comprar los 8 = trofeo Colección a resguardo (160.000 $ en total). Se compran en la app Vice City Real Estate, tras Daily Driver.')
    lug[:] = [g for g in lug if g['id'] != 'garajes_venta']
    lug.insert(0, gg)

    # ---- Requisitos del 100% que ahora se calculan con las listas
    def setreq(name, need, of, src):
        for _, rs in reqs:
            for k, r in enumerate(rs):
                if r[0] == name:
                    rs[k] = (name, need, of, src)
    setreq('Atracos a mano armada', 50, 91, ['g:at_tiendas_g', 'g:at_licor_g', 'i:at_comida'])
    setreq('Listas de reproducción', 7, 7, ['g:playlists_g'])
    setreq('Carreras ganadas', 30, 40, ['g:carreras_g'])
    setreq('Oros en desafíos de carreras', 10, 13, ['g:desafios_carr_g'])
    setreq('Canastas', 90, 100, ['g:canastas_g'])
    setreq('Carreras de drones', 42, 42, ['g:drones_g'])
    setreq('Minigolf', 2, 3, ['g:minigolf'])
    setreq('Acrobacias', 300, 397, ['g:saltos_g', 'g:puentes_g', 'g:cuchillo_g', 'g:base_g'])
    for _, rs in reqs:
        for k, r in enumerate(rs):
            if r[0] == 'Listas de reproducción':
                rs[k] = ('Listas de reproducción (7 partes)',) + r[1:]

    # ---- Servicios: solo capa del mapa
    POI = []
    svc = {'shop': 'Tiendas y servicios', 'food': 'Comer y beber', 'transport': 'Transporte', 'civic': 'Policía, bomberos y hospital',
           'leisure': 'Ocio y gimnasios', 'fence': 'Peristas y Pay \'n\' Spray', 'safehouse': 'Casas y garajes'}
    TES = {'ATM': 'Cajero', 'EV charger': 'Cargador eléctrico', 'Clothes shop': 'Tienda de ropa', 'Gas station': 'Gasolinera', 'Hair salon': 'Peluquería',
           'Shoe shop': 'Zapatería', 'Electronics': 'Electrónica', 'Mod shop': 'Taller de tuning', 'Tattoo parlour': 'Tatuajes', 'Car wash': 'Lavadero',
           'Vehicle rental': 'Alquiler de vehículos', 'Street food': 'Comida callejera', 'Bar': 'Bar', 'Café and takeout': 'Café', 'Food and drink': 'Comida y bebida',
           'Nightclub': 'Discoteca', 'Bus stop': 'Parada de bus', 'Station': 'Estación', 'Marina': 'Puerto deportivo', 'Airport': 'Aeropuerto', 'Ferry': 'Ferry',
           'Police station': 'Comisaría', 'Fire station': 'Bomberos', 'Hospital': 'Hospital', 'Gym': 'Gimnasio', 'Golf': 'Golf', 'Cinema': 'Cine',
           'Fence': 'Perista', "Pay 'n' Spray": "Pay 'n' Spray", 'Safehouse': 'Casa', 'Garage': 'Garaje', 'Ammu-Nation': 'Ammu-Nation'}
    for u in SRC:
        if u['kind'] in svc and u['id'] not in used:
            x, y = gxy(u)
            POI.append([u['kind'], TES.get(u['type'], u['type']), u['name'], x, y, where(u)])
    # ---- Fotos de otra versión del mismo modelo para los coches que no tienen la suya
    vg = [g for g in S['descubrimiento']['groups'] if re.match(r'(veh_|vh\d|especiales_g|tuner_g)', g['id'])] + [g for g in S['golpes']['groups'] if g['id'] == 'pedidos_g']
    allv = [i for g in vg for i in g['items']]
    brands = {norm(i['n']).split()[0] for g in vg if re.match(r'vh\d', g['id']) for i in g['items'] if norm(i['n'])}
    def core(n):
        w = [t for t in norm(re.sub(r'\(.*?\)', '', n)).split() if not re.fullmatch(r'\d{2}|19\d\d', t)]
        return ' '.join(w[1:] if w and w[0] in brands else w)
    vocab = sorted({core(i['n']) for g in vg if re.match(r'(vh\d|tuner_g)', g['id']) for i in g['items']} - {''}, key=len, reverse=True)
    def models(n):
        c = ' ' + core(n) + ' '  # sin la marca: «Emperor Sultan» no debe casar con el modelo «Emperor» de Albany
        return [m for m in vocab if len(m) >= 3 and ' ' + m + ' ' in c]
    def model(n):
        ms = models(n); return ms[0] if ms else None
    donors = {}
    for i in sorted(allv, key=lambda i: (i.get('img') not in ESTUDIO, len(i['n']), i['n'])):  # mejor una foto de estudio
        if i.get('img'):
            m = model(i['n'])
            if m and m not in donors: donors[m] = i
    for i in allv:
        if not i.get('img'):
            byname = {x['n']: x for x in allv if x.get('img') in ESTUDIO}
            d = byname.get({'Annis Drifter Elegy': 'Annis Elegy (Drift)'}.get(i['n'], '')) or next((donors[m] for m in models(i['n']) if m in donors), None)
            if d: i['img2'] = d['img']; i['img2n'] = d['n']
    # ---- Clase de cada vehículo (deportivo, superdeportivo, SUV…) según su modelo, para la pestaña Coches
    mcls = {}
    for g in vg:
        if re.match(r'vh\d', g['id']):
            c = re.sub(r'^Vehículos · | \(\d+\)$', '', g['t'])
            for i in g['items']:
                mcls.setdefault(core(i['n']), c)
    EXTRA_CLS = {'infernus': 'Superdeportivos', 'cheetah': 'Superdeportivos', 'toros': 'SUV', 'banshee': 'Deportivos', 'comet': 'Deportivos',
                 'elegy': 'Deportivos', 'sultan': 'Deportivos', 'futo': 'Deportivos', 'jester': 'Deportivos', 'coquette': 'Deportivos',
                 'dominator': 'Muscle', 'gauntlet': 'Muscle', 'stallion': 'Muscle', 'phoenix': 'Muscle', 'ruiner': 'Muscle', 'vigero': 'Muscle',
                 'dubsta': 'SUV', 'baller': 'SUV', 'cavalcade': 'SUV', 'caracara': 'Pickups', 'bison': 'Pickups', 'sandking': 'Pickups'}
    for i in allv:
        m = model(i['n']); c = mcls.get(m) if m else None
        if not c:
            nn = ' ' + norm(i['n']) + ' '
            c = next((v for k, v in EXTRA_CLS.items() if ' ' + k + ' ' in nn), None)
        if c: i['cls'] = c
    # ---- Coche real en el que se inspira (foto libre de Wikipedia que la app carga sola) para los que siguen sin foto
    REAL = {'futo': 'Toyota AE86', 'sentinel': 'BMW M3 (E30)', 'fr36': 'Nissan Skyline (V35)', 'feroci': 'Lexus GS', 'intruder': 'Infiniti Q45',
            'schafter s': 'Mercedes-Benz C-Class (W205)', 'schafter v12': 'Mercedes-Benz E-Class (W212)', 'schafter': 'Mercedes-Benz E-Class',
            'v str': 'Cadillac CTS-V', 'buffalo': 'Dodge Charger (LD)', 'tailgater s': 'Audi RS 3', 'tailgater': 'Audi A6', '8f drafter': 'Audi RS 5',
            'lowline': 'Ford Taurus', 'landstalker': 'Lincoln Navigator', 'rebla': 'BMW X5', 'montagne': 'Ford Explorer', 'sugoi': 'Honda Civic Type R',
            'greta': 'Volkswagen Jetta', 'animus': 'Audi A7', 'bogan': 'Chrysler Sebring', 'impaler': 'Chevrolet Impala', 'baller': 'Range Rover',
            'granger': 'Chevrolet Suburban', 'bison': 'Ram pickup', 'rancher': 'Chevrolet K5 Blazer', 'patriot': 'Humvee', 'sandking': 'Ford Super Duty',
            'bobcat': 'Chevrolet C/K', 'contender': 'Toyota Tundra', 'cavalcade': 'Cadillac Escalade', 'xls': 'Mercedes-Benz GL-Class',
            'asterope': 'Toyota Camry', 'vigero': 'Chevrolet Camaro', 'jugular': 'Jaguar XE', 'infernus': 'Lamborghini Diablo', 'buccaneer': 'Buick Riviera',
            'injection': 'Meyers Manx', 'raiden': 'Tesla Model S', 'windsor drop': 'Rolls-Royce Dawn', 'windsor': 'Rolls-Royce Wraith (2013)',
            'gauntlet': 'Dodge Challenger', 'buzzard': 'MD Helicopters MH-6 Little Bird', 'supervolito': 'AgustaWestland AW109',
            'valkyrie': 'Bell UH-1Y Venom', 'cargobob': 'Boeing CH-47 Chinook', 'rhino': 'M1 Abrams', 'burrito': 'Chevrolet Van', 'hermes': 'Mercury Eight',
            'seashark': 'Personal watercraft', 'bmx': 'BMX bike', 'dubsta': 'Mercedes-Benz G-Class', 'tempesta': 'Lamborghini Huracán',
            'stanier': 'Ford Crown Victoria', 'emperor': 'Cadillac Fleetwood', 'manana': 'Lincoln Continental Mark V', 'coquette': 'Chevrolet Corvette',
            'banshee': 'Dodge Viper', 'comet': 'Porsche 911', 'sultan': 'Lexus IS', 'elegy': 'Nissan Skyline GT-R', 'penumbra': 'Mitsubishi Eclipse',
            'blista': 'Honda CR-X', 'akane': 'Chevrolet Sonic', 'caracara': 'Ford F-150 Raptor', 'kamacho': 'Toyota Land Cruiser (J70)',
            'mesa': 'Jeep Wrangler', 'walton': 'Datsun 620', 'yosemite': 'Chevrolet C/K', 'stallion': 'Ford Mustang (first generation)',
            'dominator': 'Ford Mustang', 'phoenix': 'Pontiac Firebird', 'ruiner': 'Pontiac Firebird', 'chino': 'Lincoln Continental', 'vamos': 'Ford Torino',
            'youga': 'Dodge Ram Van', 'slamvan': 'Chevrolet Advance Design', 'ganado': 'Ford Ranchero', 'picador': 'Chevrolet El Camino', 'vitello': 'Lamborghini Urus'}
    rk = sorted(REAL, key=len, reverse=True)
    for i in allv:
        if not (i.get('img') or i.get('img2')):
            nn = ' ' + ' '.join(t for t in norm(re.sub(r'\(.*?\)', '', i['n'])).split() if not re.fullmatch(r'\d{2}|19\d\d', t)) + ' '
            k = next((k for k in rk if ' ' + k + ' ' in nn), None)
            if k: i['wk'] = REAL[k]
    return POS, POI, svc, ALT
