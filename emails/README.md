# Correos transaccionales de Ziguu

33 correos con la estética de la web (negro violáceo, degradé magenta → coral → naranja, Space Grotesk / Inter / JetBrains Mono). Cada uno viene en tres versiones:

- `plantillas/oscuro/<id>.html`: **versión recomendada**, siempre oscura como la web; los modos oscuros de Gmail/Outlook no la rompen.
- `plantillas/claro/<id>.html`: alternativa clara; en Apple Mail, iOS y Outlook Mac pasa sola a oscuro.
- `plantillas/texto/<id>.txt`: versión en texto plano. **Mandala siempre** como parte `text/plain` del mismo correo (multipart/alternative): baja la chance de caer en spam.

Otros archivos:

- `catalogo.json`: por correo, destinatario, qué lo dispara, horario, regla de envío, adjuntos, si lleva baja, asunto, preheader y variables.
- `preview/index.html`: vista previa navegable con datos de ejemplo (`python3 -m http.server` dentro de `emails/`).
- `assets/logo-ziguu.png`: logo (240×120, se muestra a 104×52). Subilo a una URL pública y pasala como `assets_url`.
- `fuente/`: el generador. `pip install chevron` y `python3 build.py <salida> <salida_preview>`; después `python3 make_readme.py <salida>`. Si cambiás un componente, se regeneran todas.

## Cómo usarlas

Plantillas **Mustache** (Handlebars, mustache.js, chevron, etc.): `{{variable}}` texto escapado, `{{#lista}}…{{/lista}}` filas repetidas, `{{#cond}}…{{/cond}}` y `{{^cond}}…{{/cond}}` bloques opcionales. Variables comunes: `assets_url`, `url_app` (Ziguu o el portal), `url_preferencias`, `url_ayuda` y, en los avisos que lo llevan, `url_baja`.

## Tildes y eñes (importante)

Todo es UTF-8. Si en el asunto ves «Restablec? tu contrase?a», el problema no es la plantilla sino cómo se arma el correo al enviarlo:

- **Asunto**: tiene que ir codificado según RFC 2047, por ejemplo `Subject: =?UTF-8?B?UmVzdGFibGVjw6kgdHUgY29udHJhc2XDsWEgZGUgWmlndXU=?=`. Las librerías lo hacen solas si les decís que el texto es UTF-8: Nodemailer lo hace por defecto (no armes el header a mano), PHPMailer necesita `$mail->CharSet = 'UTF-8';`, Python `email.message.EmailMessage` lo hace solo, Laravel/Symfony Mailer también. Si usás una API (SES, SendGrid, Resend, Postmark), mandá el asunto como string UTF-8 en el JSON, sin pasarlo por `utf8_decode` ni latin-1.
- **Cuerpo**: `Content-Type: text/html; charset=UTF-8` y `text/plain; charset=UTF-8`, con `Content-Transfer-Encoding: quoted-printable` o `base64`.
- **Archivos**: leé las plantillas como UTF-8 (`fs.readFileSync(path, 'utf8')`, `open(path, encoding='utf-8')`).
- **Remitente con nombre**: si el nombre lleva tilde, también va codificado (`=?UTF-8?B?...?=`).

## Reglas de envío (resumen)

1. **Horario laboral**: los avisos que no son urgentes salen de lunes a sábado de 8 a 20 h (Córdoba); fuera de horario quedan en cola para las 8:00. Seguridad, accesos y OC salen al momento.
2. **WhatsApp primero**: para el proveedor, WhatsApp es el canal principal. Si ya abrió el link o respondió por WhatsApp, no se le manda el mismo aviso por correo; los recordatorios por correo van solo si el WhatsApp no se leyó en 2 h.
3. **Agrupar**: nunca un correo por evento cuando pueden ser muchos (cotizaciones recibidas cada 2 h, confirmaciones de OC cada 1 h, superaciones de precio cada 6 h, alertas del auditor en un resumen diario, facturas de un lote en un solo correo). Si el usuario tiene la app abierta, no se manda el aviso de cotización.
4. **Baja**: los avisos marcados con baja llevan el enlace en el pie y además los headers `List-Unsubscribe: <{{url_baja}}>, <mailto:baja@ziguu.com>` y `List-Unsubscribe-Post: List-Unsubscribe=One-Click` (Gmail y Yahoo los exigen). Seguridad, accesos, OC y facturación no llevan baja.
5. **Remitente**: `Ziguu <avisos@ziguu.com>` con SPF, DKIM y DMARC en el dominio. Reply-To al comprador o proveedor que corresponda (consultas, OC) o a soporte.
6. **Adjuntos**: la OC al proveedor lleva el PDF adjunto además del link.

## Datos de la red

`resumen-semanal` y `resultado-sin-adjudicar` traen un bloque «En la red Ziguu» con datos agregados y anónimos (variación de precios por material, demanda por zona). Depende de que las Bases y condiciones habiliten compartir datos agregados entre empresas; si no están listas, mandá la lista vacía y el bloque igual se ve sin filas, o sacalo de la plantilla.

## Compatibilidad

Tablas y CSS en línea, máximo 600 px. Botones con VML redondeado para Outlook de Windows y degradé en el resto. Las fuentes de Google cargan en Apple Mail/iOS; en Gmail y Outlook caen a Arial. Antes de salir, probarlas en Gmail (web y app), Outlook y Apple Mail.

Reglas de producto: a un proveedor nunca se le muestran precios ni nombres de otros proveedores (solo posición y % de distancia). Los correos de comisión solo se usan cuando se active la comisión de proveedores.

## Catálogo

### Cuenta y acceso

| Archivo | Correo | Para | Dispara | Horario | Regla de envío | Asunto | Prioridad |
|---|---|---|---|---|---|---|---|
| `invitacion-empresa` | Invitación a Ziguu | Comprador nuevo (alta por invitación) | Alguien de Ziguu o un miembro de una cámara invita a una empresa nueva con código/token. | Inmediato, a cualquier hora. | Una por empresa. Si además va por WhatsApp, el correo sale igual porque trae el código. | `{{invitador}} te invitó a comprar con Ziguu` | Imprescindible |
| `invitacion-equipo` | Invitación al equipo | Usuario invitado por un admin de la empresa | Un admin agrega un usuario a su organización (Usuarios y roles). | Inmediato, a cualquier hora. | Una por usuario; se puede reenviar a mano desde Usuarios. | `{{invitador}} te sumó al equipo de compras de {{empresa}}` | Imprescindible |
| `verificar-email` | Verificar correo | Cualquier usuario nuevo (comprador o proveedor) | Alta de cuenta o cambio de email. | Inmediato, a cualquier hora. | Siempre por correo, nunca se agrupa. | `{{codigo}} es tu código de Ziguu` | Imprescindible |
| `bienvenida-comprador` | Bienvenida (comprador) | Comprador que terminó el alta | Primer ingreso / alta completa de una empresa compradora. | Inmediato, a cualquier hora. | Una sola vez, después del alta. | `{{nombre}}, te damos la bienvenida a Ziguu` | Imprescindible |
| `recuperar-contrasena` | Recuperar contraseña | Cualquier usuario | El usuario toca «Olvidé mi contraseña». | Inmediato, a cualquier hora. | Siempre por correo, nunca se agrupa. | `Restablecé tu contraseña de Ziguu` | Imprescindible |
| `contrasena-cambiada` | Contraseña cambiada | Cualquier usuario | Se cambió la contraseña (por reset o desde el perfil). | Inmediato, a cualquier hora. | Siempre por correo, nunca se agrupa. | `Tu contraseña de Ziguu cambió` | Imprescindible |
| `nuevo-inicio-sesion` | Inicio de sesión nuevo | Cualquier usuario | Ingreso desde un dispositivo o navegador que no se usó antes. | Inmediato, a cualquier hora. | Máximo 1 por dispositivo nuevo. | `Nuevo ingreso a tu cuenta de Ziguu` | Recomendado |

### Comprador

| Archivo | Correo | Para | Dispara | Horario | Regla de envío | Asunto | Prioridad |
|---|---|---|---|---|---|---|---|
| `cotizacion-recibida` | Llegó una cotización | Comprador que creó el pedido | Un proveedor envía su cotización (portal, link de WhatsApp o PDF/foto leído por IA). | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Solo la primera cotización de cada pedido avisa al toque; las siguientes se juntan en un aviso cada 2 h. Cuando responden todos va «Comparativa lista» en su lugar. Si el comprador tiene Ziguu abierto, no se manda. Con baja. | `{{proveedor}} cotizó el Pedido #{{pedido}}` | Imprescindible |
| `comparativa-lista` | Comparativa lista | Comprador que creó el pedido | Respondieron todos los proveedores o venció el plazo del pedido. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Una vez por pedido. Con baja. | `Pedido #{{pedido}}: ahorrás {{ahorro}} comprando por ítem` | Imprescindible |
| `pedido-sin-respuesta` | Proveedores sin responder | Comprador que creó el pedido | Faltan 24 h para el cierre y hay proveedores que no cotizaron. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Una vez por pedido, 24 h antes del cierre. Con baja. | `{{faltan}} proveedores todavía no cotizaron el Pedido #{{pedido}}` | Imprescindible |
| `oc-emitidas` | Órdenes de compra emitidas | Comprador (y admin / contable en copia) | Se generan las OC de un pedido (una por proveedor). | Inmediato, a cualquier hora. | Uno por tanda de OC del mismo pedido. Adjunto: Opcional: Excel del importador Bejerman. | `Emitiste {{cant_oc}} órdenes de compra del Pedido #{{pedido}}` | Imprescindible |
| `oc-confirmada` | Proveedor confirmó la OC | Comprador que emitió la OC | El proveedor confirma (o rechaza) la OC desde su portal. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Confirmaciones del mismo pedido se juntan en ventanas de 1 h. Con baja. | `{{proveedor}} confirmó la OC {{numero}}` | Recomendado |
| `oc-rechazada` | OC rechazada o modificada | Comprador que emitió la OC | El proveedor rechaza la OC o propone cambios (precio, cantidad, fecha) desde su portal. | Inmediato, a cualquier hora. | Uno por OC. También avisa en la app. | `{{proveedor}} {{accion}} la OC {{numero}}` | Imprescindible |
| `factura-con-diferencias` | Factura con diferencias | Comprador / administración | Se carga una factura (IA) vinculada a una OC y no coincide en precio, cantidad o IVA. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Si la factura vino en un lote, va dentro de «Lote procesado» y no por separado. Con baja. | `La factura de {{proveedor}} no coincide con la OC {{oc}}` | Imprescindible |
| `facturas-lote` | Lote de facturas procesado | Quien subió el ZIP/RAR | Termina la lectura con IA de una carga masiva de facturas. | Inmediato, a cualquier hora. | Al terminar de leer el lote. Con baja. | `Procesamos {{total}} facturas: {{revisar}} para revisar` | Recomendado |
| `alerta-auditor` | Alerta del Auditor IA | Admin / responsable de compras | El Auditor IA detecta un precio fuera de rango, una factura duplicada o una compra fuera de lo habitual. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Resumen diario a las 8:00 con todas las alertas; solo las facturas duplicadas avisan al momento. Con baja. | `Auditor IA: {{titulo}}` | Recomendado |
| `acopio-saldo` | Acopio por agotarse | Comprador / jefe de obra | El saldo de un acopio baja del umbral (ej. 20%) o está por vencer. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Una vez al bajar del 20%, otra al 5% y 15 días antes de que venza. Con baja. | `Acopio de {{material}} en {{proveedor}}: queda {{pct}}%` | Recomendado |
| `resumen-semanal` | Resumen semanal de ahorro | Admin y dueños de la empresa | Todos los lunes a las 8:00, si hubo actividad la semana anterior. | Lunes 8:00. | Solo si hubo actividad la semana anterior. Con baja. | `Esta semana ahorraste {{ahorro}} en {{empresa}}` | Recomendado |

### Proveedor

| Archivo | Correo | Para | Dispara | Horario | Regla de envío | Asunto | Prioridad |
|---|---|---|---|---|---|---|---|
| `invitacion-proveedor` | Invitación al portal | Proveedor que un comprador cargó en su maestro | El comprador agrega un proveedor (uno por uno o por importación masiva) y ese CUIT todavía no tiene cuenta. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Una por CUIT aunque el comprador cargue 2 vendedores; si el CUIT ya tiene cuenta no se manda y se vincula solo. Las importaciones masivas salen en tandas de 50 por hora. | `{{empresa_compradora}} te sumó como proveedor en Ziguu` | Imprescindible |
| `bienvenida-proveedor` | Cuenta de proveedor activa | Proveedor que se registró | Se valida el alta del proveedor (CUIT) en el portal. | Inmediato, a cualquier hora. | Una sola vez, al validar el CUIT. | `Tu cuenta de proveedor en Ziguu está activa` | Imprescindible |
| `solicitud-cotizacion` | Pedido de cotización | Proveedor (además del WhatsApp) | Un comprador envía un pedido al proveedor. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Sale junto con el WhatsApp (canal principal). Pedidos cargados fuera de horario salen a las 8:00. | `{{empresa_compradora}} te pide cotización: {{items_total}} ítems para {{obra}}` | Imprescindible |
| `recordatorio-cotizacion` | Recordatorio para cotizar | Proveedor que no cotizó | Faltan 24 h (y 2 h) para el cierre y el proveedor no cotizó. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | WhatsApp primero; por correo solo si el WhatsApp no se leyó en 2 h. Máximo 2 por pedido. No se manda si ya abrió el link. Con baja. | `Quedan {{quedan}} para cotizar a {{empresa_compradora}}` | Imprescindible |
| `cotizacion-enviada` | Cotización enviada | Proveedor que cotizó | El proveedor envía (o modifica) su cotización. | Inmediato, a cualquier hora. | Si cotizó respondiendo por WhatsApp (PDF o foto), se confirma por WhatsApp y no por correo. | `Recibimos tu cotización para {{empresa_compradora}}` | Imprescindible |
| `puja-superada` | Te superaron en precio | Proveedor que cotizó y dejó de ser el mejor en algún ítem | Mientras el pedido está abierto, otra cotización mejora el precio en ítems donde iba primero. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Máximo 1 cada 6 h por pedido, juntando todos los ítems superados. Con baja. | `Te superaron en {{cant}} ítems del pedido de {{empresa_compradora}}` | Recomendado |
| `pedido-cancelado` | Pedido cancelado | Proveedores que recibieron el pedido | El comprador cancela un pedido abierto. | Inmediato, a cualquier hora. | Junto con el WhatsApp, solo a quienes recibieron el pedido. | `{{empresa_compradora}} canceló el Pedido #{{pedido}}` | Recomendado |
| `oc-recibida` | Nueva orden de compra | Proveedor ganador | El comprador emite una OC a este proveedor. | Inmediato, a cualquier hora. | Junto con el WhatsApp. Lleva el PDF de la OC adjunto. Adjunto: PDF de la OC (oc-{{numero}}.pdf). | `Nueva orden de compra de {{empresa_compradora}}: {{total}}` | Imprescindible |
| `resultado-sin-adjudicar` | Esta vez no ganaste | Proveedor que cotizó y no recibió OC | Se cierra el pedido y el proveedor no ganó ningún ítem. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Una vez, al cerrar el pedido. Con baja. | `Resultado del pedido de {{empresa_compradora}}` | Recomendado |
| `recordatorio-entrega` | Recordatorio de entrega | Proveedor con entrega al día siguiente (copia al jefe de obra) | Día hábil anterior a la fecha de entrega de una OC confirmada. | Día hábil anterior a la entrega, 8:00. | Al proveedor, con copia al jefe de obra. Con baja. | `Mañana entregás la OC {{numero}} en {{obra}}` | Recomendado |
| `factura-pendiente` | Falta la factura | Proveedor con OC entregada sin factura | Pasaron X días desde la entrega (remito) y no hay factura cargada para la OC. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | A los 3 días de la entrega y otra vez a los 7. Después, solo en el portal. Con baja. | `Cargá la factura de la OC {{numero}} para cobrar` | Recomendado |
| `incidente-entrega` | Incidente en una entrega | Proveedor (copia al comprador) | La obra o el comprador registra un incidente (faltante, rotura, demora) sobre una OC. | Inmediato, a cualquier hora. | Junto con el WhatsApp. Copia al comprador. | `Incidente en la OC {{numero}}: {{tipo}}` | Recomendado |
| `nueva-consulta` | Nueva consulta / mensaje | Proveedor o comprador (sirve en los dos sentidos) | Alguien escribe una consulta en un pedido u OC. | Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente. | Solo si no la leyó en la app o el portal en 10 minutos; los mensajes del mismo hilo se juntan. Con baja. | `{{autor}} te escribió sobre el Pedido #{{pedido}}` | Recomendado |
| `resumen-comision` | Resumen mensual de comisión | Proveedor con OCs en el mes (admin de su cuenta) | Día 1 de cada mes, si la comisión de proveedores está activada. | Día 1 de cada mes, 9:00. | Solo con la comisión de proveedores activada. | `Tu resumen de {{mes}} en Ziguu: {{ocs}} órdenes por {{vendido}}` | Cuando se active |
| `acceso-pausado` | Acceso pausado por pago | Proveedor con comisión impaga después del día 5 | Día 6 del mes con saldo pendiente (comisión activada). | Día 6 de cada mes, 9:00. | Solo con la comisión activada y saldo impago. | `Pausamos los pedidos nuevos de tu cuenta` | Cuando se active |
