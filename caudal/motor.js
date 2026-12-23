/* Caudal · motor de cálculo.
   Funciones puras: reciben el estado S y la fecha de hoy, no tocan la pantalla.
   Montos en la moneda del usuario; fechas como texto 'AAAA-MM-DD' en hora local. */
const Motor = (() => {
  // ---------- fechas ----------
  const p2 = n => String(n).padStart(2, '0');
  const iso = d => `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}`;
  const aFecha = s => { const [a, m, d] = s.split('-').map(Number); return new Date(a, m - 1, d, 12); };
  const mas = (s, n) => { const d = aFecha(s); d.setDate(d.getDate() + n); return iso(d); };
  const dif = (a, b) => Math.round((aFecha(b) - aFecha(a)) / 864e5);
  const ym = s => s.slice(0, 7);
  const masMes = (m, n) => { const [a, b] = m.split('-').map(Number); const t = a * 12 + b - 1 + n; return `${Math.floor(t / 12)}-${p2(t % 12 + 1)}`; };
  const difMes = (a, b) => { const [x, y] = a.split('-').map(Number), [z, w] = b.split('-').map(Number); return (z - x) * 12 + w - y; };
  const enMes = (m, dia) => { const [a, b] = m.split('-').map(Number); return `${m}-${p2(Math.min(dia, new Date(a, b, 0).getDate()))}`; };
  const suma = (l, f = x => x) => l.reduce((t, x) => t + f(x), 0);

  // ---------- catálogo ----------
  const MEDIOS = {
    efectivo: { n: 'Efectivo', cuenta: 'efectivo' },
    debito: { n: 'Débito', cuenta: 'banco' },
    transferencia: { n: 'Transferencia', cuenta: 'banco' },
    autom: { n: 'Débito automático', cuenta: 'banco' },
    qr: { n: 'QR o billetera', cuenta: 'billetera' },
    credito: { n: 'Tarjeta de crédito', cuenta: null },
  };
  const CUENTAS = { banco: 'Banco', billetera: 'Billetera virtual', efectivo: 'Efectivo' };
  // clase: n = necesario, g = gusto. Las palabras sirven para entender lo que se escribe.
  const CATS = {
    super: { n: 'Supermercado', c: 'n', p: 'super|supermercado|chino|almacen|verduleria|carniceria|panaderia|dia|coto|carrefour|comida|mercado' },
    vivienda: { n: 'Alquiler y expensas', c: 'n', p: 'alquiler|expensas|hipoteca' },
    servicios: { n: 'Luz, gas, internet', c: 'n', p: 'luz|gas|agua|internet|wifi|celular|edenor|edesur|metrogas|telefono' },
    transporte: { n: 'Transporte', c: 'n', p: 'nafta|sube|colectivo|bondi|subte|tren|uber|cabify|didi|taxi|peaje|estacionamiento|combustible|auto' },
    salud: { n: 'Salud', c: 'n', p: 'farmacia|medico|remedio|remedios|prepaga|dentista|psicologo|psicologa|obra social' },
    educacion: { n: 'Educación', c: 'n', p: 'colegio|escuela|facultad|curso|utiles|cuota del cole|libro|libros|jardin' },
    impuestos: { n: 'Impuestos y monotributo', c: 'n', p: 'monotributo|impuesto|impuestos|patente|abl|afip|arca|municipal|contador|seguro' },
    familia: { n: 'Hijos y mascotas', c: 'n', p: 'panales|nene|nena|hijo|hija|perro|gato|veterinaria|veterinario|ninera' },
    salidas: { n: 'Salidas y delivery', c: 'g', p: 'delivery|pedidosya|rappi|restaurante|bar|birra|cerveza|cine|salida|pizza|helado|hamburguesa|cena|boliche|recital|entrada|entradas' },
    kiosco: { n: 'Kiosco y café', c: 'g', p: 'kiosco|cafe|cafecito|golosinas|cigarrillos|puchos|medialunas|alfajor|gaseosa' },
    ropa: { n: 'Ropa y calzado', c: 'g', p: 'ropa|zapatillas|remera|pantalon|campera|zapatos|vestido|buzo|jean' },
    suscripciones: { n: 'Suscripciones y gimnasio', c: 'g', p: 'netflix|spotify|disney|hbo|max|prime|youtube|gimnasio|gym|suscripcion|icloud' },
    hogar: { n: 'Hogar y tecnología', c: 'g', p: 'heladera|tele|televisor|celu nuevo|notebook|compu|muebles|mueble|electrodomestico|lavarropas|auriculares|ferreteria|silla|colchon' },
    regalos: { n: 'Regalos', c: 'g', p: 'regalo|regalos|cumple|cumpleanos' },
    viajes: { n: 'Viajes', c: 'g', p: 'viaje|hotel|pasaje|pasajes|avion|vacaciones|airbnb|micro' },
    intereses: { n: 'Intereses y comisiones', c: 'g', p: 'interes|intereses|comision|comisiones|mora' },
    otros: { n: 'Otros gastos', c: 'g', p: '' },
  };
  const INGRESOS = { sueldo: 'Sueldo', freelance: 'Changa o freelance', jubilacion: 'Jubilación o ayuda', aguinaldo: 'Aguinaldo', venta: 'Venta', otroing: 'Otro ingreso' };
  const nomCat = c => CATS[c]?.n || INGRESOS[c] || 'Otros gastos';

  // Valores de referencia para Argentina. Cada persona los edita en Ajustes.
  const REF = { inflacion: 1.5, tnaBill: 19, tnaTarj: 77, dolar: 1655 };
  const vacio = hoy => ({
    aj: { nombre: '', moneda: 'ARS', inicio: hoy, saldos: { banco: 0, billetera: 0, efectivo: 0 }, diario: 0, colchon: 0, horas: 160, ...REF, vistas: {}, pausas: {} },
    mov: [], fijo: [], tarjeta: [], meta: [], orilla: [],
  });

  // ---------- saldos ----------
  // Lo anterior al día de inicio es historia: ya estaba incluido en el saldo que cargó la persona.
  function saldos(S) {
    const s = { ...S.aj.saldos };
    for (const m of S.mov) {
      if (m.fecha < S.aj.inicio || !m.cuenta) continue;
      if (m.tipo === 'gasto' || m.tipo === 'ahorro') s[m.cuenta] -= m.monto;
      else if (m.tipo === 'ingreso' || m.tipo === 'ajuste') s[m.cuenta] += m.monto;
      else if (m.tipo === 'pase') { s[m.cuenta] -= m.monto; s[m.hacia] += m.monto; }
    }
    return s;
  }
  const disponible = S => suma(Object.values(saldos(S)));
  const ahorrado = (S, meta) => (meta.previo || 0) + suma(S.mov.filter(m => m.tipo === 'ahorro' && m.meta === meta.id), m => m.monto);

  // ---------- tarjetas ----------
  const mesVence = (t, fecha) => {
    const cierreMes = +fecha.slice(8) <= t.cierre ? ym(fecha) : masMes(ym(fecha), 1);
    return t.vence > t.cierre ? cierreMes : masMes(cierreMes, 1);
  };
  const ocurre = (f, m) => { const n = difMes(f.desde, m); return n >= 0 && n % (f.cada || 1) === 0 && (!f.hasta || m <= f.hasta); };

  // Resúmenes de una tarjeta: mes de vencimiento → { fecha, items, total, pagado }
  function resumenes(S, t, hastaMes) {
    const desdeMes = ym(S.aj.inicio), R = {};
    for (let m = desdeMes; m <= hastaMes; m = masMes(m, 1)) R[m] = { mes: m, fecha: enMes(m, t.vence), items: [], total: 0, pagado: 0, arrastre: 0 };
    const pone = (m, it) => { if (R[m]) { R[m].items.push(it); R[m].total += it.monto; } };
    for (const c of S.mov) {
      if (c.tipo !== 'gasto' || c.medio !== 'credito' || c.tarjeta !== t.id) continue;
      const n = c.cuotas || 1, m0 = mesVence(t, c.fecha);
      for (let i = 0; i < n; i++) pone(masMes(m0, i), { desc: c.desc, monto: c.monto / n, i: i + 1, n, id: c.id });
    }
    for (const f of S.fijo) {
      if (f.medio !== 'credito' || f.tarjeta !== t.id || f.tipo === 'ingreso') continue;
      for (let m = masMes(desdeMes, -2); m <= hastaMes; m = masMes(m, 1)) if (ocurre(f, m)) pone(mesVence(t, enMes(m, f.dia)), { desc: f.nombre, monto: f.monto, i: 1, n: 1, fijo: f.id });
    }
    const orden = Object.values(R).filter(r => r.fecha >= S.aj.inicio);
    orden.forEach((r, i) => {
      r.ref = `tarjeta:${t.id}:${r.mes}`;
      const pagos = S.mov.filter(m => m.ref === r.ref);
      r.pagado = suma(pagos, m => m.monto);
      const ant = orden[i - 1];
      if (ant && ant.pagado > 0) {
        const resto = ant.total - ant.pagado;
        if (resto > 1) { r.arrastre = resto * (1 + S.aj.tnaTarj / 1200); r.total += r.arrastre; r.items.push({ desc: 'Saldo que quedó sin pagar, con interés', monto: r.arrastre, i: 1, n: 1 }); }
      }
    });
    return orden;
  }

  // ---------- compromisos: todo lo que tiene fecha ----------
  function compromisos(S, hasta, hoy) {
    const L = [], ini = S.aj.inicio, pagos = new Set(S.mov.filter(m => m.ref).map(m => m.ref));
    for (const f of S.fijo) {
      if (f.medio === 'credito' && f.tipo !== 'ingreso') continue;
      for (let m = ym(ini); m <= ym(hasta); m = masMes(m, 1)) {
        if (!ocurre(f, m)) continue;
        const fecha = enMes(m, f.dia), ref = `fijo:${f.id}:${m}`;
        if (fecha >= ini && fecha <= hasta) L.push({ ref, fecha, monto: f.monto, signo: f.tipo === 'ingreso' ? 1 : -1, nombre: f.nombre, clase: f.tipo === 'ingreso' ? 'ingreso' : 'fijo', cat: f.cat, medio: f.medio, cuenta: f.cuenta, pagado: pagos.has(ref) });
      }
    }
    for (const t of S.tarjeta) for (const r of resumenes(S, t, ym(hasta))) if (r.fecha <= hasta && r.total > 0)
      L.push({ ref: r.ref, fecha: r.fecha, monto: r.total, signo: -1, nombre: `Tarjeta ${t.nombre}`, clase: 'tarjeta', tarjeta: t.id, pagado: r.pagado > 0, detalle: r });
    for (const g of S.meta) {
      if (!g.aporte || g.pausada) continue;
      let junto = ahorrado(S, g);
      for (let m = ym(g.creada > ini ? g.creada : ini); m <= ym(hasta); m = masMes(m, 1)) {
        const fecha = enMes(m, g.dia || 1), ref = `meta:${g.id}:${m}`;
        if (fecha < (g.creada || ini) || fecha > hasta) continue;
        const ya = pagos.has(ref);
        if (!ya && junto >= g.monto) break;
        // Un aporte que se pasó no es una deuda: no se reclama ni se acumula.
        if (!ya && fecha < hoy) continue;
        const monto = ya ? g.aporte : Math.min(g.aporte, g.monto - junto);
        if (!ya) junto += monto;
        L.push({ ref, fecha, monto, signo: -1, nombre: `Ahorro: ${g.nombre}`, clase: 'meta', meta: g.id, pagado: ya });
      }
    }
    for (const c of L) c.vencido = !c.pagado && c.fecha < hoy;
    return L.sort((a, b) => a.fecha < b.fecha ? -1 : a.fecha > b.fecha ? 1 : b.signo - a.signo);
  }

  // ---------- números de la vida cotidiana ----------
  function ingresoMensual(S, hoy) {
    const f = suma(S.fijo.filter(f => f.tipo === 'ingreso' && (!f.hasta || f.hasta >= ym(hoy))), f => f.monto / (f.cada || 1));
    if (f) return f;
    const d90 = mas(hoy, -90), l = S.mov.filter(m => m.tipo === 'ingreso' && m.fecha > d90);
    if (!l.length) return 0;
    const dias = Math.max(30, Math.min(90, dif(l.reduce((a, m) => m.fecha < a ? m.fecha : a, hoy), hoy)));
    return suma(l, m => m.monto) / dias * 30;
  }
  const esDiario = (m, tope) => m.tipo === 'gasto' && !m.ref && m.medio !== 'credito' && m.monto <= tope;
  // Gasto cotidiano por día: promedio de los últimos 30 días, sin contar compras extraordinarias.
  // Con pocos días de historia se mezcla con la estimación que dio la persona.
  function diario(S, hoy) {
    const n = Math.max(0, Math.min(30, dif(S.aj.inicio, hoy))), tope = (ingresoMensual(S, hoy) || 1e12) * .15;
    if (!n) return S.aj.diario || 0;
    const real = suma(S.mov.filter(m => esDiario(m, tope) && m.fecha >= mas(hoy, -n) && m.fecha < hoy), m => m.monto) / n;
    const peso = S.aj.diario ? Math.min(1, n / 21) : 1;
    return real * peso + (S.aj.diario || 0) * (1 - peso);
  }

  // ---------- el río: cuánta plata va a haber cada día ----------
  // base = con lo que tiene fecha; nivel = además descuenta el gasto cotidiano.
  function proyeccion(S, hoy, dias = 35, extra = []) {
    const caja = disponible(S), gd = diario(S, hoy), ev = Array.from({ length: dias + 1 }, () => []);
    for (const c of compromisos(S, mas(hoy, dias), hoy)) {
      if (c.pagado) continue;
      // Gasto vencido: hay que pagarlo hoy. Ingreso demorado: se espera recién mañana.
      const d = Math.max(c.signo > 0 && c.vencido ? 1 : 0, dif(hoy, c.fecha));
      if (d <= dias) ev[d].push(c);
    }
    for (const x of extra) { const d = Math.max(0, dif(hoy, x.fecha)); if (d <= dias) ev[d].push({ ...x, signo: Math.sign(x.monto), monto: Math.abs(x.monto), clase: 'simulado' }); }
    let b = caja;
    return ev.map((e, d) => { b += suma(e, c => c.signo * c.monto); return { d, fecha: mas(hoy, d), base: b, nivel: b - gd * d, ev: e }; });
  }
  const minimo = (P, k = 'nivel') => P.reduce((a, x) => x[k] < a[k] ? x : a, P[0]);

  // Nivel de los días que ya pasaron, desandando los movimientos.
  function pasado(S, hoy, dias) {
    const out = []; let n = disponible(S);
    const ef = m => !m.cuenta ? 0 : m.tipo === 'gasto' || m.tipo === 'ahorro' ? -m.monto : m.tipo === 'pase' ? 0 : m.monto;
    for (let d = 0; d > -dias; d--) {
      const f = mas(hoy, d);
      if (f <= S.aj.inicio) break;
      n -= suma(S.mov.filter(m => m.fecha === f), ef);
      out.unshift({ d: d - 1, fecha: mas(f, -1), nivel: n, ev: [] });
    }
    return out;
  }

  // Cuánto se puede gastar hoy: el mayor gasto diario parejo que, en ningún día
  // de los próximos 31, deja la plata por debajo del colchón.
  function paraHoy(S, hoy, extra = []) {
    const tope = (ingresoMensual(S, hoy) || 1e12) * .15;
    const ya = suma(S.mov.filter(m => m.fecha === hoy && esDiario(m, tope)), m => m.monto);
    let x = Infinity, cual = null;
    for (const p of proyeccion(S, hoy, 31, extra)) { const v = (p.base + ya - (S.aj.colchon || 0)) / (p.d + 1); if (v < x) { x = v; cual = p; } }
    return { porDia: Math.max(0, x), queda: Math.max(0, x - ya), gastado: ya, marca: cual, corto: x < 0 ? -x * (cual.d + 1) : 0 };
  }

  // ---------- simulador de compra ----------
  function simular(S, hoy, { monto, modo = 'contado', cuotas = 1, recargo = 0, descuento = 0, tarjeta }) {
    const t = S.tarjeta.find(x => x.id === tarjeta) || S.tarjeta[0] || { cierre: 25, vence: 5 };
    const inf = S.aj.inflacion / 100, extra = [];
    let total, valorHoy;
    if (modo === 'contado') { total = valorHoy = monto * (1 - descuento / 100); extra.push({ fecha: hoy, monto: -total, nombre: 'Tu compra' }); }
    else {
      const n = modo === 'credito' ? 1 : cuotas, m0 = mesVence(t, hoy); total = monto * (1 + recargo / 100); valorHoy = 0;
      for (let i = 0; i < n; i++) {
        const fecha = enMes(masMes(m0, i), t.vence);
        extra.push({ fecha, monto: -total / n, nombre: n > 1 ? `Tu compra, cuota ${i + 1} de ${n}` : 'Tu compra' });
        valorHoy += total / n / (1 + inf) ** (dif(hoy, fecha) / 30.4);
      }
    }
    const antes = minimo(proyeccion(S, hoy, 65)), P = proyeccion(S, hoy, 65, extra), min = minimo(P);
    const ing = ingresoMensual(S, hoy), col = S.aj.colchon || 0;
    const estado = min.nivel < 0 ? 'seco' : min.nivel < col ? 'justo' : 'bien';
    return { total, valorHoy, cuota: extra.length > 1 ? total / extra.length : 0, extra, min, antes, estado, yaEstabaSeco: antes.nivel < 0, hoy: paraHoy(S, hoy, extra), horas: ing ? total / (ing / (S.aj.horas || 160)) : 0, pctCuota: ing && extra.length > 1 ? total / extra.length / ing * 100 : 0 };
  }

  // ---------- en qué se va ----------
  function reparto(S, desde, hasta) {
    const cat = {}, medio = {}, cl = { n: 0, g: 0, a: 0 };
    for (const m of S.mov) {
      if (m.fecha < desde || m.fecha > hasta) continue;
      if (m.tipo === 'ahorro') { cl.a += m.monto; continue; }
      if (m.tipo !== 'gasto' || m.ref?.startsWith('tarjeta:')) continue; // el pago del resumen no es un gasto nuevo
      cat[m.cat] = (cat[m.cat] || 0) + m.monto; medio[m.medio] = (medio[m.medio] || 0) + m.monto; cl[CATS[m.cat]?.c || 'g'] += m.monto;
    }
    for (const f of S.fijo) if (f.medio === 'credito' && f.tipo !== 'ingreso') for (let m = ym(desde); m <= ym(hasta); m = masMes(m, 1)) {
      const d = enMes(m, f.dia); if (!ocurre(f, m) || d < desde || d > hasta || d < S.aj.inicio) continue;
      cat[f.cat] = (cat[f.cat] || 0) + f.monto; medio.credito = (medio.credito || 0) + f.monto; cl[CATS[f.cat]?.c || 'g'] += f.monto;
    }
    const ord = o => Object.entries(o).sort((a, b) => b[1] - a[1]);
    return { cat: ord(cat), medio: ord(medio), cl, total: cl.n + cl.g };
  }
  const cuotasDelMes = (S, mes) => suma(S.tarjeta, t => suma(resumenes(S, t, mes).filter(r => r.mes === mes), r => suma(r.items.filter(i => i.n > 1), i => i.monto)));

  // Meses para cancelar una deuda de tarjeta pagando un monto fijo. null = no se termina nunca.
  function cancelar(deuda, pago, tna) {
    const i = tna / 1200; let d = deuda, n = 0, pagado = 0;
    if (pago <= d * i) return null;
    while (d > .5 && n < 600) { d *= 1 + i; const p = Math.min(d, pago); d -= p; pagado += p; n++; }
    return { meses: n, pagado, interes: pagado - deuda };
  }

  // ---------- consejos ----------
  // Cada consejo: qué pasa, por qué lo digo (con la cuenta) y una sola acción.
  function consejos(S, hoy, $) {
    const L = [], pone = (id, peso, tono, t, x, porque, ac, acTxt) => { if (!(S.aj.pausas?.[id] > hoy)) L.push({ id, peso, tono, t, x, porque, ac, acTxt }); };
    const P = proyeccion(S, hoy, 35), min = minimo(P), col = S.aj.colchon || 0, ing = ingresoMensual(S, hoy), gd = diario(S, hoy);
    const C = compromisos(S, mas(hoy, 35), hoy), F = s => { const d = aFecha(s); return `${d.getDate()}/${d.getMonth() + 1}`; };
    const pct = x => Math.round(x) + '%';
    for (const c of C.filter(c => c.vencido)) pone('venc:' + c.ref, 100, 'alerta', c.signo > 0 ? `¿Ya cobraste ${c.nombre}?` : `¿Pagaste ${c.nombre}?`, `Era el ${F(c.fecha)}, por ${$(c.monto)}. Confirmalo así mis cuentas te sirven.`, c.signo > 0 ? 'Hasta que lo confirmes, supongo que entra mañana.' : 'Hasta que lo confirmes, lo cuento como algo que tenés que pagar hoy.', 'pagar:' + c.ref, c.signo > 0 ? 'Sí, cobré' : 'Registrar pago');

    if (min.nivel < 0) pone('seco', 95, 'alerta', `El ${F(min.fecha)} te quedarías sin plata`, `Si seguís como venís, te faltarían ${$(-min.nivel)}. Hoy todavía hay tiempo de acomodarlo.`, `Sumé lo que tenés (${$(P[0].base)}), los cobros y pagos con fecha hasta ese día, y tu gasto cotidiano de unos ${$(gd)} por día. ${min.d > 0 ? `Gastar ${$(-min.nivel / min.d)} menos por día hasta el ${F(min.fecha)} alcanza para no quedar en cero.` : ''}`, 'dia:' + min.d, 'Ver ese día');
    else if (col && min.nivel < col) pone('justo', 80, 'ojo', `Vas a llegar justo al ${F(min.fecha)}`, `Tu plata bajaría a ${$(min.nivel)}, por debajo del colchón de ${$(col)} que querés cuidar.`, `Es tu punto más bajo de los próximos 35 días. ${min.d > 0 ? `Con ${$((col - min.nivel) / min.d)} menos por día hasta entonces, mantenés el colchón.` : ''}`, 'dia:' + min.d, 'Ver ese día');

    const pr = C.find(c => !c.pagado && !c.vencido && c.signo < 0 && c.clase !== 'meta' && dif(hoy, c.fecha) <= 3);
    if (pr) { const d = dif(hoy, pr.fecha), caja = P[0].base; pone('prox:' + pr.ref, 70, 'ojo', `${pr.nombre} vence ${d === 0 ? 'hoy' : d === 1 ? 'mañana' : `en ${d} días`}`, `Son ${$(pr.monto)}. ${disponible(S) >= pr.monto ? 'Tenés la plata: si lo pagás ahora, te lo sacás de la cabeza.' : 'Hoy no te alcanza: mirá si podés mover un cobro o pedir unos días.'}`, `Tenés ${$(disponible(S))} disponibles entre banco, billetera y efectivo.`, 'pagar:' + pr.ref, 'Registrar pago'); }

    const s = saldos(S), quieta = Math.min(s.banco + s.efectivo * 0, minimo(P.slice(0, 11)).nivel - col);
    if (ing && quieta > ing * .05 && S.aj.tnaBill > 0) pone('quieta', 40, 'idea', `Tenés ${$(quieta)} quietos en el banco`, `No los necesitás en los próximos 10 días. En una cuenta remunerada rendirían unos ${$(quieta * S.aj.tnaBill / 1200)} por mes.`, `Uso la tasa de ${S.aj.tnaBill}% anual que figura en Ajustes, dividida por 12. Como referencia, con ${S.aj.inflacion}% de inflación mensual la plata quieta pierde unos ${$(quieta * S.aj.inflacion / 100)} de poder de compra por mes. Revisá la tasa vigente antes de moverla.`, 'leccion:inflacion', 'Entender por qué');

    if (ing) {
      const mm = masMes(ym(hoy), 1), cu = cuotasDelMes(S, mm);
      if (cu / ing > .2) pone('cuotas', 60, 'ojo', `Las cuotas se llevan ${pct(cu / ing * 100)} de tu ingreso`, `El mes que viene ya tenés ${$(cu)} comprometidos antes de empezar. Conviene no sumar otra hasta que termine alguna.`, `Dividí las cuotas que vencen el mes que viene (${$(cu)}) por tu ingreso mensual (${$(ing)}). Arriba de 20% te aviso: es un criterio prudente, no una regla fija.`, 'ir:tarjetas', 'Ver mis cuotas');
      const fj = suma(S.fijo.filter(f => f.tipo !== 'ingreso'), f => f.monto / (f.cada || 1));
      if (fj / ing > .6) pone('fijos', 45, 'ojo', `Tus gastos fijos son ${pct(fj / ing * 100)} de lo que entra`, 'Te queda poco margen para imprevistos. El fijo que más conviene revisar es el que podés renegociar con un llamado: internet, celular, seguro.', `Sumé tus fijos pasados a valor mensual (${$(fj)}) y los dividí por tu ingreso (${$(ing)}).`, 'ir:fijos', 'Revisar fijos');
      const car = S.tarjeta.flatMap(t => resumenes(S, t, mm)).find(r => r.arrastre > 0 && !r.pagado && r.fecha >= hoy);
      if (car) pone('arrastre', 75, 'alerta', 'La deuda de la tarjeta te está costando caro', `Venís arrastrando ${$(car.arrastre)}, ya con intereses. Antes de ahorrar, conviene cancelar esto.`, `Con ${S.aj.tnaTarj}% anual, cada $100 que quedan sin pagar suman unos $${(S.aj.tnaTarj / 12).toFixed(1).replace('.', ',')} de interés por mes. Ninguna cuenta remunerada paga eso.`, 'leccion:minimo', 'Ver cuánto cuesta');
    }
    const R = reparto(S, mas(hoy, -30), hoy);
    const chicos = S.mov.filter(m => m.tipo === 'gasto' && ['kiosco', 'salidas'].includes(m.cat) && m.fecha > mas(hoy, -30)), tch = suma(chicos, m => m.monto);
    if (chicos.length >= 6 && ing && tch > ing * .04) pone('hormiga', 38, 'idea', `${chicos.length} gastos chicos suman ${$(tch)}`, `Son salidas, delivery, kiosco y café de los últimos 30 días. No hace falta cortarlos: con uno de cada tres que pases a una meta, juntás ${$(tch / 3 * 12)} en un año.`, `Un tercio de ${$(tch)} son ${$(tch / 3)} por mes, por 12 meses. Es plata de hoy, sin contar rendimientos.`, 'nuevameta:' + Math.round(tch / 3), 'Armar una meta con eso');
    const nec = (suma(S.fijo.filter(f => f.tipo !== 'ingreso' && CATS[f.cat]?.c === 'n'), f => f.monto / (f.cada || 1))) + gd * 30 * .6;
    if (!S.meta.some(g => g.fondo) && nec > 0) pone('fondo', 50, 'idea', 'Te falta un fondo para imprevistos', `Empezá chico: ${$(nec / 4)}, una semana de lo indispensable. Después vamos por el mes completo.`, `Estimo que lo indispensable te cuesta ${$(nec)} por mes: tus fijos necesarios más una parte del gasto cotidiano. Las metas alcanzables se cumplen más que las enormes, por eso arrancamos con un cuarto.`, 'fondo:' + Math.round(nec / 4), 'Crear mi fondo');
    const sus = S.fijo.filter(f => f.cat === 'suscripciones'), ts = suma(sus, f => f.monto / (f.cada || 1));
    if (sus.length >= 2) pone('suscr', 30, 'idea', `${sus.length} suscripciones: ${$(ts * 12)} por año`, `${sus.map(f => f.nombre).join(', ')}. ¿Las usaste todas este mes?`, `Son ${$(ts)} por mes. Las suscripciones se renuevan solas, así que conviene mirarlas de a ratos.`, 'ir:fijos', 'Revisarlas');
    for (const g of S.meta) if (g.fecha && !g.pausada) { const r = ritmo(S, g, hoy); if (r.falta > 0 && r.meses > 0 && g.aporte < r.porMes * .95) pone('meta:' + g.id, 42, 'ojo', `«${g.nombre}» viene lenta`, `Con ${$(g.aporte)} por mes llegás en ${r.mesesReal} meses, después de la fecha que querías. Harían falta ${$(r.porMes)}, o correr la fecha.`, `Faltan ${$(r.falta)} y quedan ${r.meses} aportes hasta la fecha.`, 'editmeta:' + g.id, 'Ajustar la meta'); }
    for (const o of S.orilla) if (!o.fin && o.hasta <= hoy) pone('orilla:' + o.id, 65, 'idea', `¿Todavía querés «${o.desc}»?`, `Pasaron los días de espera. Eran ${$(o.monto)}.`, 'Lo dejaste en la orilla para decidirlo en frío.', 'ir:compro', 'Decidir');
    if (min.nivel >= col && R.cl.a > 0) pone('bien', 10, 'bien', 'Venís bien', `Los próximos 35 días están cubiertos y separaste ${$(R.cl.a)} para tus metas en los últimos 30.`, `Tu punto más bajo sería ${$(min.nivel)}, el ${F(min.fecha)}.`, 'ir:metas', 'Ver mis metas');
    return L.sort((a, b) => b.peso - a.peso);
  }
  function ritmo(S, g, hoy) {
    const falta = Math.max(0, g.monto - ahorrado(S, g)), meses = g.fecha ? Math.max(0, Math.ceil(dif(hoy, g.fecha) / 30.4)) : 0;
    return { falta, meses, porMes: meses ? falta / meses : falta, mesesReal: g.aporte ? Math.ceil(falta / g.aporte) : null };
  }

  // ---------- entender lo que se escribe ----------
  const llano = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  function numero(s) {
    s = s.replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.');
    return parseFloat(s);
  }
  function entender(texto, hoy, S) {
    let t = ' ' + llano(texto) + ' ';
    const r = { tipo: 'gasto', fecha: hoy, medio: 'debito', cuotas: 1 };
    let q = t.match(/(?:en\s+)?(\d{1,2})\s*(?:cuotas?|pagos)(\s+sin\s+interes(es)?)?/);
    if (q) { r.cuotas = Math.max(1, +q[1]); r.medio = 'credito'; t = t.replace(q[0], ' '); }
    if (/anteayer|antes de ayer/.test(t)) { r.fecha = mas(hoy, -2); t = t.replace(/anteayer|antes de ayer/, ' '); }
    else if (/\bayer\b/.test(t)) { r.fecha = mas(hoy, -1); t = t.replace(/\bayer\b/, ' '); }
    else t = t.replace(/\bhoy\b/, ' ');
    const el = t.match(/\bel (\d{1,2})(?!\d|[.,]\d)(?!\s*(?:mil|k|lucas))(?:\s|$)/);
    if (el && +el[1] >= 1 && +el[1] <= 31) { let f = enMes(ym(hoy), +el[1]); if (f > hoy) f = enMes(masMes(ym(hoy), -1), +el[1]); r.fecha = f; t = t.replace(el[0], ' '); }
    const n = t.match(/(u\$s|us\$|usd|\$)?\s*(\d[\d.,]*\d|\d)\s*(mil(?!l)|lucas?|k\b|palos?|millon(?:es)?|gambas?)?\s*(?:de\s+)?(pesos|dolares|usd|verdes)?/);
    if (n) {
      const mult = !n[3] ? 1 : /^(mil$|luca|k)/.test(n[3]) ? 1e3 : /^gamba/.test(n[3]) ? 100 : 1e6;
      r.monto = numero(n[2]) * mult;
      if (/u\$s|us\$|usd/.test(n[1] || '') || /dolares|usd|verdes/.test(n[4] || '')) { r.usd = r.monto; r.monto = Math.round(r.usd * S.aj.dolar); }
      t = t.replace(n[0], ' ');
    }
    if (/\b(saque|retire|extraje)\b/.test(t)) { r.tipo = 'pase'; r.cuenta = 'banco'; r.hacia = 'efectivo'; }
    else if (/\b(cargue|pase|transferi)\b.*\b(billetera|mercado ?pago|uala|mp)\b/.test(t)) { r.tipo = 'pase'; r.cuenta = 'banco'; r.hacia = 'billetera'; }
    else if (/\b(ahorre|guarde|separe)\b/.test(t)) { r.tipo = 'ahorro'; r.meta = S.meta[0]?.id; }
    else if (/\b(cobre|me pagaron|me depositaron|ingreso|me transfirieron|vendi|gane)\b/.test(t)) r.tipo = 'ingreso';
    if (/\b(efectivo|cash|billete)\b/.test(t)) r.medio = 'efectivo';
    else if (/\b(qr|billetera|mercado ?pago|uala|mp|modo|naranja x|cuenta dni)\b/.test(t)) r.medio = 'qr';
    else if (/\b(transferencia|transferi|transfer)\b/.test(t)) r.medio = 'transferencia';
    else if (/\b(debito automatico)\b/.test(t)) r.medio = 'autom';
    else if (/\b(credito|visa|master|mastercard|amex|tarjeta)\b/.test(t) && !/debito/.test(t)) r.medio = 'credito';
    if (r.tipo === 'ingreso') { r.cuenta = r.medio === 'efectivo' ? 'efectivo' : r.medio === 'qr' ? 'billetera' : 'banco'; r.cat = /sueldo|quincena/.test(t) ? 'sueldo' : /aguinaldo/.test(t) ? 'aguinaldo' : /jubilacion|pension|auh/.test(t) ? 'jubilacion' : /vendi|venta/.test(t) ? 'venta' : /changa|freelance|cliente|trabajo/.test(t) ? 'freelance' : 'otroing'; }
    else if (r.tipo === 'gasto') {
      if (r.medio === 'credito') r.tarjeta = S.tarjeta[0]?.id;
      r.cat = Object.keys(CATS).find(k => CATS[k].p && new RegExp(`\\b(${CATS[k].p})\\b`).test(t)) || 'otros';
      r.cuenta = MEDIOS[r.medio].cuenta;
    }
    // Lo que queda, sin verbos ni medios de pago, es la descripción (con los acentos originales).
    const sacar = /^(gaste|pague|compre|cobre|me|pagaron|depositaron|transfirieron|vendi|gane|puse|con|en|de|del|la|el|los|las|un|una|unos|unas|por|a|al|y|mi|tarjeta|debito|credito|efectivo|qr|billetera|transferencia|cash|mercado|pago|mp|visa|master|mastercard|amex|uala|modo|ayer|anteayer|hoy|pesos|dolares|usd|lucas?|mil|k|palos?|millon(es)?|cuotas?|sin|interes(es)?|saque|retire|ahorre|guarde|separe|cargue|para|automatico|ingreso|que)$/;
    const pal = texto.split(/\s+/).filter(w => w && !/\d/.test(w) && !sacar.test(llano(w).replace(/[^a-z]/g, '')));
    let d = pal.join(' ').replace(/^[^\p{L}]+|[^\p{L}\d]+$/gu, '').slice(0, 60);
    r.desc = d ? d[0].toUpperCase() + d.slice(1) : r.tipo === 'gasto' || r.tipo === 'ingreso' ? nomCat(r.cat) : '';
    return r;
  }

  // ---------- ejemplo: una persona inventada, con fechas alrededor de hoy ----------
  function ejemplo(hoy) {
    const S = vacio(mas(hoy, -48)), dia = n => +mas(hoy, n).slice(8), m0 = masMes(ym(hoy), -3);
    Object.assign(S.aj, { nombre: 'Alex', diario: 19000, colchon: 60000 });
    const f = (id, nombre, monto, n, cat, medio, x = {}) => S.fijo.push({ id, tipo: 'gasto', nombre, monto, dia: dia(n), cat, medio, cuenta: MEDIOS[medio].cuenta, desde: m0, cada: 1, ...x });
    S.fijo.push({ id: 'sue', tipo: 'ingreso', nombre: 'Sueldo', monto: 1850000, dia: dia(9), cat: 'sueldo', cuenta: 'banco', desde: m0, cada: 1 });
    f('alq', 'Alquiler', 520000, 12, 'vivienda', 'transferencia'); f('exp', 'Expensas', 96000, 15, 'vivienda', 'transferencia');
    f('luz', 'Luz y gas', 58000, 18, 'servicios', 'autom'); f('int', 'Internet', 36000, 3, 'servicios', 'autom');
    f('gym', 'Gimnasio', 42000, 11, 'suscripciones', 'debito'); f('str', 'Streaming', 14900, 6, 'suscripciones', 'credito', { tarjeta: 'visa' });
    S.tarjeta.push({ id: 'visa', nombre: 'Visa', cierre: dia(-6), vence: dia(5) });
    let n = 0; const g = (d, desc, monto, cat, medio, x = {}) => S.mov.push({ id: 'e' + n++, fecha: mas(hoy, d), tipo: 'gasto', monto, desc, cat, medio, cuenta: MEDIOS[medio].cuenta, ...x });
    g(-95, 'Heladera', 780000, 'hogar', 'credito', { tarjeta: 'visa', cuotas: 12 }); g(-40, 'Zapatillas', 138000, 'ropa', 'credito', { tarjeta: 'visa', cuotas: 3 });
    const dias = [['Super', 46800, 'super', 'debito'], ['Café', 4200, 'kiosco', 'qr'], ['SUBE', 10000, 'transporte', 'qr'], ['Delivery', 18900, 'salidas', 'qr'], ['Verdulería', 11200, 'super', 'efectivo'], ['Kiosco', 3600, 'kiosco', 'efectivo'], ['Farmacia', 14300, 'salud', 'debito'], ['Carnicería', 23500, 'super', 'debito'], ['Birras con amigos', 21000, 'salidas', 'qr'], ['Café', 4500, 'kiosco', 'qr'], ['Super', 38700, 'super', 'debito']];
    for (let d = -46, i = 0; d < 0; d++, i++) { const x = dias[i % 11]; g(d, x[0], x[1], x[2], x[3]); if (i % 4 === 1) g(d, 'Panadería', 5200, 'super', 'efectivo'); }
    g(0, 'Café y medialunas', 5400, 'kiosco', 'qr'); g(-12, 'Compra del mes', 88000, 'super', 'credito', { tarjeta: 'visa', cuotas: 1 });
    S.mov.push({ id: 'ch', fecha: mas(hoy, -13), tipo: 'ingreso', monto: 120000, desc: 'Changa de diseño', cat: 'freelance', cuenta: 'billetera' });
    S.meta.push({ id: 'vac', nombre: 'Escapada al mar', monto: 900000, aporte: 90000, dia: dia(10), fecha: mas(hoy, 210), creada: mas(hoy, -48), previo: 110000 });
    for (const c of compromisos(S, mas(hoy, -1), hoy)) if (!c.pagado) S.mov.push({ id: 'p' + n++, fecha: c.fecha, ref: c.ref, tipo: c.signo > 0 ? 'ingreso' : 'gasto', monto: Math.round(c.monto), desc: c.nombre, cat: c.cat || 'otros', medio: c.signo > 0 ? undefined : c.medio || 'debito', cuenta: 'banco' });
    // Los aportes pasados a la meta se cargan aparte porque el motor no los reclama.
    for (let k = -48; k < 0; k++) if (mas(hoy, k) === enMes(ym(mas(hoy, k)), dia(10))) S.mov.push({ id: 'a' + n++, fecha: mas(hoy, k), ref: `meta:vac:${ym(mas(hoy, k))}`, tipo: 'ahorro', monto: 90000, desc: 'Escapada al mar', meta: 'vac', cuenta: 'banco' });
    const quiero = { banco: 348000, billetera: 88000, efectivo: 36000 }, hay = saldos(S);
    for (const k in quiero) S.aj.saldos[k] = quiero[k] - hay[k];
    S.orilla.push({ id: 'o1', desc: 'Auriculares', monto: 95000, creada: mas(hoy, -1), hasta: mas(hoy, 1) });
    return S;
  }

  return { iso, aFecha, mas, dif, ym, masMes, enMes, suma, MEDIOS, CUENTAS, CATS, INGRESOS, nomCat, REF, vacio, saldos, disponible, ahorrado, mesVence, resumenes, compromisos, ingresoMensual, diario, proyeccion, minimo, pasado, paraHoy, simular, reparto, cuotasDelMes, cancelar, consejos, ritmo, llano, numero, entender, ejemplo };
})();
if (typeof module !== 'undefined') module.exports = Motor;
