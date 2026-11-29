/* Leonida al 100% — app web (GitHub Pages) + backend Apps Script */
(() => {
'use strict';
const API = (window.LEONIDA_API || '').trim();
const DEMO = !API;
const PL = [{ id: 'ivan', n: 'Iván', c: 'var(--iv)', hex: '#0c8a96' }, { id: 'adri', n: 'Adri', c: 'var(--ad)', hex: '#d62c66' }];
const CN = { M: 'Mariana', V: 'Vice-Dale', K: 'Kelly', L: 'Leonard', U: 'Lummox' };
const PREC = { o: 'Posición del mapa de la comunidad (Open GTA 6 Map)', e: 'Posición exacta', z: 'Zona aproximada: está por esta zona', c: 'Solo se sabe el condado', u: 'Posición fijada por vosotros' };
const MAPL = { prestamos: 'https://www.gtabase.com/gta-6/map/?feature=payday-loan', bandas: 'https://www.gtabase.com/gta-6/map/?feature=gang-operation' };
const IGN = 'https://www.ign.com/maps/gta-6/leonida';
const MAPSEC = new Set(['golpes', 'coleccionables', 'extranos', 'actividades', 'descubrimiento', 'lugares']);
const canPlace = it => !it.m && MAPSEC.has(ITSEC[it.i]) && !/^(vh\d|an\d|tuner_g)/.test(ITGRP[it.i] || '');
const IMGB = 'https://raw.githubusercontent.com/fbritoferreira/gta6/HEAD/public/screenshots/';
let BADIMG = null; const bad = () => BADIMG || (BADIMG = new Set(LS.get('badimg2', [])));
const okImg = f => typeof f === 'string' && /^[\w.-]+\.(webp|jpe?g|png)$/i.test(f) ;
const imgFile = it => !it || bad().has(it.i) ? '' : okImg(it.img) ? it.img : okImg(it.img2) ? it.img2 : '';
const imgAlt = it => !!imgFile(it) && !okImg(it.img) && okImg(it.img2); // foto prestada de otra versión del mismo modelo
const imgUrl = it => imgFile(it) ? IMGB + encodeURIComponent(imgFile(it)) : '';
const gimg = n => 'https://www.google.com/search?tbm=isch&q=' + encodeURIComponent('GTA 6 ' + n);
function showPhoto(id) {
  const it = IT[id], u = imgUrl(it); if (!u) return;
  $('#lbi').src = u; $('#lbi').alt = it.n; $('#lb').dataset.id = id;
  $('#lbt').innerHTML = `<b>${esc(it.n)}</b>${it.s ? ' · ' + esc(it.s) : ''}${imgAlt(it) ? `<br><span class="altn">Foto de otra versión del mismo modelo: ${esc(it.img2n || '')}</span>` : it.fs ? '<br><span class="altn">Captura del sitio donde está</span>' : ''}<br><small>Foto: Open GTA 6 Map (CC BY 4.0) · <a href="${gimg(it.n)}" target="_blank" rel="noopener">Más fotos ↗</a> · <button class="lnkb" data-bad>No es este coche</button></small>`;
  $('#lb').hidden = false;
}
function closePhoto() { $('#lb').hidden = true; $('#lbi').removeAttribute('src'); }
// Categorías del mapa: letra, color y grupos que incluye
const CATS = [
  { k: 'todot', t: 'Todoterrenos y 4x4', l: '4x4', c: '#8f5b2e', g: ['veh_4x4_g'] },
  { k: 'cocarr', t: 'Coches de carreras', l: 'Rc', c: '#e8590c', g: ['veh_carr_g'] },
  { k: 'drift', t: 'Coches de drift', l: 'Dr', c: '#ae3ec9', g: ['veh_drift_g'] },
  { k: 'coche', t: 'Otros coches especiales y encargos', l: 'V', c: '#364fc7', g: ['especiales_g', 'pedidos_g'] },
  { k: 'pieza', t: 'Piezas de coches (Wyman)', l: 'Pz', c: '#5c940d', g: ['wyman_g'] },
  { k: 'banco', t: 'Bancos', l: 'B', c: '#2f9e44', g: ['bancos', 'camaras'] },
  { k: 'joya', t: 'Joyerías y empeños', l: 'J', c: '#7950f2', g: ['alunizaje'] },
  { k: 'banda', t: 'Bandas', l: 'O', c: '#e03131', g: ['bandas'] },
  { k: 'prest', t: 'Préstamos', l: 'P', c: '#66a80f', g: ['prestamos'] },
  { k: 'atraco', t: 'Atracos', l: 'A', c: '#f76707', g: ['at_tiendas_g', 'at_licor_g'] },
  { k: 'cajero', t: 'Cajeros remolcables', l: 'C', c: '#1098ad', g: ['cajeros_g'] },
  { k: 'caja', t: 'Cajas fuertes', l: 'F', c: '#4c6ef5', g: ['cajas_g'] },
  { k: 'scoop', t: 'Contenedores SCOOP', l: 'Sc', c: '#0b7285', g: ['scoop_g'] },
  { k: 'botin', t: 'Cajas de botín', l: '$', c: '#f59f00', g: ['botin_g'] },
  { k: 'tesoro', t: 'Tesoros de Kenton', l: 'T', c: '#c79100', g: ['kenton', 'piezas_g'] },
  { k: 'flamenco', t: 'Flamencos', l: 'Fl', c: '#f06595', g: ['flamencos_mapa'] },
  { k: 'reloj', t: 'Estilos (relojes y revistas)', l: 'Es', c: '#868e96', g: ['relojes_g', 'estilo_g'] },
  { k: 'lab', t: 'Laboratorios Kitty Litter', l: 'K', c: '#d9480f', g: ['labs_g'] },
  { k: 'arte', t: 'Arte urbano de Ahol', l: 'Ah', c: '#4263eb', g: ['arte_g'] },
  { k: 'secreto', t: 'Secretos', l: '?', c: '#343a40', g: ['secretos_g'] },
  { k: 'waink', t: 'WAiNK', l: 'W', c: '#1971c2', g: ['waink_m', 'waink_c', 'waink_s', 'waink_nf'] },
  { k: 'libro', t: 'Lecturas', l: 'L', c: '#9c36b5', g: ['lecturas'] },
  { k: 'cromo', t: 'Cromos', l: 'Cr', c: '#e8590c', g: ['cromos_mapa'] },
  { k: 'medita', t: 'Meditación', l: 'M', c: '#0ca678', g: ['meditacion'] },
  { k: 'mural', t: 'Murales y listas', l: 'Mu', c: '#d6336c', g: ['murales', 'playlists_g'] },
  { k: 'paquete', t: 'Paquetes ocultos', l: 'Pq', c: '#8d6e63', g: ['paquetes_g'] },
  { k: 'meteo', t: 'Meteoritos y botellas', l: 'Me', c: '#5f3dc4', g: ['meteoritos_g', 'botellas_g'] },
  { k: 'suceso', t: 'Sucesos aleatorios', l: 'Su', c: '#c2255c', g: ['sucesos_g'] },
  { k: 'arma', t: 'Armas especiales', l: 'Ar', c: '#212529', g: ['armas_g2'] },
  { k: 'carrera', t: 'Carreras y drones', l: 'R', c: '#ff922b', g: ['carreras_g', 'desafios_carr_g', 'drones_g'] },
  { k: 'acro', t: 'Acrobacias', l: 'S', c: '#37b24d', g: ['saltos_g', 'puentes_g', 'cuchillo_g', 'base_g', 'paracaidas_g'] },
  { k: 'deporte', t: 'Canastas, golf y billar', l: 'D', c: '#e67700', g: ['canastas_g', 'minigolf', 'billar_g'] },
  { k: 'ocio', t: 'Arcade, tiro y pesca', l: 'G', c: '#1c7ed6', g: ['arcades_g', 'galerias_g', 'pesca_g', 'caza_g'] },
  { k: 'garaje', t: 'Garajes en venta', l: 'Ga', c: '#495057', g: ['garajes_g'] },
  { k: 'extra', t: 'Extraños y locos', l: 'E', c: '#495057', g: [] },
  { k: 'otro', t: 'Otros', l: '•', c: '#868e96', g: [] },
];
const CATIDX = {}; CATS.forEach(c => c.g.forEach(g => CATIDX[g] = c));
const isHid = k => FIL.size ? !FIL.has(k) : DEF_HIDDEN.includes(k);
function setFil(ks) { FIL = new Set(ks); LS.set('mfil', [...FIL]); }
const DEF_HIDDEN = ['acro', 'deporte', 'ocio', 'suceso', 'meteo', 'paquete', 'arma', 'garaje', 'cromo', 'cajero', 'botin', 'arte', 'scoop', 'reloj'];
const CHK = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const nf = new Intl.NumberFormat('es-ES', { useGrouping: 'always' });
const norm = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const hit = (text, q) => { const t = norm(text); return q.split(/\s+/).filter(Boolean).every(w => t.includes(w)); };
const LS = {
  get(k, d) { try { const v = localStorage.getItem('leo3-' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('leo3-' + k, JSON.stringify(v)); } catch (e) {} },
  del(k) { try { localStorage.removeItem('leo3-' + k); } catch (e) {} },
};

let D = null, IT = {}, GR = {}, SECOF = {}, ITSEC = {}, ITGRP = {}, PLACES = {}, LABELS = [];
let V = { ivan: {}, adri: {} }, PINES = {}, ULT = [];
let ses = LS.get('ses', null);
let active = 'ivan', view = 'cien', query = '', hide = LS.get('hide', false), editOther = false;
let tog = LS.get('tog', {});
let pend = LS.get('pend', {}), pinPend = LS.get('pinpend', {});
if (DEMO) { V = LS.get('demo', V); PINES = LS.get('demopins', {}); ses = { token: 'demo', yo: { nombre: 'Iván', jugador: 'ivan', rol: 'jugador' } }; }

const yo = () => ses && ses.yo;
const normJ = j => String(j || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toLowerCase();
function fixYo(y) { if (y) { y.jugador = normJ(y.jugador); y.rol = normJ(y.rol); } return y; }
const PLOK = y => !!(y && PL.some(p => p.id === y.jugador));
const mine = () => (yo() && yo().jugador) || 'ivan';
const canEdit = p => DEMO ? p === active : (yo() && (yo().jugador === p || (yo().rol === 'admin' && editOther)));
const other = () => active === 'ivan' ? 'adri' : 'ivan';
const pinfo = id => PL.find(p => p.id === id);
const val = (p, id) => { const x = Number(V[p][id]); return Number.isFinite(x) && x > 0 ? x : 0; };
const done = (p, it) => it.m ? val(p, it.i) >= it.m : val(p, it.i) >= 1;
const gdone = (p, g) => g.items.filter(it => done(p, it)).length;
const money = tk => `${nf.format(tk[0])}–${nf.format(tk[1])} $`;
const fmt = (x, it) => it && it.$ ? nf.format(x) + ' $' : nf.format(x);
const isOpen = id => { if (query) return true; if (id in tog) return tog[id]; if (id === 'din_done' || id === 'din_otros') return false; const g = GR[id]; return !(g && g.cl); };
function reqVal(p, r) { let s = 0; for (const src of r.src) { const [k, id] = src.split(':'); if (k === 'g') s += gdone(p, GR[id]); else { const it = IT[id]; s += it.m ? Math.min(val(p, id), it.m) : val(p, id); } } return s; }
function score(p) { let f = 0, d = 0, n = 0; for (const b of D.req) for (const r of b.reqs) { n++; const v = reqVal(p, r); f += Math.min(v / r.need, 1); if (v >= r.need) d++; } return { pct: Math.floor(f / n * 100), d, n }; }
const EXTRA = new Set(['botin_g', 'scoop_g', 'tuner_g', 'paracaidas_g']); // listas de ayuda: no suman en la pestaña
function secCount(p, s) { let a = 0, t = 0; for (const g of s.groups) { if (EXTRA.has(g.id)) continue; for (const it of g.items) { t++; if (done(p, it)) a++; } } return [a, t]; }
function catOf(id) { const g = ITGRP[id]; if (g && g.startsWith('x_')) return CATS.find(c => c.k === 'extra'); return CATIDX[g] || CATS[CATS.length - 1]; }
function ago(ts) { const m = Math.round((Date.now() - ts) / 60000); if (m < 1) return 'ahora'; if (m < 60) return `hace ${m} min`; const h = Math.round(m / 60); if (h < 24) return `hace ${h} h`; const d = Math.round(h / 24); return d === 1 ? 'ayer' : `hace ${d} días`; }

/* ---------- Posiciones ---------- */
function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
function pos(id) {
  if (PINES[id]) return { x: PINES[id][0], y: PINES[id][1], p: 'u', by: PINES[id][2], bx: PINES[id][0], byy: PINES[id][1] };
  const q = PLACES[id]; if (!q) return null;
  let [x, y, p] = q; const bx = x, byy = y;
  const h = hash(id), a = (h % 360) * Math.PI / 180;
  const r = p === 'c' ? 300 + (h % 600) : p === 'z' ? 60 + (h % 170) : 12;
  x += Math.cos(a) * r; y += Math.sin(a) * r;
  return { x, y, p, bx, byy };
}

/* ---------- API ---------- */
async function api(action, payload = {}) {
  const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ action, token: ses && ses.token, ...payload }) });
  let j;
  try { j = await r.json(); } catch (e) { throw new Error('La URL de Apps Script no responde bien: revisa config.js y que la implementación sea «Cualquier usuario»'); }
  if (!j.ok && j.error === 'sesion') { logout(j.mensaje); throw new Error('sesion'); }
  if (!j.ok) throw new Error(j.mensaje || j.error || 'Error');
  return j;
}
function sync(m, bad) { const s = $('#sync'); s.textContent = m; s.classList.toggle('bad', !!bad); }
async function cargar() {
  if (DEMO) return;
  try {
    const j = await api('estado');
    fixYo(j.yo); if (!PLOK(j.yo)) { logout('En la hoja, en «Usuarios», la columna jugador tiene que poner ivan o adri.'); return; }
    ses.yo = j.yo; LS.set('ses', ses);
    const prog = { ivan: {}, adri: {} };
    for (const p of PL) for (const [k, v] of Object.entries(j.progreso[p.id] || {})) if (IT[k]) prog[p.id][k] = Number(v) || 0;
    for (const [k, v] of Object.entries(pend)) { const [p, id] = k.split('|'); if (prog[p]) prog[p][id] = v; }
    const changed = JSON.stringify(prog) !== JSON.stringify(V) || JSON.stringify(j.pines || {}) !== JSON.stringify(PINES);
    V = prog;
    PINES = {}; for (const [k, v] of Object.entries(j.pines || {})) if (IT[k]) PINES[k] = v;
    for (const [k, v] of Object.entries(pinPend)) { if (v) PINES[k] = [v[0], v[1], yo().nombre]; else delete PINES[k]; }
    ULT = (j.ultimos || []).filter(u => IT[u[1]]);
    LS.set('cache', { V, PINES, ULT });
    sync(Object.keys(pend).length ? 'Cambios pendientes de subir…' : 'Sincronizado');
    if (changed) stale = true;
    if (changed || view === 'cien') render();
  } catch (e) { if (e.message !== 'sesion') sync('Sin conexión: trabajando con lo guardado en el móvil', true); }
}
let ft = 0, flushing = false, retryMs = 0;
function queueFlush(ms = 900) { LS.set('pend', pend); LS.set('pinpend', pinPend); clearTimeout(ft); ft = setTimeout(flush, ms); }
async function flush() {
  if (DEMO || flushing || !ses || !ses.token) return;
  const keys = Object.keys(pend), pins = Object.keys(pinPend);
  if (!keys.length && !pins.length) return;
  flushing = true; let ok = false;
  try {
    for (let i = 0; i < keys.length; i += 250) {
      const lote = keys.slice(i, i + 250), snap = {}; lote.forEach(k => snap[k] = pend[k]);
      const j = await api('guardar', { cambios: lote.map(k => { const [jugador, id] = k.split('|'); return { jugador, id, valor: snap[k] }; }) });
      for (const k of lote) if (pend[k] === snap[k]) delete pend[k];
      if (j.rechazados && j.rechazados.length) toast(`${j.rechazados.length} cambio(s) no se guardaron (la hoja no te deja tocar esa partida)`, true);
    }
    for (const id of pins) { const v = pinPend[id]; await api('pin', v ? { id, x: v[0], y: v[1] } : { id, x: null, y: null }); if (pinPend[id] === v) delete pinPend[id]; }
    LS.set('pend', pend); LS.set('pinpend', pinPend);
    ok = true; retryMs = 0; sync('Guardado');
    setTimeout(cargar, 400);
  } catch (e) {
    if (e.message !== 'sesion' && ses) { retryMs = Math.min(retryMs ? retryMs * 2 : 5000, 120000); sync(`No se pudo guardar; reintento en ${Math.round(retryMs / 1000)} s`, true); queueFlush(retryMs); }
  } finally {
    flushing = false;
    if (ok && (Object.keys(pend).length || Object.keys(pinPend).length)) queueFlush();
  }
}

/* ---------- Cambios ---------- */
let undo = [], tt, LINKED = null;
function setVal(id, x, msg, later) {
  if (!LINKED) { LINKED = {}; for (const k in IT) if (IT[k].lk) (LINKED[IT[k].lk] = LINKED[IT[k].lk] || []).push(k); }
  if (!canEdit(active)) { toast(`Esta es la partida de ${pinfo(active).n}: solo puedes mirarla`, true); return; }
  const it = IT[id]; x = Math.max(0, Math.round(Number(x) || 0)); if (it.m) x = Math.min(x, it.m);
  const prev = val(active, id); if (prev === x) { render(); return; }
  const u = { p: active, id, prev };
  if (it.lk && IT[it.lk] && !it.m && (prev >= 1) !== (x >= 1)) { // cromo del mapa: suma o resta en su set
    const t = IT[it.lk], tp = val(active, it.lk); u.lk = { id: it.lk, prev: tp };
    const still = (LINKED[it.lk] || []).filter(j => j !== id && val(active, j) >= 1).length;
    const nv = x >= 1 ? tp + 1 : Math.max(still, tp - 1);
    V[active] = { ...V[active], [it.lk]: Math.max(0, Math.min(t.m || 1e9, nv)) };
    if (!DEMO) pend[active + '|' + it.lk] = V[active][it.lk];
  }
  undo.push(u); if (undo.length > 80) undo.shift();
  apply(active, id, x, later); if (msg) toast(msg);
}
function hastaAqui(id) {
  // marca como hechas todas las misiones principales hasta esta (incluida), para pasar rápido lo ya jugado
  if (!canEdit(active)) return;
  const ids = D.sections.find(s => s.id === 'historia').groups.filter(g => /^cap\d$/.test(g.id)).flatMap(g => g.items.map(i => i.i));
  const upto = ids.slice(0, ids.indexOf(id) + 1).filter(i => !done(active, IT[i]));
  if (!upto.length) return;
  if (upto.length > 3 && !confirm(`¿Marcar como hechas ${upto.length} misiones, hasta «${IT[id].n}»?`)) return;
  undo.push({ multi: upto.map(i => ({ p: active, id: i, prev: val(active, i) })) }); if (undo.length > 80) undo.shift();
  upto.forEach((i, k) => apply(active, i, 1, k < upto.length - 1));
  toast(`${upto.length} misiones marcadas hasta «${IT[id].n}»`);
}
let rt = 0;
function apply(p, id, x, later) {
  V[p] = { ...V[p], [id]: x };
  if (DEMO) LS.set('demo', V); else { pend[p + '|' + id] = x; LS.set('pendowner', p === mine() ? mine() : LS.get('pendowner', mine())); queueFlush(); sync('Guardando…'); }
  clearTimeout(rt);
  if (!(map && view === 'mapa')) stale = true;
  if (map && view === 'mapa') { refreshMarker(id); const l = IT[id] && IT[id].lk; if (l) refreshMarker(l); paintHead(); return; }
  if (later) rt = setTimeout(render, 350); else render(); // al escribir un número, esperar para no perder el toque siguiente
}
function setPin(id, xy) {
  if (xy) PINES[id] = [Math.round(xy[0]), Math.round(xy[1]), yo().nombre]; else delete PINES[id];
  if (DEMO) LS.set('demopins', PINES); else { pinPend[id] = xy ? [Math.round(xy[0]), Math.round(xy[1])] : null; queueFlush(); }
  stale = true; if (map && view === 'mapa') drawMarkers();
}
function toast(m, noUndo) { $('#tmsg').textContent = m; $('#undo').hidden = !!noUndo || !undo.length; $('#toast').classList.add('show'); clearTimeout(tt); tt = setTimeout(() => $('#toast').classList.remove('show'), 3500); }
$('#undo').onclick = () => { const u = undo.pop(); if (!u) return; if (u.multi) { u.multi.forEach((m, k) => apply(m.p, m.id, m.prev, k < u.multi.length - 1)); $('#toast').classList.remove('show'); return; } if (u.lk) { V[u.p] = { ...V[u.p], [u.lk.id]: u.lk.prev }; if (!DEMO) pend[u.p + '|' + u.lk.id] = u.lk.prev; } apply(u.p, u.id, u.prev); $('#toast').classList.remove('show'); };

/* ---------- Pintado ---------- */
function paintHead() {
  document.documentElement.style.setProperty('--ac', pinfo(active).c);
  document.documentElement.style.setProperty('--acx', pinfo(active).hex);
  $('#who').innerHTML = (DEMO ? 'Modo prueba' : `Hola, ${esc(yo().nombre)}`) + `<br><button class="help" id="helpb" aria-label="Cómo funciona">?</button>${DEMO ? '' : '<button id="out">Salir</button>'}`;
  $('#players').innerHTML = PL.map(p => { const s = score(p.id); return `<button class="pl" style="--c:${p.c}" data-p="${p.id}" aria-pressed="${p.id === active}">
  <span class="r"><span class="nm">${p.n}${p.id === mine() ? '<span class="tu">TÚ</span>' : ''}</span><b>${s.pct}%</b></span><small>${s.d} de ${s.n} requisitos</small><span class="meter"><i style="width:${s.pct}%"></i></span></button>`; }).join('');
  const tabs = [['cien', '100%'], ['coches', 'Coches'], ['mapa', 'Mapa'], ['dinero', 'Dinero'], ...D.sections.map(s => [s.id, s.t])];
  $('#nav').innerHTML = tabs.map(([id, t]) => { const s = D.sections.find(x => x.id === id); let em = ''; if (s) { const [a, b] = secCount(active, s); em = `<em>${a}/${b}</em>`; }
    return `<a href="#${id}" ${id === view && !query ? 'aria-current="page"' : ''}>${t}${em}</a>`; }).join('');
  const nav = $('#nav a[aria-current]'); if (nav) nav.scrollIntoView({ block: 'nearest', inline: 'center' });
}
function itemRow(it) {
  const p = active, o = other(), d = done(p, it), op = pinfo(o), ed = canEdit(p), ps = pos(it.i);
  const mb = ps ? `<button class="mapb" data-a="ver">Ver en mapa</button>` : (canPlace(it) ? `<button class="mapb" data-a="sit">Situar en mapa</button>` : '');
  const hu = /^cap\d$/.test(ITGRP[it.i] || '') && ed && !d ? `<button class="mapb" data-a="hasta">Hecho hasta aquí</button>` : '';
  const ph = imgUrl(it) ? `<button class="mapb" data-a="foto">Ver foto</button>` : (ITSEC[it.i] === 'descubrimiento' ? `<a class="mapb" href="${gimg(it.n)}" target="_blank" rel="noopener">Fotos ↗</a>` : '');
  const meta = [it.s ? esc(it.s) : '', it.tk ? `<span class="badge tk">${money(it.tk)}</span>` : '', it.c ? `<span class="badge">${CN[it.c]}</span>` : '', it.p ? `<span class="badge p">Perdible: ${esc(it.p)}</span>` : '', mb, ph, hu].filter(Boolean).join(' ');
  const ov = it.m ? `${op.n} ${fmt(val(o, it.i), it)}` : (done(o, it) ? `${op.n} ✓` : `${op.n} —`);
  if (!it.m) return `<div class="it ${d ? 'done' : ''}" data-i="${it.i}"><button class="ck" data-a="t" aria-pressed="${d}" ${ed ? '' : 'disabled'} aria-label="Marcar ${esc(it.n)}">${CHK}</button>
  <div><div class="nm">${esc(it.n)}</div><div class="meta">${meta}</div></div><span class="oth" style="--oc:${op.c}">${ov}</span></div>`;
  return `<div class="it ${d ? 'done' : ''}" data-i="${it.i}"><svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18" fill="none" stroke="var(--line)" stroke-width="6"/><circle cx="22" cy="22" r="18" fill="none" stroke="var(--ac)" stroke-width="6" stroke-linecap="round" stroke-dasharray="${(Math.min(val(p, it.i) / it.m, 1) * 113.1).toFixed(1)} 113.1" transform="rotate(-90 22 22)"/></svg>
  <div><div class="nm">${esc(it.n)}</div><div class="meta">${meta}</div></div><span class="oth" style="--oc:${op.c}">${ov}</span>${counter(it, ed)}</div>`;
}
function counter(it, ed) {
  const st = it.$ ? 1000 : 1, dis = ed ? '' : 'disabled';
  return `<div class="cnt"><button data-a="d" data-s="${st}" ${dis} aria-label="Restar">−</button><input class="num" data-a="v" type="number" inputmode="numeric" min="0" max="${it.m}" step="${st}" value="${val(active, it.i)}" ${dis} aria-label="Cantidad de ${esc(it.n)}"><button data-a="u" data-s="${st}" ${dis} aria-label="Sumar">+</button><span class="of">de ${fmt(it.m, it)}</span><button class="mx" data-a="m" ${dis}>Todo</button></div>`;
}
const LAZY = {};
const rowsOf = items => items.map(itemRow).join('') || '<p class="note">Todo hecho aquí.</p>';
function groupCard(g, items) {
  // los grupos cerrados no pintan sus filas hasta que se abren: con miles de elementos, marcar algo sigue siendo instantáneo
  const tot = g.items.length, a = gdone(active, g), op = isOpen(g.id);
  if (!op) LAZY[g.id] = items; else delete LAZY[g.id];
  return `<details class="g" data-g="${g.id}" ${op ? 'open' : ''}><summary><span class="gt">${esc(g.t)}</span><span class="gn">${a}/${tot}</span>
  <span class="duo">${PL.map(p => `<span title="${p.n}"><i style="width:${gdone(p.id, g) / tot * 100}%;background:${p.c}"></i></span>`).join('')}</span></summary>
  ${g.note ? `<p class="note">${esc(g.note)}</p>` : ''}${MAPSEC.has(SECOF[g.id]) && g.items.some(i => pos(i.i)) ? `<p class="note"><a href="${MAPL[g.id] || IGN}" target="_blank" rel="noopener">Abrir en otro mapa interactivo ↗</a></p>` : ''}
  ${op ? rowsOf(items) : '<div class="lazy"></div>'}</details>`;
}
const filt = items => items.filter(it => (!hide || !done(active, it)) && (!query || hit(it.n + ' ' + (it.s || '') + ' ' + (it.c ? CN[it.c] : ''), query)));
function roNote() {
  if (canEdit(active)) return (yo() && yo().rol === 'admin' && active !== mine()) ? `<p class="ro">Estás editando la partida de ${pinfo(active).n}.<button data-a="ro-off">Dejar de editar</button></p>` : '';
  return `<p class="ro">Estás viendo la partida de ${pinfo(active).n}. Solo puedes mirarla.${yo() && yo().rol === 'admin' ? '<button data-a="ro-on">Editar igualmente</button>' : ''}</p>`;
}
function viewSection(s) { const parts = s.groups.map(g => { const its = filt(g.items); return (hide && !its.length) ? '' : groupCard(g, its); }).join(''); return `<h2>${esc(s.t)}</h2>${roNote()}${parts || '<p class="empty">Nada pendiente en esta sección.</p>'}`; }
function viewSearch() { let out = ''; for (const s of D.sections) for (const g of s.groups) { const its = filt(g.items); if (its.length) out += groupCard(g, its); } return `<h2>Resultados</h2>${roNote()}${out || '<p class="empty">No hay nada con ese nombre.</p>'}`; }
function feed() {
  const rows = ULT.slice(0, 8).map(([p, id, v, ts, por]) => { const it = IT[id], pi = pinfo(p); if (!it || !pi) return '';
    const what = it.m ? `puso ${fmt(v, it)} en «${esc(it.n)}»` : (v > 0 ? `marcó «${esc(it.n)}»` : `desmarcó «${esc(it.n)}»`);
    const quien = por && norm(por) !== norm(pi.n) ? `${esc(por)}</b> <span>(en la partida de ${pi.n})</span><b>` : pi.n;
    return `<p style="--fc:${pi.c}"><span><b>${quien}</b> ${what}</span><time>${ago(ts)}</time></p>`; }).join('');
  return rows ? `<div class="feed"><h3>Últimos avances</h3>${rows}</div>` : '';
}
const CCATS = [
  { id: 'c_super', t: 'Superdeportivos', cls: ['Hiperdeportivos', 'Superdeportivos'], d: 'Tempesta, Vitello, Emerus, Zorrusso, Thrax…', c: '#e03131', l: 'SD' },
  { id: 'c_dep', t: 'Deportivos', cls: ['Deportivos'], d: 'Elegy, Comet, Banshee, Sultan, Coquette…', c: '#f76707', l: 'D' },
  { id: 'c_muscle', t: 'Muscle', cls: ['Muscle'], d: 'Dominator, Gauntlet, Stallion, Phoenix…', c: '#c92a2a', l: 'M' },
  { id: 'c_clas', t: 'Clásicos', cls: ['Deportivos clásicos', 'Clásicos'], d: 'Coches antiguos y de colección', c: '#a0522d', l: 'Cl' },
  { id: 'veh_4x4_g', g: 'veh_4x4_g', t: 'Todoterrenos y 4x4', k: 'todot', d: '4x4, pickups preparadas, buggies y quads' },
  { id: 'veh_carr_g', g: 'veh_carr_g', t: 'De carreras', k: 'cocarr', d: 'Stock cars, circuito, derbi y motos de carreras' },
  { id: 'veh_drift_g', g: 'veh_drift_g', t: 'Para drift', k: 'drift', d: 'Con sitio y admiten ruedas de drift' },
  { id: 'tuner_g', g: 'tuner_g', t: 'Modelos con kit de drift', k: null, d: 'Los 37 Tuner: búscalos por la calle' },
  { id: 'c_suv', t: 'SUV y pickups', cls: ['SUV', 'Pickups', 'Todoterreno', 'Quads'], d: 'Dubsta, Baller, Caracara, Bison…', c: '#5f3dc4', l: 'SU' },
  { id: 'c_ber', t: 'Berlinas, cupés y lujo', cls: ['Berlinas', 'Cupés', 'Lujo', 'Descapotables', 'Compactos', 'Eléctricos', 'Personalizados'], d: 'Schafter, Windsor, Asterope…', c: '#1971c2', l: 'B' },
  { id: 'c_moto', t: 'Motos', cls: ['Motos'], d: 'Deportivas, choppers y de campo', c: '#2b8a3e', l: 'Mo' },
  { id: 'c_aire', t: 'Aviones, helicópteros y barcos', cls: ['Helicópteros', 'Aviones', 'Drones'], d: 'Para volar o navegar', c: '#1098ad', l: 'Av' },
  { id: 'c_trab', t: 'Furgonetas, camiones y de trabajo', cls: ['Furgonetas', 'Camiones', 'Industriales', 'Servicios', 'Autobuses', 'Policía y ejército', 'Remolques'], d: 'Vans, camiones, servicios', c: '#495057', l: 'T' },
  { id: 'pedidos_g', g: 'pedidos_g', t: 'Encargos de Moses y Randy', k: 'coche', d: 'Los que te piden para el taller' },
  { id: 'especiales_g', g: 'especiales_g', t: 'Otros coches especiales', k: 'coche', d: 'Únicos, de colección y escondidos' },
  { id: 'wyman_g', g: 'wyman_g', t: 'Piezas para restaurar', k: 'pieza', d: 'Piezas de los coches de Wyman' },
];
const CARG = /^(veh_|vh\d|especiales_g|pedidos_g)/;
let ccat = LS.get('ccat2', 'c_super'), cmore = 40, ONLY = null, ONLYT = '';
function catItems(c) {
  if (c.g) return GR[c.g] ? GR[c.g].items : [];
  // por clase: todos los vehículos de esa clase; si un modelo sale dos veces, se queda el que tiene sitio en el mapa
  const by = new Map();
  for (const g of D.sections.find(s => s.id === 'descubrimiento').groups.concat(GR.pedidos_g ? [GR.pedidos_g] : [])) {
    if (!CARG.test(g.id)) continue;
    for (const it of g.items) if (it.cls && c.cls.includes(it.cls)) {
      const k = norm(it.n), o = by.get(k);
      if (!o || (!pos(o.i) && pos(it.i))) by.set(k, it);
    }
  }
  return [...by.values()];
}
const phr = it => !imgFile(it) ? (it.wk ? 0.5 : 0) : imgAlt(it) ? 1 : it.fs ? 2 : 3;
const WK = LS.get('wkimg', {});
function carCard(it) {
  const d = done(active, it), ps = pos(it.i), u = imgUrl(it), ed = canEdit(active);
  const ph = u ? `<button class="ph" data-a="foto" aria-label="Ver foto de ${esc(it.n)}"><img src="${esc(u)}" alt="" loading="lazy" onerror="this.parentNode.classList.add('nf')">${imgAlt(it) ? '<span class="alt">Otra versión</span>' : it.fs ? '<span class="alt">Foto del sitio</span>' : ''}</button>`
    : it.wk ? `<a class="ph wk" href="${gimg(it.n)}" target="_blank" rel="noopener" data-wk="${esc(it.wk)}">${WK[it.wk] ? `<img src="${esc(WK[it.wk])}" alt="" loading="lazy">` : '<span>Cargando foto…</span>'}<span class="alt">Coche real: ${esc(it.wk)}</span></a>`
    : `<a class="ph nf" href="${gimg(it.n)}" target="_blank" rel="noopener"><span>Sin foto aquí<br><b>Buscar fotos ↗</b></span></a>`;
  return `<div class="car ${d ? 'done' : ''}" data-i="${it.i}">${ph}
  <div class="cb"><div class="nm">${esc(it.n)}</div>${it.s ? `<div class="meta">${esc(it.s)}</div>` : ''}
  <div class="ca"><button class="ck2" data-a="t" aria-pressed="${d}" ${ed ? '' : 'disabled'}>${d ? '✓ Lo tengo' : 'Marcar'}</button>${ps ? `<button class="mapb" data-a="ver">Dónde está</button>` : ''}</div></div></div>`;
}
async function loadWk() {
  // fotos libres de Wikipedia del coche real en el que se inspira cada modelo sin foto del juego
  const els = [...document.querySelectorAll('[data-wk]')].filter(e => !e.querySelector('img'));
  const want = [...new Set(els.map(e => e.dataset.wk))].filter(t => !(t in WK)).slice(0, 50);
  if (want.length) {
    try {
      const r = await fetch('https://en.wikipedia.org/w/api.php?action=query&format=json&origin=*&prop=pageimages&piprop=thumbnail&pithumbsize=480&redirects=1&titles=' + encodeURIComponent(want.join('|')));
      const j = await r.json(), q = j.query || {}, back = {};
      for (const t of want) back[t] = t;
      for (const n of q.normalized || []) for (const t in back) if (back[t] === n.from) back[t] = n.to;
      for (const n of q.redirects || []) for (const t in back) if (back[t] === n.from) back[t] = n.to;
      const img = {}; for (const p of Object.values(q.pages || {})) if (p.thumbnail) img[p.title] = p.thumbnail.source;
      for (const t of want) WK[t] = /^https:\/\/upload\.wikimedia\.org\//.test(img[back[t]] || '') ? img[back[t]] : '';
      LS.set('wkimg', WK);
    } catch (e) { return; }
  }
  for (const e of els) {
    const u = WK[e.dataset.wk];
    if (u) e.insertAdjacentHTML('afterbegin', `<img src="${esc(u)}" alt="" loading="lazy">`), e.querySelector('span:not(.alt)') && e.querySelector('span:not(.alt)').remove();
    else if (e.dataset.wk in WK) { e.classList.add('nf'); const sp = e.querySelector('span:not(.alt)'); if (sp) sp.innerHTML = 'Sin foto aquí<br><b>Buscar fotos ↗</b>'; }
  }
}
const TALLERES = `<details class="g tall"><summary><span class="gt">¿Dónde se pone cada kit? Los 14 talleres</span></summary>
  <p class="note">Cada taller tiene su especialidad: lleva allí el coche de ese tipo para ver todas sus piezas. Para saber la especialidad de un coche, escanéalo con WAiNK o mírala abajo a la derecha al conducirlo. Puedes buscar cada taller por su nombre en el buscador del mapa.</p>
  <table class="tt"><tr><th>Taller</th><th>Especialidad</th><th>Zona</th></tr>${[
    ['Whisler Motorsport', 'Coches de carreras (ruedas de rally, drag y circuito)', 'Kelly'], ['Vice Auto Customs', 'Tuner: ruedas y kit de drift, kits de carreras callejeras', 'Vice-Dale'],
    ['Wasteland Off-Road', 'Todoterrenos', 'Kelly'], ['Dirt Merchants', 'Motos de campo', 'Kelly'], ['Two Wheel Fury Motorsport', 'Motos deportivas', 'Vice-Dale'],
    ['Euroform Automotive', 'Coches de lujo', 'Vice-Dale'], ['Capri Classic', 'Muscle', 'Mariana'], ['Coastal Auto Care', 'Retro', 'Mariana'],
    ['Stockyard Speedshop', 'Hot rods', 'Vice-Dale'], ['Lowballers Customs', 'Lowriders', 'Vice-Dale'], ['Vice Vinyl', 'Vinilos', 'Vice-Dale'],
    ['Ledford Motorcycle Workshop', 'Choppers y motos clásicas', 'Lummox'], ['Rideout Customs', 'Donks (Edición Ultimate)', 'Vice-Dale'],
    ['One-Eyed Willie\'s', 'Todoterreno y vinilos pintados a mano (Edición Ultimate)', '—']].map(r => `<tr><td><b>${r[0]}</b></td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join('')}</table></details>`;
function viewCoches() {
  let cur = CCATS.find(c => c.id === ccat && catItems(c).length) || CCATS[0];
  ccat = cur.id;
  const all = catItems(cur);
  const list = all.filter(it => !hide || !done(active, it)).sort((a, b) => (!!pos(b.i) - !!pos(a.i)) || (phr(b) - phr(a)) || a.n.localeCompare(b.n));
  const tabs = CCATS.map(c => { const its = catItems(c); if (!its.length) return ''; const k = c.k && CATS.find(x => x.k === c.k), col = k ? k.c : c.c || '#495057', l = k ? k.l : c.l || 'K';
    return `<button class="cc" data-a="ccat" data-g="${c.id}" aria-pressed="${c.id === ccat}"><span class="mk two" style="--k:${col}">${l}</span><b>${c.t}</b><small>${its.filter(i => done(active, i)).length}/${its.length} · ${c.d}</small></button>`; }).join('');
  const conSitio = all.filter(i => pos(i.i));
  setTimeout(loadWk, 0);
  return `<h2>Coches</h2>${roNote()}<div class="ccats">${tabs}</div>${TALLERES}
  <div class="chead"><div><b>${esc(cur.t)}</b> <small>${list.length} ${hide ? 'pendientes' : 'en total'} · ${conSitio.length} con sitio</small></div>${conSitio.length ? `<button class="pri sm" data-a="cmap" data-c="${cur.id}">Ver en el mapa</button>` : ''}</div>
  ${cur.g && GR[cur.g].note ? `<p class="note">${esc(GR[cur.g].note)}</p>` : cur.cls ? '<p class="note">Primero los que tienen sitio en el mapa. Los demás son modelos que puedes encontrar por la calle: escanéalos con WAiNK.</p>' : ''}
  <div class="cars">${list.slice(0, cmore).map(carCard).join('') || '<p class="empty">Nada pendiente aquí.</p>'}</div>
  ${list.length > cmore ? `<p style="text-align:center"><button class="mapb" data-a="cmore">Ver ${Math.min(40, list.length - cmore)} más (quedan ${list.length - cmore})</button></p>` : ''}`;
}
function viewCien() {
  const o = other();
  return `<h2>Lista del 100%</h2>${feed()}<p class="lead" style="margin-top:12px">Los 35 requisitos de Progreso › Estadísticas › Compleción 100%. Se calculan solos con lo que marcáis en cada sección.</p>` +
  D.req.map((b, bi) => `<details class="g" data-g="req${bi}" ${isOpen('req' + bi) ? 'open' : ''}><summary><span class="gt">${esc(b.t)}</span><span class="gn">${b.reqs.filter(r => reqVal(active, r) >= r.need).length}/${b.reqs.length}</span></summary>` +
    b.reqs.map(r => { const v = reqVal(active, r), f = r.src[0].split(':'), sec = f[0] === 'g' ? SECOF[f[1]] : ITSEC[f[1]], it = r.$ ? { $: 1 } : null;
      return `<a class="req ${v >= r.need ? 'done' : ''}" href="#${sec}"><span class="ok">${CHK}</span><div><div class="nm">${esc(r.n)}</div><div class="meta">Necesitas ${fmt(r.need, it)}${r.of ? ` de ${fmt(r.of, it)}` : ''}</div></div>
      <div class="bars">${[active, o].map(p => { const x = reqVal(p, r); return `<div><span>${pinfo(p).n}</span><p><i style="width:${Math.min(x / r.need, 1) * 100}%;background:${pinfo(p).c}"></i></p><b>${fmt(x, it)}</b></div>`; }).join('')}</div></a>`; }).join('') + `</details>`).join('');
}
function chapterNow(p) { for (let c = 1; c <= 5; c++) { const g = GR['cap' + c]; if (g && g.items.some(it => !done(p, it))) return c; } return 5; }
const OTROS = [
  ['Atracar tiendas 24h, licorerías y comida rápida', 'Unos cientos de dólares por tienda', 1],
  ['Paquetes de droga de Donnie', 'Unos 900 $ cada uno (4 sitios), tras Lab Fees', 1],
  ['Pecios de Kenton', 'Desde unos 1.400 $ por pecio, tras Island Dreams', 1],
  ['Sucesos aleatorios (avioneta estrellada, lanchas)', '1.500–2.000 $ en paquetes', 1],
  ['Coches sin rastreador para Moses', '1.000–3.000 $ por coche, Port Gellhorn', 2],
  ['Coches al Pay \'N\' Spray', '2.500–4.000 $ por coche normal', 3],
  ['Lista de deseos de Randy', '30.000 $ o más por coche de la lista', 3],
];
function viewDinero() {
  const cap = chapterNow(active), all = [];
  for (const s of D.sections) for (const g of s.groups) for (const it of g.items) if (it.tk) all.push({ it, ch: it.ch || g.ch || 1, g: g.id });
  const byTake = (a, b) => b.it.tk[1] - a.it.tk[1] || b.it.tk[0] - a.it.tk[0];
  const now = all.filter(x => x.ch <= cap && !done(active, x.it)).sort(byTake);
  const later = all.filter(x => x.ch > cap && !done(active, x.it)).sort((a, b) => a.ch - b.ch || byTake(a, b));
  const hechos = all.filter(x => done(active, x.it));
  const pseudo = (id, t, list) => ({ id, t, items: list.map(x => x.it) });
  const pot = list => list.reduce((s, x) => s + x.it.tk[1], 0);
  const chMax = Math.max(...all.map(x => x.ch));
  return `<h2>Dinero</h2>${roNote()}<p class="lead">${pinfo(active).n} va por el <b>capítulo ${cap}</b> (según las misiones marcadas). Golpes ordenados de más a menos botín; cifras orientativas de las guías.</p>
  <div class="feed"><h3>Antes de nada</h3><p>Lo que llevas encima se pierde si te matan o te detienen: ingrésalo en un cajero o con BuckMe.</p><p>Droga, joyas y billetes marcados no valen nada hasta venderlos a un perista.</p><p>Las operaciones de bandas no salen en el mapa del juego hasta que entras en la zona.</p></div>
  ${groupCard(pseudo('din_now', `Disponible ya · hasta ${nf.format(pot(now))} $ en total`, now), now.map(x => x.it))}
  <details class="g" data-g="din_otros" ${isOpen('din_otros') ? 'open' : ''}><summary><span class="gt">Otras formas de sacar dinero</span></summary>${OTROS.map(([n, d, c]) => `<div class="it" style="grid-template-columns:44px minmax(0,1fr)"><span class="badge ${c <= cap ? 'tk' : ''}" style="justify-self:center">C${c}</span><div><div class="nm">${n}</div><div class="meta">${d}</div></div></div>`).join('')}</details>
  ${later.length ? [...new Set(later.map(x => x.ch))].map(c => { const l = later.filter(x => x.ch === c); return groupCard(pseudo('din_c' + c, `Se abre en el capítulo ${c} · ${l.length} golpes`, l), l.map(x => x.it)); }).join('') : ''}
  ${hechos.length ? groupCard(pseudo('din_done', `Ya robados por ${pinfo(active).n} (${hechos.length})`, hechos.sort(byTake)), hechos.map(x => x.it)) : ''}`;
}
let pendingRender = false;
function render() {
  if (!D) return;
  if (document.activeElement && document.activeElement.matches('input.num')) { pendingRender = true; return; }
  pendingRender = false; paintHead();
  const isMap = view === 'mapa' && !query;
  $('#mapview').hidden = !isMap; $('#view').hidden = isMap; $('#tools').hidden = isMap;
  if (!isMap && isFull()) setFull(false);
  if (isMap) { showMap(); return; }
  const s = D.sections.find(x => x.id === view);
  $('#view').innerHTML = query ? viewSearch() : s ? viewSection(s) : view === 'dinero' ? viewDinero() : view === 'coches' ? viewCoches() : viewCien();
}

/* ---------- Mapa ---------- */
const isFull = () => $('#mapwrap').classList.contains('full');
const ICO_FULL = '<svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>', ICO_X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>';
function setFull(on) {
  $('#mapwrap').classList.toggle('full', on); document.body.style.overflow = on ? 'hidden' : '';
  $('#mfull').innerHTML = on ? ICO_X : ICO_FULL; $('#mfull').setAttribute('aria-label', on ? 'Cerrar mapa' : 'Pantalla completa'); $('#mfull').title = on ? 'Cerrar mapa' : 'Pantalla completa';
  if (map) setTimeout(() => map.invalidateSize(), 60);
}
let lastView = 'cien';
let map = null, cluster = null, poiCluster = null, labelLayers = [], selCircle = null, sel = null, placing = null, focusId = null, stale = true, POI = null;
const markers = {};
let FIL = new Set(LS.get('mfil', [])), onlyPend = LS.get('mpend', false), poiOn = new Set(LS.get('mpoi', []));
const POICAT = { shop: ['Tiendas y servicios', 'Ti', '#adb5bd'], food: ['Comer y beber', 'Co', '#ced4da'], transport: ['Transporte', 'Tr', '#adb5bd'], civic: ['Policía, bomberos, hospital', '+', '#ced4da'], leisure: ['Ocio y gimnasios', 'Gy', '#adb5bd'], fence: ['Peristas y Pay \'n\' Spray', '$', '#ffd43b'], safehouse: ['Casas y garajes', 'H', '#ced4da'] };
const DEF_VIEW = () => { const w = $('#map').clientWidth, h = $('#map').clientHeight; return { c: [800, -3000], z: Math.round(Math.log2(Math.min(w / 15000, h / 19000) * 32)) }; };
function mkHtml(id, ps, extra = '') {
  const it = IT[id], c = catOf(id), d = done(active, it), od = done(other(), it);
  return `<div class="mk ${d ? 'done' : ''} ${ps ? ps.p : ''} ${extra} ${c.l.length > 2 ? 'two three' : c.l.length > 1 ? 'two' : ''}" style="--k:${c.c}">${d ? CHK.replace('<svg ', '<svg aria-hidden="true" ') : c.l}${od ? `<i style="background:${pinfo(other()).hex}" title="${pinfo(other()).n} lo tiene"></i>` : ''}</div>`;
}
const icon = (id, extra) => L.divIcon({ className: 'mkw', html: mkHtml(id, pos(id), extra), iconSize: [30, 30] });
function initMap() {
  const crs = L.extend({}, L.CRS.Simple, { transformation: new L.Transformation(1 / 32, 512, -1 / 32, 512) });
  map = L.map('map', { crs, minZoom: -2, maxZoom: 7, zoomSnap: 1, attributionControl: false, zoomControl: false, maxBounds: [[-13000, -14000], [14000, 9000]], maxBoundsViscosity: 0.8 });
  L.control.zoom({ position: 'topright', zoomInTitle: 'Acercar', zoomOutTitle: 'Alejar' }).addTo(map);
  const Tiles = L.TileLayer.extend({ getTileUrl: c => `tiles/${c.z}/${c.z},${c.y},${c.x}.jpg` });
  new Tiles('', { tileSize: 256, minZoom: -2, maxZoom: 7, minNativeZoom: 0, maxNativeZoom: 5, noWrap: true, bounds: [[-16384, -16384], [16384, 16384]], errorTileUrl: 'data:image/gif;base64,R0lGODlhAQABAAAAACw=' }).addTo(map);
  const v = LS.get('mview', null), dv = DEF_VIEW();
  map.setView(v ? v.c : dv.c, v ? v.z : dv.z);
  map.on('moveend', () => { const c = map.getCenter(); LS.set('mview', { c: [Math.round(c.lat), Math.round(c.lng)], z: map.getZoom() }); });
  labelLayers = [0, 1, 2].map(t => L.layerGroup(LABELS.filter(l => l[3] === t).map(l => L.marker([l[2], l[1]], { interactive: false, keyboard: false, icon: L.divIcon({ className: '', html: `<div class="lbl t${t}">${esc(l[0])}</div>`, iconSize: [0, 0] }) }))));
  const showLabels = () => { const z = map.getZoom(); const want = [z <= 0, z >= 1, z >= 3]; labelLayers.forEach((lg, i) => { const on = map.hasLayer(lg); if (want[i] && !on) lg.addTo(map); if (!want[i] && on) map.removeLayer(lg); }); };
  map.on('zoomend', showLabels); showLabels();
  cluster = L.markerClusterGroup({ chunkedLoading: true, maxClusterRadius: z => z >= 4 ? 30 : 50, showCoverageOnHover: false, spiderfyOnMaxZoom: true, disableClusteringAtZoom: 6,
    iconCreateFunction: cl => { const ch = cl.getAllChildMarkers(), n = ch.length, dn = ch.filter(m => m.options.done).length;
      return L.divIcon({ className: 'mkw', html: `<div class="cl ${dn === n ? 'all' : ''}">${n - dn || '✓'}</div>`, iconSize: [40, 40] }); } });
  map.addLayer(cluster);
  poiCluster = L.markerClusterGroup({ chunkedLoading: true, maxClusterRadius: 40, showCoverageOnHover: false, disableClusteringAtZoom: 5,
    iconCreateFunction: cl => L.divIcon({ className: 'mkw', html: `<div class="cl poi">${cl.getChildCount()}</div>`, iconSize: [30, 30] }) });
  map.addLayer(poiCluster);
  map.on('click', e => { if (placing) { map.panTo(e.latlng); return; } closeSheet(); });
  $('#mfull').onclick = () => { if (isFull()) { setFull(false); if (innerWidth < 700) location.hash = lastView; } else setFull(true); };
  $('#mhome').onclick = () => { const d = DEF_VIEW(); map.setView(d.c, d.z); };
  addEventListener('keydown', e => { if (e.key === 'Escape') { if (placing) stopPlacing(); else if (!$('#sheet').hidden) closeSheet(); else if (isFull()) $('#mfull').click(); } });
  drawPois();
}
function mapItems() { const out = []; for (const s of D.sections) if (MAPSEC.has(s.id)) for (const g of s.groups) for (const it of g.items) out.push(it); return out; }
function drawMarkers() {
  if (!map) return;
  stale = false;
  cluster.clearLayers(); for (const k in markers) delete markers[k];
  const list = []; let sin = 0;
  for (const it of mapItems()) {
    const ps = pos(it.i); if (!ps) { if (canPlace(it)) sin++; continue; }
    const c = catOf(it.i), d = done(active, it);
    if (ONLY ? !ONLY.has(it.i) : isHid(c.k)) continue;
    if ((onlyPend && d && it.i !== sel)) continue;
    const m = L.marker([ps.y, ps.x], { done: d, keyboard: false, title: it.n, icon: icon(it.i, it.i === sel ? 'sel' : '') });
    m.on('click', () => openSheet(it.i));
    markers[it.i] = m; list.push(m);
  }
  cluster.addLayers(list);
  $('#mexp').hidden = !Object.keys(PINES).length;
  $('#mcount').textContent = `${list.length} puntos a la vista (${sin} cosas siguen sin sitio: en la lista tienen «Situar en mapa»). Activa o quita capas con los botones de arriba. Borde discontinuo = zona aproximada; borde naranja = fijado por vosotros; punto de color = ${pinfo(other()).n} ya lo tiene.`;
  paintMbar();
}
function refreshMarker(id) {
  const m = markers[id]; if (!m) return;
  const d = done(active, IT[id]);
  if (onlyPend && d && id !== sel) { cluster.removeLayer(m); delete markers[id]; paintMbar(); return; }
  m.options.done = d; m.setIcon(icon(id, id === sel ? 'sel' : '')); cluster.refreshClusters(m); paintMbar();
}
function drawPois() {
  if (!poiCluster || !POI) return;
  poiCluster.clearLayers();
  const list = [];
  for (const p of POI.poi) {
    const [k, tipo, name, x, y, area] = p; if (!poiOn.has(k)) continue;
    const pc = POICAT[k] || ['', '•', '#ced4da'];
    const m = L.marker([y, x], { keyboard: false, title: name, icon: L.divIcon({ className: 'mkw', html: `<div class="mk poi" style="--k:${pc[2]}">${pc[1]}</div>`, iconSize: [22, 22] }) });
    m.on('click', () => openPoi(p)); list.push(m);
  }
  poiCluster.addLayers(list);
}
function openPoi(p) {
  closeSheet();
  const [k, tipo, name, x, y, area] = p;
  $('#sheet').innerHTML = `<div class="sh"><div class="mk poi" style="--k:${(POICAT[k] || [])[2] || '#ced4da'}">${(POICAT[k] || [])[1] || '•'}</div><div><h3>${esc(name)}</h3><div class="meta">${esc(tipo)}${area ? ' · ' + esc(area) : ''}</div><div class="meta">${PREC.o}</div></div><button class="x" data-s="close" aria-label="Cerrar">×</button></div>`;
  $('#sheet').dataset.id = ''; $('#sheet').hidden = false;
}
function paintMbar() {
  const cnt = {}; for (const c of CATS) cnt[c.k] = [0, 0];
  for (const it of mapItems()) { if (!pos(it.i)) continue; const k = catOf(it.i).k; cnt[k][1]++; if (done(active, it)) cnt[k][0]++; }
  const pc = {}; if (POI) for (const p of POI.poi) pc[p[0]] = (pc[p[0]] || 0) + 1;
  $('#mbar').innerHTML = `<button class="pend" data-pend aria-pressed="${onlyPend}">Solo pendientes</button>${ONLY ? `<button class="pend" data-only aria-pressed="true">${esc(ONLYT)} ✕</button>` : ''}<button class="pend" data-all aria-pressed="${!FIL.size && !ONLY}">Todo</button>` +
    [...CATS.filter(c => FIL.has(c.k)), ...CATS.filter(c => !FIL.has(c.k))].filter(c => cnt[c.k][1]).map(c => `<button data-cat="${c.k}" aria-pressed="${FIL.has(c.k)}"><span class="mk ${c.l.length > 2 ? 'two three' : c.l.length > 1 ? 'two' : ''}" style="--k:${c.c};width:26px;height:26px;font-size:12px">${c.l}</span>${c.t} <em>${cnt[c.k][0]}/${cnt[c.k][1]}</em></button>`).join('') +
    Object.entries(POICAT).filter(([k]) => pc[k]).map(([k, v]) => `<button class="svc" data-poi="${k}" aria-pressed="${poiOn.has(k)}"><span class="mk poi" style="--k:${v[2]};width:24px;height:24px">${v[1]}</span>${v[0]} <em>${pc[k]}</em></button>`).join('');
}
$('#mbar').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pend')) { onlyPend = !onlyPend; LS.set('mpend', onlyPend); drawMarkers(); }
  else if (b.hasAttribute('data-all') || b.hasAttribute('data-only')) { ONLY = null; setFil([]); drawMarkers(); }
  else if (b.dataset.poi) { const k = b.dataset.poi; poiOn.has(k) ? poiOn.delete(k) : poiOn.add(k); LS.set('mpoi', [...poiOn]); drawPois(); paintMbar(); }
  else { ONLY = null; const k = b.dataset.cat; FIL.has(k) ? FIL.delete(k) : FIL.add(k); setFil(FIL); drawMarkers(); if (FIL.size === 1 && FIL.has(k)) toast(`Solo ${CATS.find(c => c.k === k).t}. Toca otras para sumarlas o «Todo» para volver.`, true); }
});
function openSheet(id) {
  const it = IT[id], ps = pos(id), c = catOf(id), d = done(active, it), ed = canEdit(active), op = pinfo(other());
  const prev = sel; sel = id;
  if (prev && markers[prev]) markers[prev].setIcon(icon(prev));
  if (markers[id]) markers[id].setIcon(icon(id, 'sel'));
  if (selCircle) { map.removeLayer(selCircle); selCircle = null; }
  if (ps && (ps.p === 'z' || ps.p === 'c')) selCircle = L.circle([ps.byy, ps.bx], { radius: ps.p === 'c' ? 1000 : 260, color: c.c, weight: 2, dashArray: '6 6', fillOpacity: 0.08, interactive: false }).addTo(map);
  const me = pinfo(active), meTxt = it.m ? `${fmt(val(active, id), it)} de ${fmt(it.m, it)}` : (d ? 'Hecho' : 'Pendiente'), otTxt = it.m ? fmt(val(other(), id), it) : (done(other(), it) ? 'Hecho' : 'Pendiente');
  const lk = it.lk && IT[it.lk] ? `<div class="meta">Suma a «${esc(IT[it.lk].n)}»: ${val(active, it.lk)}/${IT[it.lk].m}</div>` : '';
  $('#sheet').innerHTML = `<div class="sh">${mkHtml(id, ps)}<div><h3>${esc(it.n)}</h3><div class="meta">${[c.t, it.s ? esc(it.s) : '', it.c ? CN[it.c] : '', it.tk && !(it.s || '').includes('$') ? money(it.tk) : ''].filter(Boolean).join(' · ')}</div>
    <div class="meta">${ps ? PREC[ps.p] + (ps.by ? ` (${esc(ps.by)})` : '') : 'Sin posición todavía'}</div>${lk}${it.p ? `<span class="badge p">Perdible: ${esc(it.p)}</span>` : ''}</div><button class="x" data-s="close" aria-label="Cerrar">×</button></div>
    <div class="st"><span class="${d ? 'ok' : ''}" style="${d ? `background:${me.hex}` : ''}">${me.n}: ${meTxt}</span><span class="${done(other(), it) ? 'ok' : ''}" style="${done(other(), it) ? `background:${op.hex}` : ''}">${op.n}: ${otTxt}</span></div>
    ${it.m ? (ed ? counter(it, true) : '') : ''}
    <div class="acts">${ed && !it.m ? `<button class="pri" data-s="t">${d ? 'Desmarcar' : 'Marcar como hecho'}</button>` : ''}
    <button data-s="fix">${ps && ps.p === 'u' ? 'Mover posición' : 'Ajustar posición'}</button>${ps && ps.p === 'u' ? '<button data-s="del">Quitar mi posición</button>' : ''}<button data-s="list">Ver en la lista</button></div>
    ${imgUrl(it) ? `<button class="foto" data-s="foto" aria-label="Ampliar foto"><img src="${esc(imgUrl(it))}" alt="${esc(it.n)}" loading="lazy" onerror="this.parentNode.hidden=true">${imgAlt(it) ? '<span class="alt">Foto de otra versión del mismo modelo</span>' : ''}</button>` : ''}
    <div class="ext"><a href="${gimg(it.n)}" target="_blank" rel="noopener">Fotos en Google ↗</a><a href="${IGN}" target="_blank" rel="noopener">Ver en IGN ↗</a><a href="${MAPL[ITGRP[id]] || 'https://www.gtabase.com/gta-6/map/'}" target="_blank" rel="noopener">Ver en GTABase ↗</a><span>Busca «${esc(it.n)}» en su buscador</span>${ps && ps.p === 'u' ? '<button class="lnk" data-s="exp">Copiar las posiciones que habéis fijado ↗</button>' : ''}</div>
    ${ed ? '' : `<p class="meta" style="margin:8px 0 0">Estás viendo la partida de ${me.n}.</p>`}`;
  $('#sheet').dataset.id = id; $('#sheet').hidden = false;
}
function closeSheet() {
  $('#sheet').hidden = true; if (selCircle) { map.removeLayer(selCircle); selCircle = null; }
  const prev = sel; sel = null; if (prev && markers[prev]) markers[prev].setIcon(icon(prev));
}
$('#sheet').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  const id = $('#sheet').dataset.id, it = IT[id];
  if (b.dataset.s === 'close') return closeSheet();
  if (!it) return;
  if (b.dataset.s === 't') { const d = done(active, it); setVal(id, d ? 0 : 1, `${d ? 'Desmarcado' : 'Hecho'} · ${it.n}`); openSheet(id); return; }
  if (b.dataset.s === 'fix') return startPlacing(id);
  if (b.dataset.s === 'del') { setPin(id, null); toast('Posición quitada', true); openSheet(id); return; }
  if (b.dataset.s === 'list') { query = norm(it.n); $('#q').value = it.n; closeSheet(); render(); window.scrollTo({ top: $('nav').offsetTop }); return; }
  if (b.dataset.s === 'stop') return stopPlacing();
  if (b.dataset.s === 'exp') return exportPins();
  if (b.dataset.s === 'foto') return showPhoto(sel);
  if (b.dataset.s === 'save') { const c = map.getCenter(); const pid = placing; stopPlacing(); setPin(pid, [c.lng, c.lat]); toast(`Posición guardada para los dos · ${IT[pid].n}`, true); setTimeout(() => focusItem(pid), 60); return; }
  const a = b.dataset.a; if (a && it.m) { if (a === 'm') setVal(id, it.m); else if (a === 'u' || a === 'd') setVal(id, val(active, id) + (a === 'u' ? 1 : -1) * Number(b.dataset.s)); openSheet(id); }
});
$('#sheet').addEventListener('change', e => { if (e.target.matches('input.num')) { const id = $('#sheet').dataset.id; setVal(id, e.target.value); openSheet(id); } });
function startPlacing(id, keep) {
  if (keep && placing === id && !$('#cross').hidden) return; // ya estamos ajustando: no mover el mapa
  placing = id;
  if (view !== 'mapa') { location.hash = 'mapa'; return; }
  if (!map) return;
  if (selCircle) { map.removeLayer(selCircle); selCircle = null; }
  const ps = pos(id); if (ps) map.setView([ps.byy, ps.bx], Math.max(map.getZoom(), 4));
  $('#cross').hidden = false;
  $('#sheet').innerHTML = `<div class="sh"><div><h3>Ajustar posición</h3><div class="meta">Mueve el mapa hasta dejar la cruz encima de «${esc(IT[id].n)}» y pulsa Guardar. Se guarda para los dos.</div></div></div>
    <div class="acts"><button class="pri" data-s="save">Guardar aquí</button><button data-s="stop">Cancelar</button></div>`;
  $('#sheet').dataset.id = id; $('#sheet').hidden = false;
}
function stopPlacing() { placing = null; $('#cross').hidden = true; closeSheet(); }
function keepVisible(id) {
  // si la ficha tapa el punto, sube el mapa lo justo para verlo por encima
  requestAnimationFrame(() => { const mm = markers[id], sh = $('#sheet'); if (!mm || !map || sh.hidden) return;
    const pt = map.latLngToContainerPoint(mm.getLatLng()), top = sh.getBoundingClientRect().top - $('#map').getBoundingClientRect().top;
    if (pt.y > top - 30) map.panBy([0, pt.y - Math.max(110, top / 2)], { animate: true }); });
}
function focusItem(id) {
  if (!markers[id] && ONLY && !ONLY.has(id)) { ONLY = null; drawMarkers(); }
  if (!markers[id]) { const c = catOf(id); if (isHid(c.k) || onlyPend) { if (FIL.size) FIL.add(c.k); else if (isHid(c.k)) FIL = new Set([c.k]); setFil(FIL); onlyPend = false; LS.set('mpend', false); drawMarkers(); } }
  const mm = markers[id]; if (!mm) return;
  cluster.zoomToShowLayer(mm, () => { map.setView(mm.getLatLng(), Math.max(map.getZoom(), 5)); openSheet(id); keepVisible(id); });
}
// Buscador del mapa: cosas con posición, servicios y nombres de zonas
$('#mq').addEventListener('input', e => {
  const q = norm(e.target.value.trim()); const box = $('#mres');
  if (q.length < 2) { box.hidden = true; return; }
  const res = [];
  for (const it of mapItems()) { if (res.length >= 8) break; if (pos(it.i) && hit(it.n + ' ' + (it.s || '') + ' ' + catOf(it.i).t, q)) res.push(['i', it.i]); }
  if (POI) for (const p of POI.poi) { if (res.length >= 12) break; if (hit(p[2] + ' ' + p[1] + ' ' + p[5], q)) res.push(['p', p]); }
  for (const l of LABELS) if (res.length < 14 && hit(l[0], q)) res.push(['z', l]);
  box.innerHTML = res.map((r, n) => r[0] === 'i' ? `<button data-i="${r[1]}">${mkHtml(r[1], pos(r[1]))}<span>${esc(IT[r[1]].n)}<small>${esc(catOf(r[1]).t)}${IT[r[1]].s ? ' · ' + esc(IT[r[1]].s) : ''}</small></span></button>`
    : r[0] === 'p' ? `<button data-p="${n}"><span class="mk poi" style="--k:${(POICAT[r[1][0]] || [])[2] || '#ced4da'}">${(POICAT[r[1][0]] || [])[1] || '•'}</span><span>${esc(r[1][2])}<small>${esc(r[1][1])}${r[1][5] ? ' · ' + esc(r[1][5]) : ''}</small></span></button>`
    : `<button data-z="${r[1][1]},${r[1][2]},${r[1][3]}"><span class="mk" style="--k:#2a0b12">Z</span><span>${esc(r[1][0])}<small>Zona</small></span></button>`).join('') || '<button disabled>Nada con ese nombre en el mapa</button>';
  box._res = res; box.hidden = false;
});
$('#mres').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return; const res = $('#mres')._res || []; $('#mres').hidden = true; $('#mq').value = ''; $('#mq').blur();
  if (b.dataset.i) focusItem(b.dataset.i);
  else if (b.dataset.p) { const p = res[Number(b.dataset.p)][1]; map.setView([p[4], p[3]], 5); openPoi(p); }
  else if (b.dataset.z) { const [x, y, t] = b.dataset.z.split(',').map(Number); map.setView([y, x], [1, 3, 4][t]); }
});
function showMap() {
  const first = !map; if (first) initMap();
  if (innerWidth < 700 && !isFull()) setFull(true);
  setTimeout(() => {
    map.invalidateSize();
    if (first || stale) drawMarkers(); else paintMbar();
    if (sel && !$('#sheet').hidden && !placing && IT[sel]) openSheet(sel);
    if (placing) startPlacing(placing, true);
    else if (focusId) { const f = focusId; focusId = null; focusItem(f); }
  }, 40);
}

async function exportPins() {
  const rows = Object.entries(PINES).filter(([id]) => IT[id]).map(([id, v]) => ({ nombre: IT[id].n, tipo: catOf(id).t, zona: IT[id].s || '', fijado_por: v[2] || '',
    juego_x: v[0], juego_y: v[1], openmap_x: +((v[0] + 16384) / 32).toFixed(1), openmap_y: +((16384 - v[1]) / 32).toFixed(1) }));
  const txt = JSON.stringify(rows, null, 1);
  try { await navigator.clipboard.writeText(txt); toast(`${rows.length} posiciones copiadas: pégalas en un issue de github.com/fbritoferreira/gta6 para compartirlas`, true); }
  catch (e) { toast('No se pudo copiar en este navegador', true); }
}
$('#mexp').addEventListener('click', exportPins);
$('#lb').addEventListener('click', e => {
  if (e.target.closest('[data-bad]')) { const i = $('#lb').dataset.id; if (i) { bad().add(i); LS.set('badimg2', [...bad()]); } closePhoto(); stale = true; render(); toast('Foto quitada (en este móvil). Te dejo el enlace para buscar fotos.', true); return; }
  if (!e.target.closest('a')) closePhoto();
});
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !$('#lb').hidden) closePhoto(); });

window.addEventListener('error', e => { try { sync('Algo ha fallado: ' + (e.message || 'error') + '. Recarga la página.', true); } catch (_) {} });
window.addEventListener('online', () => { if (Object.keys(pend).length || Object.keys(pinPend).length) { retryMs = 0; flush(); } });

/* ---------- Eventos ---------- */
$('#view').addEventListener('click', e => {
  const r = e.target.closest('[data-a="ro-on"],[data-a="ro-off"]'); if (r) { editOther = r.dataset.a === 'ro-on'; render(); return; }
  const b = e.target.closest('[data-a]'); if (!b || b.dataset.a === 'v' || b.disabled) return;
  if (b.dataset.a === 'ccat') { ccat = b.dataset.g; cmore = 40; LS.set('ccat2', ccat); render(); $('.chead').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
  if (b.dataset.a === 'cmore') { cmore += 40; render(); setTimeout(loadWk, 0); return; }
  if (b.dataset.a === 'cmap') { const c = CCATS.find(x => x.id === b.dataset.c); ONLY = new Set(catItems(c).filter(i => pos(i.i)).map(i => i.i)); ONLYT = c.t; onlyPend = false; stale = true; location.hash = 'mapa'; return; }
  const row = b.closest('.it, .car'); if (!row) return;
  const id = row.dataset.i, it = IT[id];
  if (b.dataset.a === 'ver') { focusId = id; query = ''; $('#q').value = ''; location.hash === '#mapa' ? render() : location.hash = 'mapa'; return; }
  if (b.dataset.a === 'sit') { query = ''; $('#q').value = ''; startPlacing(id); return; }
  if (b.dataset.a === 'foto') { showPhoto(id); return; }
  if (b.dataset.a === 'hasta') { hastaAqui(id); return; }
  if (b.dataset.a === 't') { const d = done(active, it); setVal(id, d ? 0 : 1, `${d ? 'Desmarcado' : 'Hecho'} · ${it.n}`); }
  else if (b.dataset.a === 'm') setVal(id, it.m, `Completo · ${it.n}`);
  else setVal(id, val(active, id) + (b.dataset.a === 'u' ? 1 : -1) * Number(b.dataset.s));
});
$('#view').addEventListener('change', e => { if (e.target.matches('input.num')) setVal(e.target.closest('.it').dataset.i, e.target.value, null, true); });
$('#view').addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input.num')) e.target.blur(); });
$('#view').addEventListener('focusout', e => { if (e.target.matches('input.num')) setTimeout(() => { if (pendingRender) render(); }, 0); });
$('#view').addEventListener('toggle', e => {
  const d = e.target; if (d.open && d.dataset && LAZY[d.dataset.g]) { const ph = d.querySelector(':scope > .lazy'); if (ph) ph.outerHTML = rowsOf(LAZY[d.dataset.g]); delete LAZY[d.dataset.g]; }
}, true);
$('#view').addEventListener('toggle', e => { const g = e.target.dataset && e.target.dataset.g; if (!g || query) return; tog[g] = e.target.open; LS.set('tog', tog); }, true);
$('#players').addEventListener('click', e => { const b = e.target.closest('.pl'); if (!b) return; active = b.dataset.p; stale = true; editOther = false; LS.set('act', active); if (DEMO) { ses.yo.jugador = active; ses.yo.nombre = pinfo(active).n; } render(); });
$('#who').addEventListener('click', e => { if (e.target.id === 'out') salir(); if (e.target.id === 'helpb') showIntro(); });
let qt = 0;
$('#q').addEventListener('input', e => { clearTimeout(qt); qt = setTimeout(() => { const q = norm(e.target.value.trim()); const nq = q.length >= 2 ? q : ''; if (nq !== query) { query = nq; render(); } }, 180); });
$('#hide').checked = hide; $('#hide').addEventListener('change', e => { hide = e.target.checked; LS.set('hide', hide); render(); });
function route() {
  const h = location.hash.slice(1);
  view = (['mapa', 'cien', 'dinero', 'coches'].includes(h) || (D && D.sections.some(s => s.id === h))) ? h : 'cien';
  if (view !== 'mapa') lastView = view;
  query = ''; $('#q').value = ''; render();
  if (view !== 'mapa') window.scrollTo({ top: Math.min(window.scrollY, $('nav').offsetTop) });
}
addEventListener('hashchange', route);
$('#nav').addEventListener('click', e => { const a = e.target.closest('a'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); route(); } });
document.addEventListener('visibilitychange', () => { if (!document.hidden) { cargar(); flush(); } });
setInterval(() => { if (!document.hidden) cargar(); }, 30000);

/* ---------- Bienvenida ---------- */
function showIntro() { $('#introname').textContent = DEMO ? '' : yo().nombre; $('#intro').hidden = false; $('#introok').focus(); }
$('#introok').onclick = () => { $('#intro').hidden = true; LS.set('intro', 1); };

/* ---------- Login ---------- */
let outWarn = 0;
async function salir() {
  if (Object.keys(pend).length || Object.keys(pinPend).length) {
    await flush();
    const n = Object.keys(pend).length + Object.keys(pinPend).length;
    if (n && Date.now() - outWarn > 6000) { outWarn = Date.now(); toast(`Hay ${n} cambio(s) sin subir. Conéctate y espera, o vuelve a pulsar Salir para descartarlos.`, true); return; }
  }
  logout();
}
function logout(msg) {
  LS.del('ses'); ses = null; clearTimeout(ft); retryMs = 0; undo = [];
  if (!msg) { pend = {}; pinPend = {}; LS.set('pend', pend); LS.set('pinpend', pinPend); LS.del('cache'); }
  $('#app').hidden = true; $('#login').hidden = false; $('#lerr').textContent = msg || ''; $('#lmovil').value = LS.get('movil', '');
}
$('#lform').addEventListener('submit', async e => {
  e.preventDefault(); $('#lerr').textContent = 'Entrando…';
  try {
    const j = await api('login', { movil: $('#lmovil').value, pin: $('#lpin').value });
    if (LS.get('pendowner', j.yo.jugador) !== j.yo.jugador && j.yo.rol !== 'admin') { pend = {}; pinPend = {}; LS.set('pend', pend); LS.set('pinpend', pinPend); LS.del('cache'); }
    LS.set('pendowner', j.yo.jugador);
    fixYo(j.yo);
    if (!PLOK(j.yo)) { $('#lerr').textContent = `En la hoja, en «Usuarios», la columna jugador tiene que poner ivan o adri (ahora pone «${j.yo.jugador}»).`; return; }
    ses = { token: j.token, yo: j.yo }; LS.set('ses', ses); LS.set('movil', $('#lmovil').value); LS.set('act', j.yo.jugador);
    $('#lpin').value = ''; $('#lerr').textContent = '';
    start();
  } catch (err) { $('#lerr').textContent = err.message === 'Failed to fetch' ? 'No hay conexión con la hoja' : err.message; }
});

/* ---------- Arranque ---------- */
function start() {
  $('#login').hidden = true; $('#app').hidden = false;
  if (ses) fixYo(ses.yo);
  active = LS.get('act', mine()); if (!V[active]) active = mine(); if (!V[active]) active = 'ivan';
  if (!DEMO) { const c = LS.get('cache', null); if (c) { V = c.V; PINES = c.PINES || {}; ULT = c.ULT || []; } sync('Conectando…'); }
  else sync('Modo prueba: sin URL de Apps Script en config.js, se guarda solo en este móvil');
  route(); cargar(); flush();
  if (!LS.get('intro', 0)) showIntro();
}
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  // cuando llega una versión nueva, recarga una vez sola (sin tener que cerrar y abrir dos veces)
  const had = !!navigator.serviceWorker.controller; let rl = false;
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (had && !rl) { rl = true; location.reload(); } });
  navigator.serviceWorker.register('sw.js').then(r => r.update()).catch(() => {});
}
(async () => {
  try {
    const [d, p, l] = await Promise.all(['data.json', 'places.json', 'labels.json'].map(f => fetch(f).then(r => r.json())));
    D = d; PLACES = p; LABELS = l;
    fetch('pois.json').then(r => r.json()).then(j => { POI = j; if (poiCluster) { drawPois(); paintMbar(); } }).catch(() => {});
    for (const s of D.sections) for (const g of s.groups) { GR[g.id] = g; SECOF[g.id] = s.id; for (const it of g.items) { IT[it.i] = it; ITSEC[it.i] = s.id; ITGRP[it.i] = g.id; } }
  } catch (e) { document.body.innerHTML = '<p style="padding:30px">No se pudieron cargar los datos. Recarga la página.</p>'; return; }
  if (ses) start(); else logout();
})();
})();
