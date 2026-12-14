# Correos transaccionales de Ziguu

29 plantillas HTML listas para enviar, con la estética de la web (negro violáceo, degradé magenta → coral → naranja, Space Grotesk / Inter / JetBrains Mono).

- `plantillas/oscuro/`: versión principal, siempre oscura como la web. No la invierten los modos oscuros de Gmail/Outlook.
- `plantillas/claro/`: alternativa clara; en Apple Mail, iOS y Outlook Mac pasa sola a oscuro si el usuario usa modo oscuro.
- `preview/`: las mismas plantillas con datos de ejemplo. Abrí `preview/index.html` (con `python3 -m http.server`) para navegarlas.
- `catalogo.json`: cada correo con destinatario, disparador, asunto, preheader y variables.
- `assets/logo-ziguu.png`: logo (240×120, se muestra a 104×52). Subilo a una URL pública y pasala como `assets_url`.
- `fuente/`: el generador (`python3 build.py <salida_plantillas> <salida_preview>`, requiere `pip install chevron`). Si cambiás un componente, regenerás las 29.

## Cómo usarlas

Son plantillas **Mustache** (compatibles con Handlebars, mustache.js, chevron, etc.):

- `{{variable}}` texto (se escapa).
- `{{#lista}}…{{/lista}}` repite filas (ítems, OCs, diferencias).
- `{{#cond}}…{{/cond}}` / `{{^cond}}…{{/cond}}` muestran u ocultan un bloque.

Variables comunes a todas: `assets_url`, `url_app` (Ziguu o el portal de proveedores), `url_preferencias`, `url_ayuda`. El asunto y el preheader de cada correo están en `catalogo.json` y también en el `<title>`/primer `<div>` oculto de cada archivo.

Remitente sugerido: `Ziguu <avisos@ziguu.com>` con SPF, DKIM y DMARC configurados en el dominio. Responder-a: el comprador o soporte según el correo.

## Compatibilidad

Maquetadas con tablas y CSS en línea, ancho máximo 600 px, botones con color sólido de respaldo para Outlook (el degradé se ve en Gmail, Apple Mail, iOS y Outlook nuevo). Las fuentes de Google cargan en Apple Mail/iOS; en Gmail y Outlook caen a Arial. Probadas en Chrome de escritorio y a 390 px de ancho; antes de salir conviene pasarlas por Litmus o Email on Acid.

Reglas de producto respetadas: a un proveedor nunca se le muestran precios ni nombres de otros proveedores (solo posición y % de distancia); los correos de comisión solo se activan cuando se prenda la comisión de proveedores.

## Catálogo

### Cuenta y acceso

| Archivo | Correo | Para | Cuándo | Asunto | Prioridad |
|---|---|---|---|---|---|
| `invitacion-empresa.html` | Invitación a Ziguu | Comprador nuevo (alta por invitación) | Alguien de Ziguu o un miembro de una cámara invita a una empresa nueva con código/token. | `{{invitador}} te invitó a comprar con Ziguu` | Imprescindible |
| `invitacion-equipo.html` | Invitación al equipo | Usuario invitado por un admin de la empresa | Un admin agrega un usuario a su organización (Usuarios y roles). | `{{invitador}} te sumó al equipo de compras de {{empresa}}` | Imprescindible |
| `verificar-email.html` | Verificar correo | Cualquier usuario nuevo (comprador o proveedor) | Alta de cuenta o cambio de email. | `{{codigo}} es tu código de Ziguu` | Imprescindible |
| `bienvenida-comprador.html` | Bienvenida (comprador) | Comprador que terminó el alta | Primer ingreso / alta completa de una empresa compradora. | `Bienvenido a Ziguu, {{nombre}}` | Imprescindible |
| `recuperar-contrasena.html` | Recuperar contraseña | Cualquier usuario | El usuario toca «Olvidé mi contraseña». | `Restablecé tu contraseña de Ziguu` | Imprescindible |
| `contrasena-cambiada.html` | Contraseña cambiada | Cualquier usuario | Se cambió la contraseña (por reset o desde el perfil). | `Tu contraseña de Ziguu cambió` | Imprescindible |
| `nuevo-inicio-sesion.html` | Inicio de sesión nuevo | Cualquier usuario | Ingreso desde un dispositivo o navegador que no se usó antes. | `Nuevo ingreso a tu cuenta de Ziguu` | Recomendado |

### Comprador

| Archivo | Correo | Para | Cuándo | Asunto | Prioridad |
|---|---|---|---|---|---|
| `cotizacion-recibida.html` | Llegó una cotización | Comprador que creó el pedido | Un proveedor envía su cotización (portal, link de WhatsApp o PDF/foto leído por IA). | `{{proveedor}} cotizó el Pedido #{{pedido}}` | Imprescindible |
| `comparativa-lista.html` | Comparativa lista | Comprador que creó el pedido | Respondieron todos los proveedores o venció el plazo del pedido. | `Pedido #{{pedido}}: ahorrás {{ahorro}} comprando por ítem` | Imprescindible |
| `pedido-sin-respuesta.html` | Proveedores sin responder | Comprador que creó el pedido | Faltan 24 h para el cierre y hay proveedores que no cotizaron. | `{{faltan}} proveedores todavía no cotizaron el Pedido #{{pedido}}` | Imprescindible |
| `oc-emitidas.html` | Órdenes de compra emitidas | Comprador (y admin / contable en copia) | Se generan las OC de un pedido (una por proveedor). | `Emitiste {{cant_oc}} órdenes de compra del Pedido #{{pedido}}` | Imprescindible |
| `oc-confirmada.html` | Proveedor confirmó la OC | Comprador que emitió la OC | El proveedor confirma (o rechaza) la OC desde su portal. | `{{proveedor}} confirmó la OC {{numero}}` | Recomendado |
| `factura-con-diferencias.html` | Factura con diferencias | Comprador / administración | Se carga una factura (IA) vinculada a una OC y no coincide en precio, cantidad o IVA. | `La factura de {{proveedor}} no coincide con la OC {{oc}}` | Imprescindible |
| `facturas-lote.html` | Lote de facturas procesado | Quien subió el ZIP/RAR | Termina la lectura con IA de una carga masiva de facturas. | `Procesamos {{total}} facturas: {{revisar}} para revisar` | Recomendado |
| `alerta-auditor.html` | Alerta del Auditor IA | Admin / responsable de compras | El Auditor IA detecta un precio fuera de rango, una factura duplicada o una compra fuera de lo habitual. | `Auditor IA: {{titulo}}` | Recomendado |
| `acopio-saldo.html` | Acopio por agotarse | Comprador / jefe de obra | El saldo de un acopio baja del umbral (ej. 20%) o está por vencer. | `Acopio de {{material}} en {{proveedor}}: queda {{pct}}%` | Recomendado |
| `resumen-semanal.html` | Resumen semanal de ahorro | Admin y dueños de la empresa | Todos los lunes a las 8:00, si hubo actividad la semana anterior. | `Esta semana ahorraste {{ahorro}} en {{empresa}}` | Recomendado |

### Proveedor

| Archivo | Correo | Para | Cuándo | Asunto | Prioridad |
|---|---|---|---|---|---|
| `solicitud-cotizacion.html` | Pedido de cotización | Proveedor (además del WhatsApp) | Un comprador envía un pedido al proveedor. | `{{empresa_compradora}} te pide cotización: {{items_total}} ítems para {{obra}}` | Imprescindible |
| `recordatorio-cotizacion.html` | Recordatorio para cotizar | Proveedor que no cotizó | Faltan 24 h (y 2 h) para el cierre y el proveedor no cotizó. | `Quedan {{quedan}} para cotizar a {{empresa_compradora}}` | Imprescindible |
| `cotizacion-enviada.html` | Cotización enviada | Proveedor que cotizó | El proveedor envía (o modifica) su cotización. | `Recibimos tu cotización para {{empresa_compradora}}` | Imprescindible |
| `puja-superada.html` | Te superaron en precio | Proveedor que cotizó y dejó de ser el mejor en algún ítem | Mientras el pedido está abierto, otra cotización mejora el precio en ítems donde iba primero. | `Te superaron en {{cant}} ítems del pedido de {{empresa_compradora}}` | Recomendado |
| `oc-recibida.html` | Nueva orden de compra | Proveedor ganador | El comprador emite una OC a este proveedor. | `Nueva orden de compra de {{empresa_compradora}}: {{total}}` | Imprescindible |
| `resultado-sin-adjudicar.html` | Esta vez no ganaste | Proveedor que cotizó y no recibió OC | Se cierra el pedido y el proveedor no ganó ningún ítem. | `Resultado del pedido de {{empresa_compradora}}` | Recomendado |
| `bienvenida-proveedor.html` | Cuenta de proveedor activa | Proveedor que se registró | Se valida el alta del proveedor (CUIT) en el portal. | `Tu cuenta de proveedor en Ziguu está activa` | Imprescindible |
| `factura-pendiente.html` | Falta la factura | Proveedor con OC entregada sin factura | Pasaron X días desde la entrega (remito) y no hay factura cargada para la OC. | `Cargá la factura de la OC {{numero}} para cobrar` | Recomendado |
| `incidente-entrega.html` | Incidente en una entrega | Proveedor (copia al comprador) | La obra o el comprador registra un incidente (faltante, rotura, demora) sobre una OC. | `Incidente en la OC {{numero}}: {{tipo}}` | Recomendado |
| `nueva-consulta.html` | Nueva consulta / mensaje | Proveedor o comprador (sirve en los dos sentidos) | Alguien escribe una consulta en un pedido u OC. | `{{autor}} te escribió sobre el Pedido #{{pedido}}` | Recomendado |
| `resumen-comision.html` | Resumen mensual de comisión | Proveedor con OCs en el mes (admin de su cuenta) | Día 1 de cada mes, si la comisión de proveedores está activada. | `Tu resumen de {{mes}} en Ziguu: {{ocs}} órdenes por {{vendido}}` | Cuando se active |
| `acceso-pausado.html` | Acceso pausado por pago | Proveedor con comisión impaga después del día 5 | Día 6 del mes con saldo pendiente (comisión activada). | `Pausamos los pedidos nuevos de tu cuenta` | Cuando se active |
