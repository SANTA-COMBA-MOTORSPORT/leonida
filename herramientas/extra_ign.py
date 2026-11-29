# Categorías añadidas tras comparar con las categorías del mapa de IGN (21 nov 2026).
# Solo nombres de categorías, recuentos y nombres de especies/modelos; nada de posiciones.

def build(it, grp):
    G = {}
    # ---------- Golpes: desglose IGN ----------
    G['atracos'] = grp("atracos", "Atracos a mano armada (Stick Ups)", [
        it("at_tiendas", "Tiendas 24h", None, m=72),
        it("at_comida", "Locales de comida rápida", None, m=21),
        it("at_licor", "Licorerías", None, m=14)],
        "Para el 100% cuentan 50 de 91. El mapa de IGN marca 107 locales, por eso los contadores suman más.")
    G['otros_golpes'] = grp("otros_golpes", "Otros golpes", [
        it("cajeros_rem", "Cajeros remolcables robados", "Te los llevas con grúa", m=99),
        it("cajas_fuertes", "Cajas fuertes abiertas", None, m=40),
        it("contactos", "Contactos de robos conocidos", None, m=10)],
        "No cuentan para el 100%, pero dan dinero.")
    G['encargos_veh'] = grp("encargos_veh", "Vehículos de encargo", [
        it("moses_veh", "Vehículos entregados a Moses", "Port Gellhorn", m=7),
        it("destacados", "Vehículos destacados encontrados", None, m=85)])

    # ---------- Actividades: carreras por serie ----------
    G['carreras'] = grp("carreras", "Carreras (40)", [
        it("cr_intro", "Carrera de introducción", None, m=1),
        it("cr_mud", "Thrillbilly Mud Club", None, m=8),
        it("cr_animal", "Animal Crackers", None, m=8),
        it("cr_hitrun", "Hit 'n' Run VC", None, m=9),
        it("cr_hamlet", "Hamlet Boone Speedway", None, m=2),
        it("cr_ambrosia", "Ambrosia Raceway", None, m=2),
        it("cr_gellhorn", "Gellhorn Raceway", None, m=10)],
        "Necesitas ganar 30 distintas. 20 = trofeo Gana pasta, no kudos.")
    G['sitios_act'] = grp("sitios_act", "Sitios de actividades", [
        it("mesas_billar", "Mesas de billar", None, m=17),
        it("campos_golf", "Campos de golf", None, m=2),
        it("galerias", "Puntos de galería de tiro visitados", "El mapa de IGN marca 15", m=15),
        it("arcades", "Máquinas arcade", None, m=31),
        it("pesca", "Puntos de pesca", None, m=35)])
    G['murales'] = grp("murales", "Murales 1010", [it("murales_1010", "Murales 1010 encontrados", None, m=5)])

    # ---------- Lugares ----------
    def counters(gid, t, rows, note=None):
        return grp(gid, t, [it(f"lg_{gid}_{j}", n, None, m=c) for j, (n, c) in enumerate(rows, 1)], note)
    G['lugares'] = [
        counters("poi", "Puntos de interés", [("Cajeros automáticos", 193), ("Gimnasios", 9), ("Clubs", 5), ("Ammu-Nation", 24)]),
        counters("transporte", "Vehículos y transporte", [("Pay 'N' Spray", 19), ("Talleres de tuning", 14), ("Gasolineras", 57), ("Lavaderos", 6),
            ("Cargadores eléctricos", 89), ("Paradas de autobús", 276), ("Estaciones de tren", 21), ("Terminales de ferry", 2),
            ("Alquiler de vehículos", 2), ("Garajes", 4)]),
        grp("garajes_venta", "Garajes en venta (8)", [it("garajes_comprados", "Garajes comprados", "App Vice City Real Estate, tras Daily Driver · trofeo Colección a resguardo", m=8)]),
        counters("ropa", "Ropa y estilo", [("Ropa casual y urbana", 17), ("Ropa deportiva", 11), ("Ropa formal", 10), ("Souvenirs y bañadores", 24),
            ("Tiendas de segunda mano", 5), ("Calzado", 17), ("Peluquería y belleza", 18), ("Tatuajes", 11), ("Electrónica", 15)]),
        counters("comer", "Comer y beber", [("Cafés y comida para llevar", 89), ("Bares", 118), ("Puestos de comida callejera", 95)]),
    ]
    for g in G['lugares']:
        g['cl'] = 1
    G['lugares'][0]['note'] = "Recuentos del mapa de IGN. Apunta los que vayas visitando si te sirve; no cuentan para el 100%."

    # ---------- Animales (nombres del mapa de IGN, en español con el nombre en inglés) ----------
    AN = [
     ("Caza", [("Caimán americano","American Alligator"),("Caimán de anteojos albino","Albino Spectacled Caiman"),("Oso negro americano","American Black Bear"),
       ("Cocodrilo americano","American Crocodile"),("Zorro rojo americano","American Red Fox"),("Zorro negro","Black Fox"),("Tortuga de caja","Box Turtle"),
       ("Barnacla canadiense","Canada Goose"),("Sapo de caña","Cane Toad"),("Serpiente del maizal","Corn Snake"),("Serpiente coralillo oriental","Eastern Coral Snake"),
       ("Conejo de cola de algodón","Eastern Cottontail Rabbit"),("Serpiente de cascabel diamantina","Eastern Diamondback Rattlesnake"),("Ardilla gris","Eastern Gray Squirrel"),
       ("Mofeta moteada oriental","Eastern Spotted Skunk"),("Zarigüeya de Gloriana","Gloriana Opossum"),("Zorro dorado","Golden Fox"),("Zorro gris","Gray Fox"),
       ("Iguana verde","Green Iguana"),("Tortuga de caja del Golfo","Gulf Coast Box Turtle"),("Lince negro de Leonida","Leonida Black Bobcat"),("Lince rojo de Leonida","Leonida Bobcat"),
       ("Pantera negra de Leonida","Leonida Black Panther"),("Mocasín de agua de Leonida","Leonida Cottonmouth"),("Serpiente real de Leonida","Leonida Kingsnake"),
       ("Pantera de Leonida","Leonida Panther"),("Pavo salvaje de Leonida","Leonida Wild Turkey"),("Pavo salvaje blanco de Leonida","Leonida Wild White Tom"),
       ("Conejo de pantano","Marsh Rabbit"),("Pato moteado","Mottled Duck"),("Varano del Nilo","Nile Monitor"),("Armadillo de nueve bandas","Nine-Banded Armadillo"),
       ("Nutria de río norteamericana","North American River Otter"),("Mapache albino","Northern Albino Raccoon"),("Coyote negro","Northern Black Coyote"),
       ("Coyote","Northern Coyote"),("Mapache","Northern Raccoon"),("Coyote plateado","Northern Silver Coyote"),("Coipo","Nutria"),
       ("Ciervo de cola blanca píbaldo","Piebald Whitetail Buck"),("Rata almizclera de cola redonda","Round-Tailed Muskrat"),("Tortuga mordedora","Snapping Turtle"),
       ("Tortuga de caparazón blando","Softshell Turtle"),("Caimán de anteojos","Spectacled Caiman"),("Nutria blanca de río","White River Otter"),
       ("Ciervo de cola blanca","Whitetail Deer"),("Jabalí","Wild Boar"),
       ("Caimán del pantano único","Unique Swamp Alligator"),("Oso negro único","Unique Black Bear"),("Jabalí único","Unique Wild Boar"),("Coyote único","Unique Coyote"),
       ("Cocodrilo único","Unique Crocodile"),("Ciervo único","Unique Buck"),("Zorro blanco único","Unique White Fox"),("Pantera única","Unique Panther")]),
     ("Pesca", [("Anguila americana","American Eel"),("Pez paleta atlántico","Atlantic Spadefish"),("Tarpón","Atlantic Tarpon"),("Mero negro","Black Grouper"),
       ("Ronco rayado","Bluestriped Grunt"),("Cobia","Cobia"),("Róbalo común","Common Snook"),("Gran barracuda","Great Barracuda"),("Morena verde","Green Moray Eel"),
       ("Pargo pluma","Hogfish"),("Chupapiedras de lago","Lake Chubsucker"),("Lubina negra","Largemouth Bass"),("Pluma cabezona","Littlehead Porgy"),("Palometa","Permit"),
       ("Pez león rojo","Red Lionfish"),("Pez sol de pecho rojo","Redbreast Sunfish"),("Morena pintada","Spotted Moray Eel"),("Loro brillante","Stoplight Parrotfish"),
       ("Mero tigre","Tiger Grouper"),("Rabirrubia","Yellowtail Snapper")]),
     ("Mamíferos", [("Cabra alpina","Alpine Goat"),("Caballo cuarto de milla","American Quarter Horse"),("Tigre de Bengala","Bengal Tiger"),("Murciélago marrón","Big Brown Bat"),
       ("Rata parda","Brown Rat"),("Chimpancé","Chimpanzee"),("Oveja de la costa del Golfo","Gulf Coast Sheep"),("Vaca holstein","Holstein Cattle"),("Ratón doméstico","House Mouse"),
       ("Manatí de Leonida","Leonida Manatee"),("Orca","Orca"),("Cerdo yorkshire","American Yorkshire Pig"),("Macaco rhesus","Rhesus Macaque"),("Capuchino cariblanco","White-Headed Capuchin")]),
     ("Perros y gatos", [("Gato americano de pelo corto","American Shorthair"),("Gato bombay","Bombay"),("Pitbull terrier americano","American Pit Bull Terrier"),
       ("Foxhound americano","American Foxhound"),("Pastor australiano","Australian Shepherd"),("Pastor belga malinois","Belgian Malinois"),("Border collie","Border Collie"),
       ("Bóxer","Boxer"),("Catahoula","Catahoula Cur"),("Chihuahua","Chihuahua"),("Dóberman","Doberman Pinscher"),("Bulldog francés","French Bulldog"),
       ("Pastor alemán","German Shepherd"),("Perro de Gloriana","Gloriana Dog"),("Labrador","Labrador Retriever"),("Maltés","Maltese Dog"),("Rottweiler","Rottweiler"),
       ("Caniche estándar","Standard Poodle"),("Yorkshire terrier","Yorkshire Terrier")]),
     ("Reptiles y anfibios", [("Rana toro","American Bullfrog"),("Tortuga gopher","Gopher Tortoise"),("Rana arborícola verde","Green Tree Frog"),("Tortuga verde","Green Sea Turtle"),
       ("Rana leopardo del sur","Southern Leopard Frog"),("Sapo del sur","Southern Toad")]),
     ("Aves", [("Aninga americana","American Anhinga"),("Lechuza común","American Barn Owl"),("Cuervo americano","American Crow"),("Flamenco americano","American Flamingo"),
       ("Jilguero americano","American Goldfinch"),("Gaviota argéntea americana","American Herring Gull"),("Pato pekinés","American Pekin Duck"),("Petirrojo americano","American Robin"),
       ("Ibis blanco americano","American White Ibis"),("Pelícano blanco americano","American White Pelican"),("Pigargo americano","Bald Eagle"),("Carbonero de capucha negra","Black-Capped Chickadee"),
       ("Zopilote negro","Black Vulture"),("Arrendajo azul","Blue Jay"),("Guacamayo azul y amarillo","Blue-and-Yellow Macaw"),("Pagaza piquirroja","Caspian Tern"),
       ("Colimbo grande","Common Loon"),("Caracara crestado","Crested Caracara")]),
    ]
    G['animales'] = []
    for ci, (cat, rows) in enumerate(AN, 1):
        G['animales'].append(grp(f"an{ci}", f"Animales · {cat} ({len(rows)})", [it(f"an{ci}_{j}", es, en) for j, (es, en) in enumerate(rows, 1)]))
        G['animales'][-1]['cl'] = 1
    G['animales'][0]['note'] = "Nombres del mapa de IGN (traducidos; entre paréntesis el original). Basta con estudiarlos con prismáticos. La lista de aves y otras está incompleta: el resto, en «Otros animales»."
    G['animales'].append(grp("an_otros", "Otros animales estudiados", [it("animales_otros", "Animales que no están en las listas", None, m=255)]))

    # ---------- Vehículos (modelos del mapa de IGN) ----------
    VH = [
     ("Autobuses", ["Declasse Rental Bus","Vapid Shuttle","Whiffler Airport Bus","Whiffler Dashound"]),
     ("Clásicos", ["Albany '59 Devanity","Albany '77 Manana","Declasse '71 Parkland","Declasse '78 Tulip M-100","Schyster '85 Woodland","Sirius '61 Sungrazer"]),
     ("Compactos", ["Declasse Akane","Dinka '85 Blista"]),
     ("Descapotables", ["Ubermacht '85 Sentinel","Ubermacht Apoc","Vapid Dominator GT"]),
     ("Cupés", ["Dundreary '93 Arcturus","Emperor Vectre","Fathom FR36","Karin '85 Futo","Maibatsu '97 Penumbra FF","Maibatsu Penumbra","Obey 8F Drafter","Ubermacht Cypher","Vapid Dominator ASP"]),
     ("Personalizados", ["Declasse '67 Yosemite","Vapid '32 Hustler","Vapid '56 Slamvan"]),
     ("Eléctricos", ["Benefactor Schafter S","Coil Raiden","Pfister Neon"]),
     ("Hiperdeportivos", ["Grandforma Zorrusso","Progen Emerus","Truffade Thrax"]),
     ("Lujo", ["Ascot Paragon","Buckingham Jubilee","Buckingham Windsor Drop"]),
     ("Muscle", ["Albany '65 Buccaneer","Bravado '69 Gauntlet Custom","Bravado Gauntlet Hellfire","Classique '68 Stallion","Declasse '72 Tulip","Declasse '74 Vamos","Dundreary '65 Chino","Imponte '77 Phoenix","Imponte '82 Ruiner","Vapid '65 Dominator","Vapid Dominator"]),
     ("Todoterreno", ["BF '73 Injection","BF '77 Bandito","Bravado '95 Bison 900","Bravado Swamp Blaster","Canis Mesa","HVY Wastelander","Mer-Can Outlaw","Vapid Marshall"]),
     ("Pickups", ["Bravado Bison","Bravado Bison 1800","Bravado Bison 3800","Canis '82 Crawler","Canis Kamacho","Declasse '55 Bobcat 500","Declasse '72 Picador","Declasse '81 Walton","Declasse '84 Bobcat XL","Declasse '86 Rancher","Declasse Yosemite 1500","Karin '84 Rebel","Karin Contender","Vapid '70 Ganado","Vapid '70 Reclaimer","Vapid Caracara 4X4","Vapid Montagne Pickup","Vapid Reclaimer","Vapid Sandking XL","Vapid Sandking XT"]),
     ("SUV", ["Albany Cavalcade XL","Annis '95 Hellion","Benefactor Dubsta","Benefactor XLS","Bravado Dorado","Bravado Gresley XT","Declasse Granger 3600LX","Dundreary Landstalker XL","Gallivanter Baller","Gallivanter Baller ST-D","Karin Allander","Pegassi Toros","Pfister Astron","Ubermacht Rebla GTS","Vapid Aleutian","Vapid Montagne","Vapid Montagne XL"]),
     ("Berlinas", ["Albany '85 Emperor","Albany Primo","Albany V-STR","BF Greta","Declasse '95 Impaler SZ","Dinka Chavos XS","Dinka Sugoi","Emperor Sultan","Karin '98 Feroci","Karin Asterope GZ","Karin Intruder","Obey Animus","Obey Tailgater S","Schyster PMP 700","Vapid '98 Stanier","Vapid Lowline","Vapid Stanier G2","Willard '92 Grouse","Willard Transient"]),
     ("Deportivos", ["Annis '90 Elegy","Bravado Banshee","Declasse Vigero ZX Convertible","Grotti Carbonizzare","Invetero Coquette","Invetero Coquette D10","Ocelot Jugular","Pfister Comet S2","Pfister Growler"]),
     ("Deportivos clásicos", ["Grotti '95 Cheetah","Invetero '64 Coquette","Pegassi '96 Infernus","Pfister '88 Comet","Willard '90 Lasso"]),
     ("Superdeportivos", ["Grotti Itali RSX","Pegassi Tempesta","Pegassi Vitello","Piccia Furia"]),
     ("Drones", ["Voyair DZY200"]),
     ("Helicópteros", ["Bottcher Buzzard","Buckingham Maverick","Buckingham Police Maverick","Buckingham Supervolito","Buckingham Swift","Buckingham Valkyrie","Buckingham Volatus","Decker Crake","Hauners Cargobob","Nagasaki Sea Sparrow"]),
     ("Industriales", ["Brute Ripley","HVY Airtug","HVY Bulldozer","HVY Lifta","HVY TH42 Telehandler","Hauners Ridgway","Jack Sheepe B3000 Excavator","MTL CR5013","MTL Dump"]),
     ("Policía y ejército", ["Brute Police Riot","Declasse Granger","Hauners APC","Hauners Rhino Tank","Mammoth '92 Patriot"]),
     ("Motos", ["Dinka '72 Enduro","Dinka Double-T","LCC Avarus","Maibatsu Manchez","Maibatsu Sanchez","Nagasaki Carbon RS","Nagasaki Nimbe","Nagasaki SFB 1000","Principe Alvino V1","Principe Esskey","Principe Lectro","Taci Ragno","Ubermacht FCR 1000","Western '72 Cliffhanger","Western Nightblade","Western Sovereign 107","Western Zombie Bobber"]),
     ("Aviones", ["Bottcher 015A","Bottcher 020","Bottcher Duster","Buckingham Shamal","Hauners P-996 Lazer","Lapwing 300-H","Lapwing Mallard","Lapwing Mammatus","Lapwing Nimbus","Lapwing Streamer 216-C","Mammoth Dodo"]),
     ("Quads", ["Dinka Verus","Mer-Can Blast","Nagasaki Street Blazer"]),
     ("Remolques", ["HVY Trailer Baggage","Jack Sheepe Bale Trailer","Jack Sheepe Graintrailer","Jack Sheepe Muckspreader","Jack Sheepe Sprayer","Jack Sheepe Spreader","Stolly Quad Trailer","Stolly Trailer Advert","Stolly Trailer Airport","Stolly Trailer Boats","Stolly Trailer Box","Stolly Trailer Car","Stolly Trailer Food","Stolly Trailer Fuel","Stolly Trailer Generator","Stolly Trailer Gooseneck","Stolly Trailer Livestock","Stolly Trailer Motorbike","Stolly Trailer Small","Stolly Trailer Smoker","Stolly Trailer Tip","Trailer Box","Trailer Container","Trailer Flatbed","Trailer Tanker","Willard Voyager"]),
     ("Camiones", ["Brute Taco Van","Cartright Biff","Cartright Hauler","Declasse D7700","Interstate '80 Yankee","Interstate '97 Benson","JoBuilt '81 Phantom Custom","JoBuilt MB2-10","JoBuilt Rubble","MTL Packer","Maibatsu Mule","Vapid Guardian TX2"]),
     ("Servicios", ["Declasse Ambulance","Interstate Ambulance","Jack Sheepe '99 Fieldmaster","MTL Pumper","Maibatsu '82 Caddy","Maibatsu Caddy","Maibatsu Iota","Stanley Furrow TC 2350","Vapid '32 Golfer"]),
     ("Furgonetas", ["Benefactor Spritz","Bravado '74 Youga","Bravado '79 Youga XL","Bravado Sojourn","Brute Boxville","Declasse '98 Burrito"]),
    ]
    G['vehiculos'] = []
    for ci, (cat, rows) in enumerate(VH, 1):
        G['vehiculos'].append(grp(f"vh{ci}", f"Vehículos · {cat} ({len(rows)})", [it(f"vh{ci}_{j}", n) for j, n in enumerate(rows, 1)]))
        G['vehiculos'][-1]['cl'] = 1
    G['vehiculos'][0]['note'] = "Modelos del mapa de IGN. Escanéalos con el móvil del juego. Faltan algunas berlinas y furgonetas y los barcos: súmalos en «Otros vehículos»."
    G['vehiculos'].append(grp("vh_otros", "Otros vehículos escaneados", [it("coches_otros", "Vehículos que no están en las listas", None, m=277)]))
    G['armas'] = grp("armas_g", "Armas", [it("armas", "Armas estándar encontradas", "Únicas perdibles: H&L .38 de Donnie (Don Gone) y la pistola de 1992 de Monty (The Missing Link)", m=66)], "Necesitas 50 de 66.")
    return G
