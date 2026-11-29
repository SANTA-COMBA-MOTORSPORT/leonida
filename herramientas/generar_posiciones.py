import os
WEB = os.environ.get('WEB_DIR', '../web')
import math
import json, math
L = json.load(open('gtadb/map/data/6/landmarks.json'))
A = json.load(open('zonas.json'))

def lm(k):
    return L[k][1]

def ar(name, dx=0, dy=0):
    x, y, _ = A[name]
    return [x + dx, y + dy]

# e = coincide con un lugar concreto del mapa · z = zona aproximada (barrio/isla) · c = solo condado
E, Z, C = 'e', 'z', 'c'
P = {}
def put(i, xy, p): P[i] = [round(xy[0]), round(xy[1]), p]

# Bancos pequeños
put('bk1', ar('Key Lento'), Z); put('bk2', ar('Watson Bay'), Z); put('bk3', ar('Capri'), Z)
put('bk4', ar('Peacock Bay'), Z); put('bk5', ar('Peacock Bay'), Z); put('bk6', lm('L224'), E)
put('bk7', lm('L1102'), E); put('bk8', ar('Bayside'), Z); put('bk9', lm('L1786'), E)
put('bk10', lm('L470'), E); put('bk11', lm('L2150'), E); put('bk12', ar('Shorefront Ave'), Z)
put('bk13', ar('Belville'), Z); put('bk14', ar('Ambrosia'), Z)
# Cámaras
put('bv1', ar('Vice City International Airport'), Z); put('bv2', ar('Tequesta'), Z)
put('bv3', ar('Downtown'), Z); put('bv4', ar('Downtown'), Z); put('bv5', lm('L2155'), E)
put('bv6', ar('Ocean Beach'), Z); put('bv7', ar('Ocean Beach'), Z); put('bv8', ar('Ocean Beach'), Z)
# Préstamos
put('pd1', ar('Hamlet'), Z); put('pd2', ar('Hamlet'), Z); put('pd3', ar('Southside'), Z)
put('pd4', ar('Little Cuba'), Z); put('pd5', ar('Rockridge'), Z); put('pd6', ar('La Perle'), Z)
put('pd7', ar('Port Gellhorn'), Z)
# Alunizajes
for i in ('sg1', 'sg2', 'sg3'): put(i, ar('Mariana County'), C)
for i in ('sg4','sg5','sg6','sg7','sg9','sg10','sg11','sg15','sg16','sg17','sg18','sg28'): put(i, ar('Vice City'), C)
put('sg8', ar('Shoreline'), Z)
for i in ('sg12', 'sg13', 'sg14'): put(i, ar('Vice Decor District'), Z)
put('sg19', ar('Hamlet'), Z); put('sg20', ar('Southside'), Z); put('sg21', ar('Southside'), Z)
put('sg22', lm('L1009'), E); put('sg23', ar('Little Cuba'), Z); put('sg24', ar('Rockridge'), Z)
put('sg25', ar('Rockridge'), Z); put('sg26', ar('Rockridge'), Z); put('sg27', lm('L539'), E)
put('sg29', ar('Ocean Beach'), Z); put('sg30', ar('Belville'), Z); put('sg31', ar('Waning Sands'), Z)
put('sg32', ar('Waning Sands'), Z); put('sg33', ar('Port Gellhorn'), Z); put('sg34', ar('Port Gellhorn'), Z)
put('sg35', ar('Kelly County'), C)
# Bandas (ids go1..go39 en orden de gen.py)
put('go1', lm('L3446'), Z); put('go2', lm('L265'), E); put('go3', ar('Mariana County'), C)
put('go4', ar('Port Gellhorn'), Z); put('go6', ar('Port Gellhorn'), Z)
put('go12', ar('Watson Bay'), Z); put('go18', ar('La Perle'), Z); put('go22', ar('Southside'), Z)
put('go30', ar('Key Lento'), Z); put('go35', ar('Ocean Beach'), Z)
# Kenton: pecios alrededor de Key Lento
import math
for j, ang in enumerate([150, 180, 210, 270, 300, 330, 0], 1):  # pecios: en el agua alrededor de Key Lento
    kx, ky, _ = A['Key Lento']; put(f'kt{j}', [kx + 1000 * math.cos(math.radians(ang)), ky + 1000 * math.sin(math.radians(ang))], Z)
# WAiNK
put('wm1', ar('Key Lento'), Z); put('wm2', ar('Key Lento'), Z); put('wm3', lm('L2033'), Z)
put('wm4', lm('L530'), Z); put('wm5', lm('L530'), Z); put('wm6', ar('Port Gellhorn'), Z)
put('wm7', lm('L3422'), Z); put('wm8', ar('Moreau'), Z); put('wm9', ar('Emerald Springs'), Z)
put('wm10', ar('Capri'), Z)
put('wc2', ar('Abismo Key'), Z); put('wc3', lm('L3439'), Z); put('wc4', lm('L3439'), Z); put('wc5', lm('L3439'), Z)
put('wc6', lm('L1377'), Z); put('wc9', ar('Key Lento'), Z); put('wc10', ar('Dalton Island'), Z)
put('wc11', ar('Belpoint', 0, 450), Z)
put('ws1', lm('L332'), E); put('ws2', ar('Key Lento', -400, -500), Z); put('ws3', ar('Key Lento'), Z)
put('ws4', lm('L625'), E); put('ws5', ar('Vice Decor District'), Z); put('ws6', lm('L530'), Z)
put('ws7', ar('Ocean Beach'), Z); put('ws8', ar('Salton Memorial Island'), Z)
# Lecturas
for i in ('rd1', 'rd2', 'rd3', 'rd4', 'rd5', 'rd6', 'rd19'): put(i, ar('Key Lento'), Z)
put('rd7', lm('L1159'), E); put('rd8', lm('L1159'), E); put('rd9', ar('Port Gellhorn'), Z)
put('rd10', ar('Bayside'), Z); put('rd11', ar('Bayside'), Z); put('rd12', lm('L1869'), E)
put('rd13', ar('Belville'), Z); put('rd14', ar('Port Gellhorn'), Z); put('rd15', ar('La Perle'), Z)
put('rd16', ar('La Perle'), Z); put('rd17', ar('Crosstown'), Z); put('rd21', lm('L130'), E)
put('rd22', [lm('L2489')[0] + 450, lm('L2489')[1]], Z); put('bs1', ar('Waning Sands'), Z)
# Meditación
put('md1L', ar('Key Lento'), Z)
for w in 'JL':
    put(f'md2{w}', ar('Capri', -700, 0), Z); put(f'md3{w}', ar('Buckskin'), Z)
    put(f'md4{w}', ar('Emerald Springs'), Z); put(f'md5{w}', lm('L1341'), Z)
    put(f'md6{w}', ar('Moreau'), Z); put(f'md7{w}', lm('L1563'), Z)
    put(f'md8{w}', [lm('L2490')[0] - 400, lm('L2490')[1] + 400], Z)
put('md10', lm('L530'), Z)
# Extraños y locos
put('x_shirley1', ar('Key Lento'), Z); put('x_shirley2', ar('Key Lento'), Z)
put('x_cal1', lm('L3451'), Z)
for j in (1, 2, 3): put(f'x_kirk{j}', lm('L3448'), Z)
for j in (1, 2): put(f'x_moses{j}', ar('Port Gellhorn'), Z)
put('x_bret1', lm('L530'), Z)
put('x_yago1', ar('Salton'), Z)
for j in range(1, 6): put(f'x_andy{j}', ar('Belville'), Z)
put('x_pete3', ar('Mariana County'), C)

D = json.load(open(WEB + '/data.json'))
ids = {it['i'] for s in D['sections'] for g in s['groups'] for it in g['items']}
# Posiciones del Open GTA 6 Map (CC BY 4.0): mandan sobre las aproximadas
OPEN = json.load(open('posiciones_openmap.json'))
ALT = json.load(open('posiciones_openmap_copias.json'))
for k, v in OPEN.items():
    if k in ALT and k in P:  # varias copias: la más cercana a la que describe la guía
        best = min(ALT[k], key=lambda c: math.dist(c, P[k][:2]))
        v = [best[0], best[1], 'o']
    P[k] = v
# Afinados a mano con sitios con nombre (casas, tiendas y lugares del mapa abierto y de gtadb)
SRC = json.load(open('openmap/locations.json'))
def om(name):
    u = next(x for x in SRC if x['name'] == name)
    return [round(u['x'] * 32 - 16384), round(16384 - u['y'] * 32), 'o']
FIX = {
    'md1L': om("Jason's House"),
    'rd10': om('Bayside Apartments, 201'), 'rd11': om('Bayside Apartments, 201'),
    'rd7': lm('L304') + ['e'], 'rd14': lm('L308') + ['e'], 'rd21': lm('L130') + ['e'],
    'x_pete3': lm('L1562') + ['e'], 'x_shirley1': om("Jason's House")[:2] + ['z'],
}
try:
    FIX['rd15'] = om('Xero Food Mart - La Perle'); FIX['rd16'] = om('Xero Food Mart - La Perle')
except StopIteration:
    pass
for k, v in FIX.items():
    if k in ids and (k not in P or P[k][2] != 'o' or v[2] == 'o'):
        P[k] = [round(v[0]), round(v[1]), v[2]]
gone = [k for k in P if k not in ids]
for k in gone: del P[k]
print('quitadas (ya no existen):', len(gone))
json.dump(P, open(WEB + '/places.json', 'w'), separators=(',', ':'))
from collections import Counter
print(len(P), Counter(v[2] for v in P.values()))
