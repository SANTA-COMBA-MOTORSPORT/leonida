import os
WEB = os.environ.get('WEB_DIR', '../web')
import json
from extra_ign import build as build_extra

def it(i, n, s=None, c=None, m=None, p=None, money=False):
    d = {"i": i, "n": n}
    if s: d["s"] = s
    if c: d["c"] = c
    if m is not None: d["m"] = m
    if p: d["p"] = p
    if money: d["$"] = 1
    return d

def grp(gid, t, items, note=None):
    g = {"id": gid, "t": t, "items": items}
    if note: g["note"] = note
    return g

PJ = {"J": "Jason", "L": "Lucia"}

# ---------- HISTORIA ----------
caps = [
 ("Just Like Paradise", [("Prologue","L"),("Gone Fishing","J","Día de pesca"),("Gear Up","J"),("Just a Scratch","J"),("Lab Fees","J"),("Unwanted Attention","J"),("Pipework","J"),("Hey Arnold!","J"),("Island Dreams","J"),("Feng Shui","J"),("Coming Home","J"),("Buck Me",),("Clean Up After Donnie",),("Down to Earth",),("Clear Skies",),("Day Release",),("Swamped",),("Don Gone",),("Recalibration",),("Tourist Trap",),("Home Sweet Home",),("Discharge Time",)]),
 ("Paradise Lost", [("What's in the Bag?",),("Ambulance Chaser",),("Just Moved In",),("Girls' Trip",),("Moses",),("Daily Driver",),("Slam Dunk",),("Breakfast Run",None,"Desayuno turbulento"),("Coffee Break",),("Afternoon Delight",),("Checking Out",)]),
 ("Tits Ass Drug Money", [("Welcome to Vice City",),("Dealer's Choice","J"),("Meet the Heders",),("Dubious Provenance",),("Mami Knows Best","L"),("South Leonida Real Estate",),("Tyrone",),("Here, Kitty Kitty","J"),("Car Service","L"),("Top Billing",),("Boobie Time","J"),("First Impressions",),("Caught Slipping",),("Crosstown Traffic","L"),("Credit Check",),("Steal the Zorrusso for Randy",),("Sinfrontera National Bank",),("Security Expert",),("Ride or Die","J"),("Company Property",),("The Missing Link",),("Safe Word",),("Cooties",),("Bricked Up",),("Hidden Charges",),("The Cartel Heist",None,"El golpe del cártel")]),
 ("Vice City, Baby", [("Ocean Beach",),("Another Life",),("Company Cars",),("Lawyer Up",),("Party Hard",),("Heavy Lifting",),("Photo/Shoot",),("Making Gainz","L"),("Watch It","J"),("Cash Injections",),("Amateur Hour",),("Dirty Work",),("Too Much Baggage","J"),("Adventures in Babysitting",),("Fresh Evidence","J"),("Power Play","L"),("Child's Play",None,"Cosas de críos"),("Headliners",None,"Cabezas de cartel"),("Close Surveillance",),("Delivery Method",),("Team Building",),("Fully Catered",),("VCIA Takedown",None,"Robo en el AIVC"),("Sunset",),("Starting From Zero",)]),
 ("Top of the World, Ma", [("Bird in the Hand",),("Taking Liberties",),("VC Baby",),("Doggie Bag",),("Operation Savage Glory",None,"Operación Bestia Gloriosa"),("Protective Custody",),("The End of the Road",)]),
]
hist_groups = []
k = 0
for ci, (ct, ms) in enumerate(caps, 1):
    items = []
    for m in ms:
        k += 1
        bits = []
        if len(m) > 1 and m[1]: bits.append(PJ[m[1]])
        if len(m) > 2: bits.append("En español: " + m[2])
        items.append(it(f"m{k}", f"{k}. {m[0]}", " · ".join(bits) or None))
    hist_groups.append(grp(f"cap{ci}", f"Capítulo {ci}: {ct}", items))
assert k == 91

hist_groups.append(grp("hopt", "Tareas opcionales de la historia", [
 it("o1","Comprar la compra (Pick up Groceries)","Cap. 1"), it("o2","Comprar flores","Cap. 1"), it("o3","Comprarle un collar a Lucia","Cap. 1"),
 it("o4","Get the Chop","Cap. 1"), it("o5","Recoger la ropa de Lucia","Cap. 1"), it("o6","Ingresar dinero en BuckMe","Cap. 1"),
 it("o7","Ahorrar para el futuro (Save for the Future)","Cap. 1 · mete 5.000 $ en ahorros antes de Tourist Trap", p="Cap. 1"),
 it("o8","Encontrar la droga perdida de Donnie","Cap. 1"), it("o9","Clock Out","Cap. 1"), it("o10","Building a Life","Cap. 1"),
 it("o11","Take Care of Jason","Cap. 2"), it("o12","Overnight Charges","Cap. 2"), it("o13","Conseguir un arma","Cap. 2"),
 it("o14","New Look","Cap. 2"), it("o15","How Do I Look?","Cap. 2"), it("o16","Proveedor de analgésicos","Cap. 2"),
 it("o17","Behind on Payments","Cap. 2"), it("o18","Robar Avery Pawn","Cap. 2"), it("o19","Robar Kingpin Bowling","Cap. 2"),
 it("o20","Vehículo en el depósito","Cap. 2"), it("o21","Prepararse para Vice City","Cap. 2"),
 it("o22","Disco duro cifrado","Cap. 3"), it("o23","Encargos de joyería de Yasmani","Cap. 3 · Richardson, Donovan Banks, Casa de Empeño y vender a Yasmani"),
 it("o24","Pool Day","Cap. 4"), it("o25","It's A Date!","Cap. 4"), it("o26","Pagar la tarifa de Abe","Cap. 4"),
 it("o27","This Is a Free Call From…","Cap. 4 · Lucia", p="Cap. 4, por tiempo"),
], "Lista para no olvidarte de ninguna. Para el 100% cuenta el número total del juego: apúntalo en el contador de abajo (todo marcador morado suma)."))
hist_groups.append(grp("htareas", "Contador de tareas opcionales", [
 it("h_tareas","Tareas opcionales completadas","Copia el número de Progreso › Estadísticas (con 100 basta)", m=100)
], "Necesitas 100 para el 100%."))

# ---------- EXTRAÑOS Y LOCOS ----------
xs = [
 ("shirley","Shirley · Cap. 1",[("Conseguir el ron de Shirley","Key Lento","Antes de Tourist Trap"),("Robar el scooter","Key Lento","Antes de Tourist Trap")]),
 ("cal","Cal · Cap. 1",[("Catch a Bigger Fish","Shoeless Keys · trofeo de pesca",None)]),
 ("kirk","Kirk · Cap. 1 ★",[("Skunk Apeology 101 (de noche)","Pelican Valley",None),("Buscar las efigies de árbol","Pelican Valley",None),("Advanced Skunk Apeonomics","Solo Lucia, de noche · acaba en Cap. 2",None)]),
 ("kyle","Kyle · Cap. 2 ★",[("Check Out McKittrick Farm",None,None),("Recoger químicos para Kyle",None,None),("Buddy? (ver a Kyle)",None,None)]),
 ("moses","Moses · Cap. 2",[("Robar vehículos para Moses","Port Gellhorn · repetible",None),("Recoger el regalo de Moses",None,None)]),
 ("bret","Bret Vogel · Cap. 2",[("Veteran Hunted","Solo Jason · Lummox",None)]),
 ("billy","Billy · Cap. 2",[("Thrillbillies",None,None),("Twist Wrist, Smash, Grab",None,None),("Mall Rats",None,None),("The Impaler",None,None),("Hometown Heroes","Trofeo A solas por el asfalto",None)]),
 ("yago","Yago · Cap. 3 ★",[("Join a Street Race","Salton",None),("Bumper to Bumper","Jason",None),("Race Against Yago","Por tiempo","Cap. 3, por tiempo"),("Brother to Brother","Jason",None)]),
 ("andy","Andy · Cap. 3",[("Climbing the Cellerichain (1–3)","Solo Lucia · Belville",None),("Pagar la cuota de Cellerica","Solo Lucia",None),("Peach!","Solo Lucia",None),("Read the Label","Solo Lucia",None),("Puff Puff Pass","Solo Lucia · trofeo",None)]),
 ("yasmani","Yasmani · Cap. 3",[("Encargos de joyería",None,None),("Encargos de cajeros",None,None),("Encargos de prestamistas",None,None),("Seguir al furgón blindado",None,None)]),
 ("randy","Randy · Cap. 3",[("Lista de deseos de Randy (16 coches)","Trofeo Oferta y demanda",None)]),
 ("tyrone","Tyrone · Cap. 3",[("Take Out Kitty Litter (laboratorios)","Vice City",None),("Spin On This (cerrar los laboratorios)","Trofeo",None)]),
 ("dunk","Dunk · Cap. 3",[("Consejos de robo de Dunk",None,None)]),
 ("eddie","Eddie Acosta · Cap. 4",[("Ir a la fiesta de Eddie Acosta",None,None)]),
 ("pete","Pilot Pete · Cap. 4 ★",[("The Last Mile: Passing the Torch","Solo Jason",None),("The Last Mile: Backseat Pilot","Solo Jason",None),("Entregas de Pete: Southpoint Airfield","Solo Jason · Mariana",None),("Entregas de Pete: Avery Allen & Co.","Solo Jason",None),("Entregar paquetes","Solo Jason",None)]),
 ("felipe","Felipe · Cap. 4",[("Bad Driver! (encontrar a Felipe)",None,"Antes de Power Play")]),
]
x_groups = []
for sid, t, ms in xs:
    items = [it(f"x_{sid}{j}", n, s, p=p) for j,(n,s,p) in enumerate(ms,1)]
    if sid == "randy":
        items[0] = it("x_randy1", "Coches de la lista de Randy", "Trofeo Oferta y demanda", m=16)
    x_groups.append(grp("x_"+sid, t, items))
x_groups[0]["note"] = "★ = confirmado que cuenta para el trofeo Extraños y locos (hacen falta 8 historias). Kenton está en Coleccionables."

# ---------- GOLPES ----------
CM = {"M":"Mariana","V":"Vice-Dale","K":"Kelly","L":"Leonard","U":"Lummox"}
banks_small = [("Fleeca – Key Lento","Key Lento","M","5–20k $"),("Shorefront – Watson Bay","Watson Bay","M","5–20k $"),("Gibson Brothers Bank","Capri","M","10–30k $"),
 ("Lombank – Peacock Bay","Peacock Bay","V","5–20k $"),("Fleeca – Peacock Bay","Peacock Bay","V","5–20k $"),("Shorefront – Downtown","Downtown","V","5–15k $"),
 ("Shorefront – Rockridge","Rockridge","V","5–20k $"),("Lombank – Bayside","Bayside","V","15–45k $"),("Fleeca – Washington Beach","Oldby Island","V","10–30k $"),
 ("Lombank – Ocean Beach","Ocean Beach (Vice Beach)","V","15–45k $"),("Fleeca – Ocean Beach","Ocean Beach","V","5–15k $"),("Shorefront – Ocean Beach","Ocean Beach","V",None),
 ("Druthers State Bank","Belville","L","15–45k $"),("Shorefront – Ambrosia","Ambrosia","K","5–15k $")]
vaults = [("Fleeca – VCIA","Salton","100–150k $"),("Fleeca – Tequesta","Tequesta","65–110k $"),("Lombank – Downtown","Downtown","135–205k $"),("Fleeca – Downtown","Downtown","100–150k $"),
 ("Lombank – Ocean Beach","Ocean Beach","135–205k $"),("Fleeca – Ocean Beach","Ocean Beach","75–135k $"),("Lombank – Ocean Beach (2ª)","Ocean Beach","75–135k $"),("Shorefront – Ocean Beach","Ocean Beach","95–140k $")]
g_bancos = grp("bancos","Bancos pequeños (14)",[it(f"bk{j}",n,f"{a}"+(f" · {b}" if b else ""),c) for j,(n,a,c,b) in enumerate(banks_small,1)],"Se desbloquean en el Cap. 3. Ojo: el mapa de IGN marca 10 bancos pequeños, las guías 14.")
g_camaras = grp("camaras","Cámaras acorazadas (8)",[it(f"bv{j}",n+" (cámara)",f"{a} · {b}","V") for j,(n,a,b) in enumerate(vaults,1)],"Al final del Cap. 4. Cinco cámaras con huida = trofeo Pánico bancario.")
payday = [("Quick Buck – Hamlet","Hamlet","V"),("Payline Loans 247","Hamlet","V"),("Payday Loans Store – Southside","Southside","V"),("Payday Loans Store – Little Cuba","Little Cuba","V"),
 ("Payday Loans Store – Rockridge","Rockridge","V"),("Quick Buck – La Perle","La Perle","V"),("Cash Flow","Port Gellhorn","K")]
g_prest = grp("prestamos","Casas de préstamos (7)",[it(f"pd{j}",n,a,c) for j,(n,a,c) in enumerate(payday,1)],"Tras la misión Credit Check (Cap. 3).")
smash = [("The Siren's Chest","Joyería","","M"),("Victoria Lee Jeweler","Joyería","","M"),("Timeless Peculiars","Empeños","","M"),
 ("Donovan Banks & Co.","Joyería","","V"),("Plush","Joyería","","V"),("Icegem Diamonds & Watches","Joyería","","V"),("Richardson Jewelry & Diamonds","Joyería","","V"),
 ("All That Glitters","Joyería","Shoreline","V"),("Peacock","Joyería","","V"),("The Jewelry Place","Joyería","","V"),("Crown Jewels","Joyería","","V"),
 ("Blanc & Giroux","Joyería","Decor District","V"),("Roval Jewelry","Joyería","Decor District","V"),("Covgari","Joyería","Decor District","V"),("Akoya Jewelers","Joyería","","V"),
 ("Marshal's","Joyería","","V"),("Legendary Custom Jewelry","Joyería","","V"),("Rococo Rich","Joyería","","V"),
 ("Hamlet Pawn","Empeños","Hamlet","V"),("Joyeria Empenos","Empeños","Southside","V"),("Ernesto's Pawn","Empeños","Southside","V"),("Pawn City","Empeños","Salton","V"),
 ("Fast Cash","Empeños","Little Cuba","V"),("Dorado Pawn Shop","Empeños","Rockridge","V"),("White Sands Jewelry Pawn","Empeños","Rockridge","V"),("Down Town Pawn","Empeños","Rockridge","V"),
 ("Vice City Pawn","Empeños","","V"),("Pawn Stash","Empeños","","V"),("Casa De Empeño","Empeños","Ocean Beach","V"),
 ("Brilliant Cuts","Joyería","Belville","L"),("Skala","Joyería","Waning Sands","L"),("Kowalski","Joyería","Waning Sands","L"),
 ("Buck's Jewelry & Pawn","Empeños","Port Gellhorn","K"),("Avery Pawn","Empeños","Port Gellhorn","K"),("Florence & Co.","Empeños","","K")]
assert len(smash) == 35
g_smash = grp("alunizaje","Robos de alunizaje: joyerías y empeños (35)",[it(f"sg{j}",n," · ".join(x for x in (t,a) if x),c) for j,(n,t,a,c) in enumerate(smash,1)],
 "Empeños desde Coffee Break (Cap. 2), joyerías tras los encargos de Yasmani (Cap. 3). Hay que vaciar vitrinas y la caja fuerte del fondo. El mapa de IGN marca 8 joyerías baratas, 8 de lujo y 13 casas de empeño.")
gangs = [("Kingfishers",[("Fishing Shacks","Wetman Bay"),("Sunrise RV Park","Pelican Valley"),("Manatee Motel","")]),
 ("Kolts & Associates",[("Kingpin Bowling","Port Gellhorn"),("June Warehouse",""),("La Cascara Motel",""),("Brooks Boatworks",""),("Stash House","")]),
 ("M7",[("M7 Compound",""),("Weed Grow","")]),
 ("La Polilla Negra",[("Palmer Fishing Warehouse",""),("Watson Bay Safehouse","Watson Bay")]),
 ("Final Chapter",[("Biker Hideout",""),("Farm Fix Meth Lab",""),("Hog Stars Garage",""),("Irons Building Supply","")]),
 ("San4San",[("Sound4Sond Studio",""),("La Perle Trap House","La Perle"),("Illegal Sneaker Trade",""),("JanJak's Garage",""),("Parlor Apartments","")]),
 ("PTT Youngin$",[("Southside Trap House","Southside"),("Kamar Devon Community Center","")]),
 ("Guardia Brothers",[("Casa Guardia",""),("Saber Shipping Facility",""),("Saber Shipping Yard","")]),
 ("Otros criminales",[("Backroom Weed Front",""),("Carter Mining Boathouse",""),("Chatfield Storage & Logistics",""),("Cigar Import Front",""),("Exotic Animals Front","Key Lento"),("Gas Station Meth Front",""),("Industrial Weed Grow",""),("Leonida Carrier Warehouse",""),("Mill Station Radar Base",""),("Ocean Beach Lab","Ocean Beach"),("Slator Towing Inc",""),("Vespucci Mansion",""),("Walker Farm","")])]
gitems = []; j = 0
for gname, ops in gangs:
    for n, a in ops:
        j += 1
        gitems.append(it(f"go{j}", n, " · ".join(x for x in (gname, a) if x)))
assert j == 39
g_bandas = grp("bandas","Operaciones ilegales de las bandas (39)",gitems,"Hay que hacer las 39. Robar una de cada banda = trofeo Control de plagas. No salen en el mapa del juego hasta que entras en la zona.")

# ---------- Botín orientativo (guías: bloxodes, PowerPyx, gtaboom; 18-21 nov 2026) y capítulo de desbloqueo ----------
TAKE = {
 # bandas
 "Fishing Shacks":(4000,16000),"Sunrise RV Park":(23800,42200),"Manatee Motel":(2800,6200),"Kingpin Bowling":(15100,25600),"June Warehouse":(5800,10200),
 "La Cascara Motel":(21600,47200),"Brooks Boatworks":(30100,42600),"Palmer Fishing Warehouse":(14400,22600),"Farm Fix Meth Lab":(22500,37600),
 "Irons Building Supply":(9400,24600),"Sound4Sond Studio":(8000,18900),"JanJak's Garage":(14300,22000),"Casa Guardia":(19400,27000),
 "Exotic Animals Front":(5000,7000),"Slator Towing Inc":(5500,7500),"Chatfield Storage & Logistics":(5500,6500),"Leonida Carrier Warehouse":(12000,13000),
 "Cigar Import Front":(9500,10500),"Gas Station Meth Front":(8100,14400),"Backroom Weed Front":(7000,13500),"Carter Mining Boathouse":(18000,37000),
 # préstamos
 "Quick Buck – Hamlet":(5000,15000),"Payline Loans 247":(5000,15000),"Payday Loans Store – Southside":(5000,15000),"Payday Loans Store – Little Cuba":(15000,25000),
 "Payday Loans Store – Rockridge":(5000,15000),"Quick Buck – La Perle":(5000,15000),"Cash Flow":(2000,10000),
 # empeños
 "Timeless Peculiars":(4500,12000),"Hamlet Pawn":(4500,12000),"Joyeria Empenos":(4500,12000),"Ernesto's Pawn":(4500,12000),"Pawn City":(1000,10000),"Fast Cash":(1000,10000),
 "Dorado Pawn Shop":(4500,12000),"White Sands Jewelry Pawn":(4500,12000),"Down Town Pawn":(1000,10000),"Vice City Pawn":(4500,12000),"Pawn Stash":(4500,12000),
 "Casa De Empeño":(4500,12000),"Buck's Jewelry & Pawn":(1000,10000),"Avery Pawn":(1000,10000),"Florence & Co.":(4500,12000),
 # joyerías
 "The Siren's Chest":(1000,10000),"Victoria Lee Jeweler":(9000,20000),"Donovan Banks & Co.":(14000,25000),"Plush":(9000,20000),"Icegem Diamonds & Watches":(14000,25000),
 "Richardson Jewelry & Diamonds":(4500,12000),"All That Glitters":(9000,20000),"Peacock":(9000,20000),"The Jewelry Place":(1000,10000),"Crown Jewels":(1000,10000),
 "Blanc & Giroux":(14000,25000),"Roval Jewelry":(14000,25000),"Covgari":(14000,25000),"Akoya Jewelers":(14000,25000),"Marshal's":(9000,20000),"Rococo Rich":(14000,25000),
 "Legendary Custom Jewelry":(14000,25000),"Brilliant Cuts":(9000,20000),"Skala":(14000,25000),"Kowalski":(14000,25000),
}
import re as _re
def _parse_k(txt):
    m=_re.search(r"(\d+)–(\d+)k \$", txt or "")
    return (int(m.group(1))*1000,int(m.group(2))*1000) if m else None
for _g,_ch in ((g_bancos,3),(g_camaras,4),(g_prest,3),(g_bandas,1)):
    _g["ch"]=_ch
g_smash["ch"]=2
for _g in (g_bancos,g_camaras,g_prest,g_smash,g_bandas):
    for _it in _g["items"]:
        t=TAKE.get(_it["n"]) or (_parse_k(_it.get("s")) if _g in (g_bancos,g_camaras) else None)
        if t: _it["tk"]=list(t)
        if _g is g_smash: _it["ch"]=3 if _it["s"].startswith("Joyería") else 2
X = build_extra(it, grp)
g_atracos = X["atracos"]
g_peristas = grp("peristas","Vendido a peristas",[
 it("f_narcos","Narcóticos vendidos",None,m=100000,money=True),it("f_joyas","Joyas vendidas",None,m=100000,money=True),
 it("f_billetes","Billetes marcados blanqueados","250.000 $ = también trofeo Dinero nuevecito",m=250000,money=True),it("f_vehiculos","Vehículos vendidos",None,m=200000,money=True)],
 "Apunta la cifra que marque el menú del juego.")

# ---------- COLECCIONABLES ----------
cards = [("Vice City Flamingos",24),("Vice City Narcos",24),("Vice City Manatees",24),("Vice City Club De Fútbol",30),("Liberty City Swingers",24),("Liberty City Penetrators",24),
 ("Liberty City Wrath",24),("Los Santos Corkers",24),("Los Santos Panic",24),("Los Santos Pounders",24),("Backyard Wrestling",12),("America's Next Top Hooker",24),
 ("Delights Dancers",18),("Jack of Hearts Dancers",36),("Nine1Nine Dancers",36),("The Legends of Ratface",36),("Right Wing: America's Hero",36),("Ed Comics Universe",36)]
assert sum(c for _,c in cards) == 480
g_cromos = grp("cromos","Conjuntos de cromos (18 · 480 cartas)",[it(f"cr{j}",n,None,m=c) for j,(n,c) in enumerate(cards,1)],
 "Ve sumando cartas; el set cuenta al completarlo. 3 sets = trofeo No me toques la baraja.")
kenton = [("Nuestra Señora del Ocio","10 doblones de oro · se registra en Island Dreams"),("Nuestra Señora de la Noche","7 objetos"),("Nuestra Señora de la Ética Laxa","5 objetos"),
 ("Nuestra Señora Lujuriosa",None),("Urca de Cinco Torres",None),("Urca de Santa Sierra","6 objetos"),("Séptimo pecio","nombre aún sin confirmar")]
g_kenton = grp("kenton","Tesoros de Kenton (7)",[it(f"kt{j}",n,s,"M") for j,(n,s) in enumerate(kenton,1)],
 "Tras Island Dreams (Cap. 1), alrededor de Key Lento. Para los 33 descubrimientos submarinos necesitas los 7.")
g_sub = grp("submarinos","Descubrimientos submarinos",[it("sub","Descubrimientos submarinos encontrados",None,m=33)],"Necesitas los 33.")
wm = [("Badger R&D Tower","Key Lento","M"),("Thicc Herbie","Key Lento","M"),("Riquezas Key Radome","Riquezas Keys","M"),("Imperial Spanish Ruins","Mt Kalaga, pico SO","U"),
 ("Kalaga Lookout","Mt Kalaga","U"),("Gellhorn Funfair","Port Gellhorn","K"),("St Lucia Lighthouse","Little Hardin Island",None),("Paper Mill","Moreau",None),
 ("Selkie Hole","Emerald Springs",None),("Halloween House","Capri","M")]
wc = [("Plunge Masters Deep Sea Chalet",None,None),("Abismo Key Carcass","Abismo Key","M"),("Derelict Spy Vessel","Permit Keys","M"),("Beach Party Site","Permit Keys","M"),
 ("Fingerpost","Permit Keys","M"),("Desert Island Piano",None,None),("Vibrant Pond",None,None),("NoFlusher Homestead",None,None),("Christmas House","Key Lento","M"),
 ("Big Entrance","Dalton Island",None),("Hovercraft Crash","Bancos de arena al N de Belpoint","M"),("Wreck of the Meerwunder","Featherstone Islands",None)]
ws = [("The Wonder Whale","Key Lento","M"),("Fatal Incursion Plaque","Key Lento, punta SO","M"),("Triangler Sculpture","Key Lento","M"),("Grassrivers Visitor Center Statue","Shoeless Keys","M"),
 ("Gimme All Your Oil","Decor District","V"),("Junkyard T-Rex","Mt Kalaga, junto a la cabaña de Bret","U"),("Large Lure","Ocean Beach","V"),("Blanco Memorial","Salton Memorial Island","V")]
g_wm = grp("waink_m","WAiNK · Monumentos (31; 10 con nombre)",[it(f"wm{j}",n,a,c) for j,(n,a,c) in enumerate(wm,1)],"Lista parcial: los que aún no tienen nombre publicado, súmalos en «Otros escaneos».")
g_wc = grp("waink_c","WAiNK · Curiosidades (35; 12 con nombre)",[it(f"wc{j}",n,a,c) for j,(n,a,c) in enumerate(wc,1)])
g_ws = grp("waink_s","WAiNK · Esculturas (23; 8 con nombre)",[it(f"ws{j}",n,a,c) for j,(n,a,c) in enumerate(ws,1)])
g_wo = grp("waink_o","WAiNK · Otros escaneos",[it("waink_otros","Escaneos que no están en las listas",None,m=82)],"Necesitas 100 en total (unos 112 en el juego). 100 = trofeo ¡WAiNKea!")
reads = [("Ashes of Glory","Casa de Jason, Key Lento","Cap. 1"),("Lethal By Design","Casa de Jason","Cap. 1"),("Orca: A Whole Different Animal","Casa de Jason","Cap. 1"),
 ("Off the Hook","Cobertizo bajo la casa de Jason","Cap. 1"),("Body Copy","Terraza trasera de Jason","Cap. 1"),("RX Men","24/7, Key Lento",None),
 ("Help Me Help You Help Me","Recepción del Starlet Motel, Gellhorn","Cap. 2"),("Wizard Wang","Cafetería del Starlet Motel","Cap. 2"),("Dicked Down Deep in Space","Caravana Lost Vista, Port Gellhorn",None),
 ("Passion B.C.","Apartamento de Bayside","Cap. 3"),("Two Pricks in the Bush","Apartamento de Bayside","Cap. 3"),("Remote Strike","Ajax Gym, Washington Beach (Lucia, Cap. 4+)",None),
 ("Foiled","Garaje al O de la casa de Andy, Belville",None),("The Johnsons #1","Alpha Gas, Gellhorn",None),("Ratface #1","Xero Food Mart, La Perle",None),
 ("Special Friends Force #1","Xero Food Mart, La Perle",None),("High Rollerz #37","Jack of Hearts, Crosstown",None),("¡BOMBAZO! #2342","Ron Stop'n'Snack, Oldby Island",None),
 ("Peche #69","Casa de fiestas SE, Key Lento",None),("The Cowboy's Prayer Is to Die Young","Al N de Taco Bomb, West Kalaga",None),
 ("Lights, Camera, Affirmative Action","Ático Pegassi Residences (Cap. 5)",None),("11:59 Survivalist Culture","Al E del embalse de Kalaga",None)]
ritems = [it(f"rd{j}",n,a,p=(f"{p} (suele haber otro ejemplar)" if p else None)) for j,(n,a,p) in enumerate(reads,1)]
for q in range(23, 28): ritems.append(it(f"rd{q}", f"Lectura sin identificar ({q-22})", "aún no publicada en guías"))
ritems.append(it("bs1","Intercambio de libros 1","Outback Gas Junkie, Waning Sands","L"))
for q in range(2, 8): ritems.append(it(f"bs{q}", f"Intercambio de libros {q}", "ubicación pendiente"))
assert len(ritems) == 34
g_reads = grp("lecturas","Revistas, libros y cómics (34)",ritems,"27 lecturas + 7 intercambios de libros según las guías (el mapa de IGN marca 29 revistas + 7 intercambios). Cada título cuenta una vez.")
med = [("Casa de Jason (balcón)","Key Lento","M",["L"]),("Smooth Sand","Banco de arena al O de Capri","M",["J","L"]),("Swamp","Buckskin Swamp","K",["J","L"]),
 ("Worn Stone","Emerald River, Camp Moonflower","K",["J","L"]),("Red Rocks","Manifest Canyon","K",["J","L"]),("Water Wheel","Moreau",None,["J","L"]),
 ("Jutting Cliff","Dawson Dam, Mt Kalaga","U",["J","L"]),("Waterfall","NO de Tallaloko","U",["J","L"]),("Seaside","Vinewood Beach",None,["J","L"]),("Ascent Mountain","Círculo de piedras de la cima del Kalaga","U",[None])]
mitems = []
for j,(n,a,c,who) in enumerate(med,1):
    for w in who:
        mitems.append(it(f"md{j}{w or ''}", n + (f" · {PJ[w]}" if w else ""), a, c,
           p=("Cap. 1, tras Down to Earth" if j == 1 else None)))
assert len(mitems) == 18
g_med = grp("meditacion","Puntos de meditación (10 sitios · 18 meditaciones)",mitems,"Desde Coffee Break (Cap. 2) cada sitio se hace con Jason y con Lucia. El de la cima aparece al final.")
g_flam = grp("flamencos","Flamencos de cocaína",[it("flamencos","Flamencos destruidos","Los buenos tienen el pico blanco y negro",m=125)],"Necesitas 100. Con 50 se desbloquea un truco.")
g_otros = grp("expl","Estilos y música",[it("estilos","Estilos descubiertos",None,m=79),it("playlists","Listas de reproducción únicas completadas","El mapa de IGN marca 7 puntos relacionados",m=2)],"Necesitas 70 estilos (tatuajes de revistas y relojes de lujo) y las 2 listas.")

# ---------- ACTIVIDADES ----------
g_act = grp("actividades","Actividades",[
 it("oroscarr","Oros en desafíos de carreras",None,m=13),
 it("tiro","Oros en galerías de tiro","42 pruebas · todas = trofeo Puntería fina",m=42),
 it("drones","Carreras de drones (Top Fun)","42 pruebas en 14 sitios",m=42),
 it("billar","Rivales de billar derrotados","Uno en Skeeter's (Keys)",m=7),
 it("canastas","Canastas de baloncesto",None,m=100),
 it("videojuegos","Videojuegos jugados","La consola de Jason no está en casi todo el Cap. 2",m=4),
 it("bret","Barajas de caza de Bret","Solo Jason · trofeo Caza mayor",m=15)],
 "Necesitas: 10 oros de carreras, 42 de tiro, 42 drones, 5 rivales de billar, 90 canastas, 4 videojuegos y 15 barajas.")
g_golf = grp("minigolf","Minigolf (3)",[it("mg1","King Gator"),it("mg2","Frontier Adventure Golf"),it("mg3","Tercer campo","nombre sin confirmar")],"Necesitas 2.")
g_stunt = grp("acrobacias","Acrobacias (397)",[it("st_saltos","Saltos acrobáticos",None,m=130),it("st_puentes","Pasar bajo puentes",None,m=202),
 it("st_cuchillo","Vuelos a cuchillo",None,m=40),it("st_base","Saltos base",None,m=25)],"Necesitas 300 para el 100% (250 para el trofeo Cunning Stunts).")

# ---------- DESCUBRIMIENTO ----------
# (vehículos, animales y armas: ver extra_ign.py)

# ---------- DESAFÍOS ----------
ch = [("Combate","Speeder 700 GT / Bravado Banshee",["Velocidad mortal","Combate cuerpo a cuerpo","Combate con explosivos","Tiros a la cabeza","Tiroteo desde vehículos","Francotirador y sigilo","Ataques incendiarios","Tiros a la cabeza con revólver","Disparos a distancia","Explosivos potentes"]),
 ("Crimen","Maibatsu Sanchez / Western Zombie Bobber",["Robo","Atracos","Robo de coches","Ola de robos","Robo de coche de policía","Robo de arma de policía","Ola de atracos","Remolque policial","Ola de robos de coches","Profesional del robo de coches"]),
 ("Exploración","Nagasaki Sea Sparrow / Nagasaki Carbon RS",["Ubicaciones de WAiNK","Rascacielos","Cromos coleccionables","Enciclopedia","Descubrimientos submarinos","Paseo en tren","Tesoros submarinos","Pecios de agujero negro","Viaje por carretera","Vuelos por helipuertos"]),
 ("Aptitud física","Tuff BMX / '65 Vapid Dominator",["Miembro del gimnasio","Viajes a pie","Ciclista profesional","Profesional de la natación","Entrenamiento equilibrado","Rutina de fuerza","Rutina de cardio","Carrera en Waning Sands","Natación en Tequesta","Ciclismo en Southwind"]),
 ("Tiendas","Maibatsu Boomazoom / Truffade Thrax",["Modificador de vehículos","Haciendo la compra","Armas a tutiplén","Cuidado personal","Con armas y mucho estilo","Como un pincel","Vehículo personalizado","Con armas hasta los dientes","Modificaciones a lo loco","Buen colchón"]),
 ("Deportes","Vapid Stanier G2 Taxi / Brimstone Golfer",["Principiante en baloncesto","Principiante en golf","Racha de baloncesto","Racha de billar","Gira de baloncesto","Profesional del golf","Tres embocadas","Profesional del baloncesto","Rompiendo la bola 8","Doble hoyo en uno"]),
 ("Supervivencia","Airboat 09 / Hauners Rhino Tank",["Muertes de caimanes","Pez grande","Tiro preciso","Captura del día","Amante de la zoología","Amante de la pesca","Profesional del tiro preciso","Racha de caza","Profesional de la pesca","Leyenda de la caza"]),
 ("Vehículos","Lapwing Mallard / Progen Emerus",["Descubrimiento de vehículo","Caballito","Racha de victorias","A todo trapo","Salto de puente levadizo","Velocidad máxima","Aterrizaje en tren","Salto del Oceanarium","Victoria en el rally","Salto del tren"])]
hints = {"Ola de atracos":"2 tiendas en los 5 condados en menos de 20 min","Vuelos por helipuertos":"41 helipuertos en menos de 10 min","Profesional del baloncesto":"Las 100 canastas",
 "Pecios de agujero negro":"11 pecios","Tesoros submarinos":"85 tesoros","Buen colchón":"1.500.000 $ en BuckMe","Leyenda de la caza":"8 animales únicos"}
d_groups = []
for ci,(cn, rew, names) in enumerate(ch,1):
    d_groups.append(grp(f"des{ci}", f"Desafíos de {cn.lower()}", [it(f"d{ci}_{j}", n, hints.get(n)) for j,n in enumerate(names,1)], f"Premios a los 5 / 10: {rew}. Para el 100% hacen falta 70 de los 80."))
d_groups[0]["note"] += " Todos disponibles desde el principio; 50 = trofeo Una cosa más."

# ---------- TROFEOS ----------
tro = [("¡El vicio tiene un precio!","Platino","Todos los demás trofeos"),("A Long Road","Oro","100% del juego"),("Hay que saber cuándo dejarlo","Oro · oculto","Última misión"),
 ("Cunning Stunts","Plata","250 acrobacias"),("Puntería fina","Plata","Oro en todas las pruebas de tiro"),("Extraños y locos","Plata","8 historias de extraños"),
 ("No me toques la baraja","Plata","3 sets de cromos"),("¡WAiNKea!","Plata","100 lugares WAiNK"),("Pánico bancario","Plata","5 cámaras acorazadas y escapar"),
 ("Quien mucho abarca…","Bronce","Un intento de cada actividad: pesca, caza, golf, tiro, billar, baloncesto, arcade, carreras y acrobacias"),
 ("Top Fun","Bronce","Ganar una carrera de drones en cada sitio"),("Gana pasta, no kudos","Bronce","Ganar 20 carreras distintas"),("Muérdeme el anzuelo","Bronce","Ganar a Cal pescando"),
 ("Toquetea la palanca","Bronce","Terminar un juego arcade"),("Actitud mental positiva","Bronce","Meditar en todos los puntos"),("Una cosa más","Bronce","50 desafíos"),
 ("Hot Together","Bronce","Perder 4 estrellas con tu pareja"),("Terapia de cheque","Bronce","Robar 3 tiendas seguidas con tu pareja"),("Whip It Good","Bronce","Descubrir 100 vehículos"),
 ("En el blanco","Bronce","5 bajas en un solo Combat Focus"),("De guante blanco","Bronce","Robar una joyería sin ser detectado"),("El típico golpe por sorpresa","Bronce","Robar un furgón blindado y huir"),
 ("El estado de la diversión","Bronce","Explorar todo Leonida"),("Control de plagas","Bronce","Una operación ilegal de cada banda"),("Dinero nuevecito","Bronce","Blanquear 250.000 $ en billetes marcados"),
 ("Date un capricho","Bronce","Gastar 100.000 $ en tiendas"),("Colección a resguardo","Bronce","Comprar los 8 garajes (app Vice City Real Estate, tras Daily Driver)"),
 ("Siempre a tu disposición","Bronce","Registrar 10 vehículos en Scooter Bros"),("Just Like Paradise","Bronce · oculto","Completar Gone Fishing"),("El paraíso perdido","Bronce · oculto","Capítulo 1"),
 ("T***s, culos y dinero de las drogas","Bronce · oculto","Capítulo 2"),("¡Vice City, baby!","Bronce · oculto","Capítulo 3"),("En la cima del mundo, mamá","Bronce · oculto","Capítulo 4"),
 ("¿Confías en mí?","Bronce · oculto","Breakfast Run"),("La banca no siempre gana","Bronce · oculto","The Cartel Heist"),("Cosas de casa","Bronce · oculto","Child's Play"),
 ("DWN NADIE","Bronce · oculto","Headliners"),("Un golpe de altos vuelos","Bronce · oculto","VCIA Takedown"),("Tormenta de nieve","Bronce · oculto","Operation Savage Glory"),
 ("Camino a la rehabilitación","Bronce · oculto","Última misión de Andy"),("No fue un accidente de navegación","Bronce · oculto","Última misión de Kenton"),("A solas por el asfalto","Bronce · oculto","Última misión de Billy"),
 ("Oferta y demanda","Bronce · oculto","Última misión de Randy"),("Spin On This!","Bronce · oculto","Última misión de Tyrone"),("Caza mayor","Bronce · oculto","Cazar el animal único de Bret"),
 ("Atrápame si puedes","Bronce · oculto","Salida no programada en el AIVC"),("Al atanque","Bronce · oculto","Algo con un tanque Rhino…"),("Al principio…","Bronce · oculto","Un cóctel con vistas en Ocean Beach"),
 ("Pecado Capital","Bronce · oculto","Salir a lo bruto de un concesionario"),("¿Unos bolos?","Bronce · oculto","La bolera de Kolt & Associates"),("Plusmarca personal","Bronce · oculto","«Una sociedad con tirón»"),
 ("Los actos pesan más que las palabras","Bronce · oculto","«Decisiones tomadas»"),("Mala suerte, supongo","Bronce · oculto","«A la segunda va la vencida»"),("La verdad está ahí fuera","Bronce · oculto","«¿Qué demonios ha pasado?»"),
 ("Pleno","Bronce · oculto","Bolos a lo bruto desde un vehículo")]
assert len(tro) == 55
g_tro = grp("trofeos","Trofeos y logros (55)",[it(f"t{j}",n,f"{g} · {r}") for j,(n,g,r) in enumerate(tro,1)],"Usar trucos desactiva trofeos y guardado en esa sesión.")

# ---------- PERDIBLES ----------
perd = [("Cap. 1 · antes de Tourist Trap",[("Meditación en el balcón de Jason (Lucia)",),("Encargos de Shirley: ron y scooter",),("Leer los 5 libros de la casa de Jason",),("Jugar en la consola de Jason",),
   ("Tener 5.000 $ en ahorros familiares","Tourist Trap te quita la casa y el efectivo"),("Coger la H&L .38 de Donnie del maletero","Durante Don Gone"),("Dinero de la caravana Kingfisher","Durante Gone Fishing"),
   ("Vender lo robado al perista Donnie","Desaparece tras la misión Swamped"),("Vender lo robado al perista Brian","Desaparece al acabar el cap. 1"),("Edición Ultimate: moto y kayak de la casa","Solo se pueden usar en el cap. 1")]),
 ("Cap. 2 · antes de Checking Out",[("Las 2 lecturas del Starlet Motel",),("Cromo de Vicki (Delights) en el baño de la recepción del motel","Hay otra copia fuera del motel"),
   ("Cromo de Victor Maravilla (Los Santos Corkers) en la cocina del motel","Hay otra copia fuera del motel"),("Tener 15.000 $ para poder empezar Checking Out",)]),
 ("Cap. 3",[("Race Against Yago","Por tiempo: hazla en cuanto salga"),("Las 2 lecturas del apartamento de Bayside",),("Pistola de 1992 de Monty","The Missing Link")]),
 ("Cap. 4",[("This Is a Free Call From… (Lucia)","Por tiempo: hazla en cuanto salga"),("Bad Driver! de Felipe","Antes de Power Play"),("Edición Ultimate: barco de Washington Beach","Úsalo en este capítulo por si acaso")]),
 ("Antes de la misión final",[("Personal Best, Hot Together y Retail Therapy","Necesitan a Jason y a Lucia"),("Todas las misiones de Andy","Solo Lucia"),
   ("Todas las misiones de Bret, Tyrone y Pilot Pete","Solo Jason"),("Guardar partida antes de la última misión del cap. 4 y antes del final","Para poder volver y ver el otro final")])]
p_groups = []
for ci,(t, ps) in enumerate(perd,1):
    p_groups.append(grp(f"perd{ci}", t, [it(f"p{ci}_{j}", x[0], x[1] if len(x)>1 else None) for j,x in enumerate(ps,1)]))
p_groups[0]["note"] = "Punto de no retorno: Tourist Trap. Desde ahí no hay juego libre hasta el cap. 2 y pierdes la casa y el efectivo que lleves encima. No hay repetición de misiones: guarda partida a mano. Nada de esto bloquea el 100%."
p_groups[1]["note"] = "Punto de no retorno: Checking Out (pide acabar las demás misiones del capítulo y tener 15.000 $). Al empezarla pierdes el motel."
p_groups[2]["note"] = "Al acabar el capítulo pierdes el apartamento."
p_groups[4]["note"] = "Según el final, puede que solo puedas jugar con uno de los dos. Las misiones con reloj de arena caducan: hazlas en cuanto aparezcan."


sections = [
 {"id":"historia","t":"Historia","groups":hist_groups},
 {"id":"golpes","t":"Golpes","groups":[g_bancos,g_camaras,g_prest,g_smash,g_bandas,g_atracos,X["otros_golpes"],g_peristas,X["encargos_veh"]]},
 {"id":"coleccionables","t":"Coleccionables","groups":[g_cromos,g_kenton,g_sub,g_wm,g_wc,g_ws,g_wo,g_reads,g_med,g_flam,g_otros,X["murales"]]},
 {"id":"actividades","t":"Actividades","groups":[X["carreras"],g_act,g_golf,g_stunt,X["sitios_act"]]},
 {"id":"descubrimiento","t":"Descubrimiento","groups":X["vehiculos"]+X["animales"]+[X["armas"]]},
 {"id":"lugares","t":"Lugares","groups":X["lugares"]},
 {"id":"extranos","t":"Extraños y locos","groups":x_groups},
 {"id":"desafios","t":"Desafíos","groups":d_groups},
 {"id":"trofeos","t":"Trofeos","groups":[g_tro]},
 {"id":"perdibles","t":"Perdibles","groups":p_groups},
]

reqs = [
 ("Historia y tareas",[
  ("Historia completada",91,91,["g:cap1","g:cap2","g:cap3","g:cap4","g:cap5"]),
  ("Tareas opcionales",100,None,["i:h_tareas"]),
  ("Operaciones de bandas",39,39,["g:bandas"]),
  ("Golpes a bancos",22,22,["g:bancos","g:camaras"]),
  ("Casas de préstamos",7,7,["g:prestamos"]),
  ("Robos de alunizaje",34,35,["g:alunizaje"]),
  ("Atracos a mano armada",50,91,["i:at_tiendas","i:at_comida","i:at_licor"]),
  ("Narcóticos a peristas",100000,None,["i:f_narcos"]),
  ("Joyas a peristas",100000,None,["i:f_joyas"]),
  ("Billetes marcados",250000,None,["i:f_billetes"]),
  ("Cámaras acorazadas",8,8,["g:camaras"]),
  ("Vehículos a peristas",200000,None,["i:f_vehiculos"])]),
 ("Exploración y actividades",[
  ("Tesoros de Kenton",5,7,["g:kenton"]),
  ("Sets de cromos",15,18,["g:cromos"]),
  ("Lugares WAiNK",100,112,["g:waink_m","g:waink_c","g:waink_s","i:waink_otros"]),
  ("Descubrimientos submarinos",33,33,["i:sub"]),
  ("Revistas, libros y cómics",30,34,["g:lecturas"]),
  ("Meditaciones",15,18,["g:meditacion"]),
  ("Flamencos de cocaína",100,125,["i:flamencos"]),
  ("Listas de reproducción",2,2,["i:playlists"]),
  ("Estilos descubiertos",70,79,["i:estilos"]),
  ("Carreras ganadas",30,40,["i:cr_intro","i:cr_mud","i:cr_animal","i:cr_hitrun","i:cr_hamlet","i:cr_ambrosia","i:cr_gellhorn"]),
  ("Oros en desafíos de carreras",10,13,["i:oroscarr"]),
  ("Oros en galerías de tiro",42,42,["i:tiro"]),
  ("Videojuegos",4,4,["i:videojuegos"]),
  ("Rivales de billar",5,7,["i:billar"]),
  ("Minigolf",2,3,["g:minigolf"]),
  ("Canastas",90,100,["i:canastas"]),
  ("Carreras de drones",42,42,["i:drones"]),
  ("Acrobacias",300,397,["i:st_saltos","i:st_puentes","i:st_cuchillo","i:st_base"]),
  ("Desafíos",70,80,[f"g:des{i}" for i in range(1,9)]),
  ("Barajas de caza de Bret",15,15,["i:bret"])]),
 ("Descubrimiento",[
  ("Vehículos escaneados",200,277,[f"g:vh{i}" for i in range(1,29)]+["i:coches_otros"]),
  ("Armas encontradas",50,66,["i:armas"]),
  ("Animales estudiados",100,255,[f"g:an{i}" for i in range(1,7)]+["i:animales_otros"])])]
assert sum(len(r) for _,r in reqs) == 35
money = {"Narcóticos a peristas","Joyas a peristas","Billetes marcados","Vehículos a peristas"}
from openmap import integrate
POS_OPEN, POI, SVC, ALT = integrate(sections, reqs, it, grp)
json.dump(ALT, open("posiciones_openmap_copias.json","w"), separators=(",",":"))
json.dump(POS_OPEN, open("posiciones_openmap.json","w"), separators=(",",":"))
json.dump({"cats":SVC,"poi":POI}, open(WEB + "/pois.json","w"), ensure_ascii=False, separators=(",",":"))
R = [{"t":t,"reqs":[dict(n=n,need=need,of=of,src=src,**({"$":1} if n in money else {})) for n,need,of,src in rs]} for t,rs in reqs]

# checks: ids unique, sources exist
ids=set(); gids=set()
for s in sections:
    for g in s["groups"]:
        assert g["id"] not in gids, g["id"]; gids.add(g["id"])
        for x in g["items"]:
            assert x["i"] not in ids, x["i"]; ids.add(x["i"])
for r in R:
    for q in r["reqs"]:
        for src in q["src"]:
            kind,v = src.split(":")
            assert (v in gids) if kind=="g" else (v in ids), src

# marcar como perdibles los elementos reales afectados (salen con aviso en la lista y en el mapa)
PD = {"x_andy": "Antes de la misión final (solo Lucia)", "x_bret": "Antes de la misión final (solo Jason)",
      "x_tyrone": "Antes de la misión final (solo Jason)", "x_pete": "Antes de la misión final (solo Jason)"}
import zlib as _z
PDI = {'om_card_' + format(_z.crc32(b'card-delights-002'), '08x'): "Cap. 2: solo hasta Checking Out (hay otra copia)"}
for s_ in sections:
    for g_ in s_["groups"]:
        for i_ in g_["items"]:
            if i_["i"] in PDI: i_["p"] = PDI[i_["i"]]
            elif g_["id"] in PD and not i_.get("p"): i_["p"] = PD[g_["id"]]
            elif s_["id"] == "trofeos" and i_["n"] in ("Hot Together", "Retail Therapy", "Personal Best") : i_["p"] = "Antes de la misión final (Jason y Lucia)"
out = {"version":"2026-11-21","cm":CM,"sections":sections,"req":R}
json.dump(out, open(WEB + "/data.json","w"), ensure_ascii=False, separators=(",",":"))
print(len(ids), "items", len(gids), "groups")
