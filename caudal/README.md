# Caudal

Tu plata, dibujada como un río, con un guía que te ayuda a cuidarla. App web de economía personal, en español rioplatense, pensada primero para el celular.

*Caudal* es a la vez el agua que corre y el patrimonio de una persona. Esa es la idea: el nivel del agua es la plata que vas a tener cada día.

## Qué la hace distinta

| Lo habitual | En Caudal |
|---|---|
| Muestra en qué gastaste | Muestra qué va a pasar: 35 días hacia adelante, y dónde se seca el río |
| Presupuestos por categoría | Un solo número: cuánto podés gastar hoy |
| Formularios largos | Una frase: «zapatillas 120 lucas en 6 cuotas» |
| Consejos genéricos | Cada consejo muestra la cuenta que lo justifica y propone una sola acción |
| Te enterás después de comprar | «¿Lo compro?» simula contado, un pago y cuotas antes de decidir |

## Qué cubre

- **Formas de pago:** efectivo, débito, transferencia, débito automático, QR o billetera, crédito y cuotas; también dólares.
- **Gastos:** cotidianos, fijos (mensuales a anuales), tarjetas con cierre y vencimiento, pago parcial con interés.
- **Ahorro:** metas con aporte por mes y por día, fondo para imprevistos, compras «en la orilla» por 48 horas.
- **Aprender:** seis lecciones cortas que se prueban con números propios.
- **Nilo, el guía:** reglas propias siempre disponibles. Dentro de claude.ai, además, preguntas libres respondidas por Claude.

## Usarla

```bash
cd caudal && npm start
```

Abrí `http://localhost:4173`. No necesita instalar dependencias.

```bash
cd caudal && npm test
```

## Código

- `motor.js`: todos los cálculos, funciones puras sin pantalla.
- `app.js`: pantallas, formularios, guardado y chat.
- `app.css`, `index.html`: diseño e ilustraciones.
- `test/motor.test.js`: pruebas del motor.

## Cómo se calcula

- **Hoy podés gastar:** el mayor gasto diario parejo que, en ninguno de los próximos 31 días, deja la plata por debajo del colchón.
- **Nivel del río:** saldos, más cobros y menos pagos con fecha, menos el gasto cotidiano promedio de los últimos 30 días (sin compras de más del 15% del ingreso).
- **En plata de hoy:** las cuotas futuras se descuentan por la inflación mensual cargada en Ajustes.

## Límites

- No se conecta con bancos ni billeteras: los movimientos se anotan a mano.
- Fuera de claude.ai, los datos quedan solo en el navegador y el chat responde únicamente con las cuentas de la app.
- Las tasas de Ajustes son referencias de diciembre de 2026 y no se actualizan solas.
- El interés de la tarjeta no incluye IVA ni comisiones.
- Es una guía educativa, no asesoramiento financiero profesional.
