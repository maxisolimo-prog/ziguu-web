# Ziguu · Registro y autologin desde la web

15/12/2026 · Propuesta para revisar con Matías y Maxi.

Doc vivo: https://claude.ai/artifact/8o2xwfpt7Si62DSu2GN8Yf · Mockup: https://claude.ai/artifact/X1LU3KFuuXnzpBjnW1apYZ

Registro abierto en la web para compradores y proveedores, con 6 o 7 campos, Cloudflare Turnstile y autologin inmediato a un "modo inicial" que muestra poco y no puede escribirle a terceros hasta verificar el email. Faltan 6 decisiones tuyas; abajo va mi recomendación para cada una.

## Decisiones para Matías

| # | Decisión | Recomiendo | Alternativa |
| --- | --- | --- | --- |
| 1 | ¿Registro abierto o solo con código? | Abierto, con un código de invitación opcional. Cambia lo decidido el 10/12 (alta de compradores solo por invitación). | Solo con código: menos abuso, pero va contra "barrera abajo". |
| 2 | ¿Quién habilita el sistema completo? | Con código válido: automático al verificar el email. Sin código: el equipo Ziguu aprueba con 1 clic desde un panel. | Todo automático, o todo manual. |
| 3 | ¿CUIT obligatorio para ambos roles? | Sí. Evita empresas duplicadas (tu regla del 10/12) y es la base de OCs y facturas. | Pedirlo recién al emitir la primera OC (más fácil, pero duplica empresas). |
| 4 | ¿Autologin antes de verificar el email? | Sí: entra al instante y verifica con el código de 6 dígitos (mail `verificar-email` ya diseñado). Sin verificar no envía nada a nadie. | Verificar primero y después entrar (30 segundos más, menos conversión). |
| 5 | ¿Login con Google? | Todavía no. Sumarlo cuando haya volumen. | Sumarlo ahora: más rápido, pero no trae CUIT ni WhatsApp. |
| 6 | ¿Mostrar datos de la red (precios anónimos) en el modo inicial? | Sí, pero con datos de ejemplo hasta publicar las Bases y condiciones. | Ocultarlo hasta tenerlas. |

Captcha: recomiendo Cloudflare Turnstile salvo que prefieras otro. Es gratis sin tope de verificaciones e invisible para el usuario ([planes de Turnstile](https://developers.cloudflare.com/turnstile/plans/)). hCaptcha sirve igual, pero a veces muestra el desafío de imágenes.

Antes de salir: el formulario pide aceptar las Bases y condiciones. Maxi tendría una versión; hay que confirmar que cubra compartir datos anónimos entre empresas y publicarla en una URL para enlazarla desde el formulario.

## Flujo: de la web al autologin

El usuario entra a la app apenas manda el formulario, sin esperar ningún mail. Lo que se gana después (verificar, código o aprobación) solo destraba funciones.

Flujo:

1. Formulario web (rol, datos, Turnstile) → el servidor valida captcha y límites.
2. ¿El CUIT ya existe? Sí → pedido de acceso al admin de esa empresa (o reclamo del perfil precargado). No → se crea la cuenta y la sesión (autologin) en modo inicial.
3. El usuario verifica el email con el código de 6 dígitos.
4. ¿Vino con código de invitación? Sí → acceso completo. No → aprobación del equipo Ziguu (1 clic en el panel) → acceso completo.

El link de la web lleva el rol y el código en la URL (`/registro?rol=proveedor`, `/registro?codigo=K7M2Q9`), así las landings de eventos y las invitaciones llegan con todo precargado. Si el CUIT ya existe, nunca se crea una empresa nueva. Si esa empresa ya tiene usuarios, su admin recibe el pedido y lo suma al equipo. Si es un proveedor que un comprador cargó antes (alta precargada) y nadie lo reclamó, quien se registra reclama ese perfil y hereda sus solicitudes de cotización.

## Campos por rol

Una sola pantalla con dos pestañas, "Compro materiales" y "Vendo materiales". Se pide solo lo que hace falta para entrar y no duplicar empresas; el resto se completa adentro, de a una pregunta por vez.

| Campo | Comprador | Proveedor | Para qué |
| --- | --- | --- | --- |
| Nombre y apellido | Obligatorio | Obligatorio | Saludo, firma de OCs y mails |
| Email de trabajo | Obligatorio | Obligatorio | Login, código de verificación, recuperar contraseña |
| WhatsApp (celular) | Obligatorio | Obligatorio | Canal principal de Ziguu (pedidos y avisos) |
| Contraseña (mín. 8) | Obligatorio | Obligatorio | Login. Se rechazan las contraseñas más comunes. |
| CUIT de la empresa | Obligatorio | Obligatorio | Evita duplicados; se valida el dígito verificador |
| Empresa (nombre comercial) | Obligatorio | Obligatorio | Cómo la ven los demás en la red |
| Rubros que vendés | No | Obligatorio (chips, varios) | Lo encuentran por material en la red |
| Código de invitación | Opcional | Opcional | Acceso completo directo |
| Acepto Bases y condiciones | Obligatorio | Obligatorio | Cubre compartir datos anónimos de la red |

Se pregunta adentro, después de entrar: obras en curso y rol en compras (comprador), zonas de entrega y logo (proveedor), razón social y condición frente al IVA (ambos, cuando emiten o reciben la primera OC). Gmail y otros correos gratis se aceptan, porque muchos corralones los usan; solo se bloquean los correos descartables.

## Antiabuso

El riesgo principal no es un bot creando cuentas, sino una cuenta nueva usando el número de WhatsApp de Ziguu para mandar spam: Meta baja la calificación del número o lo bloquea. Por eso las cuentas nuevas no le escriben a nadie hasta verificar, y después tienen tope.

| Capa | Qué hace | Regla propuesta |
| --- | --- | --- |
| Cloudflare Turnstile | Frena bots sin molestar a personas | Token validado en el servidor (siteverify); sin token válido no se crea nada |
| Honeypot + tiempo mínimo | Frena bots simples | Campo oculto que debe venir vacío; formulario enviado en menos de 3 s se rechaza |
| Límite por IP | Frena altas masivas | 5 registros por hora por IP; 10 intentos de código por hora por cuenta |
| Correos descartables | Frena cuentas truchas | Lista pública de dominios descartables, actualizada cada mes |
| CUIT | Frena datos inventados y duplicados | Dígito verificador; si ya existe, pedido de acceso al admin |
| Email verificado | Habilita escribir a terceros | Sin verificar: no envía pedidos ni invitaciones |
| Tope de cuenta nueva | Protege el número de WhatsApp | Hasta aprobación: 1 pedido por día, a 5 proveedores como máximo |
| Limpieza | Saca cuentas abandonadas | Sin verificar a los 7 días: se borra |

Si el email ya tiene cuenta, la pantalla no lo dice: muestra el mismo mensaje que un alta nueva y manda por mail un link para entrar. Así nadie puede averiguar quién usa Ziguu probando emails.

## Vista básica después del registro

El modo inicial muestra el valor de Ziguu con un ejemplo y deja hacer una sola cosa real por rol. Lo demás se ve en el menú como bloqueado, con "Se habilita cuando activamos tu cuenta" y un botón de WhatsApp para hablar con el equipo.

|  | Comprador | Proveedor |
| --- | --- | --- |
| Arriba | Checklist de 3 pasos: verificar email, cargar proveedores, primer pedido | Checklist: verificar email, completar perfil (rubros, zonas, logo), subir lista de precios |
| Ejemplo | Pedido de muestra con la matriz comparativa y el ahorro por ítem (solo lectura) | Solicitud de cotización de muestra para ver cómo se cotiza |
| Acción real | Crear un pedido y mandarlo a sus proveedores (con el tope de cuenta nueva) | Cotizar las solicitudes que le lleguen; ver su posición en la puja (nunca precios ni nombres de otros) |
| Dato de la red | Precio reciente del cemento 25 kg en la red (anónimo) | Demanda de la semana en su rubro y zona (anónima) |
| Bloqueado | OCs y exportación a Bejerman, Facturas, Auditor IA, Acopios, integraciones, equipo | Recibir OCs, facturación, tablero de ventas, "lo que más se vende" |

Un proveedor que llega por la invitación de un comprador ya entra con esa solicitud real arriba de todo, en lugar de la de muestra. El [mockup](https://claude.ai/artifact/X1LU3KFuuXnzpBjnW1apYZ) tiene el formulario (con las pestañas comprador/proveedor funcionando) y las dos vistas. La página real de registro en la web mantiene favicon, meta description e imagen OG como el resto del sitio.

En todo lo que ve el usuario (formulario, mails, app) se dice solo "código de invitación": nunca se nombra CEDUC ni otro origen. El origen de cada código queda solo en el panel interno.

## Para Maxi: notas técnicas

- La web es estática (repo `ziguu-web`): el formulario hace POST a un endpoint de la app (por ejemplo `POST /api/registro`), que valida todo y responde con la URL de entrada.
- Autologin: la app crea la sesión y redirige a `app.ziguu.com/inicio` con un token de un solo uso que vence en 60 segundos; la cookie de sesión queda `HttpOnly`, `Secure`, `SameSite=Lax`. Nunca poner la contraseña ni datos personales en la URL.
- Turnstile: site key en la web, secret solo en el servidor; validar el token contra siteverify antes de cualquier otra cosa.
- Estado de la cuenta: un campo `nivel` con `inicial` → `verificada` → `completa`. Cada función del sistema chequea el nivel, así el menú bloqueado y los topes salen de un solo lugar.
- CUIT: validar el dígito verificador (módulo 11) en el navegador y en el servidor. Más adelante se puede completar la razón social desde el padrón de ARCA.
- Mails que ya existen en `emails/`: `verificar-email`, `bienvenida-comprador`, `bienvenida-proveedor`. Falta uno nuevo: "pedido de acceso a tu empresa" para el admin cuando el CUIT ya existe.
- Panel interno: lista de cuentas en modo inicial con botón Aprobar, origen (qué código usó, o si llegó solo) y datos de contacto.
- Medir el embudo desde el día uno: visita a /registro → cuenta creada → email verificado → primer pedido (comprador) o primera cotización (proveedor), separado por rol y por origen. Son los números para mostrar volumen.
- Más adelante, cuando las plantillas de Meta estén aprobadas: verificar también el WhatsApp con un código, sobre todo en proveedores.
