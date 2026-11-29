/**
 * Leonida al 100% — backend (Google Sheet + Apps Script)
 * Progreso de GTA VI de Iván y Adri, acceso con móvil + PIN.
 *
 * Instalación:
 *  1. Crea una Google Sheet nueva → Extensiones → Apps Script → pega este archivo.
 *  2. Ejecuta setup() una vez (acepta permisos).
 *  3. Rellena en la hoja «Usuarios» el móvil y el PIN de cada uno.
 *  4. Implementar → Nueva implementación → Aplicación web
 *     (Ejecutar como: yo · Quién tiene acceso: cualquier usuario). Copia la URL /exec.
 *  5. Pega esa URL en web/config.js.
 */

const HOJAS = {
  usuarios: ['Nombre', 'Móvil', 'PIN', 'Jugador', 'Rol', 'Activo'],
  progreso: ['Jugador', 'Id', 'Valor', 'Actualizado', 'Por'],
  pines: ['Id', 'X', 'Y', 'Por', 'Actualizado'],
};
const NOMBRES = { usuarios: 'Usuarios', progreso: 'Progreso', pines: 'Pines' };
const JUGADORES = ['ivan', 'adri'];
const DIAS_TOKEN = 60;

/* ---------- Instalación ---------- */
function setup() {
  const ss = SpreadsheetApp.getActive();
  Object.keys(HOJAS).forEach(k => {
    let sh = ss.getSheetByName(NOMBRES[k]);
    if (!sh) sh = ss.insertSheet(NOMBRES[k]);
    sh.getRange(1, 1, 1, HOJAS[k].length).setValues([HOJAS[k]]).setFontWeight('bold').setBackground('#ff7a4d').setFontColor('#ffffff');
    sh.setFrozenRows(1);
  });
  const us = ss.getSheetByName(NOMBRES.usuarios);
  us.getRange('B:C').setNumberFormat('@'); // móvil y PIN como texto
  if (us.getLastRow() < 2) {
    us.getRange(2, 1, 2, 6).setValues([
      ['Iván', '', '', 'ivan', 'admin', true], // PIN de 4 cifras
      ['Adri', '', '', 'adri', 'admin', true],
    ]);
  }
  const props = PropertiesService.getScriptProperties();
  if (!props.getProperty('SECRET')) props.setProperty('SECRET', Utilities.getUuid() + Utilities.getUuid());
  const hoja1 = ss.getSheetByName('Hoja 1') || ss.getSheetByName('Sheet1');
  if (hoja1 && hoja1.getLastRow() === 0 && ss.getSheets().length > 3) ss.deleteSheet(hoja1);
  Logger.log('Listo. Rellena móvil y PIN en «Usuarios» y publica como aplicación web.');
}

/* ---------- Entrada HTTP ---------- */
function doGet(e) { // por URL solo se permite comprobar que funciona: el PIN nunca va en la dirección
  return json({ ok: true, app: 'Leonida al 100%' });
}
function doPost(e) {
  let body = {};
  try { body = JSON.parse(e.postData.contents || '{}'); } catch (err) { return json({ ok: false, error: 'JSON no válido' }); }
  return responder(body);
}

function responder(p) {
  try {
    switch (p.action) {
      case 'ping': return json({ ok: true, app: 'Leonida al 100%' });
      case 'login': return json(login(p.movil, p.pin));
    }
    const yo = verificar(p.token);
    if (!yo) return json({ ok: false, error: 'sesion', mensaje: 'Sesión caducada, vuelve a entrar' });
    switch (p.action) {
      case 'estado': return json(estado(yo));
      case 'guardar': return json(guardar(yo, p.cambios || []));
      case 'pin': return json(pin(yo, p.id, p.x, p.y));
    }
    return json({ ok: false, error: 'Acción desconocida' });
  } catch (err) {
    return json({ ok: false, error: String(err && err.message || err) });
  }
}

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

/* ---------- Sesión: móvil + PIN ---------- */
function normMovil(m) { return String(m || '').replace(/\D/g, '').slice(-9); }

function usuarios() {
  const sh = SpreadsheetApp.getActive().getSheetByName(NOMBRES.usuarios);
  const v = sh.getDataRange().getValues().slice(1);
  return v.filter(r => r[0] && (r[5] === true || String(r[5]).toLowerCase() === 'true' || r[5] === 'TRUE' || r[5] === 'sí'))
    .map(r => ({ nombre: String(r[0]), movil: normMovil(r[1]), pin: String(r[2]).trim(), jugador: String(r[3]).normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toLowerCase(), rol: String(r[4]).trim().toLowerCase() }));
}

function login(movil, pin) {
  const m = normMovil(movil);
  if (m.length < 9 || !pin) return { ok: false, error: 'login', mensaje: 'Pon tu móvil y tu PIN' };
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const cache = CacheService.getScriptCache(), props = PropertiesService.getScriptProperties();
    const hoy = Utilities.formatDate(new Date(), 'Europe/Madrid', 'yyyyMMdd');
    const k = 'fallos_' + m, kd = 'dia_' + m + '_' + hoy;
    const fallos = Number(cache.get(k) || 0), delDia = Number(props.getProperty(kd) || 0), todos = Number(cache.get('fallos_todos') || 0);
    if (delDia >= 15) return { ok: false, error: 'login', mensaje: 'Demasiados intentos hoy con este móvil. Vuelve a probar mañana.' };
    if (fallos >= 5 || todos >= 30) return { ok: false, error: 'login', mensaje: 'Demasiados intentos. Espera 10 minutos.' };
    const us = usuarios(), conocido = us.some(x => x.movil === m);
    const u = us.find(x => x.movil === m && x.pin === String(pin).trim());
    if (!u) {
      cache.put(k, String(fallos + 1), 600); cache.put('fallos_todos', String(todos + 1), 600);
      if (conocido) { // solo se apuntan en la hoja de propiedades los móviles que existen: no crece sin límite
        Object.keys(props.getProperties()).forEach(x => { if (x.indexOf('dia_') === 0 && x.slice(-8) !== hoy) props.deleteProperty(x); });
        props.setProperty(kd, String(delDia + 1));
      }
      return { ok: false, error: 'login', mensaje: 'Móvil o PIN incorrectos' };
    }
    cache.remove(k);
    return { ok: true, token: firmar(m, u.pin), yo: publico(u) };
  } finally {
    lock.releaseLock();
  }
}

function publico(u) { return { nombre: u.nombre, jugador: u.jugador, rol: u.rol }; }

function firmar(movil, pin) {
  const exp = Date.now() + DIAS_TOKEN * 864e5;
  const base = movil + '.' + exp;
  return base + '.' + sello(base + '.' + pin); // si cambias el PIN en la hoja, las sesiones abiertas caducan
}

function sello(base) {
  const secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  const raw = Utilities.computeHmacSha256Signature(base, secret);
  return Utilities.base64EncodeWebSafe(raw).replace(/=+$/, '');
}

function verificar(token) {
  const t = String(token || '').split('.');
  if (t.length !== 3) return null;
  const u = usuarios().find(x => x.movil === t[0]);
  if (!u || Number(t[1]) < Date.now() || sello(t[0] + '.' + t[1] + '.' + u.pin) !== t[2]) return null;
  return u;
}

/* ---------- Datos ---------- */
function estado(yo) {
  const ss = SpreadsheetApp.getActive();
  const prog = {}; JUGADORES.forEach(j => prog[j] = {});
  const filas = ss.getSheetByName(NOMBRES.progreso).getDataRange().getValues().slice(1);
  filas.forEach(r => {
    const j = String(r[0]), id = String(r[1]), v = Number(r[2]) || 0;
    if (prog[j] && id) prog[j][id] = v; // si hay filas repetidas, manda la última
  });
  JUGADORES.forEach(j => Object.keys(prog[j]).forEach(id => { if (!(prog[j][id] > 0)) delete prog[j][id]; }));
  // Últimos avances (para el aviso «Adri marcó…»)
  const ultimos = filas.filter(r => r[3] instanceof Date && JUGADORES.indexOf(String(r[0])) >= 0)
    .sort((a, b) => b[3] - a[3]).slice(0, 25)
    .map(r => [String(r[0]), String(r[1]), Number(r[2]) || 0, r[3].getTime(), String(r[4] || '')]);
  const pines = {};
  ss.getSheetByName(NOMBRES.pines).getDataRange().getValues().slice(1).forEach(r => {
    if (r[0] !== '' && r[1] !== '' && r[2] !== '') pines[String(r[0])] = [Number(r[1]), Number(r[2]), String(r[3])];
  });
  return { ok: true, yo: publico(yo), progreso: prog, pines: pines, ultimos: ultimos, ts: Date.now() };
}

const ID_OK = /^[A-Za-z0-9_]{1,32}$/;

function guardar(yo, cambios) {
  if (!Array.isArray(cambios) || !cambios.length) return { ok: true, guardados: 0 };
  if (cambios.length > 300) throw new Error('Demasiados cambios de golpe');
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sh = SpreadsheetApp.getActive().getSheetByName(NOMBRES.progreso);
    const n = Math.max(sh.getLastRow() - 1, 0);
    const filas = n ? sh.getRange(2, 1, n, 2).getValues() : [];
    const idx = {};
    filas.forEach((r, i) => idx[r[0] + '|' + r[1]] = i + 2);
    const ahora = new Date();
    const nuevas = [];
    let hechos = 0;
    const rechazados = [];
    cambios.forEach(c => {
      const j = String(c.jugador || '').toLowerCase();
      if (JUGADORES.indexOf(j) < 0 || !ID_OK.test(String(c.id))) { rechazados.push(j + '|' + c.id); return; }
      if (j !== yo.jugador && yo.rol !== 'admin') { rechazados.push(j + '|' + c.id); return; } // cada uno edita lo suyo
      const v = Math.max(0, Math.min(1e9, Math.round(Number(c.valor) || 0)));
      const k = j + '|' + c.id;
      if (idx[k] > 0) sh.getRange(idx[k], 3, 1, 3).setValues([[v, ahora, yo.nombre]]);
      else if (idx[k] < 0) nuevas[-idx[k] - 1][2] = v; // repetido en el mismo envío
      else { nuevas.push([j, String(c.id), v, ahora, yo.nombre]); idx[k] = -nuevas.length; }
      hechos++;
    });
    if (nuevas.length) sh.getRange(sh.getLastRow() + 1, 1, nuevas.length, 5).setValues(nuevas);
    return { ok: true, guardados: hechos, rechazados: rechazados };
  } finally {
    lock.releaseLock();
  }
}

function pin(yo, id, x, y) {
  if (!ID_OK.test(String(id))) throw new Error('Id no válido');
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sh = SpreadsheetApp.getActive().getSheetByName(NOMBRES.pines);
    const n = Math.max(sh.getLastRow() - 1, 0);
    const ids = n ? sh.getRange(2, 1, n, 1).getValues().map(r => String(r[0])) : [];
    const fila = ids.indexOf(String(id));
    const borrar = x === null || x === undefined || x === '';
    if (borrar) { if (fila >= 0) sh.deleteRow(fila + 2); return { ok: true }; }
    const X = Number(x), Y = Number(y);
    if (!isFinite(X) || !isFinite(Y) || Math.abs(X) > 16384 || Math.abs(Y) > 16384) throw new Error('Posición fuera del mapa');
    const fila5 = [String(id), Math.round(X), Math.round(Y), yo.nombre, new Date()];
    if (fila >= 0) sh.getRange(fila + 2, 1, 1, 5).setValues([fila5]);
    else sh.appendRow(fila5);
    return { ok: true };
  } finally {
    lock.releaseLock();
  }
}
