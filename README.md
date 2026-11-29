# Leonida al 100%

App privada para seguir el progreso de GTA VI de Iván y Adri, con listas, 100% y mapa de Leonida.
Misma arquitectura que el resto de apps: **Google Sheet + Apps Script** (datos y acceso con móvil + PIN) y **web en GitHub Pages**.

```
apps-script/Code.gs      → backend (va pegado en el Apps Script de la hoja)
index.html, app.js, app.css, config.js, sw.js → la web (GitHub Pages sirve la raíz del repositorio)
data.json                → unos 5.000 elementos (misiones, golpes, coleccionables, vehículos, animales, lugares, desafíos, trofeos…)
places.json              → más de 4.000 posiciones en el mapa
tiles/                   → mapa de Leonida (42 MB) · vendor/ → Leaflet
herramientas/            → scripts que regeneran los datos (los usa la actualización diaria)
.github/workflows/       → actualización automática del mapa
```

## 1. Hoja y Apps Script

1. Crea una Google Sheet nueva (por ejemplo «Leonida al 100%»).
2. Extensiones → Apps Script → borra lo que haya y pega `apps-script/Code.gs`.
3. Ejecuta `setup` una vez y acepta los permisos. Se crean las pestañas **Usuarios**, **Progreso** y **Pines**.
4. En **Usuarios** rellena el móvil y el PIN de Iván y de Adri (PIN de 4 cifras: tras 5 fallos se bloquea 10 minutos y tras 15 en un día, hasta el día siguiente). Los dos son `admin`: cada uno marca lo suyo y, si hace falta, puede corregir la partida del otro con «Editar igualmente». Si algún día queréis que uno solo pueda tocar la suya, cambia su rol a `jugador`.
5. Implementar → Nueva implementación → **Aplicación web** · Ejecutar como: *yo* · Acceso: *cualquier usuario*. Copia la URL que acaba en `/exec`.
   - Si la hoja está en la cuenta de Workspace de SC Motorsport, la opción «Cualquier usuario» tiene que estar permitida en la consola de administración; si no aparece, crea la hoja con una cuenta personal de Gmail.
   - **Cada vez que cambies Code.gs** hay que ir a Implementar → Gestionar implementaciones → editar → Versión: *Nueva versión*. Si no, la URL sigue sirviendo el código antiguo.
   - Para comprobar que va: abre la URL `/exec` en el navegador; debe responder `{"ok":true,"app":"Leonida al 100%"}`.

## 2. Web en GitHub Pages

1. En `config.js` (en la raíz del repositorio) pega la URL `/exec`:
   `window.LEONIDA_API = 'https://script.google.com/macros/s/…/exec';`
2. Settings → Pages → Source: *Deploy from a branch* · rama `main` · carpeta `/ (root)`.
3. Settings → Actions → General → Workflow permissions: *Read and write permissions* (para la actualización diaria).
4. Subdominio propio: en Settings → Pages → Custom domain pon `leonida.santacombamotorsport.es`, y en Dinahosting crea un registro CNAME `leonida` → `santa-comba-motorsport.github.io`. Cuando GitHub lo valide, marca *Enforce HTTPS*.
5. En el móvil: abrir la web → Compartir → «Añadir a pantalla de inicio» para tenerla como app.

Sin URL en `config.js` la app arranca en **modo demo** y guarda solo en ese móvil (útil para probar).

## Cómo funciona

- Arriba, las tarjetas **Iván** y **Adri**. Cada uno marca su partida; el otro la ve en solo lectura.
- **100%**: los 35 requisitos del juego, calculados solos con lo que vais marcando.
- **Dinero**: los golpes con botín conocido (bandas, joyerías, empeños, préstamos, bancos y cámaras), ordenados de más a menos dinero. Separa lo que ya puedes hacer según el capítulo en el que vas (lo deduce de las misiones marcadas) de lo que se abre más adelante, y añade otras formas de sacar dinero. Cifras orientativas de las guías.
- **Mapa** (en el móvil se abre a pantalla completa; la X lo cierra):
  - Más de 4.000 puntos con su sitio (sobre todo del Open GTA 6 Map): bancos (B), joyerías y empeños (J), bandas (O), préstamos (P), atracos (A), cajeros remolcables (C), cajas fuertes (F), coches especiales y encargos (V), tesoros (T), WAiNK (W), lecturas (L), cromos (Cr), meditación (M), murales y listas (Mu), paquetes ocultos (Pq), meteoritos y botellas (Me), sucesos (Su), armas (Ar), carreras y drones (R), acrobacias (S), deportes (D), ocio (G), garajes (Ga) y extraños (E). Algunas capas vienen apagadas para no saturar: se encienden con su botón. Los servicios (tiendas, comida, transporte, peristas, Pay 'n' Spray…) son otra capa opcional.
  - Al marcar un cromo en el mapa se suma solo al contador de su set.
  - Relleno = hecho; borde discontinuo = zona aproximada (al tocarlo se dibuja el círculo de la zona); borde naranja = posición fijada por vosotros; punto de color = tu hermano ya lo tiene.
  - De lejos se agrupan en círculos con el número de pendientes; al acercarte aparecen los nombres de zonas y barrios.
  - Buscador (cosas y zonas), filtros por tipo, «Solo pendientes» y botón de casa para ver todo Leonida. Recuerda dónde lo dejaste.
  - Al tocar un icono sale una ficha abajo: marcar hecho, contador, **Ajustar posición** (mueves el mapa bajo una cruz y guardas; queda para los dos) y «Ver en la lista».
- **Cuentas separadas**: cada uno entra con su móvil y PIN y solo marca lo suyo; la partida del otro se ve en solo lectura. En «100%» salen los últimos avances de los dos. Si en la hoja pones a alguien como `admin`, le aparece un botón «Editar igualmente» (por si hay que corregir algo).
- La primera vez sale una guía de 3 pasos; el botón «?» de arriba la vuelve a abrir.
- Funciona sin conexión: una vez abierta, la app (y las zonas del mapa que hayas visto) se guardan en el móvil; los cambios esperan y se suben solos al volver la cobertura, con reintentos cada vez más espaciados.
- La hoja se consulta cada 30 s; si no hay conexión, los cambios esperan en el móvil y se suben solos.

## Actualización automática del mapa

El repositorio trae una acción de GitHub (`.github/workflows/actualizar-mapa.yml`) que cada día (de madrugada) descarga los datos nuevos del Open GTA 6 Map y de gtadb.org, regenera `data.json`, `places.json` y `pois.json`, comprueba que todo cuadra y que no se pierde ninguna posición exacta, y lo publica. Si algo no cuadra, no publica nada y la app sigue como estaba.

- Para lanzarla a mano: pestaña **Actions** → «Actualizar mapa» → **Run workflow**.
- Si GitHub la desactiva tras 60 días sin actividad en el repositorio, se reactiva desde la misma pestaña.
- Las marcas de cada uno van por id: si la comunidad renombrara internamente un punto, ese punto saldría como nuevo (el resto no se toca).

## Créditos y licencias

- Posiciones de bancos, joyerías, bandas, tiendas, cajeros, cajas fuertes, cromos, WAiNK, lecturas, carreras, acrobacias, paquetes, meteoritos, servicios…: [Open GTA 6 Map](https://github.com/fbritoferreira/gta6) (fbritoferreira y colaboradores), **CC BY 4.0**. Cambios: coordenadas convertidas a metros del juego, categorías traducidas, emparejadas con las listas de la app y agrupadas. Copia de los datos y su licencia en `herramientas/openmap/`.
- Mapa base y lugares: [gtadb.org](https://gtadb.org) y colaboradores, **CC BY 4.0** (ver `web/tiles/LICENCIA-gtadb-CC-BY-4.0.txt`). Es un mapa de la comunidad, no oficial de Rockstar.
- Leaflet 1.9.4, licencia BSD-2 (`web/vendor/LEAFLET-LICENSE`).
- Listas recopiladas de guías publicadas del 18 al 21 de noviembre de 2026. El juego acababa de salir: conviene revisarlas pasada una semana.

## Regenerar datos

```
cd herramientas
WEB_DIR=.. python3 generar_datos.py          # escribe ../data.json (usa extra_ign.py)
git clone --depth 1 --filter=blob:none --sparse https://github.com/rolux/gtadb.org gtadb
git -C gtadb sparse-checkout set map/data/6
WEB_DIR=.. python3 generar_posiciones.py     # escribe ../places.json (usa openmap/ y las posiciones de gtadb)
# para actualizar las posiciones de la comunidad: copia de nuevo public/data/locations.json de github.com/fbritoferreira/gta6 a herramientas/openmap/
```
Si cambias ids en `generar_datos.py`, el progreso guardado con el id antiguo se pierde: añade, no renombres.
