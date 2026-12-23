// node --test caudal/test/
const test = require('node:test'), A = require('node:assert/strict'), M = require('../motor.js');
const HOY = '2026-12-23', base = () => { const S = M.vacio('2026-12-20'); S.aj.saldos = { banco: 100000, billetera: 20000, efectivo: 5000 }; S.aj.colchon = 10000; S.tarjeta = [{ id: 'v', nombre: 'Visa', cierre: 20, vence: 5 }]; return S; };
const gasto = x => ({ id: 'g' + Math.random(), tipo: 'gasto', fecha: HOY, cat: 'otros', desc: 'x', medio: 'debito', cuenta: 'banco', ...x });
const cerca = (a, b, e = 1) => A.ok(Math.abs(a - b) <= e, `${a} ≠ ${b}`);

test('fechas: fin de mes y cambio de año', () => { A.equal(M.enMes('2027-02', 31), '2027-02-28'); A.equal(M.masMes('2026-12', 1), '2027-01'); A.equal(M.mas('2026-12-31', 1), '2027-01-01'); A.equal(M.masMes('2027-01', -1), '2026-12'); });
test('saldos: gasto, pase y lo anterior al inicio no cuenta', () => {
  const S = base(); S.mov = [gasto({ monto: 1000 }), gasto({ monto: 9999, fecha: '2026-12-01' }), { tipo: 'pase', fecha: HOY, monto: 3000, cuenta: 'banco', hacia: 'efectivo' }];
  A.deepEqual(M.saldos(S), { banco: 96000, billetera: 20000, efectivo: 8000 }); A.equal(M.disponible(S), 124000);
});
test('tarjeta: después del cierre pasa al resumen siguiente', () => { const t = base().tarjeta[0]; A.equal(M.mesVence(t, '2026-12-20'), '2027-01'); A.equal(M.mesVence(t, '2026-12-21'), '2027-02'); A.equal(M.mesVence({ cierre: 5, vence: 20 }, '2026-12-03'), '2026-12'); });
test('cuotas: una compra vieja sólo trae las que faltan', () => {
  const S = base(); S.mov = [gasto({ monto: 120000, fecha: '2026-10-10', medio: 'credito', cuenta: null, tarjeta: 'v', cuotas: 6 })];
  const R = M.resumenes(S, S.tarjeta[0], '2027-08').filter(r => r.total); A.deepEqual(R.map(r => [r.mes, r.total, r.items[0].i]), [['2027-01', 20000, 3], ['2027-02', 20000, 4], ['2027-03', 20000, 5], ['2027-04', 20000, 6]]);
});
test('pago parcial de tarjeta: el resto pasa al mes siguiente con interés', () => {
  const S = base(); S.aj.tnaTarj = 72; S.mov = [gasto({ monto: 50000, fecha: '2026-12-18', medio: 'credito', cuenta: null, tarjeta: 'v' }), gasto({ monto: 10000, ref: 'tarjeta:v:2027-01', fecha: '2027-01-05' })];
  const R = M.resumenes(S, S.tarjeta[0], '2027-02'); cerca(R[1].total, 40000 * 1.06);
});
test('proyección: fijos, sueldo y mínimo', () => {
  const S = base(); S.fijo = [{ id: 'a', tipo: 'gasto', nombre: 'Alq', monto: 90000, dia: 28, desde: '2026-01', cada: 1, medio: 'debito', cat: 'vivienda' }, { id: 's', tipo: 'ingreso', nombre: 'Sueldo', monto: 300000, dia: 1, desde: '2026-01', cada: 1 }];
  const P = M.proyeccion(S, HOY, 20); A.equal(P[5].base, 35000); A.equal(P[9].base, 335000); A.equal(M.minimo(P, 'base').fecha, '2026-12-28');
  const h = M.paraHoy(S, HOY); cerca(h.porDia, 25000 / 9, 1); A.equal(h.marca.fecha, '2026-12-31');
});
test('para hoy: gastar exactamente eso cada día nunca perfora el colchón', () => {
  const S = M.ejemplo(HOY), h = M.paraHoy(S, HOY), P = M.proyeccion(S, HOY, 31);
  for (const p of P) A.ok(p.base + h.gastado - h.porDia * (p.d + 1) >= S.aj.colchon - 1);
});
test('un pago registrado sale de lo pendiente', () => {
  const S = base(); S.fijo = [{ id: 'a', tipo: 'gasto', nombre: 'Alq', monto: 9000, dia: 21, desde: '2026-01', cada: 1, medio: 'debito', cat: 'vivienda' }];
  A.equal(M.compromisos(S, HOY, HOY)[0].vencido, true); A.equal(M.proyeccion(S, HOY)[0].base, 116000);
  S.mov.push(gasto({ monto: 9000, ref: 'fijo:a:2026-12' })); A.equal(M.compromisos(S, HOY, HOY)[0].pagado, true); A.equal(M.proyeccion(S, HOY)[0].base, 116000);
});
test('simulador: contado y cuotas', () => {
  const S = base(), c = M.simular(S, HOY, { monto: 60000, descuento: 10 }); A.equal(c.total, 54000);
  const q = M.simular(S, HOY, { monto: 60000, modo: 'cuotas', cuotas: 3, recargo: 20 }); A.equal(q.cuota, 24000); A.ok(q.valorHoy < q.total); A.equal(q.extra[0].fecha, '2027-02-05');
  A.equal(M.simular(S, HOY, { monto: 500000 }).estado, 'seco');
});
test('pago mínimo que no cubre el interés no termina nunca', () => { A.equal(M.cancelar(100000, 6000, 77), null); A.equal(M.cancelar(100000, 200000, 77).meses, 1); });
test('el pago del resumen no se cuenta dos veces como gasto', () => { const S = base(); S.mov = [gasto({ monto: 500, medio: 'credito', tarjeta: 'v' }), gasto({ monto: 500, ref: 'tarjeta:v:2027-01' })]; A.equal(M.reparto(S, HOY, HOY).total, 500); });
test('entender frases', () => {
  const S = base(), e = t => M.entender(t, HOY, S), ver = (t, x) => { const r = e(t); for (const k in x) A.deepEqual(r[k], x[k], `${t} → ${k}: ${r[k]}`); };
  ver('gasté 8.500 en el super con débito', { monto: 8500, cat: 'super', medio: 'debito', desc: 'Super', tipo: 'gasto' });
  ver('Compré zapatillas 120 lucas en 6 cuotas', { monto: 120000, cuotas: 6, medio: 'credito', cat: 'ropa', desc: 'Zapatillas', tarjeta: 'v' });
  ver('café 4500 qr ayer', { monto: 4500, medio: 'qr', fecha: '2026-12-22', cat: 'kiosco', cuenta: 'billetera' });
  ver('cobré 1,2 palos de sueldo', { monto: 1200000, tipo: 'ingreso', cat: 'sueldo', cuenta: 'banco' });
  ver('saqué 50 mil del cajero', { tipo: 'pase', monto: 50000, hacia: 'efectivo' });
  ver('pagué 20 dólares de spotify', { usd: 20, monto: 20 * 1655, cat: 'suscripciones' });
  ver('farmacia 12.300,50 el 15', { monto: 12300.5, fecha: '2026-12-15', cat: 'salud' });
  ver('nafta 45k efectivo', { monto: 45000, medio: 'efectivo', cat: 'transporte' });
  ver('heladera 2 millones 12 cuotas', { monto: 2e6, cuotas: 12, cat: 'hogar' });
});
test('ejemplo: coherente en cualquier día del año', () => {
  for (let i = 0; i < 366; i += 1) { const h = M.mas('2026-12-23', i), S = M.ejemplo(h); cerca(M.disponible(S), 472000); A.ok(!M.compromisos(S, h, h).some(c => c.vencido), h); A.ok(M.consejos(S, h, String).length > 1); for (const c of M.consejos(S, h, x => '$' + Math.round(x))) A.ok(!/NaN|undefined|null|Infinity/.test(JSON.stringify(c)), JSON.stringify(c)); }
});
