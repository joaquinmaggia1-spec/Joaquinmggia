/* Caudal · interfaz. Los cálculos viven en motor.js. */
{
const M = Motor, $id = i => document.getElementById(i), hoy = () => M.iso(new Date());
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const MONEDAS = { ARS: ['$', 'Peso argentino'], UYU: ['$', 'Peso uruguayo'], CLP: ['$', 'Peso chileno'], COP: ['$', 'Peso colombiano'], MXN: ['$', 'Peso mexicano'], PEN: ['S/', 'Sol peruano'], BOB: ['Bs', 'Boliviano'], PYG: ['₲', 'Guaraní'], EUR: ['€', 'Euro'], USD: ['US$', 'Dólar'] };
const MES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'], MESL = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
let S = M.ejemplo(hoy()), modo = 'ejemplo', tab = 'rio', sub = 'mov', sel = 0, filtro = { q: '', cat: '' }, mesVer = hoy().slice(0, 7), verTodos = false, tope = 40, lec = null, sampler = null, dict = null, dl = null, form = null;
let sim = { desc: 'Notebook', monto: 600000, modo: 'cuotas', cuotas: 6, recargo: 0, descuento: 10 };
let chat = [];
const sig = () => MONEDAS[S.aj.moneda]?.[0] || '$';
const $ = x => { const r = Math.round(x) || 0; return (r < 0 ? '−' : '') + sig() + Math.abs(r).toLocaleString('es-AR'); };
const corto = x => { const a = Math.abs(x), s = x < 0 ? '−' : ''; return s + sig() + (a >= 1e6 ? (a / 1e6).toLocaleString('es-AR', { maximumFractionDigits: 2 }) + ' M' : a >= 1e4 ? Math.round(a / 1e3).toLocaleString('es-AR') + ' mil' : Math.round(a).toLocaleString('es-AR')); };
const diaMes = s => `${+s.slice(8)} ${MES[+s.slice(5, 7) - 1]}`, diaLargo = s => `${+s.slice(8)} de ${MESL[+s.slice(5, 7) - 1]}`, mesNom = m => `${MESL[+m.slice(5) - 1]} ${m.slice(0, 4)}`;
const cuando = s => { const d = M.dif(hoy(), s); return d === 0 ? 'Hoy' : d === -1 ? 'Ayer' : d === 1 ? 'Mañana' : diaLargo(s); };
const nid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
const leer = s => { const n = M.numero(String(s).replace(/[^\d.,-]/g, '')); return isNaN(n) ? 0 : n; };
const miles = n => n ? n.toLocaleString('es-AR', { maximumFractionDigits: 2 }) : '';
const ico = n => `<svg aria-hidden="true"><use href="#${n}"/></svg>`;
const min = t => t ? (t.startsWith('QR') ? t : t.toLowerCase()) : '';
const COL = ['mov', 'fijo', 'tarjeta', 'meta', 'orilla'];

// ---------- guardado ----------
// En claude.ai: espacio privado de cada persona. Fuera de ahí: este navegador.
const Datos = {
  tipo: null, db: null, base: '', cola: Promise.resolve(), listo: null,
  local() { try { return JSON.parse(localStorage.getItem('caudal:v1')); } catch { return null; } },
  async abrir() {
    const cl = window.claude;
    if (!cl?.use) return this.usarLocal();
    const [db, user] = await Promise.all([cl.use('db').catch(() => null), cl.use('user').catch(() => null)]);
    const id = db && user ? await user.id() : null;
    if (!id) return this.usarLocal();
    this.db = db; this.base = 'data/users/' + id;
    return new Promise(ok => {
      const falta = new Set([...COL, 'aj']), R = { aj: null }; COL.forEach(c => R[c] = []);
      const reloj = setTimeout(() => { if (falta.size) estadoGuardado = 'Todavía no pude leer lo que tenés guardado. Sigo intentando.', aviso(); }, 10000);
      const llega = (k, val, cache) => {
        R[k] = val;
        if (!cache) falta.delete(k);
        if (falta.size) return;
        clearTimeout(reloj); this.tipo = 'nube'; estadoGuardado = '';
        if (R.aj) { S = normal({ aj: R.aj, ...Object.fromEntries(COL.map(c => [c, [...R[c]]])) }); if (modo !== 'mio') { modo = 'mio'; marca(1); } if (!document.activeElement?.closest?.('#v input')) pintar(); else aviso(); }
        else aviso();
        ok();
      };
      const mal = () => { clearTimeout(reloj); estadoGuardado = 'Se cortó la conexión con tu guardado. Recargá la página antes de seguir anotando.'; this.tipo = 'error'; aviso(); ok(); };
      db.doc(this.base + '/ajustes').onSnapshot(s => llega('aj', s.exists ? s.data() : null, s.metadata.fromCache), mal);
      for (const c of COL) db.collection(`${this.base}/lists/${c}`).onSnapshot(s => llega(c, s.docs.map(d => ({ ...d.data(), id: d.id })), s.metadata.fromCache), mal);
    });
  },
  usarLocal() { this.tipo = 'local'; const l = this.local(); if (l?.aj) { S = normal(l); modo = 'mio'; } pintar(); },
  escribir(col, id, val) {
    if (modo !== 'mio') return;
    if (this.tipo === 'local') { try { localStorage.setItem('caudal:v1', JSON.stringify(S)); } catch { toast('Este navegador no me deja guardar. Lo que anotes se pierde al cerrar.'); } return; }
    if (this.tipo !== 'nube') { toast('No hay conexión con tu guardado: esto no quedó registrado.'); return; }
    const ref = this.db.doc(col === 'aj' ? this.base + '/ajustes' : `${this.base}/lists/${col}/${id}`), d = val && JSON.parse(JSON.stringify(val));
    this.cola = this.cola.then(() => d ? ref.set(d) : ref.delete()).catch(e => toast(e?.code === 'quota_exceeded' ? 'Se llenó el espacio de guardado. Exportá y borrá movimientos viejos.' : 'No pude guardar el último cambio. Probá de nuevo.'));
  },
};
let estadoGuardado = '';
const marca = x => { try { x ? localStorage.setItem('caudal:mio', '1') : localStorage.removeItem('caudal:mio'); return localStorage.getItem('caudal:mio'); } catch { } };
const yaUso = () => { try { return localStorage.getItem('caudal:mio'); } catch { } };
function normal(s) { const v = M.vacio(hoy()); return { ...v, ...s, aj: { ...v.aj, ...s.aj, saldos: { ...v.aj.saldos, ...s.aj?.saldos }, vistas: { ...s.aj?.vistas }, pausas: { ...s.aj?.pausas } } }; }
// Aplica cambios [colección, id, valor|null] y devuelve los inversos para poder deshacer.
function aplicar(cambios) {
  const inv = [];
  for (const [c, id, val] of cambios) {
    if (c === 'aj') { inv.unshift(['aj', '', S.aj]); S.aj = val; } else { const i = S[c].findIndex(x => x.id === id); inv.unshift([c, id, i < 0 ? null : S[c][i]]); if (val) i < 0 ? S[c].push(val) : S[c][i] = val; else if (i >= 0) S[c].splice(i, 1); }
    Datos.escribir(c, id, val);
  }
  return inv;
}
function hacer(cambios, txt) { const inv = aplicar(cambios); pintar(); if (txt) toast(txt, () => { aplicar(inv); pintar(); toast('Deshecho'); }); }
const setAj = x => aplicar([['aj', '', { ...S.aj, ...x }]]);
let tT; function toast(t, des) { clearTimeout(tT); $id('toast').innerHTML = `<div><span>${esc(t)}</span>${des ? '<button class="b" id="des">Deshacer</button>' : '<span></span>'}</div>`; if (des) $id('des').onclick = des; tT = setTimeout(() => $id('toast').innerHTML = '', des ? 7000 : 4000); }

function aviso() {
  $id('aviso').innerHTML = estadoGuardado ? `<div><p>${esc(estadoGuardado)}</p></div>` : modo === 'ejemplo' ? `<div><p><b>Esto es un ejemplo</b> con una persona inventada. Tocá todo: nada se guarda.</p><button class="b" data-a="empezar">Empezar con lo mío</button></div>` : '';
}
const TABS = [['rio', 'Río', 'i-rio'], ['registro', 'Registro', 'i-reg'], ['+'], ['compro', '¿Compro?', 'i-com'], ['metas', 'Metas', 'i-met'], ['nilo', 'Nilo', 'nilo']];
function pintar() {
  $id('nav').innerHTML = TABS.map(([k, n, i]) => k === '+' ? `<button data-a="anotar"><i>${ico('i-mas')}</i>Anotar</button>` : `<a href="#${k}" ${tab === k ? 'aria-current="page"' : ''}><svg class="${k === 'nilo' ? 'cara' : ''}" aria-hidden="true"><use href="#${i}"/></svg>${n}</a>`).join('');
  aviso(); obs?.disconnect(); $id('v').innerHTML = { rio: vRio, registro: vRegistro, compro: vCompro, metas: vMetas, nilo: vNilo }[tab]();
  const el = document.querySelector('.tabs [aria-selected=true]'); if (el) el.parentNode.scrollLeft = el.offsetLeft - 60;
  if (tab === 'rio') armarRio(); if (tab === 'compro') armarSim(); if (tab === 'nilo') armarNilo();
}
const ir = t => { if (location.hash !== '#' + t) location.hash = t; else { tab = t; pintar(); } };

// ---------- RÍO ----------
let pts = [], obs;
const consejos = () => M.consejos(S, hoy(), $);
const frase = (id, ph) => `<form class="frase" data-f="${id}"><input id="${id}" autocomplete="off" enterkeyhint="go" placeholder="${ph}" aria-label="Contá un gasto o un cobro">${dict ? `<button type="button" class="ic" data-a="mic:${id}" aria-label="Dictar">${ico('i-mic')}</button>` : ''}<button class="ic p" aria-label="Anotar">${ico('i-env')}</button></form>`;
const vConsejo = c => `<article class="con"><span class="est ${c.tono}">${{ alerta: 'Atención', ojo: 'Ojo', idea: 'Idea', bien: 'Bien' }[c.tono]}</span><h3>${esc(c.t)}</h3><p>${esc(c.x)}</p><details><summary>Por qué te lo digo</summary><p>${esc(c.porque)}</p></details><div class="fila"><button class="b t" data-a="${esc(c.ac)}">${esc(c.acTxt)}</button>${c.tono !== 'bien' && !c.id.startsWith('venc') ? `<button class="b l" data-a="pausa:${esc(c.id)}">Ahora no</button>` : ''}</div></article>`;
function vRio() {
  const h = hoy(), p = M.paraHoy(S, h), C = consejos(), s = M.saldos(S), prox = M.compromisos(S, M.mas(h, 40), h).filter(c => !c.pagado).slice(0, 7);
  const m = p.marca, ev = m.ev.filter(e => e.signo < 0).sort((a, b) => b.monto - a.monto)[0];
  const expl = p.corto ? `Con lo que ya tiene fecha, te faltan ${$(p.corto)} para llegar al ${diaLargo(m.fecha)}${S.aj.colchon ? ' sin tocar tu colchón' : ''}.` : m.d === 0 ? 'Es lo que tenés por encima de tu colchón.' : `Podés repetirlo cada día y llegar al ${diaLargo(m.fecha)}${ev ? `, cuando ${ev.clase === 'tarjeta' ? 'vence la tarjeta' : 'sale ' + ev.nombre.toLowerCase()}` : ''}${S.aj.colchon ? `, con ${$(S.aj.colchon)} de colchón` : ''}.`;
  const vs = verTodos ? C : C.slice(0, 3);
  return `<section class="rio"><div class="cab"><div><h1 style="font:500 17px/1.3 Figtree,sans-serif">${S.aj.nombre ? `Hola, ${esc(S.aj.nombre)}. ` : ''}Hoy podés gastar</h1><div class="num hoy" id="hoyv">${$(p.queda)}</div></div><small>${esc(expl)}${p.gastado ? ` Ya gastaste ${$(p.gastado)} hoy.` : ''}</small></div>
  <svg id="esc" role="img" aria-label="Río con el nivel de tu plata día por día. Usá el control de abajo para recorrerlo."></svg></section>
  <section class="lee"><div><input type="range" id="dia" aria-label="Elegir día"><div class="num" id="lt"></div><p id="lx" aria-live="polite"></p></div></section>
  <div class="w"><div class="dos"><div class="pila">${frase('q1', 'Café 4.500 con QR')}<p class="s">Escribilo como te salga: «zapatillas 120 lucas en 6 cuotas», «cobré 300 mil», «saqué 50 mil del cajero».</p>
  <div class="nilo" style="margin-top:14px"><svg aria-hidden="true"><use href="#nilo"/></svg><div><h2 style="padding:8px 0 16px">Nilo te sugiere</h2>${vs.length ? vs.map(vConsejo).join('') : '<p>Por ahora no tengo nada para marcarte. Seguí anotando y te aviso.</p>'}${C.length > 3 ? `<button class="b l" data-a="todos">${verTodos ? 'Mostrar menos' : `Ver ${C.length - 3} más`}</button>` : ''}</div></div></div>
  <div class="pila"><h2>Lo que viene</h2>${prox.length ? `<ul class="l">${prox.map(c => `<li><span class="fec"><i>${+c.fecha.slice(8)}<small>${MES[+c.fecha.slice(5, 7) - 1]}</small></i><span><b>${esc(c.nombre)}</b><small>${c.vencido ? '<span class="err">Sin confirmar</span>' : { ingreso: 'Entra', fijo: M.MEDIOS[c.medio]?.n, tarjeta: 'Resumen', meta: 'Te pagás a vos' }[c.clase]}</small></span></span><span class="der"><span class="num ${c.signo > 0 ? 'mas' : ''}">${c.signo > 0 ? '+' : ''}${$(c.monto)}</span><button class="b l" data-a="pagar:${esc(c.ref)}" aria-label="${c.signo > 0 ? 'Cobré' : 'Pagar'} ${esc(c.nombre)}">${c.signo > 0 ? 'Cobré' : c.clase === 'meta' ? 'Separar' : 'Pagué'}</button></span></li>`).join('')}</ul>` : `<div class="vacio"><p>Todavía no cargaste gastos ni cobros con fecha. Con eso el río empieza a mostrar el futuro.</p><button class="b t" data-a="fijo:">Agregar uno</button></div>`}
  <div class="fila" style="margin-top:14px"><h2 class="x">Dónde está tu plata</h2><button class="b l" data-a="saldos">Corregir</button></div><div class="cta">${Object.entries(M.CUENTAS).map(([k, n]) => `<div><small>${n}</small><div class="num">${$(s[k])}</div></div>`).join('')}</div></div></div></div>`;
}
function armarRio() {
  const h = hoy(), pas = M.pasado(S, h, 5), P = M.proyeccion(S, h, 35); pts = [...pas, ...P];
  const r = $id('dia'); r.min = pts[0].d; r.max = 35; sel = Math.min(35, Math.max(pts[0].d, sel)); r.value = sel; r.oninput = () => { sel = +r.value; mover(); };
  const e = $id('esc'), toca = x => { const b = e.getBoundingClientRect(), n = pts.length - 1; sel = pts[Math.round(Math.max(0, Math.min(1, (x.clientX - b.left - geo.m) / (geo.w - 2 * geo.m))) * n)].d; r.value = sel; mover(); };
  let baja = false; e.onpointerdown = x => { baja = true; try { e.setPointerCapture(x.pointerId); } catch { } toca(x); }; e.onpointermove = x => baja && toca(x); e.onpointerup = e.onpointercancel = () => baja = false;
  obs = new ResizeObserver(dibujar); obs.observe(e); dibujar();
}
let geo = {};
function dibujar() {
  const e = $id('esc'); if (!e) return; const w = e.clientWidth, H = e.clientHeight; if (!w) return;
  const m = Math.max(26, (w - 1240) / 2 + 26), n = pts.length - 1, max = Math.max(1, ...pts.map(p => p.nivel)), min = Math.min(0, ...pts.map(p => p.nivel));
  const y0 = 128, piso = H - 30, X = i => m + i * (w - 2 * m) / n, Y = v => y0 + (max - v) / (max - min) * (piso - 16 - y0), yz = Y(0); geo = { w, m, X, Y, yz };
  const lin = f => pts.map((p, i) => { const x = X(i), y = f(p); if (!i) return `M0 ${y}L${x} ${y}`; const a = X(i - 1), b = f(pts[i - 1]), c = (a + x) / 2; return `C${c} ${b} ${c} ${y} ${x} ${y}`; }).join('') + `L${w} ${f(pts[n])}`;
  const agua = lin(p => Math.min(yz, Y(p.nivel))), seco = min < 0 ? lin(p => Math.max(yz, Y(p.nivel))) : '';
  const i0 = pts.findIndex(p => p.d === 0);
  // carteles: los eventos más grandes, acomodados en filas para que no se pisen
  const ev = pts.flatMap((p, i) => p.ev.map(c => ({ ...c, i, y: Math.min(yz, Y(p.nivel)) }))), filas = [[], [], []], car = [];
  for (const c of [...ev].sort((a, b) => b.monto - a.monto).slice(0, w < 600 ? 5 : 9)) {
    const n1 = c.nombre.length > 17 ? c.nombre.slice(0, 16).trim() + '…' : c.nombre, n2 = (c.signo > 0 ? '+' : '') + corto(c.monto), an = Math.max(n1.length, n2.length) * 7 + 18, x = Math.max(4, Math.min(w - an - 4, X(c.i) - an / 2));
    const k = [2, 1, 0].find(k => 8 + k * 44 + 40 < c.y - 6 && filas[k].every(([a, b]) => x + an + 5 < a || x > b + 5) && !car.some(o => o.k > k ? o.c.i !== c.i && X(c.i) > o.x - 3 && X(c.i) < o.x + o.an + 3 : o.k < k && X(o.c.i) > x - 3 && X(o.c.i) < x + an + 3)); if (k == null) continue;
    filas[k].push([x, x + an]); car.push({ c, x, an, k, n1, n2, y: 8 + k * 44 });
  }
  const T = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-3 0C-2-20-3-34 0-46c3 12 2 26 4 46z" fill="var(--monte2)"/><path d="M0-78c22 0 34 16 32 34-3-5-7-7-11-7 2 6 2 12 0 18-4-7-8-10-13-11-3 5-10 5-14 0-6 1-11 5-14 11-3-6-3-13-1-18-5 0-8 3-11 7-3-19 10-34 32-34z" fill="var(--monte2)"/><path d="M0-78c-22 0-35 15-32 34 3-4 6-7 11-7 3-12 10-21 21-27z" fill="var(--monte)" opacity=".7"/></g>`;
  const orilla = yz - Math.min(26, (yz - y0) * .2), tic = pts.map((p, i) => [p, i]).filter(([p]) => p.d !== 0 && p.d % (w < 600 ? 10 : 5) === 0 && p.d > 2);
  e.innerHTML = `<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--agua)"/><stop offset="1" stop-color="var(--agua2)"/></linearGradient><pattern id="gr" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="var(--boton)" opacity=".28"/><rect width="3" height="9" fill="var(--boton)"/></pattern></defs>
  <circle cx="${w * .86}" cy="46" r="30" fill="var(--sol)"/>
  <path d="M0 ${orilla - 34}C${w * .15} ${orilla - 70} ${w * .28} ${orilla - 60} ${w * .42} ${orilla - 30}S${w * .75} ${orilla - 74} ${w} ${orilla - 42}V${yz}H0z" fill="var(--monte)" opacity=".55"/>
  <path d="M0 ${orilla - 8}C${w * .2} ${orilla - 34} ${w * .35} ${orilla - 2} ${w * .55} ${orilla - 12}S${w * .85} ${orilla - 30} ${w} ${orilla - 10}V${yz}H0z" fill="var(--monte)"/>
  ${T(w * .31, orilla + 4, .95)}${T(w * .37, orilla + 6, .65)}${w > 700 ? T(w * .12, orilla - 4, .8) : ''}
  <rect y="${yz}" width="${w}" height="${H - yz}" fill="var(--arena)"/><path d="M0 ${H - 20}Q${w * .25} ${H - 28} ${w * .5} ${H - 21}T${w} ${H - 22}V${H}H0z" fill="var(--tierra)"/>
  <path d="${agua}V${yz}H0z" fill="url(#ga)"/><path d="${agua}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2"/>
  ${[.35, .6, .8].map((f, k) => `<path d="${lin(p => { const y = Math.min(yz, Y(p.nivel)); return y + (yz - y) * f; })}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5" stroke-dasharray="${18 + k * 14} ${26 + k * 9}"/>`).join('')}
  ${seco ? `<path d="${seco}V${yz}H0z" fill="url(#gr)"/><path d="${seco}" fill="none" stroke="var(--boton)" stroke-width="2"/>` : ''}
  ${S.aj.colchon && S.aj.colchon < max ? `<path d="M0 ${Y(S.aj.colchon)}H${w}" stroke="var(--sol)" stroke-width="1.5" stroke-dasharray="4 5"/>` : ''}
  <path d="M${X(i0)} ${Math.min(yz, Y(pts[i0].nivel)) - 16}V${H - 22}" stroke="var(--ink)" stroke-width="2" stroke-dasharray="2 4"/>
  ${tic.map(([p, i]) => `<text x="${X(i)}" y="${H - 6}" text-anchor="middle" fill="var(--ink)">${diaMes(p.fecha)}</text>`).join('')}<text x="${X(i0)}" y="${H - 6}" text-anchor="middle" fill="var(--ink)" style="font-weight:700">Hoy</text>
  ${car.map(o => `<path d="M${X(o.c.i)} ${o.y + 38}V${o.c.y}" stroke="var(--ink)" stroke-width="1.5"/>`).join('')}${car.map(o => `<rect x="${o.x}" y="${o.y}" width="${o.an}" height="39" rx="9" fill="var(--bg)"/><text x="${o.x + 9}" y="${o.y + 16}" fill="var(--ink)" style="font-weight:500">${esc(o.n1)}</text><text x="${o.x + 9}" y="${o.y + 32}" fill="${o.c.signo > 0 ? 'var(--teal)' : 'var(--ink)'}" style="font-weight:700">${o.n2}</text>`).join('')}
  ${ev.map(c => `<circle cx="${X(c.i)}" cy="${c.y}" r="5.500" fill="${c.signo > 0 ? 'var(--sol)' : c.clase === 'meta' ? '#fff' : 'var(--boton)'}" stroke="#fff" stroke-width="2"/>`).join('')}
  <g id="barco"><use href="#bote" width="84" height="70"/></g>`;
  mover();
}
function mover() {
  const i = pts.findIndex(p => p.d === sel), p = pts[i]; if (!p) return;
  const y = Math.min(geo.yz, geo.Y(p.nivel)), x = Math.max(44, Math.min(geo.w - 44, geo.X(i)));
  $id('barco')?.setAttribute('style', `transform:translate(${x - 42}px,${y - 58}px)`);
  $id('lt').textContent = p.d === 0 ? `Hoy tenés ${$(M.disponible(S))}` : p.d < 0 ? `El ${diaLargo(p.fecha)} tenías ${$(p.nivel)}` : p.nivel < 0 ? `El ${diaLargo(p.fecha)} te faltarían ${$(-p.nivel)}` : `El ${diaLargo(p.fecha)} tendrías ${$(p.nivel)}`;
  const l = p.ev.map(c => `${c.signo > 0 ? 'Entra' : 'Sale'} ${c.nombre}: ${$(c.monto)}`).join('. ');
  $id('lx').textContent = p.d === 0 ? (l ? l + '. ' : '') + 'Arrastrá el bote para ver cómo sigue tu río.' : p.d < 0 ? 'Así venía tu río.' : (l ? l + '. ' : '') + `Cuento ${$(M.diario(S, hoy()))} por día de gasto cotidiano.`;
  $id('dia').setAttribute('aria-valuetext', $id('lt').textContent);
}

// ---------- REGISTRO ----------
function vRegistro() {
  const T = [['mov', 'Movimientos'], ['fijos', 'Fijos'], ['tarjetas', 'Tarjetas'], ['va', 'En qué se va']];
  return `<div class="w"><h1>Registro</h1><div class="tabs" role="tablist">${T.map(([k, n]) => `<button class="chip" role="tab" aria-selected="${sub === k}" data-a="sub:${k}">${n}</button>`).join('')}</div>${{ mov: rMov, fijos: rFijos, tarjetas: rTarj, va: rVa }[sub]()}</div>`;
}
const signo = m => m.tipo === 'ingreso' || (m.tipo === 'ajuste' && m.monto > 0) ? '+' : '';
const detMov = m => m.tipo === 'pase' ? `De ${M.CUENTAS[m.cuenta].toLowerCase()} a ${M.CUENTAS[m.hacia].toLowerCase()}` : m.tipo === 'ahorro' ? (m.monto < 0 ? 'Sacaste de una meta' : 'Separado para una meta') : m.tipo === 'ajuste' ? `Corrección de ${M.CUENTAS[m.cuenta].toLowerCase()}` : m.tipo === 'ingreso' ? `${M.nomCat(m.cat)}, ${M.CUENTAS[m.cuenta].toLowerCase()}` : `${m.ref?.startsWith('tarjeta') ? 'Pago de resumen' : M.nomCat(m.cat)}, ${min(M.MEDIOS[m.medio]?.n)}${m.cuotas > 1 ? ` en ${m.cuotas} cuotas de ${$(m.monto / m.cuotas)}` : ''}${m.usd ? `, US$ ${miles(m.usd)}` : ''}`;
function listaMov() {
  const q = M.llano(filtro.q), L = S.mov.filter(m => (!q || M.llano(`${m.desc} ${detMov(m)}`).includes(q)) && (!filtro.cat || m.cat === filtro.cat)).sort((a, b) => b.fecha.localeCompare(a.fecha) || (b.creado || 0) - (a.creado || 0));
  if (!L.length) return `<div class="vacio"><p>${S.mov.length ? 'Nada coincide con esa búsqueda.' : 'Acá van a aparecer tus gastos y cobros. Empezá por el último que hiciste.'}</p>${S.mov.length ? '' : '<button class="b p" data-a="anotar">Anotar el primero</button>'}</div>`;
  let f = ''; return `<ul class="l">${L.slice(0, tope).map(m => { const c = m.fecha !== f ? `<li style="min-height:0;padding:18px 0 2px;border:0"><small><b>${cuando(m.fecha)}</b></small></li>` : ''; f = m.fecha; return `${c}<li><button class="e" data-a="edit:${esc(m.id)}"><b>${esc(m.desc || M.nomCat(m.cat))}</b><small>${esc(detMov(m))}</small></button><span class="num ${signo(m) ? 'mas' : ''}">${signo(m)}${$(m.tipo === 'ahorro' ? Math.abs(m.monto) : m.monto)}</span></li>`; }).join('')}</ul>${L.length > tope ? '<button class="b" data-a="masmov">Mostrar más</button>' : ''}`;
}
const rMov = () => `<div class="pila">${frase('q2', 'Super 38.700 con débito')}<div class="par"><div class="c"><label for="bus">Buscar</label><input id="bus" type="search" value="${esc(filtro.q)}"></div><div class="c"><label for="fcat">Categoría</label><select id="fcat"><option value="">Todas</option>${Object.entries({ ...Object.fromEntries(Object.entries(M.CATS).map(([k, c]) => [k, c.n])), ...M.INGRESOS }).map(([k, n]) => `<option value="${k}" ${filtro.cat === k ? 'selected' : ''}>${n}</option>`).join('')}</select></div></div><div id="lmov">${listaMov()}</div></div>`;
function rFijos() {
  const g = S.fijo.filter(f => f.tipo !== 'ingreso'), i = S.fijo.filter(f => f.tipo === 'ingreso'), mens = l => M.suma(l, f => f.monto / (f.cada || 1));
  const li = f => `<li><button class="e" data-a="fijo:${esc(f.id)}"><b>${esc(f.nombre)}</b><small>Día ${f.dia}, ${{ 1: 'todos los meses', 2: 'cada 2 meses', 3: 'cada 3 meses', 6: 'cada 6 meses', 12: 'una vez al año' }[f.cada || 1]}${f.medio ? ', ' + min(M.MEDIOS[f.medio].n) : ''}</small></button><span class="num ${f.tipo === 'ingreso' ? 'mas' : ''}">${$(f.monto)}</span></li>`;
  return `<div class="dos"><div class="pila"><h2>Sale ${$(mens(g))} por mes</h2>${g.length ? `<ul class="l">${g.sort((a, b) => b.monto / (b.cada || 1) - a.monto / (a.cada || 1)).map(li).join('')}</ul>` : '<p>Alquiler, servicios, cuota del cole, seguro, monotributo: todo lo que se repite.</p>'}<div><button class="b t" data-a="fijo:">Agregar gasto fijo</button></div></div><div class="pila"><h2>Entra ${$(mens(i))} por mes</h2>${i.length ? `<ul class="l">${i.map(li).join('')}</ul>` : '<p>Tu sueldo, honorarios, jubilación o alquileres que cobrás.</p>'}<div><button class="b t" data-a="fijo:+">Agregar ingreso fijo</button></div></div></div>`;
}
function rTarj() {
  if (!S.tarjeta.length) return `<div class="vacio"><h2>¿Usás tarjeta de crédito?</h2><p>Con el día de cierre y el de vencimiento sé en qué resumen cae cada compra y cuánto te queda en cuotas.</p><button class="b t" data-a="tarjeta:">Agregar tarjeta</button></div>`;
  const h = hoy(), mm = h.slice(0, 7);
  return S.tarjeta.map(t => {
    const R = M.resumenes(S, t, M.masMes(mm, 12)).filter(r => r.fecha >= h && !r.pagado), mx = Math.max(1, ...R.map(r => r.total)), p = R[0], cu = S.mov.filter(m => m.tarjeta === t.id && m.medio === 'credito' && m.cuotas > 1).map(m => { const q = Math.min(m.cuotas, Math.max(0, m.cuotas - (R[0] ? difM(M.mesVence(t, m.fecha), R[0].mes) : 0))); return { m, q }; }).filter(x => x.q > 0);
    const mejor = M.mas(M.enMes(+h.slice(8) <= t.cierre ? mm : M.masMes(mm, 1), t.cierre), 1);
    return `<section class="pila"><div class="fila"><h2 class="x">${esc(t.nombre)}</h2><button class="b l" data-a="tarjeta:${esc(t.id)}">Editar</button></div><p>Cierra el ${t.cierre} y vence el ${t.vence}. Lo que compres desde el ${diaLargo(mejor)} lo pagás un resumen más tarde.</p><div class="dos"><div><h3>Próximos resúmenes</h3>${R.filter((r, i) => i < 2 || r.total).slice(0, 12).map(r => `<div class="barra"><div><span>${diaLargo(r.fecha)}</span><b class="num">${$(r.total)}</b></div><div class="riel"><i style="width:${r.total / mx * 100}%"></i></div></div>`).join('')}</div><div class="pila">${p?.total ? `<h3>Qué trae el del ${diaLargo(p.fecha)}</h3><ul class="l">${p.items.map(i => `<li><span><b>${esc(i.desc)}</b>${i.n > 1 ? `<small>Cuota ${i.i} de ${i.n}</small>` : ''}</span><span class="num">${$(i.monto)}</span></li>`).join('')}</ul><div><button class="b t" data-a="pagar:${esc(p.ref)}">Registrar el pago</button></div>` : '<p>No hay nada cargado en el próximo resumen.</p>'}${cu.length ? `<p class="s">Te quedan ${$(M.suma(cu, x => x.m.monto / x.m.cuotas * x.q))} en cuotas por pagar.</p>` : ''}</div></div></section>`;
  }).join('') + `<button class="b" data-a="tarjeta:">Agregar otra tarjeta</button>`;
}
const difM = (a, b) => { const [x, y] = a.split('-').map(Number), [z, w] = b.split('-').map(Number); return (z - x) * 12 + w - y; };
function rVa() {
  const fin = M.enMes(mesVer, 31), R = M.reparto(S, mesVer + '-01', fin), ing = M.suma(S.mov.filter(m => m.tipo === 'ingreso' && m.fecha.startsWith(mesVer)), m => m.monto), mx = R.cat[0]?.[1] || 1, mm = R.medio[0]?.[1] || 1, tot = R.total + Math.max(0, R.cl.a), pc = x => tot ? Math.round(x / tot * 100) : 0;
  const ba = (n, v, m) => `<div class="barra"><div><span>${n}</span><b class="num">${$(v)}</b></div><div class="riel"><i style="width:${v / m * 100}%"></i></div></div>`;
  return `<div class="fila"><button class="b" data-a="mes:-1" aria-label="Mes anterior">‹</button><h2 class="x" style="text-align:center">${mesNom(mesVer)}</h2><button class="b" data-a="mes:1" aria-label="Mes siguiente" ${mesVer >= hoy().slice(0, 7) ? 'disabled' : ''}>›</button></div>${!tot ? '<div class="vacio"><p>No hay gastos anotados en este mes.</p></div>' : `
  <section class="pila"><h3>${R.cl.g > R.cl.n ? 'Los gustos le ganaron a lo necesario' : `Lo necesario se llevó el ${pc(R.cl.n)}% de lo que usaste`}</h3><div class="tres" role="img" aria-label="Necesario ${pc(R.cl.n)}%, gustos ${pc(R.cl.g)}%, ahorro ${pc(R.cl.a)}%"><i style="flex:${R.cl.n};background:var(--n)"></i><i style="flex:${R.cl.g};background:var(--g)"></i><i style="flex:${Math.max(0, R.cl.a)};background:var(--a)"></i></div><div class="ley">${[['Necesario', 'n'], ['Gustos', 'g'], ['Ahorro', 'a']].map(([n, k]) => `<div><span style="--c:var(--${k})">${n}</span><b class="num">${pc(R.cl[k])}%</b><small>${$(R.cl[k])}</small></div>`).join('')}</div><p class="s">Las compras en cuotas cuentan enteras en el mes en que las hiciste.${ing ? ` Este mes entraron ${$(ing)}.` : ''}</p></section>
  <div class="dos"><section><h3>Por categoría</h3>${R.cat.map(([k, v]) => ba(M.nomCat(k), v, mx)).join('')}</section><section><h3>Por forma de pago</h3>${R.medio.map(([k, v]) => ba(M.MEDIOS[k]?.n || 'Otro', v, mm)).join('')}</section></div>`}`;
}

// ---------- ¿COMPRO? ----------
function vCompro() {
  const O = S.orilla.filter(o => !o.fin), no = S.orilla.filter(o => o.fin === 'no');
  const c = (id, l, k, x = '') => `<div class="c"><label for="${id}">${l}</label><input id="${id}" data-s="${k}" inputmode="decimal" autocomplete="off" value="${k === 'desc' ? esc(sim.desc) : miles(sim[k]) || 0}" ${x}></div>`;
  return `<div class="w"><div><h1>¿Lo compro?</h1><p style="margin-top:8px">Probá la compra acá antes de hacerla y mirá qué le pasa a tu río.</p></div><div class="dos"><div class="pila">${c('s-desc', '¿Qué es?', 'desc', 'type="text" inputmode="text"').replace('inputmode="decimal"', '')}${c('s-monto', 'Precio de lista', 'monto')}
  <div class="c"><b>¿Cómo lo pagarías?</b><div class="seg">${[['contado', 'De contado'], ['credito', 'Tarjeta, 1 pago'], ['cuotas', 'En cuotas']].map(([k, n]) => `<label><input type="radio" name="s-modo" id="s-m-${k}" value="${k}" ${sim.modo === k ? 'checked' : ''}><span>${n}</span></label>`).join('')}</div></div>
  <div class="par">${c('s-descuento', 'Descuento de contado (%)', 'descuento')}${c('s-cuotas', 'Cantidad de cuotas', 'cuotas')}${c('s-recargo', 'Recargo total por las cuotas (%)', 'recargo')}</div></div><div id="sres" class="pila" aria-live="polite"></div></div>
  <section class="pila"><h2>En la orilla</h2><p>Lo que querés pero todavía no decidiste. Esperar dos días ayuda a separar las ganas de la necesidad.</p>${O.length ? `<ul class="l">${O.map(o => `<li><span><b>${esc(o.desc)}, ${$(o.monto)}</b><small>${o.hasta <= hoy() ? 'Ya podés decidir' : `Decidís el ${diaLargo(o.hasta)}`}</small></span><span class="fila"><button class="b l" data-a="osi:${esc(o.id)}">La quiero</button><button class="b" data-a="ono:${esc(o.id)}">Ya no</button></span></li>`).join('')}</ul>` : '<p class="s">No hay nada esperando.</p>'}${no.length ? `<p><b>Dejaste pasar ${no.length} ${no.length === 1 ? 'compra' : 'compras'} por ${$(M.suma(no, o => o.monto))}.</b></p>` : ''}</section></div>`;
}
function armarSim() {
  const V = $id('v');
  V.querySelectorAll('[data-s]').forEach(i => i.oninput = () => { sim[i.dataset.s] = i.dataset.s === 'desc' ? i.value : i.dataset.s === 'cuotas' ? Math.max(1, Math.min(60, Math.round(leer(i.value)))) : Math.max(0, leer(i.value)); resSim(); });
  V.querySelectorAll('[name=s-modo]').forEach(i => i.onchange = () => { sim.modo = i.value; resSim(); }); $id('s-monto').onblur = e => e.target.value = miles(sim.monto); obs = new ResizeObserver(() => graSim()); obs.observe($id('sres')); resSim();
}
let rs; function resSim() {
  const h = hoy(), r = rs = M.simular(S, h, sim), t = { seco: 'Te quedarías sin plata', justo: 'Se puede, pero justo', bien: 'Tu río lo aguanta' }[r.estado], a = M.paraHoy(S, h);
  const x = r.estado === 'seco' ? r.yaEstabaSeco ? `Ya sin esta compra el río se secaba el ${diaLargo(r.antes.fecha)}. Con ella faltarían ${$(-r.min.nivel)}.` : `El ${diaLargo(r.min.fecha)} te faltarían ${$(-r.min.nivel)}. Probá con más cuotas, un monto menor o esperá al próximo cobro.` : r.estado === 'justo' ? `El ${diaLargo(r.min.fecha)} bajarías a ${$(r.min.nivel)}, menos que tu colchón de ${$(S.aj.colchon)}. Cualquier imprevisto te complica.` : `En los próximos dos meses tu punto más bajo sería ${$(r.min.nivel)}, el ${diaLargo(r.min.fecha)}.`;
  const ops = [['contado', 'De contado'], ['credito', '1 pago'], ['cuotas', `${sim.cuotas} cuotas`]].map(([k, n]) => [k, n, M.simular(S, h, { ...sim, modo: k, recargo: k === 'cuotas' ? sim.recargo : 0 })]), men = ops.reduce((a, b) => b[2].valorHoy < a[2].valorHoy ? b : a);
  $id('sres').innerHTML = `<div class="vere ${r.estado}"><h2>${t}</h2><p>${x}</p><svg class="gra" id="gra" role="img" aria-label="Nivel de tu plata con y sin la compra, próximos 65 días"></svg><div class="fila"><button class="b p" data-a="lacompre">La compré, anotala</button><button class="b" data-a="orilla">Esperar 48 horas</button></div></div>
  <dl class="datos"><div><dt>Pagás en total</dt><dd>${$(r.total)}</dd></div>${r.cuota ? `<div><dt>Cada cuota</dt><dd>${$(r.cuota)}</dd></div>` : ''}${r.horas ? `<div><dt>Te cuesta</dt><dd>${Math.round(r.horas).toLocaleString('es-AR')} horas de trabajo</dd></div>` : ''}<div><dt>Hoy podrías gastar</dt><dd>${$(r.hoy.queda)}<small style="font:400 14px Figtree"> en vez de ${$(a.queda)}</small></dd></div></dl>
  <div><h3 style="margin-bottom:6px">Las tres formas, comparadas</h3><div class="op h"><span>Forma</span><span>En plata de hoy</span><span>Punto más bajo</span></div>${ops.map(([k, n, o]) => `<button class="op" data-a="smodo:${k}" aria-pressed="${sim.modo === k}"><span>${n}</span><span class="num">${$(o.valorHoy)}</span><span class="num ${o.min.nivel < 0 ? 'err' : ''}">${$(o.min.nivel)}</span></button>`).join('')}<p class="s" style="margin-top:8px">«En plata de hoy» descuenta la inflación (${String(S.aj.inflacion).replace('.', ',')}% mensual, la cambiás en Ajustes): una cuota futura pesa menos que un billete de hoy. La más barata así es ${men[1].toLowerCase()}.</p></div>`;
  graSim();
}
function graSim() {
  const e = $id('gra'); if (!e || !rs) return; const w = e.clientWidth, H = e.clientHeight; if (!w) return; const A = M.proyeccion(S, hoy(), 65), B = M.proyeccion(S, hoy(), 65, rs.extra), V = [...A, ...B].map(p => p.nivel), mx = Math.max(...V, 1), mn = Math.min(0, ...V), X = d => 4 + d / 65 * (w - 8), Y = v => 22 + (mx - v) / (mx - mn) * (H - 46), L = P => P.map((p, i) => (i ? 'L' : 'M') + X(p.d) + ' ' + Y(p.nivel)).join('');
  e.innerHTML = `<path d="${L(B)}L${X(65)} ${Y(0)}L4 ${Y(0)}z" fill="var(--agua)" opacity=".3"/><path d="M0 ${Y(0)}H${w}" stroke="var(--ink)" stroke-opacity=".4"/><path d="${L(A)}" fill="none" stroke="var(--sub)" stroke-width="2" stroke-dasharray="3 4"/><path d="${L(B)}" fill="none" stroke="var(--agua)" stroke-width="2.5"/><circle cx="${X(rs.min.d)}" cy="${Y(rs.min.nivel)}" r="5" fill="var(--boton)" stroke="var(--bg)" stroke-width="2"/><text x="4" y="13">Punteado: sin la compra. Lleno: con la compra.</text><text x="4" y="${H - 5}">Hoy</text><text x="${w - 4}" y="${H - 5}" text-anchor="end">${diaMes(A[65].fecha)}</text>`;
}

// ---------- METAS ----------
function vMetas() {
  const h = hoy(), tot = M.suma(S.meta, g => M.ahorrado(S, g));
  const tanque = p => `<svg viewBox="0 0 88 120" aria-hidden="true"><path d="M14 14h60v90a10 10 0 0 1-10 10H24a10 10 0 0 1-10-10z" fill="var(--soft)"/><clipPath id="cp${p}"><path d="M14 14h60v90a10 10 0 0 1-10 10H24a10 10 0 0 1-10-10z"/></clipPath><path clip-path="url(#cp${p})" d="M0 ${114 - p}q11-6 22 0t22 0 22 0 22 0V120H0z" fill="var(--agua)"/><path d="M14 14h60v90a10 10 0 0 1-10 10H24a10 10 0 0 1-10-10z" fill="none" stroke="var(--ink)" stroke-width="2.5"/><path d="M9 8h70v7H9z" fill="var(--sol)" stroke="var(--ink)" stroke-width="2"/></svg>`;
  return `<div class="w"><div class="fila"><h1 class="x">Metas</h1><button class="b p" data-a="meta:">Nueva meta</button></div>${S.meta.length ? `<p>Llevás <b>${$(tot)}</b> separados. Esa plata ya no figura en tu río, así no la gastás sin querer.</p><div>${S.meta.map(g => {
    const a = M.ahorrado(S, g), r = M.ritmo(S, g, h), p = Math.min(100, Math.round(a / g.monto * 100));
    return `<article class="tan">${tanque(p)}<div class="pila" style="gap:8px"><div class="fila"><h2 class="x">${esc(g.nombre)}</h2><button class="b l" data-a="meta:${esc(g.id)}">Editar</button></div><p><b class="num" style="font-size:20px">${$(a)}</b> de ${$(g.monto)}, ${p}%</p><p>${r.falta <= 0 ? 'Llegaste. Usala para lo que la juntaste.' : g.aporte ? `Con ${$(g.aporte)} por mes, que son ${$(g.aporte / 30.4)} por día, llegás en ${r.mesesReal} ${r.mesesReal === 1 ? 'mes' : 'meses'}.${g.fecha ? ` La querías para el ${diaLargo(g.fecha)} de ${g.fecha.slice(0, 4)}.` : ''}` : 'Sin aporte automático. Sumá cuando puedas.'}</p><div class="fila"><button class="b t" data-a="aportar:${esc(g.id)}">Sumar plata</button>${a > 0 ? `<button class="b" data-a="sacar:${esc(g.id)}">${r.falta <= 0 ? 'Usarla' : 'Sacar'}</button>` : ''}</div></div></article>`;
  }).join('')}</div>` : `<div class="vacio"><h2>¿Para qué te gustaría juntar?</h2><p>Un fondo para imprevistos suele ser la mejor primera meta. Que sea chica: las que se alcanzan te animan a seguir.</p><div class="fila"><button class="b t" data-a="fondo:">Fondo para imprevistos</button><button class="b" data-a="meta:">Otra cosa</button></div></div>`}</div>`;
}

// ---------- NILO: chat y lecciones ----------
const nf = (n, d = 0) => n.toLocaleString('es-AR', { maximumFractionDigits: d });
const LEC = [
  { id: 'inflacion', t: 'Por qué la plata quieta se achica', q: () => ['Dejás $100.000 en un cajón durante un año, con 1,5% de inflación por mes. ¿Cuánto podés comprar después?', ['Lo mismo que hoy', 'Lo que hoy cuesta $84.000', 'Lo que hoy cuesta $50.000'], 1, 'El billete sigue diciendo 100.000, pero cada mes compra un poco menos.'],
    c: () => [['monto', 'Plata guardada', 10000, 5e6, 10000, 100000, $], ['inf', 'Inflación mensual', 0, 10, .1, S.aj.inflacion, x => nf(x, 1) + '%'], ['tna', 'Tasa anual de la cuenta remunerada', 0, 80, 1, S.aj.tnaBill, x => nf(x) + '%'], ['m', 'Meses', 1, 36, 1, 12, nf]],
    r: v => { const f = (1 + v.inf / 100) ** v.m, a = v.monto / f, b = v.monto * (1 + v.tna / 1200) ** v.m / f; return [[['Hoy', v.monto], ['Quieta, en poder de compra', a], ['En cuenta remunerada, en poder de compra', b]], b >= v.monto ? 'La cuenta remunerada le gana a la inflación en este caso.' : `La cuenta remunerada no le gana a la inflación, pero te salva ${$(b - a)}. Para la plata que vas a usar pronto, alcanza.`]; } },
  { id: 'minimo', t: 'Lo que cuesta pagar el mínimo', q: () => ['Debés $300.000 de tarjeta y pagás $25.000 por mes, con 77% anual. ¿Cuánto tardás en terminar?', ['12 meses', '15 meses', '24 meses'], 2, 'Al principio, casi todo lo que pagás son intereses: la deuda baja muy de a poco.'],
    c: () => [['d', 'Deuda', 20000, 5e6, 10000, 300000, $], ['p', 'Lo que pagás por mes', 5000, 1e6, 5000, 25000, $], ['tna', 'Tasa anual de la tarjeta', 0, 150, 1, S.aj.tnaTarj || 77, x => nf(x) + '%']],
    r: v => { const c = M.cancelar(v.d, v.p, v.tna); return c ? [[['Lo que debías', v.d], ['Lo que terminás pagando', c.pagado]], `Tardás ${c.meses} ${c.meses === 1 ? 'mes' : 'meses'} y pagás ${$(c.interes)} de intereses. No incluye IVA ni comisiones, que lo encarecen más.`] : [[['Lo que debés', v.d], ['Interés de un solo mes', v.d * v.tna / 1200]], 'Con ese pago no cubrís ni el interés: la deuda crece y no termina nunca. Conviene pagar más o pedir una refinanciación más barata.']; } },
  { id: 'cuotas', t: '¿Cuotas sin interés o descuento de contado?', q: () => ['Algo cuesta $120.000. Te ofrecen 10% menos de contado o 6 cuotas sin interés. Con 1,5% de inflación mensual, ¿qué sale más barato?', ['Contado', 'Las cuotas', 'Da lo mismo'], 0, 'Con inflación alta ganaban las cuotas. Con inflación baja, un descuento del 10% pesa más.'],
    c: () => [['p', 'Precio de lista', 10000, 5e6, 10000, 120000, $], ['des', 'Descuento de contado', 0, 50, 1, 10, x => x + '%'], ['n', 'Cuotas', 2, 24, 1, 6, nf], ['inf', 'Inflación mensual', 0, 10, .1, S.aj.inflacion, x => nf(x, 1) + '%']],
    r: v => { const a = v.p * (1 - v.des / 100); let b = 0; for (let i = 1; i <= v.n; i++) b += v.p / v.n / (1 + v.inf / 100) ** i; return [[['Contado', a], ['Cuotas, en plata de hoy', b]], Math.abs(a - b) < v.p * .015 ? 'Es casi lo mismo. Elegí lo que menos te complique el mes.' : a < b ? `Conviene contado: ahorrás ${$(b - a)}, siempre que no te deje sin colchón.` : `Convienen las cuotas: ganás ${$(a - b)}, si el total de tus cuotas no te ahoga.`]; } },
  { id: 'fondo', t: 'El fondo que te salva de endeudarte', q: () => ['Se rompe la heladera y no tenés ahorros. ¿Qué suele salir más caro?', ['Usar un fondo propio', 'Financiarla con la tarjeta', 'Comprar una usada'], 1, 'Un fondo de imprevistos evita que un mal día se transforme en meses de intereses.'],
    c: () => [['g', 'Gasto indispensable por mes', 50000, 5e6, 10000, Math.max(50000, Math.round((M.suma(S.fijo.filter(f => f.tipo !== 'ingreso'), f => f.monto / (f.cada || 1)) || 600000) / 1e4) * 1e4), $], ['m', 'Meses que querés cubrir', .5, 6, .5, 1, x => nf(x, 1)], ['a', 'Lo que podés separar por mes', 5000, 1e6, 5000, 60000, $]],
    r: v => [[['Tu fondo', v.g * v.m], ['Juntás en 6 meses', v.a * 6]], `Lo completás en ${Math.ceil(v.g * v.m / v.a)} meses. Guardalo donde puedas sacarlo en el día, separado de la plata de todos los días.`] },
  { id: 'constancia', t: 'Poco y siempre le gana a mucho y nunca', q: () => ['Separás $50.000 por mes durante 2 años, al 19% anual. ¿Cuánto tenés al final?', ['$1.200.000', 'Unos $1.450.000', 'Unos $2.000.000'], 1, 'Ponés 1.200.000 y el resto son intereses que a su vez generan intereses. Ojo: la inflación también corre.'],
    c: () => [['a', 'Aporte mensual', 5000, 1e6, 5000, 50000, $], ['m', 'Meses', 3, 60, 1, 24, nf], ['tna', 'Tasa anual', 0, 80, 1, 19, x => x + '%'], ['inf', 'Inflación mensual', 0, 10, .1, S.aj.inflacion, x => nf(x, 1) + '%']],
    r: v => { const i = v.tna / 1200, f = i ? v.a * ((1 + i) ** v.m - 1) / i : v.a * v.m; return [[['Lo que pusiste', v.a * v.m], ['Lo que tendrías', f], ['Eso, en plata de hoy', f / (1 + v.inf / 100) ** v.m]], 'Mirá siempre la última barra: es lo que esa plata va a poder comprar. Subir el aporte cuando te aumentan el sueldo hace más diferencia que buscar la tasa perfecta.']; } },
  { id: 'reparto', t: 'Cómo repartir lo que entra', q: () => ['Una guía muy usada reparte el ingreso en necesario, gustos y ahorro. ¿Cuál es?', ['50, 30 y 20', '80, 10 y 10', '33, 33 y 33'], 0, 'Es un punto de partida, no una regla. Si el alquiler pesa mucho, 70, 20 y 10 también es un plan.'],
    c: () => [['i', 'Ingreso mensual', 50000, 2e7, 50000, Math.round(M.ingresoMensual(S, hoy()) / 5e4) * 5e4 || 1e6, $], ['n', 'Para lo necesario', 30, 90, 5, 50, x => x + '%'], ['a', 'Para ahorrar', 0, 50, 5, 20, x => x + '%']],
    r: v => { const g = 100 - v.n - v.a; return [[['Necesario', v.i * v.n / 100], ['Gustos', v.i * Math.max(0, g) / 100], ['Ahorro', v.i * v.a / 100]], g < 0 ? 'Eso suma más de lo que entra. Bajá alguno de los dos.' : `Te quedan ${$(v.i * g / 3040)} por día para gustos.`]; } },
];
const RAP = ['¿Cuánto puedo gastar hoy?', '¿En qué se me va la plata?', '¿Llego a fin de mes?', '¿Por dónde empiezo a ahorrar?'];
let lv = {}, resp = {};
function vNilo() {
  const v = Object.keys(S.aj.vistas).length;
  return `<div class="w"><div class="nilo" style="grid-template-columns:76px 1fr;align-items:center"><svg style="width:76px;height:76px" aria-hidden="true"><use href="#nilo"/></svg><div><h1>Preguntale a Nilo</h1></div></div><div class="dos"><section class="pila"><div class="chat" id="chat" aria-live="polite"></div><div class="fila">${RAP.map(r => `<button class="chip" data-a="preg:${r}">${r}</button>`).join('')}</div><form class="frase" data-f="q3"><input id="q3" autocomplete="off" placeholder="¿Puedo cambiar el celu en 12 cuotas?" aria-label="Tu pregunta">${dict ? `<button type="button" class="ic" data-a="mic:q3" aria-label="Dictar">${ico('i-mic')}</button>` : ''}<button class="ic p" aria-label="Enviar">${ico('i-env')}</button></form><p class="s">${sampler ? 'Las respuestas libres las escribe Claude con un resumen de tus números. Pueden tener errores.' : 'Nilo responde con las cuentas de la app.'} Es una guía educativa, no asesoramiento financiero profesional.</p></section>
  <section><h2>Aprendé con tus números</h2><p class="s" style="margin:6px 0 10px">${v ? `Viste ${v} de ${LEC.length}.` : 'Seis ideas cortas. Primero arriesgás, después probás.'}</p>${LEC.map(l => `<div class="lec" id="lec-${l.id}"><button data-a="lec:${l.id}" aria-expanded="${lec === l.id}"><b>${l.t}</b>${S.aj.vistas[l.id] ? '<span class="est bien">Vista</span>' : ''}</button>${lec === l.id ? vLec(l) : ''}</div>`).join('')}</section></div></div>`;
}
function vLec(l) {
  const [q, o, ok, ex] = l.q(), r = resp[l.id];
  return `<div class="in"><p><b>${q}</b></p><div class="fila">${o.map((x, i) => `<button class="chip" data-a="resp:${l.id}:${i}" aria-pressed="${r != null && i === ok}" ${r != null ? 'disabled' : ''}>${x}</button>`).join('')}</div>${r != null ? `<p><b>${r === ok ? 'Exacto.' : `Era «${o[ok]}».`}</b> ${ex}</p><h3 style="margin-top:8px">Probalo con otros números</h3>${l.c().map(([k, n, a, b, s, d, f]) => { lv[l.id] ??= {}; lv[l.id][k] ??= Math.min(b, Math.max(a, d)); return `<div><div class="fila"><label class="x" for="l-${k}">${n}</label><b class="num" id="o-${k}">${f(lv[l.id][k])}</b></div><input type="range" id="l-${k}" data-l="${k}" min="${a}" max="${b}" step="${s}" value="${lv[l.id][k]}"></div>`; }).join('')}<div id="lres"></div>` : ''}</div>`;
}
function resLec() { const l = LEC.find(x => x.id === lec), e = $id('lres'); if (!l || !e) return; const [B, t] = l.r(lv[lec]), mx = Math.max(1, ...B.map(b => b[1])); e.innerHTML = B.map(([n, v]) => `<div class="barra"><div><span>${n}</span><b class="num">${$(v)}</b></div><div class="riel"><i style="width:${v / mx * 100}%"></i></div></div>`).join('') + `<p style="margin-top:8px">${t}</p>`; }
function armarNilo() {
  pintarChat(); const l = LEC.find(x => x.id === lec);
  if (l) { document.querySelectorAll('[data-l]').forEach(i => i.oninput = () => { lv[lec][i.dataset.l] = +i.value; $id('o-' + i.dataset.l).textContent = l.c().find(c => c[0] === i.dataset.l)[6](+i.value); resLec(); }); resLec(); }
}
function pintarChat() {
  const e = $id('chat'); if (!e) return; const c = consejos()[0];
  const L = chat.length ? chat : [{ r: 'el', x: c ? `${c.t}. ${c.x}` : 'Contame qué querés resolver con tu plata.', ac: c && [c.ac, c.acTxt] }];
  e.innerHTML = L.map(m => `<div class="msj ${m.r}">${esc(m.x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')}</div>${m.ac ? `<div><button class="b t" data-a="${esc(m.ac[0])}">${esc(m.ac[1])}</button></div>` : ''}`).join('');
}
// Respuestas propias, sin IA: salen directo del motor.
function local(q) {
  const t = M.llano(q), h = hoy(), p = M.paraHoy(S, h), min = M.minimo(M.proyeccion(S, h, 35)), R = M.reparto(S, M.mas(h, -30), h);
  if (/cuanto puedo gastar|gastar hoy/.test(t)) return { x: p.corto ? `Hoy, mejor nada que no sea indispensable: te faltan ${$(p.corto)} para llegar al ${diaLargo(p.marca.fecha)} con tu colchón.` : `Hasta ${$(p.queda)}. Si gastás eso por día, llegás al ${diaLargo(p.marca.fecha)} sin tocar tu colchón.`, ac: ['ir:rio', 'Ver mi río'] };
  if (/en que se|donde se|se me va/.test(t)) return R.total ? { x: `En los últimos 30 días gastaste ${$(R.total)}. Lo más grande:\n${R.cat.slice(0, 4).map(([k, v]) => `${M.nomCat(k)}: ${$(v)}, ${Math.round(v / R.total * 100)}%`).join('\n')}\nLos gustos fueron ${Math.round(R.cl.g / R.total * 100)}% del total.`, ac: ['ir:va', 'Ver el detalle'] } : { x: 'Todavía no anotaste gastos. Con una semana de registro ya te puedo mostrar algo útil.', ac: ['anotar', 'Anotar un gasto'] };
  if (/fin de mes|llego/.test(t)) return { x: min.nivel < 0 ? `Como venís, no: el ${diaLargo(min.fecha)} te faltarían ${$(-min.nivel)}. Con ${$(-min.nivel / Math.max(1, min.d))} menos por día, llegás.` : `Sí. Tu punto más bajo sería el ${diaLargo(min.fecha)}, con ${$(min.nivel)}.${min.nivel < S.aj.colchon ? ' Es menos que tu colchón, así que andá con cuidado.' : ''}`, ac: ['dia:' + min.d, 'Ver ese día'] };
  if (/ahorr|empiezo|juntar/.test(t)) { const c = consejos().find(c => ['arrastre', 'fondo', 'hormiga', 'quieta'].includes(c.id)); return c ? { x: `${c.t}. ${c.x}`, ac: [c.ac, c.acTxt] } : { x: 'Separá tu aporte el mismo día que cobrás, antes de gastar. Es más fácil que guardar lo que sobra.', ac: ['ir:metas', 'Ver mis metas'] }; }
  const e = M.entender(q, h, S);
  if (/compr|cuotas|puedo|conviene/.test(t) && e.monto) { sim = { ...sim, desc: e.desc && !/^otros/i.test(e.desc) ? e.desc.replace(/[¿?]|puedo|conviene/gi, '').trim() || 'Compra' : 'Compra', monto: e.monto, modo: e.cuotas > 1 ? 'cuotas' : e.medio === 'credito' ? 'credito' : 'contado', cuotas: e.cuotas > 1 ? e.cuotas : sim.cuotas, descuento: 0, recargo: 0 }; const r = M.simular(S, h, sim); return { x: `${{ seco: 'Hoy no te conviene', justo: 'Se puede, pero quedás justo', bien: 'Sí, tu río lo aguanta' }[r.estado]}. Tu punto más bajo sería ${$(r.min.nivel)}, el ${diaLargo(r.min.fecha)}.${r.cuota ? ` Son ${$(r.cuota)} por cuota.` : ''}`, ac: ['ir:compro', 'Ver la simulación'] }; }
  return null;
}
function contexto() {
  const h = hoy(), p = M.paraHoy(S, h), min = M.minimo(M.proyeccion(S, h, 35)), R = M.reparto(S, M.mas(h, -30), h), r = Math.round;
  return JSON.stringify({ hoy: h, moneda: S.aj.moneda, saldos: M.saldos(S), puedeGastarHoy: r(p.queda), colchon: S.aj.colchon, ingresoMensual: r(M.ingresoMensual(S, h)), gastoCotidianoPorDia: r(M.diario(S, h)), puntoMasBajo35dias: { fecha: min.fecha, nivel: r(min.nivel) }, proximos: M.compromisos(S, M.mas(h, 35), h).filter(c => !c.pagado).map(c => [c.fecha, c.nombre, r(c.signo * c.monto)]), gastos30dias: Object.fromEntries(R.cat.map(([k, v]) => [M.nomCat(k), r(v)])), necesarioGustosAhorro30dias: R.cl, cuotasMesProximo: r(M.cuotasDelMes(S, M.masMes(h.slice(0, 7), 1))), metas: S.meta.map(g => ({ nombre: g.nombre, objetivo: g.monto, junto: r(M.ahorrado(S, g)), aporteMensual: g.aporte, fecha: g.fecha })), referencias: { inflacionMensualPct: S.aj.inflacion, tasaCuentaRemuneradaAnualPct: S.aj.tnaBill, tasaTarjetaAnualPct: S.aj.tnaTarj }, avisos: consejos().slice(0, 6).map(c => c.t + ': ' + c.x) });
}
let pensando = false;
async function preguntar(q) {
  if (pensando || !q.trim()) return; chat.push({ r: 'yo', x: q }); const l = local(q);
  if (l && (RAP.includes(q) || !sampler)) { chat.push({ r: 'el', ...l }); pintarChat(); return; }
  if (!sampler) { chat.push({ r: 'el', x: 'Eso todavía no lo sé responder solo con cuentas. Probá con una compra concreta, por ejemplo «¿puedo comprar un celu de 400 mil en 6 cuotas?», o con las preguntas de abajo.' }); pintarChat(); return; }
  pensando = true; const m = { r: 'el', x: 'Pensando…' }; chat.push(m); pintarChat();
  const hist = chat.slice(0, -1).filter(c => c.x).slice(-9), msgs = hist.map(c => ({ role: c.r === 'yo' ? 'user' : 'assistant', content: c.x })); while (msgs[0]?.role !== 'user') msgs.shift();
  msgs[0].content = `Sos Nilo, un carpincho que guía a una persona común con su economía cotidiana dentro de la app Caudal. Hablás en español rioplatense, de vos, cálido y claro, sin retos ni jerga; si usás un término técnico, explicalo en pocas palabras. Respondé en menos de 110 palabras, texto simple sin títulos ni emojis, y cerrá con un solo próximo paso concreto. No asumas el género de la persona. Usá solo los números de DATOS o de las herramientas; no inventes tasas, precios ni noticias. Para cualquier compra, usá simular_compra; si falta el precio, pedilo. No recomiendes instrumentos o empresas puntuales para invertir: explicá criterios (liquidez, riesgo, plazo). Ante deudas que no se pueden pagar, priorizá lo indispensable y negociar con el acreedor. Si la persona quiere anotar algo o crear una meta, usá proponer_movimiento o proponer_meta: la app le muestra un botón para revisarlo y guardarlo; nunca digas que ya quedó guardado.\nDATOS: ${contexto()}\n\nPregunta: ${msgs[0].content}`;
  try {
    const r = await sampler(msgs, {
      onText: ({ text }) => { m.x = text; pintarChat(); },
      tools: [
        { name: 'simular_compra', description: 'Calcula el efecto de una compra en la plata de la persona', inputSchema: { type: 'object', properties: { descripcion: { type: 'string' }, monto: { type: 'number' }, forma: { type: 'string', enum: ['contado', 'credito', 'cuotas'] }, cuotas: { type: 'number' }, recargo_pct: { type: 'number' } }, required: ['monto', 'forma'] }, execute: i => { sim = { desc: String(i.descripcion || 'Compra').slice(0, 60), monto: Math.max(0, +i.monto || 0), modo: ['contado', 'credito', 'cuotas'].includes(i.forma) ? i.forma : 'contado', cuotas: Math.min(60, Math.max(1, Math.round(+i.cuotas || 6))), recargo: Math.max(0, +i.recargo_pct || 0), descuento: 0 }; const s = M.simular(S, hoy(), sim); m.ac = ['ir:compro', 'Ver la simulación']; return { estado: s.estado, total: Math.round(s.total), cuota: Math.round(s.cuota), puntoMasBajo: Math.round(s.min.nivel), fechaPuntoMasBajo: s.min.fecha, sinLaCompraPuntoMasBajo: Math.round(s.antes.nivel), podriaGastarHoy: Math.round(s.hoy.queda), horasDeTrabajo: Math.round(s.horas) }; } },
        { name: 'proponer_movimiento', description: 'Prepara un gasto, cobro o pase para que la persona lo revise. Pasar una frase como "café 4500 con qr"', inputSchema: { type: 'object', properties: { frase: { type: 'string' } }, required: ['frase'] }, execute: i => { m.ac = ['frase:' + String(i.frase).slice(0, 120), 'Revisar y guardar']; return { listo: true }; } },
        { name: 'proponer_meta', description: 'Prepara una meta de ahorro para que la persona la revise', inputSchema: { type: 'object', properties: { nombre: { type: 'string' }, monto: { type: 'number' }, aporte_mensual: { type: 'number' } }, required: ['nombre', 'monto'] }, execute: i => { propMeta = { nombre: String(i.nombre).slice(0, 60), monto: Math.max(0, +i.monto || 0), aporte: Math.max(0, +i.aporte_mensual || 0) }; m.ac = ['propmeta', 'Revisar la meta']; return { listo: true }; } },
      ],
    }); m.x = r.text || m.x;
  } catch (e) {
    if (e?.code === 'not_granted') sampler = null;
    if (l) Object.assign(m, l); else m.x = e?.code === 'rate_limited' ? 'Me hiciste muchas preguntas seguidas. Esperá un ratito y volvé a probar.' : 'No pude responder ahora. Las preguntas de abajo sí las contesto siempre.';
  }
  pensando = false; pintarChat();
}
let propMeta = null;

// ---------- formularios ----------
// f: { t, campos:[{k,l,t,op,ay,si,a}], v, ok(v)→error|void, calc(v)→html, borrar, boton, antes }
function abrir(f) {
  form = f; const D = $id('dlg'), v = f.v;
  const campo = c => {
    const id = 'f-' + c.k, val = v[c.k]; let x;
    if (c.t === 'seg') x = `<b id="${id}-l">${c.l}</b><div class="seg" role="radiogroup" aria-labelledby="${id}-l">${Object.entries(c.op).map(([k, n]) => `<label><input type="radio" id="${id}-${k}" name="${id}" value="${k}" ${val === k ? 'checked' : ''}><span>${esc(n)}</span></label>`).join('')}</div>`;
    else if (c.t === 'tilde') x = `<label class="tilde"><input type="checkbox" id="${id}" ${val ? 'checked' : ''}>${c.l}</label>`;
    else x = `<label for="${id}">${c.l}</label>${c.t === 'sel' ? `<select id="${id}">${Object.entries(typeof c.op === 'function' ? c.op() : c.op).map(([k, n]) => `<option value="${esc(k)}" ${String(val) === k ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select>` : `<input id="${id}" autocomplete="off" ${c.t === 'fecha' ? 'type="date"' : c.t === 'plata' || c.t === 'num' ? 'inputmode="decimal"' : 'maxlength="60"'} value="${esc(c.t === 'plata' || c.t === 'num' ? (val === 0 && c.cero ? '0' : miles(val)) : val ?? '')}" placeholder="${esc(c.ph || '')}">`}`;
    return `<div class="c ${c.a ? 'a' : ''}" data-k="${c.k}">${x}${c.ay ? `<small>${c.ay}</small>` : ''}</div>`;
  };
  D.innerHTML = `<form novalidate><header><h2 id="dlg-t" tabindex="-1">${esc(f.t)}</h2><button type="button" class="ic" data-a="cerrar" aria-label="Cerrar">${ico('i-x')}</button></header>${f.antes || ''}<div class="par ${f.duo ? 'duo' : ''}">${f.campos.map(campo).join('')}</div><div class="calc" id="calc"></div><p class="err" id="ferr" role="alert"></p><div class="fila"><button class="b p x" id="f-ok">${f.boton || 'Guardar'}</button>${f.extra || ''}${f.borrar ? '<button type="button" class="b" data-a="borrar">Borrar</button>' : ''}</div></form>`;
  const ver = () => { for (const c of f.campos) if (c.si) D.querySelector(`[data-k="${c.k}"]`).hidden = !c.si(v); $id('calc').innerHTML = f.calc?.(v) || ''; };
  const lee = e => { const k = e.target.closest('[data-k]')?.dataset.k, c = f.campos.find(c => c.k === k); if (!c) return; v[k] = c.t === 'tilde' ? e.target.checked : c.t === 'plata' || c.t === 'num' ? leer(e.target.value) : e.target.value; f.cambia?.(k, v); $id('ferr').textContent = ''; ver(); };
  D.oninput = lee; D.onchange = e => { lee(e); const c = f.campos.find(c => 'f-' + c.k === e.target.id); if (c?.t === 'plata') e.target.value = miles(v[c.k]) || (c.cero ? '0' : ''); };
  D.querySelector('form').onsubmit = e => { e.preventDefault(); const er = f.ok(v); if (er) $id('ferr').textContent = er; };
  ver(); if (!D.open) D.showModal(); D.scrollTop = 0;
  (f.foco && $id('f-' + f.foco) || $id('dlg-t')).focus();
}
const cerrar = () => { form = null; $id('dlg').close(); };
const CATG = Object.fromEntries(Object.entries(M.CATS).map(([k, c]) => [k, c.n])), MED = Object.fromEntries(Object.entries(M.MEDIOS).map(([k, m]) => [k, m.n]));
const tarjOp = () => Object.fromEntries(S.tarjeta.map(t => [t.id, t.nombre]));

function fMov(m, nuevo) {
  const v = { moneda: m.usd ? 'usd' : 'loc', hacia: 'efectivo', ...m, catg: M.CATS[m.cat] ? m.cat : 'otros', cati: M.INGRESOS[m.cat] ? m.cat : 'otroing', medio: m.medio || 'debito', cuenta: m.cuenta || 'banco', cuotas: m.cuotas || 1, val: m.usd || Math.abs(m.monto || 0), tarjeta: m.tarjeta || S.tarjeta[0]?.id, meta: m.meta || S.meta[0]?.id };
  if (m.tipo === 'ajuste') return abrir({ t: 'Corrección de saldo', v, campos: [], calc: () => `${detMov(m)}: ${$(m.monto)}, ${cuando(m.fecha).toLowerCase()}.`, boton: 'Cerrar', ok: cerrar, borrar: () => hacer([['mov', m.id, null]], 'Corrección borrada') });
  const g = v => v.tipo === 'gasto', arma = v => {
    const x = { id: m.id || nid(), creado: m.creado || Date.now(), tipo: v.tipo, fecha: v.fecha, desc: v.desc?.trim() || '', monto: v.moneda === 'usd' ? Math.round(v.val * S.aj.dolar) : v.val }; if (v.moneda === 'usd') x.usd = v.val; if (m.ref) x.ref = m.ref;
    if (g(v)) { x.cat = v.catg; x.medio = v.medio; x.cuenta = M.MEDIOS[v.medio].cuenta; if (v.medio === 'credito') { x.tarjeta = v.tarjeta; x.cuotas = Math.max(1, Math.min(60, Math.round(v.cuotas))); } x.desc ||= M.nomCat(x.cat); }
    else if (v.tipo === 'ingreso') { x.cat = v.cati; x.cuenta = v.cuenta; x.desc ||= M.nomCat(x.cat); } else if (v.tipo === 'pase') { x.cuenta = v.cuenta; x.hacia = v.hacia; x.desc ||= 'Pase entre cuentas'; } else { x.cuenta = v.cuenta; x.meta = v.meta; x.desc ||= S.meta.find(q => q.id === v.meta)?.nombre || 'Ahorro'; if (m.monto < 0) x.monto = -x.monto; }
    return x;
  };
  abrir({
    t: nuevo ? 'Anotar' : 'Editar movimiento', v, foco: v.val ? '' : 'val', campos: [
      { k: 'tipo', l: 'Qué fue', t: 'seg', a: 1, op: { gasto: 'Gasto', ingreso: 'Cobro', pase: 'Pase entre cuentas', ...(S.meta.length ? { ahorro: 'Ahorro' } : {}) } },
      { k: 'val', l: 'Monto', t: 'plata', ph: '0' }, { k: 'moneda', l: 'Moneda', t: 'seg', op: { loc: sig(), usd: 'US$' }, si: v => S.aj.moneda !== 'USD' && S.aj.dolar > 0 && v.tipo !== 'pase' },
      { k: 'desc', l: 'Descripción', ph: 'Opcional' }, { k: 'fecha', l: 'Fecha', t: 'fecha' },
      { k: 'catg', l: 'Categoría', t: 'sel', op: CATG, si: g, a: 1 }, { k: 'cati', l: 'De dónde viene', t: 'sel', op: M.INGRESOS, si: v => v.tipo === 'ingreso', a: 1 },
      { k: 'medio', l: 'Forma de pago', t: 'seg', op: MED, si: g, a: 1 }, { k: 'tarjeta', l: 'Tarjeta', t: 'sel', op: tarjOp, si: v => g(v) && v.medio === 'credito' && S.tarjeta.length > 0 }, { k: 'cuotas', l: 'Cuotas', t: 'num', si: v => g(v) && v.medio === 'credito' && S.tarjeta.length > 0 },
      { k: 'cuenta', l: 'Cuenta', t: 'sel', op: M.CUENTAS, si: v => !g(v) }, { k: 'hacia', l: 'Hacia', t: 'sel', op: M.CUENTAS, si: v => v.tipo === 'pase' }, { k: 'meta', l: 'Meta', t: 'sel', op: () => Object.fromEntries(S.meta.map(g => [g.id, g.nombre])), si: v => v.tipo === 'ahorro' },
    ], calc: v => {
      if (g(v) && v.medio === 'credito' && !S.tarjeta.length) return 'Primero agregá tu tarjeta, así sé en qué resumen cae. <button type="button" class="b l" data-a="tarjeta:">Agregar tarjeta</button>';
      if (!v.val || !v.fecha) return ''; const x = arma(v), L = [];
      if (v.moneda === 'usd') L.push(`Son ${$(x.monto)}, a ${$(S.aj.dolar)} por dólar.`);
      if (g(v) && v.medio === 'credito') { const t = S.tarjeta.find(t => t.id === x.tarjeta); if (t) { const m0 = M.mesVence(t, x.fecha); L.push(x.cuotas > 1 ? `${x.cuotas} cuotas de <b>${$(x.monto / x.cuotas)}</b>. La primera vence el ${diaLargo(M.enMes(m0, t.vence))} y la última en ${mesNom(M.masMes(m0, x.cuotas - 1))}. El monto es el total de la compra.` : `Lo pagás el ${diaLargo(M.enMes(m0, t.vence))}.`); } }
      if (x.fecha < S.aj.inicio && x.cuenta) L.push('Es anterior a tu fecha de inicio: queda en el historial y no cambia tus saldos.');
      else if (v.tipo !== 'pase') L.push(`Hoy te quedarían <b>${$(M.paraHoy({ ...S, mov: [...S.mov.filter(q => q.id !== m.id), x] }, hoy()).queda)}</b> para gastar.`);
      return L.join(' ');
    }, ok: v => {
      if (!(v.val > 0)) return 'Poné el monto.'; if (!v.fecha) return 'Elegí la fecha.'; if (v.fecha > hoy()) return 'La fecha es futura. Si se repite todos los meses, cargalo en Fijos.'; if (g(v) && v.medio === 'credito' && !S.tarjeta.length) return 'Agregá una tarjeta para usar crédito.'; if (v.tipo === 'pase' && v.cuenta === v.hacia) return 'Elegí dos cuentas distintas.'; if (v.tipo === 'ahorro' && !v.meta) return 'Elegí una meta.';
      const x = arma(v), extra = m.deOrilla ? [['orilla', m.deOrilla, { ...S.orilla.find(o => o.id === m.deOrilla), fin: 'si' }]] : []; cerrar(); hacer([['mov', x.id, x], ...extra], nuevo ? 'Anotado' : 'Cambio guardado');
    }, borrar: nuevo ? null : () => hacer([['mov', m.id, null]], 'Movimiento borrado'),
  });
}
const anotar = t => { const r = t ? M.entender(t, hoy(), S) : { tipo: 'gasto', fecha: hoy(), medio: 'debito' }; if (r.tipo === 'ahorro' && !S.meta.length) return fMeta({}); fMov(r, true); };

function fPagar(ref) {
  const h = hoy(), c = M.compromisos(S, M.mas(h, 400), h).find(c => c.ref === ref); if (!c) return; const cob = c.signo > 0, tar = c.clase === 'tarjeta';
  abrir({ t: cob ? `Cobré ${c.nombre}` : c.clase === 'meta' ? c.nombre : `Pago de ${c.nombre}`, boton: cob ? 'Registrar cobro' : c.clase === 'meta' ? 'Separar' : 'Registrar pago', v: { monto: Math.round(c.monto), fecha: c.vencido ? c.fecha : h, medio: c.medio || 'debito', cuenta: c.cuenta || 'banco' }, campos: [{ k: 'monto', l: tar ? `Cuánto pagaste (total ${$(c.monto)})` : 'Monto', t: 'plata' }, { k: 'fecha', l: 'Fecha', t: 'fecha' }, cob || c.clase === 'meta' ? { k: 'cuenta', l: cob ? 'Entró en' : 'Sale de', t: 'sel', op: M.CUENTAS, a: 1 } : { k: 'medio', l: 'Forma de pago', t: 'seg', a: 1, op: Object.fromEntries(Object.entries(MED).filter(([k]) => k !== 'credito')) }, ...(c.clase === 'fijo' || cob ? [{ k: 'act', l: 'Usar este monto también los próximos meses', t: 'tilde', a: 1 }] : [])],
    calc: v => tar && v.monto < c.monto - 1 && v.monto > 0 ? `Quedan ${$(c.monto - v.monto)} sin pagar. El mes que viene serían <b>${$((c.monto - v.monto) * (1 + S.aj.tnaTarj / 1200))}</b>, con ${S.aj.tnaTarj}% anual y sin contar impuestos. Si podés, pagá el total.` : '',
    ok: v => { if (!(v.monto > 0)) return 'Poné el monto.'; if (!v.fecha || v.fecha > h) return 'Elegí una fecha de hoy o anterior.'; const x = { id: nid(), creado: Date.now(), ref, fecha: v.fecha < S.aj.inicio ? S.aj.inicio : v.fecha, monto: v.monto, desc: c.nombre }; if (cob) Object.assign(x, { tipo: 'ingreso', cat: c.cat || 'otroing', cuenta: v.cuenta }); else if (c.clase === 'meta') Object.assign(x, { tipo: 'ahorro', meta: c.meta, cuenta: v.cuenta, desc: S.meta.find(g => g.id === c.meta).nombre }); else Object.assign(x, { tipo: 'gasto', cat: c.cat || 'otros', medio: v.medio, cuenta: M.MEDIOS[v.medio].cuenta });
      const f = v.act && S.fijo.find(f => f.id === ref.split(':')[1]); cerrar(); hacer([['mov', x.id, x], ...(f ? [['fijo', f.id, { ...f, monto: v.monto }]] : [])], cob ? 'Cobro registrado' : c.clase === 'meta' ? 'Separado para tu meta' : 'Pago registrado'); } });
}
function fFijo(id) {
  const f = S.fijo.find(f => f.id === id), v = f ? { ...f, cada: String(f.cada || 1), catg: M.CATS[f.cat] ? f.cat : 'otros', cati: M.INGRESOS[f.cat] ? f.cat : 'sueldo', medio: f.medio || 'debito', cuenta: f.cuenta || 'banco', prox: f.desde } : { tipo: id === '+' ? 'ingreso' : 'gasto', cada: '1', dia: 1, catg: 'servicios', cati: 'sueldo', medio: 'debito', cuenta: 'banco', tarjeta: S.tarjeta[0]?.id, prox: hoy().slice(0, 7) };
  const meses = () => { const o = {}, a = hoy().slice(0, 7); if (f) o[f.desde] = mesNom(f.desde); for (let i = 0; i < 12; i++) o[M.masMes(a, i)] = mesNom(M.masMes(a, i)); return o; }, g = v => v.tipo === 'gasto';
  abrir({ t: f ? f.nombre : 'Algo que se repite', v, campos: [{ k: 'tipo', l: 'Qué es', t: 'seg', op: { gasto: 'Gasto', ingreso: 'Ingreso' }, a: 1 }, { k: 'nombre', l: 'Nombre', ph: 'Alquiler', a: 1 }, { k: 'monto', l: 'Monto', t: 'plata', ph: '0', ay: 'Si varía, poné un promedio.' }, { k: 'dia', l: 'Día del mes', t: 'num' }, { k: 'cada', l: 'Cada cuánto', t: 'sel', op: { 1: 'Todos los meses', 2: 'Cada 2 meses', 3: 'Cada 3 meses', 6: 'Cada 6 meses', 12: 'Una vez al año' } }, { k: 'prox', l: 'Desde', t: 'sel', op: meses, si: v => v.cada !== '1' || !f }, { k: 'catg', l: 'Categoría', t: 'sel', op: CATG, si: g, a: 1 }, { k: 'cati', l: 'De dónde viene', t: 'sel', op: M.INGRESOS, si: v => !g(v) }, { k: 'medio', l: 'Forma de pago', t: 'seg', op: MED, si: g, a: 1 }, { k: 'tarjeta', l: 'Tarjeta', t: 'sel', op: tarjOp, si: v => g(v) && v.medio === 'credito' }, { k: 'cuenta', l: 'Entra en', t: 'sel', op: M.CUENTAS, si: v => !g(v) }],
    calc: v => v.monto ? `Son ${$(v.monto * 12 / +v.cada)} por año.` : '',
    ok: v => { if (!v.nombre?.trim()) return 'Ponele un nombre.'; if (!(v.monto > 0)) return 'Poné el monto.'; if (!(v.dia >= 1 && v.dia <= 31)) return 'El día va de 1 a 31.'; if (g(v) && v.medio === 'credito' && !v.tarjeta) return 'Primero agregá una tarjeta en Registro, Tarjetas.'; const x = { id: f?.id || nid(), tipo: v.tipo, nombre: v.nombre.trim(), monto: v.monto, dia: Math.round(v.dia), cada: +v.cada, desde: v.prox }; if (g(v)) { Object.assign(x, { cat: v.catg, medio: v.medio, cuenta: M.MEDIOS[v.medio].cuenta }); if (v.medio === 'credito') x.tarjeta = v.tarjeta; } else Object.assign(x, { cat: v.cati, cuenta: v.cuenta }); cerrar(); hacer([['fijo', x.id, x]], 'Guardado'); },
    borrar: f && (() => hacer([['fijo', f.id, null]], `Borraste ${f.nombre}`)) });
}
function fTarjeta(id) {
  const t = S.tarjeta.find(t => t.id === id), usa = t && (S.mov.some(m => m.tarjeta === id) || S.fijo.some(f => f.tarjeta === id));
  abrir({ t: t ? t.nombre : 'Nueva tarjeta', v: t ? { ...t } : { nombre: '', cierre: 25, vence: 5 }, campos: [{ k: 'nombre', l: 'Nombre', ph: 'Visa del banco', a: 1, ay: 'Solo un nombre para reconocerla. No pongas el número.' }, { k: 'cierre', l: 'Día de cierre', t: 'num' }, { k: 'vence', l: 'Día de vencimiento', t: 'num' }], calc: () => usa ? 'Tiene compras o gastos fijos asociados. Para borrarla, primero pasalos a otra forma de pago.' : '', ok: v => { if (!v.nombre.trim()) return 'Ponele un nombre.'; if (![v.cierre, v.vence].every(d => d >= 1 && d <= 31)) return 'Los días van de 1 a 31.'; const x = { id: t?.id || nid(), nombre: v.nombre.trim(), cierre: Math.round(v.cierre), vence: Math.round(v.vence) }; cerrar(); hacer([['tarjeta', x.id, x]], 'Tarjeta guardada'); }, borrar: t && !usa && (() => hacer([['tarjeta', id, null]], 'Tarjeta borrada')) });
}
function fMeta(p, id) {
  const g = S.meta.find(g => g.id === id), cobro = S.fijo.find(f => f.tipo === 'ingreso');
  abrir({ t: g ? g.nombre : p.fondo ? 'Fondo para imprevistos' : 'Nueva meta', v: g ? { ...g } : { nombre: '', monto: 0, aporte: 0, dia: cobro ? Math.min(31, cobro.dia + 1) : 1, previo: 0, fecha: '', ...p }, campos: [{ k: 'nombre', l: '¿Para qué?', ph: 'Vacaciones', a: 1 }, { k: 'monto', l: 'Cuánto necesitás', t: 'plata', ph: '0' }, { k: 'fecha', l: 'Para cuándo (opcional)', t: 'fecha' }, { k: 'aporte', l: 'Aporte por mes', t: 'plata', ph: '0' }, { k: 'dia', l: 'Día del aporte', t: 'num', ay: 'Mejor justo después de cobrar.' }, { k: 'previo', l: 'Ya tengo juntado', t: 'plata', ph: '0', a: 1, ay: 'Solo lo que está aparte y no contaste en tus saldos.' }],
    calc: v => { if (!v.monto) return ''; const r = M.ritmo({ ...S, mov: S.mov }, { ...v, id: g?.id }, hoy()), L = []; if (v.fecha && r.meses) L.push(`Para llegar a tiempo hacen falta <b>${$(r.porMes)}</b> por mes.`); if (v.aporte) { L.push(`Con ${$(v.aporte)} por mes, que son <b>${$(v.aporte / 30.4)} por día</b>, llegás en ${r.mesesReal} meses.`); const i = M.ingresoMensual(S, hoy()); if (i && v.aporte / i > .2) L.push(`Es ${Math.round(v.aporte / i * 100)}% de tu ingreso: asegurate de poder sostenerlo.`); } return L.join(' '); },
    ok: v => { if (!v.nombre.trim()) return 'Contame para qué es.'; if (!(v.monto > 0)) return 'Poné cuánto necesitás.'; const x = { id: g?.id || nid(), creada: g?.creada || hoy(), nombre: v.nombre.trim(), monto: v.monto, aporte: v.aporte || 0, dia: Math.min(31, Math.max(1, Math.round(v.dia || 1))), previo: v.previo || 0, fecha: v.fecha || '', ...(v.fondo ? { fondo: true } : {}) }; cerrar(); if (!g) { hacer([['meta', x.id, x]], 'Meta creada'); ir('metas'); } else hacer([['meta', x.id, x]], 'Meta guardada'); },
    borrar: g && (() => hacer([...S.mov.filter(m => m.meta === id).map(m => ['mov', m.id, null]), ['meta', id, null]], 'Meta borrada. Lo separado volvió a tus cuentas')) });
}
function fMover(id, s) {
  const g = S.meta.find(g => g.id === id), a = M.ahorrado(S, g);
  abrir({ t: s > 0 ? `Sumar a ${g.nombre}` : `Sacar de ${g.nombre}`, v: { monto: s > 0 ? g.aporte : a, cuenta: 'banco' }, campos: [{ k: 'monto', l: 'Monto', t: 'plata' }, { k: 'cuenta', l: s > 0 ? 'Sale de' : 'Va a', t: 'sel', op: M.CUENTAS }], calc: v => s > 0 ? `Llegarías a ${$(a + v.monto)} de ${$(g.monto)}.` : 'La plata vuelve a tus cuentas y a tu río.', ok: v => { if (!(v.monto > 0)) return 'Poné el monto.'; if (s < 0 && v.monto > a + 1) return `Hay ${$(a)} en esta meta.`; const x = { id: nid(), creado: Date.now(), fecha: hoy(), tipo: 'ahorro', monto: s * v.monto, meta: id, cuenta: v.cuenta, desc: g.nombre }, r = `meta:${id}:${hoy().slice(0, 7)}`; if (s > 0 && v.monto >= g.aporte && g.aporte && !S.mov.some(m => m.ref === r)) x.ref = r; cerrar(); hacer([['mov', x.id, x]], s > 0 ? 'Sumado a tu meta' : 'Volvió a tus cuentas'); } });
}
function fSaldos() {
  const s = M.saldos(S); abrir({ t: 'Dónde está tu plata', antes: '<p>Abrí tu banco y tu billetera, contá el efectivo y poné lo que hay de verdad. Yo registro la diferencia.</p>', v: { ...s }, campos: Object.entries(M.CUENTAS).map(([k, l]) => ({ k, l, t: 'plata', cero: 1, a: 1 })), calc: v => { const d = M.suma(Object.keys(s), k => v[k] - s[k]); return Math.abs(d) >= 1 ? `${d < 0 ? 'Faltan' : 'Sobran'} ${$(Math.abs(d))} respecto de lo anotado.${d < 0 ? ' Suelen ser gastos chicos que no se registraron.' : ''}` : ''; }, ok: v => { const L = Object.keys(s).filter(k => Math.abs(v[k] - s[k]) >= .5).map(k => { const id = nid(); return ['mov', id, { id, creado: Date.now(), tipo: 'ajuste', fecha: hoy(), monto: v[k] - s[k], cuenta: k, desc: 'Corrección de saldo' }]; }); cerrar(); if (L.length) hacer(L, 'Saldos al día'); } });
}
function fAjustes() {
  const a = S.aj; abrir({ t: 'Ajustes', v: { ...a }, extra: `<button type="button" class="b" data-a="exportar">Exportar</button>${modo === 'mio' ? '<button type="button" class="b l" data-a="reset">Borrar todo</button>' : ''}`, campos: [{ k: 'nombre', l: 'Cómo te llamo' }, { k: 'moneda', l: 'Moneda', t: 'sel', op: Object.fromEntries(Object.entries(MONEDAS).map(([k, m]) => [k, m[1]])) }, { k: 'colchon', l: 'Colchón', t: 'plata', cero: 1, ay: 'Lo mínimo que querés tener siempre.' }, { k: 'horas', l: 'Horas que trabajás por mes', t: 'num', ay: 'Para mostrarte precios en tiempo.' }, { k: 'inflacion', l: 'Inflación mensual (%)', t: 'num', cero: 1 }, { k: 'tnaBill', l: 'Tasa anual de tu cuenta remunerada (%)', t: 'num', cero: 1 }, { k: 'tnaTarj', l: 'Tasa anual de tu tarjeta (%)', t: 'num', cero: 1 }, { k: 'dolar', l: 'Valor del dólar', t: 'plata', cero: 1 }], antes: '<p class="s">Las tasas iniciales son referencias de Argentina a diciembre de 2026: inflación de noviembre 1,5% (INDEC), dólar oficial $1.655 (Banco Nación, 22/12), tarjetas 77% (promedio de octubre) y cuentas remuneradas cerca de 19%. Cambian seguido: actualizalas con las tuyas.</p>', ok: v => { cerrar(); hacer([['aj', '', { ...S.aj, nombre: v.nombre.trim(), moneda: v.moneda, colchon: Math.max(0, v.colchon), horas: v.horas || 160, inflacion: v.inflacion, tnaBill: v.tnaBill, tnaTarj: v.tnaTarj, dolar: v.dolar }]], 'Ajustes guardados'); } });
}
async function exportar() {
  const q = x => { let s = String(x ?? ''); if (/^[=+@\t]/.test(s) || /^-\D/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; }, csv = '\ufeff' + [['Fecha', 'Tipo', 'Descripción', 'Categoría', 'Forma de pago', 'Cuenta', 'Cuotas', 'Monto'], ...[...S.mov].sort((a, b) => a.fecha.localeCompare(b.fecha)).map(m => [m.fecha, m.tipo, m.desc, m.cat ? M.nomCat(m.cat) : '', MED[m.medio] || '', M.CUENTAS[m.cuenta] || '', m.cuotas || '', String(m.monto).replace('.', ',')])].map(f => f.map(q).join(';')).join('\r\n'), filename = `caudal-${hoy()}.csv`;
  try { if (dl) await dl.save({ filename, data: csv }); else if (!window.claude?.use) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' })); a.download = filename; a.click(); } else { await navigator.clipboard.writeText(csv); toast('Copié tus movimientos: pegalos en una planilla.'); } } catch { toast('No se exportó nada.'); }
}
function fReset() { abrir({ t: '¿Borrar todo?', antes: '<p>Se borran tus movimientos, fijos, tarjetas, metas y ajustes. No se puede deshacer. Si querés una copia, exportá antes.</p>', v: {}, campos: [], boton: 'Borrar todo', ok: () => { const L = COL.flatMap(c => S[c].map(x => [c, x.id])); for (const [c, i] of L) Datos.escribir(c, i, null); Datos.escribir('aj', '', null); try { localStorage.removeItem('caudal:v1'); } catch { } marca(0); modo = 'ejemplo'; S = M.ejemplo(hoy()); cerrar(); pintar(); toast('Borré todo. Volviste al ejemplo.'); } }); }

// ---------- primeros pasos ----------
function empezar() {
  const N = { nombre: '', moneda: 'ARS', banco: 0, billetera: 0, efectivo: 0, ing: 0, ingDia: 1, tj: 'no', cierre: 25, vence: 5, resumen: 0, diario: 0, colchon: 0 }, F = [['alq', 'Alquiler o hipoteca', 'vivienda', 5], ['exp', 'Expensas', 'vivienda', 10], ['ser', 'Luz, gas y agua', 'servicios', 15], ['int', 'Internet y celular', 'servicios', 10], ['sal', 'Prepaga o salud', 'salud', 5], ['imp', 'Monotributo o impuestos', 'impuestos', 20]]; F.forEach(f => { N[f[0]] = 0; N[f[0] + 'D'] = f[3]; });
  const P = [
    { t: 'Empecemos por lo que tenés', antes: '<p>Son cuatro pasos. Poné números aproximados: después se corrigen.</p>', campos: [{ k: 'nombre', l: 'Cómo te llamo' }, { k: 'moneda', l: 'Moneda', t: 'sel', op: Object.fromEntries(Object.entries(MONEDAS).map(([k, m]) => [k, m[1]])) }, { k: 'banco', l: 'En el banco', t: 'plata', ph: '0' }, { k: 'billetera', l: 'En billeteras virtuales', t: 'plata', ph: '0' }, { k: 'efectivo', l: 'En efectivo', t: 'plata', ph: '0', a: 1 }] },
    { t: 'Lo que entra', antes: '<p>Tu ingreso principal. Si varía, poné un mes flojo: es más seguro planear con eso.</p>', campos: [{ k: 'ing', l: 'Cuánto por mes', t: 'plata', ph: '0' }, { k: 'ingDia', l: 'Qué día suele entrar', t: 'num' }] },
    { t: 'Lo que sale siempre', duo: 1, antes: '<p>Dejá en blanco lo que no tengas.</p>', campos: F.flatMap(([k, l]) => [{ k, l, t: 'plata', ph: '0' }, { k: k + 'D', l: 'Día de pago', t: 'num' }]) },
    { t: 'El día a día', antes: '', campos: [{ k: 'diario', l: 'Gasto cotidiano por día', t: 'plata', ph: '0', ay: 'Comida, transporte, salidas. A ojo.' }, { k: 'colchon', l: 'Colchón', t: 'plata', ph: '0', ay: 'Lo mínimo que no querés tocar.' }, { k: 'tj', l: '¿Usás tarjeta de crédito?', t: 'seg', op: { si: 'Sí', no: 'No' }, a: 1 }, { k: 'cierre', l: 'Día de cierre', t: 'num', si: v => v.tj === 'si' }, { k: 'vence', l: 'Día de vencimiento', t: 'num', si: v => v.tj === 'si' }, { k: 'resumen', l: 'Próximo resumen, aproximado', t: 'plata', ph: '0', si: v => v.tj === 'si', a: 1 }] },
  ];
  const paso = i => abrir({ ...P[i], v: N, boton: i < 3 ? 'Seguir' : 'Ver mi río', extra: i ? '<button type="button" class="b" data-a="atras">Atrás</button>' : '', atras: () => paso(i - 1), ok: v => {
    const dias = i === 1 ? [v.ingDia] : i === 2 ? F.filter(f => v[f[0]]).map(f => v[f[0] + 'D']) : i === 3 && v.tj === 'si' ? [v.cierre, v.vence] : []; if (!dias.every(d => d >= 1 && d <= 31)) return 'Los días van de 1 a 31.'; if (i < 3) return void paso(i + 1);
    if (!Datos.tipo) return 'Todavía estoy conectando con tu guardado. Probá en unos segundos.'; if (Datos.tipo === 'error') return 'No hay conexión con tu guardado. Recargá la página.';
    const h = hoy(), z = M.vacio(h), mes = h.slice(0, 7), C = []; Object.assign(z.aj, { nombre: v.nombre.trim(), moneda: v.moneda, saldos: { banco: v.banco, billetera: v.billetera, efectivo: v.efectivo }, diario: v.diario, colchon: v.colchon }); if (v.moneda !== 'ARS') Object.assign(z.aj, { inflacion: 0, tnaBill: 0, tnaTarj: 0, dolar: 0 });
    const fi = x => { const id = nid(); C.push(['fijo', id, { id, cada: 1, desde: mes, ...x }]); }; if (v.ing) fi({ tipo: 'ingreso', nombre: 'Ingreso principal', monto: v.ing, dia: Math.round(v.ingDia), cat: 'sueldo', cuenta: 'banco' }); for (const [k, l, cat] of F) if (v[k]) fi({ tipo: 'gasto', nombre: l, monto: v[k], dia: Math.round(v[k + 'D']), cat, medio: 'debito', cuenta: 'banco' });
    if (v.tj === 'si') { const t = { id: nid(), nombre: 'Mi tarjeta', cierre: Math.round(v.cierre), vence: Math.round(v.vence) }; C.push(['tarjeta', t.id, t]); if (v.resumen) { const m = M.enMes(mes, t.vence) >= h ? mes : M.masMes(mes, 1); let d = h; while (M.mesVence(t, d) > m) d = M.mas(d, -1); const id = nid(); C.push(['mov', id, { id, creado: Date.now(), tipo: 'gasto', fecha: d, monto: v.resumen, desc: 'Resumen que ya venía', cat: 'otros', medio: 'credito', cuenta: null, tarjeta: t.id, cuotas: 1 }]); } }
    S = z; modo = 'mio'; marca(1); chat = []; sel = 0; C.push(['aj', '', S.aj]); cerrar(); aplicar(C); ir('rio'); pintar(); scrollTo(0, 0); toast('Este es tu río. Arrastrá el bote.');
  } }); paso(0);
}

// ---------- acciones ----------
const AC = {
  anotar: () => anotar(), frase: t => anotar(t), ajustes: fAjustes, saldos: fSaldos, cerrar, exportar, reset: fReset, empezar, atras: () => form.atras(), borrar: () => { const b = form.borrar; cerrar(); b(); },
  edit: id => { const m = S.mov.find(m => m.id === id); if (m) fMov(m); }, pagar: fPagar, fijo: fFijo, tarjeta: fTarjeta, meta: id => fMeta({}, id), editmeta: id => fMeta({}, id), aportar: id => fMover(id, 1), sacar: id => fMover(id, -1),
  fondo: n => fMeta({ fondo: true, nombre: 'Fondo para imprevistos', monto: +n || 0, aporte: +n ? Math.ceil(+n / 4 / 1000) * 1000 : 0 }), nuevameta: n => fMeta({ aporte: +n }), propmeta: () => propMeta && fMeta(propMeta),
  pausa: id => { const inv = S.aj; setAj({ pausas: { ...S.aj.pausas, [id]: M.mas(hoy(), 7) } }); pintar(); toast('Te lo recuerdo en una semana', () => { aplicar([['aj', '', inv]]); pintar(); }); }, todos: () => { verTodos = !verTodos; pintar(); },
  dia: d => { sel = +d; ir('rio'); scrollTo({ top: 0, behavior: 'smooth' }); }, ir: t => { if (['fijos', 'tarjetas', 'va', 'mov'].includes(t)) { sub = t; ir('registro'); } else ir(t); scrollTo(0, 0); }, leccion: id => { lec = id; ir('nilo'); setTimeout(() => $id('lec-' + id)?.scrollIntoView({ block: 'start' }), 60); },
  sub: k => { sub = k; pintar(); }, masmov: () => { tope += 60; $id('lmov').innerHTML = listaMov(); }, mes: n => { mesVer = M.masMes(mesVer, +n); pintar(); },
  smodo: k => { sim.modo = k; $id('s-m-' + k).checked = true; resSim(); }, lacompre: () => { if (!(sim.monto > 0)) return toast('Poné el precio.'); fMov({ tipo: 'gasto', fecha: hoy(), desc: sim.desc, monto: Math.round(rs.total), cat: M.entender(sim.desc, hoy(), S).cat, medio: sim.modo === 'contado' ? 'debito' : 'credito', cuotas: sim.modo === 'cuotas' ? sim.cuotas : 1, deOrilla: sim.orilla && S.orilla.some(o => o.id === sim.orilla) ? sim.orilla : null }, true); },
  orilla: () => { if (!(sim.monto > 0)) return toast('Poné el precio.'); const id = nid(); hacer([['orilla', id, { id, desc: sim.desc.trim() || 'Compra', monto: sim.monto, creada: hoy(), hasta: M.mas(hoy(), 2) }]], 'Quedó en la orilla por 48 horas'); },
  osi: id => { const o = S.orilla.find(o => o.id === id); sim = { ...sim, desc: o.desc, monto: o.monto, orilla: id }; pintar(); scrollTo(0, 0); }, ono: id => { const o = S.orilla.find(o => o.id === id); hacer([['orilla', id, { ...o, fin: 'no' }]], `Dejaste pasar ${corto(o.monto)}. Podés sumarlo a una meta`); },
  preg: preguntar, lec: id => { lec = lec === id ? null : id; pintar(); }, resp: a => { const [id, i] = a.split(':'); resp[id] = +i; if (!S.aj.vistas[id]) setAj({ vistas: { ...S.aj.vistas, [id]: hoy() } }); pintar(); },
  mic: async (id, b) => { if (b.classList.contains('oye')) return dict.stop(); const i = $id(id); let fijo = ''; micA = { i, b, set: (t, f) => { i.value = (fijo + ' ' + t).trim(); if (f) fijo = i.value; } }; try { const p = dict.start(); b.classList.add('oye'); await p; } catch (e) { b.classList.remove('oye'); if (e?.code === 'not_granted') { dict = null; pintar(); } } },
};
let micA = null;
document.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a, i = a.indexOf(':'), k = i < 0 ? a : a.slice(0, i); AC[k]?.(i < 0 ? undefined : a.slice(i + 1), b); });
document.addEventListener('submit', e => { const f = e.target.dataset.f; if (!f) return; e.preventDefault(); const i = $id(f), t = i.value.trim(); if (!t && f === 'q3') return; i.value = ''; f === 'q3' ? preguntar(t) : anotar(t); });
$id('v').addEventListener('input', e => { if (e.target.id === 'bus') filtro.q = e.target.value; else if (e.target.id === 'fcat') filtro.cat = e.target.value; else return; tope = 40; $id('lmov').innerHTML = listaMov(); });
const ruta = () => { const h = location.hash.slice(1); tab = TABS.some(t => t[0] === h && h !== '+') ? h : 'rio'; };
addEventListener('hashchange', () => { ruta(); pintar(); scrollTo(0, 0); $id('v').focus({ preventScroll: true }); });
let diaPintado = hoy(); document.addEventListener('visibilitychange', () => { if (!document.hidden && hoy() !== diaPintado) { diaPintado = hoy(); if (modo === 'ejemplo') S = M.ejemplo(hoy()); if (!form) pintar(); } });

function arranca(d) {
  if (d?.sim) { sim = d.sim; sub = d.sub; sel = d.sel; lec = d.lec; chat = d.chat || []; }
  ruta(); if (!yaUso() || !window.claude?.use) pintar(); Datos.listo = Datos.abrir();
  if (window.claude?.use) {
    const usa = n => window.claude.use(n).catch(() => null), re = () => { if (!form && !document.activeElement?.closest?.('#v form,#v input') && (tab === 'nilo' || tab === 'rio')) pintar(); };
    usa('sample').then(s => { if (s) { sampler = s; re(); } }); usa('downloads').then(s => dl = s);
    usa('dictation').then(s => { if (!s) return; dict = s; s.onPartial(({ text }) => micA?.set(text)); s.onFinal(({ text }) => micA?.set(text, 1)); s.onState(({ state }) => { if (state === 'idle') document.querySelectorAll('.oye').forEach(b => b.classList.remove('oye')); }); re(); });
  }
}
window.claude?.hot?.snapshot?.(() => ({ sim, sub, sel, lec, chat }));
window.claude?.hot?.ready ? window.claude.hot.ready(arranca) : arranca(window.claude?.hot?.data);
}
