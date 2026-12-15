from components import *

IMP, REC, ACT = "Imprescindible", "Recomendado", "Cuando se active"

COMMON_VARS = {
    "assets_url": "URL pública donde están las imágenes (logo-ziguu.png)",
    "url_app": "URL de Ziguu (comprador) o del portal (proveedor)",
    "url_preferencias": "Pantalla de avisos por correo del usuario",
    "url_ayuda": "Ayuda / WhatsApp de soporte",
}
COMMON_SAMPLE = {
    "assets_url": "assets", "url_app": "https://ziguu.com", "url_preferencias": "https://ziguu.com/perfil/avisos",
    "url_ayuda": "https://ziguu.com/ayuda",
}

R_CUENTA = "Recibís este correo por una acción en tu cuenta de Ziguu."
R_COMPRA = "Recibís este correo porque sos parte del equipo de compras de {{empresa}} en Ziguu."
R_PROV = "Recibís este correo porque {{empresa_compradora}} te tiene como proveedor en Ziguu."
R_PROV2 = "Recibís este correo porque tenés cuenta de proveedor en Ziguu."

PEDIDO_ITEMS = [
    {"item": "Hierro 8 mm × 12 m", "cant": "120", "unidad": "barras"},
    {"item": "Cemento 25 kg", "cant": "300", "unidad": "bolsas"},
    {"item": "Malla 15×15 Ø4,2", "cant": "40", "unidad": "paneles"},
    {"item": "Ladrillo hueco 18", "cant": "2.500", "unidad": "u."},
    {"item": "Caño PVC 110", "cant": "60", "unidad": "u."},
]

E = []

# ============ CUENTA Y ACCESO ============

E.append(dict(
    id="invitacion-empresa", actor="Cuenta y acceso", name="Invitación a Ziguu", priority=IMP,
    to="Comprador nuevo (alta por invitación)",
    trigger="Alguien de Ziguu o un miembro de una cámara invita a una empresa nueva con código/token.",
    subject="{{invitador}} te invitó a comprar con Ziguu",
    preheader="Tu código de invitación vence el {{vence}}. Activalo en 2 minutos.",
    tag="Invitación", reason="Recibís este correo porque {{invitador}} te invitó a Ziguu.",
    body=[
        kicker("Te invitaron a Ziguu"),
        h1("Un pedido, muchos proveedores, un ganador por ítem."),
        p("Hola {{nombre}}, {{invitador}} te invitó a sumar a <strong>{{empresa}}</strong> a Ziguu. Mandás el pedido de la obra a todos tus proveedores por WhatsApp, Ziguu lee cada presupuesto y te muestra cuánto ahorrás comprando lo mejor de cada uno."),
        stats([("150+", "ítems por cotización"), ("10", "presupuestos en paralelo"), ("0", "instalaciones para tus proveedores")]),
        p("Tu código de invitación:", muted=True, size=14, mb=8),
        code("{{codigo}}"),
        button("Activar mi cuenta", "{{url_aceptar}}"),
        spacer(8),
        p("El código vence el {{vence}} y sirve para una sola empresa.", size=13, muted=True, mb=12),
        link_line("", "{{url_aceptar}}"),
    ],
    vars={"nombre": "Nombre del invitado", "invitador": "Quién invita", "empresa": "Empresa invitada", "codigo": "Código/token",
          "url_aceptar": "Link de alta con el token", "vence": "Fecha de vencimiento"},
    sample={"nombre": "Ignacio", "invitador": "José Luis Acevedo", "empresa": "Grupo Canter", "codigo": "ZG-7K4Q",
            "url_aceptar": "https://ziguu.com/alta?token=ZG-7K4Q", "vence": "21/12/2026"},
))

E.append(dict(
    id="invitacion-equipo", actor="Cuenta y acceso", name="Invitación al equipo", priority=IMP,
    to="Usuario invitado por un admin de la empresa",
    trigger="Un admin agrega un usuario a su organización (Usuarios y roles).",
    subject="{{invitador}} te sumó al equipo de compras de {{empresa}}",
    preheader="Entrás como {{rol}}. Creá tu contraseña para empezar.",
    tag="Equipo", reason="Recibís este correo porque {{invitador}} te agregó a {{empresa}} en Ziguu.",
    body=[
        kicker("Equipo de {{empresa}}"),
        h1("{{invitador}} te sumó a Ziguu"),
        p("Hola {{nombre}}, ya tenés lugar en el equipo de compras de <strong>{{empresa}}</strong>. Creá tu contraseña y vas a ver los pedidos, las cotizaciones y las órdenes de compra de tus obras."),
        kv([("Empresa", "{{empresa}}", False), ("Tu rol", "{{rol}}", False), ("Usuario", "{{email}}", False)]),
        button("Crear mi contraseña", "{{url_aceptar}}"),
        spacer(8),
        p("La invitación vence en 7 días. Si no esperabas este correo, podés ignorarlo.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "invitador": "Admin que invita", "empresa": "Organización", "rol": "Rol asignado",
          "email": "Email del invitado", "url_aceptar": "Link para crear contraseña"},
    sample={"nombre": "Lucía", "invitador": "Ignacio", "empresa": "Grupo Canter", "rol": "Compradora",
            "email": "lucia@grupocanter.com", "url_aceptar": "https://ziguu.com/invitacion/abc123"},
))

E.append(dict(
    id="verificar-email", actor="Cuenta y acceso", name="Verificar correo", priority=IMP,
    to="Cualquier usuario nuevo (comprador o proveedor)",
    trigger="Alta de cuenta o cambio de email.",
    subject="{{codigo}} es tu código de Ziguu",
    preheader="Ingresalo para confirmar tu correo. Vence en 15 minutos.",
    tag="Verificación", reason=R_CUENTA,
    body=[
        kicker("Confirmá tu correo"),
        h1("Tu código de verificación"),
        p("Hola {{nombre}}, ingresá este código en Ziguu para confirmar que <a href='mailto:{{email}}' style='color:@@ink@@;text-decoration:none;font-weight:600' class='z-ink'>{{email}}</a> es tuyo. Así podés recuperar tu cuenta si algún día olvidás la contraseña."),
        code("{{codigo}}"),
        p("También podés confirmar con un clic:", size=14, muted=True, mb=8),
        button("Confirmar mi correo", "{{url_verificar}}"),
        spacer(8),
        p("El código vence en 15 minutos. Si no fuiste vos, ignorá este correo.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "email": "Email a verificar", "codigo": "Código de 6 dígitos", "url_verificar": "Link de verificación"},
    sample={"nombre": "Ignacio", "email": "ignacio@grupocanter.com", "codigo": "482 915", "url_verificar": "https://ziguu.com/verificar?t=x"},
))

E.append(dict(
    id="bienvenida-comprador", actor="Cuenta y acceso", name="Bienvenida (comprador)", priority=IMP,
    to="Comprador que terminó el alta",
    trigger="Primer ingreso / alta completa de una empresa compradora.",
    subject="{{nombre}}, te damos la bienvenida a Ziguu",
    preheader="Tres pasos para tu primera compra con ahorro.",
    tag="Bienvenida", reason=R_COMPRA,
    body=[
        kicker("Ya estás adentro"),
        h1("Tu primera compra con ahorro, en tres pasos"),
        p("Hola {{nombre}}, <strong>{{empresa}}</strong> ya tiene Ziguu. Esto es todo lo que necesitás para empezar:"),
        steps([
            ("Cargá tus proveedores", "Importalos desde un Excel o sumalos uno por uno. Ellos no instalan nada."),
            ("Armá el pedido de la obra", "Subí la lista de materiales o escribila. Ziguu la manda por WhatsApp a todos."),
            ("Elegí un ganador por ítem", "Ziguu lee cada presupuesto, arma la comparativa y te muestra cuánto ahorrás."),
        ]),
        button("Crear mi primer pedido", "{{url_nuevo_pedido}}"),
        spacer(12),
        p("¿Querés que lo armemos juntos? Respondé este correo y te ayudamos con tu primer pedido.", size=14, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "empresa": "Organización", "url_nuevo_pedido": "Link a nuevo pedido"},
    sample={"nombre": "Ignacio", "empresa": "Grupo Canter", "url_nuevo_pedido": "https://ziguu.com/pedidos/nuevo"},
))

E.append(dict(
    id="recuperar-contrasena", actor="Cuenta y acceso", name="Recuperar contraseña", priority=IMP,
    to="Cualquier usuario",
    trigger="El usuario toca «Olvidé mi contraseña».",
    subject="Restablecé tu contraseña de Ziguu",
    preheader="El enlace vence en 60 minutos.",
    tag="Seguridad", reason=R_CUENTA,
    body=[
        kicker("Recuperar acceso"),
        h1("¿Olvidaste tu contraseña?"),
        p("Hola {{nombre}}, recibimos un pedido para restablecer la contraseña de <a href='mailto:{{email}}' style='color:@@ink@@;text-decoration:none;font-weight:600' class='z-ink'>{{email}}</a>. Tocá el botón y elegí una nueva."),
        button("Elegir nueva contraseña", "{{url_reset}}"),
        spacer(12),
        alert("info", "¿No fuiste vos?", "Ignorá este correo: tu contraseña no cambia. El enlace vence en 60 minutos y se usa una sola vez."),
        link_line("", "{{url_reset}}"),
    ],
    vars={"nombre": "Nombre", "email": "Email de la cuenta", "url_reset": "Link con token de reset"},
    sample={"nombre": "Ignacio", "email": "ignacio@grupocanter.com", "url_reset": "https://ziguu.com/reset?t=9f2c"},
))

E.append(dict(
    id="contrasena-cambiada", actor="Cuenta y acceso", name="Contraseña cambiada", priority=IMP,
    to="Cualquier usuario",
    trigger="Se cambió la contraseña (por reset o desde el perfil).",
    subject="Tu contraseña de Ziguu cambió",
    preheader="Si no fuiste vos, bloqueá la cuenta ahora.",
    tag="Seguridad", reason=R_CUENTA,
    body=[
        kicker("Aviso de seguridad"),
        h1("Cambiaste tu contraseña"),
        p("Hola {{nombre}}, la contraseña de tu cuenta de Ziguu se cambió correctamente."),
        kv([("Fecha", "{{fecha}}", True), ("Dispositivo", "{{dispositivo}}", False), ("Ubicación aproximada", "{{ubicacion}}", False)]),
        alert("danger", "¿No fuiste vos?", "Bloqueá la cuenta y escribinos: cerramos todas las sesiones abiertas."),
        button("No fui yo, bloquear cuenta", "{{url_bloquear}}"),
    ],
    vars={"nombre": "Nombre", "fecha": "Fecha y hora", "dispositivo": "Navegador / SO", "ubicacion": "Ciudad aprox.", "url_bloquear": "Link de bloqueo"},
    sample={"nombre": "Ignacio", "fecha": "14/12/2026 16:42", "dispositivo": "Chrome en Windows", "ubicacion": "Córdoba, AR",
            "url_bloquear": "https://ziguu.com/seguridad/bloquear?t=x"},
))

E.append(dict(
    id="nuevo-inicio-sesion", actor="Cuenta y acceso", name="Inicio de sesión nuevo", priority=REC,
    to="Cualquier usuario",
    trigger="Ingreso desde un dispositivo o navegador que no se usó antes.",
    subject="Nuevo ingreso a tu cuenta de Ziguu",
    preheader="{{dispositivo}} · {{ubicacion}} · {{fecha}}",
    tag="Seguridad", reason=R_CUENTA,
    body=[
        kicker("Aviso de seguridad"),
        h1("Entraste desde un dispositivo nuevo"),
        p("Hola {{nombre}}, detectamos un ingreso a tu cuenta desde un lugar que no conocíamos. Si fuiste vos, no hace falta que hagas nada."),
        kv([("Fecha", "{{fecha}}", True), ("Dispositivo", "{{dispositivo}}", False), ("Ubicación aproximada", "{{ubicacion}}", False)]),
        button("No fui yo, proteger mi cuenta", "{{url_bloquear}}"),
    ],
    vars={"nombre": "Nombre", "fecha": "Fecha y hora", "dispositivo": "Navegador / SO", "ubicacion": "Ciudad aprox.", "url_bloquear": "Link de bloqueo"},
    sample={"nombre": "Ignacio", "fecha": "14/12/2026 09:15", "dispositivo": "Safari en iPhone", "ubicacion": "Córdoba, AR",
            "url_bloquear": "https://ziguu.com/seguridad/bloquear?t=x"},
))

# ============ COMPRADOR ============

E.append(dict(
    id="cotizacion-recibida", actor="Comprador", name="Llegó una cotización", priority=IMP,
    to="Comprador que creó el pedido",
    trigger="Un proveedor envía su cotización (portal, link de WhatsApp o PDF/foto leído por IA).",
    subject="{{proveedor}} cotizó el Pedido #{{pedido}}",
    preheader="Van {{respondieron}} de {{invitados}} proveedores. Ahorro parcial: {{ahorro_parcial}}.",
    tag="Pedido #{{pedido}}", reason=R_COMPRA,
    body=[
        kicker("{{obra}} · Pedido #{{pedido}}"),
        h1("{{proveedor}} cotizó tu pedido"),
        p("Cotizó <strong>{{items_cotizados}} de {{items_total}} ítems</strong> por {{total_proveedor}}. {{#ganando}}Ya es el mejor precio en {{ganando}} ítems.{{/ganando}}"),
        progress("pct", "{{respondieron}} de {{invitados}} proveedores respondieron"),
        stat("{{ahorro_parcial}}", "Ahorro hasta ahora vs. mejor proveedor único", "Se actualiza con cada cotización nueva."),
        button("Ver la comparativa", "{{url_pedido}}"),
    ],
    vars={"proveedor": "Proveedor que cotizó", "pedido": "Nº de pedido", "obra": "Obra", "items_cotizados": "Ítems cotizados",
          "items_total": "Ítems del pedido", "total_proveedor": "Total de esa cotización", "ganando": "Ítems donde es el mejor (vacío si 0)",
          "respondieron": "Proveedores que respondieron", "invitados": "Proveedores invitados", "pct": "respondieron/invitados × 100 (entero)",
          "ahorro_parcial": "Ahorro parcial", "url_pedido": "Link al pedido"},
    sample={"proveedor": "Aceros Centro", "pedido": "214", "obra": "Torre Norte", "items_cotizados": "4", "items_total": "5",
            "total_proveedor": "$ 1.402.380", "ganando": "2", "respondieron": "3", "invitados": "4", "pct": "75",
            "ahorro_parcial": "$ 182.940", "url_pedido": "https://ziguu.com/pedidos/214", "empresa": "Grupo Canter"},
))

E.append(dict(
    id="comparativa-lista", actor="Comprador", name="Comparativa lista", priority=IMP,
    to="Comprador que creó el pedido",
    trigger="Respondieron todos los proveedores o venció el plazo del pedido.",
    subject="Pedido #{{pedido}}: ahorrás {{ahorro}} comprando por ítem",
    preheader="{{respondieron}} proveedores cotizaron. Ya podés elegir y generar las órdenes de compra.",
    tag="Pedido #{{pedido}}", reason=R_COMPRA,
    body=[
        kicker("{{obra}} · Pedido #{{pedido}}"),
        h1("Tu comparativa está lista"),
        p("Cotizaron <strong>{{respondieron}} proveedores</strong>. Si comprás cada ítem al mejor precio, ahorrás esto contra el mejor proveedor único:"),
        stat("{{ahorro}} · −{{ahorro_pct}}", "Ahorro estimado", "{{total_mejor}} por ítem vs. {{total_unico}} con un solo proveedor"),
        h2("Ganador por ítem"),
        table("ganadores", [("Ítem", "left", None), ("Ganador", "left", None), ("Precio", "right", None)],
              ["{{item}}", '<span class="z-body" style="color:@@body@@">{{proveedor}}</span>', pill("{{precio}}")]),
        button("Elegir y generar OC", "{{url_pedido}}"),
    ],
    vars={"pedido": "Nº de pedido", "obra": "Obra", "respondieron": "Proveedores que cotizaron", "ahorro": "Ahorro $",
          "ahorro_pct": "Ahorro %", "total_mejor": "Total mejor por ítem", "total_unico": "Total mejor proveedor único",
          "ganadores": "Lista: item, proveedor, precio (unitario)", "url_pedido": "Link al pedido"},
    sample={"pedido": "214", "obra": "Torre Norte", "respondieron": "4", "ahorro": "$ 247.318", "ahorro_pct": "16%",
            "total_mejor": "$ 1.288.823", "total_unico": "$ 1.536.141", "url_pedido": "https://ziguu.com/pedidos/214", "empresa": "Grupo Canter",
            "ganadores": [{"item": "Hierro 8 mm × 12 m", "proveedor": "Aceros Centro", "precio": "$ 7.950"},
                          {"item": "Cemento 25 kg", "proveedor": "Corralón Norte", "precio": "$ 6.480"},
                          {"item": "Malla 15×15 Ø4,2", "proveedor": "Materiales Sur", "precio": "$ 38.950"},
                          {"item": "Ladrillo hueco 18", "proveedor": "Materiales Sur", "precio": "$ 945"},
                          {"item": "Caño PVC 110", "proveedor": "Sanitarios Oeste", "precio": "$ 11.650"}]},
))

E.append(dict(
    id="pedido-sin-respuesta", actor="Comprador", name="Proveedores sin responder", priority=IMP,
    to="Comprador que creó el pedido",
    trigger="Faltan 24 h para el cierre y hay proveedores que no cotizaron.",
    subject="{{faltan}} proveedores todavía no cotizaron el Pedido #{{pedido}}",
    preheader="El pedido cierra {{cierre}}. Podés reenviarles el link por WhatsApp.",
    tag="Pedido #{{pedido}}", reason=R_COMPRA,
    body=[
        kicker("{{obra}} · Pedido #{{pedido}}"),
        h1("Faltan {{faltan}} cotizaciones"),
        p("El pedido cierra <strong>{{cierre}}</strong>. Más cotizaciones, más chances de ahorrar. Estos proveedores todavía no respondieron:"),
        table("pendientes", [("Proveedor", "left", None), ("Visto", "left", None), ("Enviado", "right", None)],
              ["{{proveedor}}", '<span class="z-body" style="color:@@body@@">{{visto}}</span>', "{{enviado}}"]),
        button("Reenviar por WhatsApp", "{{url_reenviar}}", secondary=("Extender plazo", "{{url_extender}}")),
    ],
    vars={"pedido": "Nº de pedido", "obra": "Obra", "faltan": "Cantidad sin responder", "cierre": "Cuándo cierra",
          "pendientes": "Lista: proveedor, visto (Sí/No), enviado (fecha)", "url_reenviar": "Link reenviar", "url_extender": "Link extender plazo"},
    sample={"pedido": "214", "obra": "Torre Norte", "faltan": "2", "cierre": "mañana a las 12:00", "empresa": "Grupo Canter",
            "pendientes": [{"proveedor": "Materiales Sur", "visto": "Abrió el link", "enviado": "12/12"},
                           {"proveedor": "Sanitarios Oeste", "visto": "Sin abrir", "enviado": "12/12"}],
            "url_reenviar": "https://ziguu.com/pedidos/214/reenviar", "url_extender": "https://ziguu.com/pedidos/214/plazo"},
))

E.append(dict(
    id="oc-emitidas", actor="Comprador", name="Órdenes de compra emitidas", priority=IMP,
    to="Comprador (y admin / contable en copia)",
    trigger="Se generan las OC de un pedido (una por proveedor).",
    subject="Emitiste {{cant_oc}} órdenes de compra del Pedido #{{pedido}}",
    preheader="Total {{total}} · ahorro {{ahorro}}. Ya están en el portal de cada proveedor.",
    tag="Pedido #{{pedido}}", reason=R_COMPRA,
    body=[
        kicker("{{obra}} · Pedido #{{pedido}}"),
        h1("Listo, tus órdenes de compra salieron"),
        p("Le avisamos a cada proveedor y ya pueden verlas y confirmarlas en su portal."),
        table("ocs", [("OC", "left", None), ("Proveedor", "left", None), ("Total", "right", None)],
              ['<span style="font-family:' + F_MONO + ';font-size:13px">{{numero}}</span>', "{{proveedor}}", "{{total}}"],
              foot=("Total", "{{total}}")),
        stat("{{ahorro}}", "Ahorro de esta compra", None),
        button("Ver órdenes de compra", "{{url_ocs}}", secondary=("Excel para Bejerman", "{{url_excel}}")),
    ],
    vars={"pedido": "Nº de pedido", "obra": "Obra", "cant_oc": "Cantidad de OC", "ocs": "Lista: numero, proveedor, total",
          "total": "Total general", "ahorro": "Ahorro", "url_ocs": "Link a OCs", "url_excel": "Descarga Excel importador Bejerman"},
    sample={"pedido": "214", "obra": "Torre Norte", "cant_oc": "4", "total": "$ 1.288.822,82", "ahorro": "$ 247.318", "empresa": "Grupo Canter",
            "ocs": [{"numero": "0001-00000870", "proveedor": "Aceros Centro", "total": "$ 312.400,00"},
                    {"numero": "0001-00000871", "proveedor": "Materiales Sur", "total": "$ 541.300,00"},
                    {"numero": "0001-00000872", "proveedor": "Corralón Norte", "total": "$ 268.950,00"},
                    {"numero": "0001-00000873", "proveedor": "Sanitarios Oeste", "total": "$ 166.172,82"}],
            "url_ocs": "https://ziguu.com/pedidos/214/oc", "url_excel": "https://ziguu.com/pedidos/214/oc.xlsx"},
))

E.append(dict(
    id="oc-confirmada", actor="Comprador", name="Proveedor confirmó la OC", priority=REC,
    to="Comprador que emitió la OC",
    trigger="El proveedor confirma (o rechaza) la OC desde su portal.",
    subject="{{proveedor}} confirmó la OC {{numero}}",
    preheader="Entrega estimada: {{entrega}} en {{obra}}.",
    tag="OC {{numero}}", reason=R_COMPRA,
    body=[
        kicker("Orden de compra confirmada"),
        h1("{{proveedor}} confirmó tu orden"),
        kv([("OC", "{{numero}}", True), ("Total", "{{total}}", True), ("Entrega estimada", "{{entrega}}", False), ("Lugar", "{{obra}}", False)]),
        "{{#nota}}" + quote("Nota de {{proveedor}}", "{{nota}}") + "{{/nota}}",
        button("Ver la orden", "{{url_oc}}"),
    ],
    vars={"proveedor": "Proveedor", "numero": "Nº OC", "total": "Total", "entrega": "Fecha estimada", "obra": "Obra / dirección",
          "nota": "Comentario del proveedor (opcional)", "url_oc": "Link a la OC"},
    sample={"proveedor": "Materiales Sur", "numero": "0001-00000871", "total": "$ 541.300,00", "entrega": "Jueves 17/12",
            "obra": "Torre Norte", "nota": "Mandamos el ladrillo en dos viajes, la malla va en el primero.",
            "url_oc": "https://ziguu.com/oc/871", "empresa": "Grupo Canter"},
))

E.append(dict(
    id="factura-con-diferencias", actor="Comprador", name="Factura con diferencias", priority=IMP,
    to="Comprador / administración",
    trigger="Se carga una factura (IA) vinculada a una OC y no coincide en precio, cantidad o IVA.",
    subject="La factura de {{proveedor}} no coincide con la OC {{oc}}",
    preheader="{{cant_dif}} diferencias por {{monto_dif}}. Revisala antes de pagar.",
    tag="Facturas", reason=R_COMPRA,
    body=[
        kicker("Suite Ziguu · Control de facturas"),
        h1("Encontramos diferencias en una factura"),
        p("Ziguu leyó la factura <strong>{{factura}}</strong> de {{proveedor}} y la comparó con la OC {{oc}}."),
        table("diferencias", [("Ítem", "left", None), ("OC", "right", None), ("Factura", "right", None)],
              ["{{item}}<br><span class=\"z-muted\" style=\"font-size:12px;color:@@muted@@\">{{motivo}}</span>", "{{en_oc}}",
               '<span class="z-accent" style="color:@@danger@@;font-weight:600">{{en_factura}}</span>'],
              foot=("Diferencia a favor del proveedor", "{{monto_dif}}")),
        alert("warn", "Antes de pagar", "Podés aprobarla igual, pedir nota de crédito o rechazarla. El proveedor recibe tu respuesta en su portal."),
        button("Revisar factura", "{{url_factura}}"),
    ],
    vars={"proveedor": "Proveedor", "factura": "Tipo y nº de factura", "oc": "Nº OC", "cant_dif": "Cantidad de diferencias",
          "monto_dif": "Monto total de diferencia", "diferencias": "Lista: item, motivo, en_oc, en_factura", "url_factura": "Link a la factura"},
    sample={"proveedor": "Aceros Centro", "factura": "A 0003-00012345", "oc": "0001-00000870", "cant_dif": "2", "monto_dif": "$ 21.840",
            "empresa": "Grupo Canter", "url_factura": "https://ziguu.com/facturas/12345",
            "diferencias": [{"item": "Hierro 8 mm × 12 m", "motivo": "Precio unitario", "en_oc": "$ 7.950", "en_factura": "$ 8.130"},
                            {"item": "Alambre negro 17", "motivo": "No está en la OC", "en_oc": "—", "en_factura": "$ 240"}]},
))

E.append(dict(
    id="facturas-lote", actor="Comprador", name="Lote de facturas procesado", priority=REC,
    to="Quien subió el ZIP/RAR",
    trigger="Termina la lectura con IA de una carga masiva de facturas.",
    subject="Procesamos {{total}} facturas: {{revisar}} para revisar",
    preheader="{{ok}} quedaron vinculadas a su OC. Te mostramos las que necesitan un ojo.",
    tag="Facturas", reason=R_COMPRA,
    body=[
        kicker("Carga masiva · {{archivo}}"),
        h1("Tus facturas ya están leídas"),
        stats([("{{total}}", "facturas leídas"), ("{{ok}}", "vinculadas a su OC"), ("{{revisar}}", "para revisar")]),
        table("a_revisar", [("Factura", "left", None), ("Motivo", "left", None), ("Importe", "right", None)],
              ['{{proveedor}}<br><span class="z-muted" style="font-size:12px;color:@@muted@@;font-family:' + F_MONO + '">{{numero}}</span>',
               '<span class="z-body" style="color:@@body@@">{{motivo}}</span>', "{{importe}}"]),
        button("Revisar las {{revisar}} facturas", "{{url_lote}}"),
    ],
    vars={"archivo": "Nombre del ZIP/RAR", "total": "Leídas", "ok": "Vinculadas OK", "revisar": "Con problemas",
          "a_revisar": "Lista: proveedor, numero, motivo, importe", "url_lote": "Link al lote"},
    sample={"archivo": "facturas-noviembre.zip", "total": "48", "ok": "45", "revisar": "3", "empresa": "Grupo Canter",
            "url_lote": "https://ziguu.com/facturas/lotes/31",
            "a_revisar": [{"proveedor": "Aceros Centro", "numero": "A 0003-00012345", "motivo": "Precio distinto a la OC", "importe": "$ 334.240"},
                          {"proveedor": "Corralón Norte", "numero": "A 0002-00004410", "motivo": "Sin OC asociada", "importe": "$ 58.900"},
                          {"proveedor": "Vidriería Alta", "numero": "B 0001-00000981", "motivo": "Posible duplicada", "importe": "$ 121.000"}]},
))

E.append(dict(
    id="alerta-auditor", actor="Comprador", name="Alerta del Auditor IA", priority=REC,
    to="Admin / responsable de compras",
    trigger="El Auditor IA detecta un precio fuera de rango, una factura duplicada o una compra fuera de lo habitual.",
    subject="Auditor IA: {{titulo}}",
    preheader="{{detalle_corto}}",
    tag="Auditoría", reason=R_COMPRA,
    body=[
        kicker("Auditor IA"),
        h1("{{titulo}}"),
        p("{{detalle}}"),
        kv([("Ítem", "{{item}}", False), ("Precio pagado", "{{precio}}", True), ("Tu promedio últimos 90 días", "{{promedio}}", True),
            ("Diferencia", "{{diferencia}}", True)]),
        alert("warn", "Por qué te avisamos", "{{por_que}}"),
        button("Ver el caso", "{{url_caso}}", secondary=("Marcar como revisado", "{{url_ok}}")),
    ],
    vars={"titulo": "Título del hallazgo", "detalle_corto": "Preheader", "detalle": "Descripción", "item": "Ítem", "precio": "Precio",
          "promedio": "Promedio", "diferencia": "Diferencia %", "por_que": "Regla que disparó", "url_caso": "Link", "url_ok": "Link revisado"},
    sample={"titulo": "Cemento 25 kg 18% arriba de tu promedio", "detalle_corto": "OC 0001-00000880 · Corralón Norte · $ 7.650 la bolsa",
            "detalle": "En la OC 0001-00000880 de Corralón Norte el cemento salió bastante más caro que lo que venís pagando.",
            "item": "Cemento 25 kg", "precio": "$ 7.650", "promedio": "$ 6.480", "diferencia": "+18%",
            "por_que": "Ese ítem se compró más de 15% arriba del promedio de tus últimas compras y había otra cotización más barata en el mismo pedido.",
            "url_caso": "https://ziguu.com/auditoria/77", "url_ok": "https://ziguu.com/auditoria/77/ok", "empresa": "Grupo Canter"},
))

E.append(dict(
    id="acopio-saldo", actor="Comprador", name="Acopio por agotarse", priority=REC,
    to="Comprador / jefe de obra",
    trigger="El saldo de un acopio baja del umbral (ej. 20%) o está por vencer.",
    subject="Acopio de {{material}} en {{proveedor}}: queda {{pct}}%",
    preheader="Te quedan {{saldo}} de {{total}}. Pedí cotización antes de quedarte sin stock.",
    tag="Acopios", reason=R_COMPRA,
    body=[
        kicker("Acopios · {{obra}}"),
        h1("Tu acopio de {{material}} se está terminando"),
        progress("pct", "Queda {{pct}}% · {{saldo}} de {{total}}"),
        kv([("Proveedor", "{{proveedor}}", False), ("Retirado", "{{retirado}}", True), ("Último retiro", "{{ultimo}}", False),
            ("Vence el acopio", "{{vence}}", False)]),
        button("Cotizar reposición", "{{url_cotizar}}", secondary=("Ver acopio", "{{url_acopio}}")),
    ],
    vars={"material": "Material", "proveedor": "Proveedor", "obra": "Obra", "pct": "% restante (entero)", "saldo": "Saldo", "total": "Total acopiado",
          "retirado": "Retirado", "ultimo": "Último retiro", "vence": "Vencimiento", "url_cotizar": "Link nuevo pedido", "url_acopio": "Link acopio"},
    sample={"material": "hierro 8 mm", "proveedor": "Aceros Centro", "obra": "Torre Norte", "pct": "15", "saldo": "180 barras",
            "total": "1.200 barras", "retirado": "1.020 barras", "ultimo": "11/12 · remito 4471", "vence": "31/03/2027", "empresa": "Grupo Canter",
            "url_cotizar": "https://ziguu.com/pedidos/nuevo?acopio=12", "url_acopio": "https://ziguu.com/acopios/12"},
))

E.append(dict(
    id="resumen-semanal", actor="Comprador", name="Resumen semanal de ahorro", priority=REC,
    to="Admin y dueños de la empresa",
    trigger="Todos los lunes a las 8:00, si hubo actividad la semana anterior.",
    subject="Esta semana ahorraste {{ahorro}} en {{empresa}}",
    preheader="{{pedidos}} pedidos, {{ocs}} órdenes de compra y {{cotizaciones}} cotizaciones comparadas.",
    tag="Semana {{semana}}", reason=R_COMPRA,
    body=[
        kicker("Resumen semanal · {{semana}}"),
        h1("Ahorraste {{ahorro}} esta semana"),
        stat("{{ahorro}}", "Ahorro vs. mejor proveedor único", "Acumulado del año: {{ahorro_anual}}"),
        stats([("{{pedidos}}", "pedidos"), ("{{ocs}}", "órdenes de compra"), ("{{cotizaciones}}", "cotizaciones")]),
        h2("Dónde más ahorraste"),
        table("top", [("Ítem", "left", None), ("Obra", "left", None), ("Ahorro", "right", None)],
              ["{{item}}", '<span class="z-body" style="color:@@body@@">{{obra}}</span>', pill("{{ahorro}}")]),
        button("Ver el tablero", "{{url_tablero}}"),
    ],
    vars={"empresa": "Organización", "semana": "Rango de fechas", "ahorro": "Ahorro semana", "ahorro_anual": "Ahorro acumulado",
          "pedidos": "Pedidos", "ocs": "OCs", "cotizaciones": "Cotizaciones", "top": "Lista: item, obra, ahorro", "url_tablero": "Link"},
    sample={"empresa": "Grupo Canter", "semana": "7 al 13/12", "ahorro": "$ 612.400", "ahorro_anual": "$ 9.840.000", "pedidos": "6",
            "ocs": "14", "cotizaciones": "23", "url_tablero": "https://ziguu.com/inicio",
            "top": [{"item": "Hierro 8 mm × 12 m", "obra": "Torre Norte", "ahorro": "$ 186.000"},
                    {"item": "Cemento 25 kg", "obra": "Barrio Las Lomas", "ahorro": "$ 121.500"},
                    {"item": "Ladrillo hueco 18", "obra": "Torre Norte", "ahorro": "$ 87.500"}]},
))

# ============ PROVEEDOR ============

E.append(dict(
    id="solicitud-cotizacion", actor="Proveedor", name="Pedido de cotización", priority=IMP,
    to="Proveedor (además del WhatsApp)",
    trigger="Un comprador envía un pedido al proveedor.",
    subject="{{empresa_compradora}} te pide cotización: {{items_total}} ítems para {{obra}}",
    preheader="Cotizá antes del {{cierre}}. No hace falta instalar nada.",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Pedido de cotización"),
        h1("{{empresa_compradora}} te pide precio"),
        p("Hola {{nombre}}, {{comprador}} de <strong>{{empresa_compradora}}</strong> necesita estos materiales para <strong>{{obra}}</strong>. Cargá tus precios y listo."),
        table("items", [("Ítem", "left", None), ("Cantidad", "right", "110")], ["{{item}}", "{{cant}} {{unidad}}"]),
        "{{#mas_items}}" + p("y {{mas_items}} ítems más en el pedido.", size=14, muted=True) + "{{/mas_items}}",
        kv([("Cierra", "{{cierre}}", False), ("Entrega en", "{{lugar_entrega}}", False), ("Condición de pago", "{{pago}}", False)]),
        button("Cotizar ahora", "{{url_cotizar}}"),
        spacer(10),
        p("¿Primera vez? Te registrás con tu CUIT en un minuto. También podés responder con tu PDF o una foto del presupuesto: Ziguu lo lee por vos.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre del vendedor", "comprador": "Nombre del comprador", "empresa_compradora": "Empresa compradora",
          "obra": "Obra", "pedido": "Nº de pedido", "items": "Lista (máx. 6): item, cant, unidad", "items_total": "Ítems totales",
          "mas_items": "Ítems no listados (vacío si 0)", "cierre": "Fecha/hora de cierre", "lugar_entrega": "Dirección/localidad",
          "pago": "Condición de pago", "url_cotizar": "Link al portal con token"},
    sample={"nombre": "Carlos", "comprador": "Ignacio", "empresa_compradora": "Grupo Canter", "obra": "Torre Norte", "pedido": "214",
            "items": PEDIDO_ITEMS, "items_total": "5", "mas_items": "", "cierre": "martes 15/12 a las 12:00",
            "lugar_entrega": "Córdoba capital", "pago": "30 días", "url_cotizar": "https://proveedores.ziguu.com/c/214?t=abc"},
))

E.append(dict(
    id="recordatorio-cotizacion", actor="Proveedor", name="Recordatorio para cotizar", priority=IMP,
    to="Proveedor que no cotizó",
    trigger="Faltan 24 h (y 2 h) para el cierre y el proveedor no cotizó.",
    subject="Quedan {{quedan}} para cotizar a {{empresa_compradora}}",
    preheader="Pedido #{{pedido}} · {{items_total}} ítems · cierra {{cierre}}.",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Pedido #{{pedido}} · {{obra}}"),
        h1("Quedan {{quedan}} para cotizar"),
        p("Hola {{nombre}}, {{empresa_compradora}} cierra el pedido <strong>{{cierre}}</strong>. {{#otros}}Ya cotizaron {{otros}} proveedores.{{/otros}} Si cotizás ahora, entrás en la comparativa."),
        button("Cotizar ahora", "{{url_cotizar}}"),
        spacer(8),
        p("¿No tenés alguno de los ítems? Cotizá solo los que tengas: se compara ítem por ítem.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Empresa compradora", "pedido": "Nº", "obra": "Obra", "items_total": "Ítems",
          "quedan": "Tiempo restante (ej. 24 horas)", "cierre": "Cierre", "otros": "Cuántos ya cotizaron (sin nombres)", "url_cotizar": "Link"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "pedido": "214", "obra": "Torre Norte", "items_total": "5",
            "quedan": "24 horas", "cierre": "mañana a las 12:00", "otros": "3", "url_cotizar": "https://proveedores.ziguu.com/c/214?t=abc"},
))

E.append(dict(
    id="cotizacion-enviada", actor="Proveedor", name="Cotización enviada", priority=IMP,
    to="Proveedor que cotizó",
    trigger="El proveedor envía (o modifica) su cotización.",
    subject="Recibimos tu cotización para {{empresa_compradora}}",
    preheader="{{items_cotizados}} ítems por {{total}}. Podés modificarla hasta el {{cierre}}.",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Cotización enviada"),
        h1("Tu cotización ya está en la comparativa"),
        p("{{empresa_compradora}} la va a ver junto con las demás. Te avisamos apenas haya resultado."),
        kv([("Pedido", "#{{pedido}} · {{obra}}", False), ("Ítems cotizados", "{{items_cotizados}} de {{items_total}}", False),
            ("Total", "{{total}}", True), ("Validez", "{{validez}}", False)]),
        button("Ver o modificar", "{{url_cotizacion}}"),
        spacer(8),
        p("Podés mejorar tu precio hasta el {{cierre}}.", size=13, muted=True, mb=0),
    ],
    vars={"empresa_compradora": "Comprador", "pedido": "Nº", "obra": "Obra", "items_cotizados": "Cotizados", "items_total": "Totales",
          "total": "Total", "validez": "Validez de la oferta", "cierre": "Cierre", "url_cotizacion": "Link"},
    sample={"empresa_compradora": "Grupo Canter", "pedido": "214", "obra": "Torre Norte", "items_cotizados": "5", "items_total": "5",
            "total": "$ 1.511.900", "validez": "7 días", "cierre": "15/12 a las 12:00", "url_cotizacion": "https://proveedores.ziguu.com/c/214"},
))

E.append(dict(
    id="puja-superada", actor="Proveedor", name="Te superaron en precio", priority=REC,
    to="Proveedor que cotizó y dejó de ser el mejor en algún ítem",
    trigger="Mientras el pedido está abierto, otra cotización mejora el precio en ítems donde iba primero.",
    subject="Te superaron en {{cant}} ítems del pedido de {{empresa_compradora}}",
    preheader="Todavía podés mejorar tu precio hasta el {{cierre}}.",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Pedido #{{pedido}} · en curso"),
        h1("Te superaron en {{cant}} ítems"),
        p("Hola {{nombre}}, otro proveedor mejoró el precio. Así estás hoy (nunca mostramos precios ni nombres de otros proveedores):"),
        table("posiciones", [("Ítem", "left", None), ("Tu posición", "left", None), ("Distancia al mejor", "right", None)],
              ["{{item}}", '<span class="z-body" style="color:@@body@@">{{posicion}}</span>', '<span class="z-accent" style="color:@@accent@@">{{gap}}</span>']),
        button("Mejorar mi precio", "{{url_cotizacion}}"),
        spacer(8),
        p("El pedido cierra {{cierre}}.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Comprador", "pedido": "Nº", "cant": "Ítems superados",
          "posiciones": "Lista: item, posicion (ej. 2º de 4), gap (ej. +3,1%)", "cierre": "Cierre", "url_cotizacion": "Link"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "pedido": "214", "cant": "2", "cierre": "mañana a las 12:00",
            "url_cotizacion": "https://proveedores.ziguu.com/c/214",
            "posiciones": [{"item": "Cemento 25 kg", "posicion": "2º de 4", "gap": "+3,1%"},
                           {"item": "Ladrillo hueco 18", "posicion": "3º de 4", "gap": "+7,9%"}]},
))

E.append(dict(
    id="oc-recibida", actor="Proveedor", name="Nueva orden de compra", priority=IMP,
    to="Proveedor ganador",
    trigger="El comprador emite una OC a este proveedor.",
    subject="Nueva orden de compra de {{empresa_compradora}}: {{total}}",
    preheader="OC {{numero}} · {{items_cant}} ítems · entrega {{entrega}}. Confirmala desde tu portal.",
    tag="OC {{numero}}", reason=R_PROV,
    body=[
        kicker("Ganaste · Pedido #{{pedido}}"),
        h1("Tenés una orden de compra nueva"),
        p("Hola {{nombre}}, <strong>{{empresa_compradora}}</strong> te compró estos ítems para {{obra}}."),
        table("items", [("Ítem", "left", None), ("Cant.", "right", "70"), ("Precio", "right", None), ("Subtotal", "right", None)],
              ["{{item}}", "{{cant}}", "{{precio}}", "{{subtotal}}"], foot=("Total (sin IVA)", "{{total}}")),
        kv([("OC", "{{numero}}", True), ("Entrega", "{{entrega}}", False), ("Dirección", "{{direccion}}", False), ("Pago", "{{pago}}", False)]),
        button("Confirmar orden", "{{url_oc}}", secondary=("Descargar PDF", "{{url_pdf}}")),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Comprador", "pedido": "Nº pedido", "obra": "Obra", "numero": "Nº OC",
          "items": "Lista: item, cant, precio, subtotal", "items_cant": "Cantidad de ítems", "total": "Total", "entrega": "Fecha",
          "direccion": "Dirección de entrega", "pago": "Condición de pago", "url_oc": "Link al portal", "url_pdf": "PDF de la OC"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "pedido": "214", "obra": "Torre Norte", "numero": "0001-00000871",
            "items_cant": "2", "total": "$ 541.300,00", "entrega": "jueves 17/12", "direccion": "Av. Colón 4200, Córdoba", "pago": "30 días",
            "url_oc": "https://proveedores.ziguu.com/oc/871", "url_pdf": "https://proveedores.ziguu.com/oc/871.pdf",
            "items": [{"item": "Malla 15×15 Ø4,2", "cant": "40", "precio": "$ 3.857,50", "subtotal": "$ 154.300,00"},
                      {"item": "Ladrillo hueco 18", "cant": "2.500", "precio": "$ 154,80", "subtotal": "$ 387.000,00"}]},
))

E.append(dict(
    id="resultado-sin-adjudicar", actor="Proveedor", name="Esta vez no ganaste", priority=REC,
    to="Proveedor que cotizó y no recibió OC",
    trigger="Se cierra el pedido y el proveedor no ganó ningún ítem.",
    subject="Resultado del pedido de {{empresa_compradora}}",
    preheader="Esta vez no ganaste, pero quedaste cerca en {{cerca}} ítems.",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Pedido #{{pedido}} · cerrado"),
        h1("Esta vez no ganaste"),
        p("Gracias por cotizar, {{nombre}}. {{empresa_compradora}} eligió otras ofertas. Para que la próxima te vaya mejor, así quedaste en cada ítem:"),
        table("posiciones", [("Ítem", "left", None), ("Posición", "left", None), ("Distancia al ganador", "right", None)],
              ["{{item}}", '<span class="z-body" style="color:@@body@@">{{posicion}}</span>', "{{gap}}"]),
        alert("info", "Dato", "Los que ganan suelen cotizar en las primeras 6 horas y completar todos los ítems."),
        button("Ver mis cotizaciones", "{{url_portal}}"),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Comprador", "pedido": "Nº", "cerca": "Ítems a menos de 5%",
          "posiciones": "Lista: item, posicion, gap (sin precios ni nombres ajenos)", "url_portal": "Link"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "pedido": "214", "cerca": "2", "url_portal": "https://proveedores.ziguu.com",
            "posiciones": [{"item": "Hierro 8 mm × 12 m", "posicion": "2º de 4", "gap": "+2,1%"},
                           {"item": "Cemento 25 kg", "posicion": "2º de 4", "gap": "+4,2%"},
                           {"item": "Malla 15×15 Ø4,2", "posicion": "4º de 4", "gap": "+5,8%"}]},
))

E.append(dict(
    id="bienvenida-proveedor", actor="Proveedor", name="Cuenta de proveedor activa", priority=IMP,
    to="Proveedor que se registró",
    trigger="Se valida el alta del proveedor (CUIT) en el portal.",
    subject="Tu cuenta de proveedor en Ziguu está activa",
    preheader="Ya podés cotizar, recibir órdenes de compra y cargar tus facturas.",
    tag="Portal de proveedores", reason=R_PROV2,
    body=[
        kicker("Portal de proveedores"),
        h1("{{razon_social}} ya está en Ziguu"),
        p("Hola {{nombre}}, validamos tu CUIT <span style=\"font-family:" + F_MONO + "\">{{cuit}}</span>. Desde tu portal vas a poder:"),
        steps([
            ("Cotizar desde el celular", "Te llega el pedido por WhatsApp y correo. Cargás precios o subís tu PDF."),
            ("Recibir órdenes de compra", "Las confirmás con un clic y descargás el PDF."),
            ("Cargar tus facturas", "Las vinculás a la OC y ves cuándo te pagan."),
        ]),
        button("Entrar a mi portal", "{{url_portal}}"),
        spacer(8),
        p("Sumá a tus vendedores desde Equipo para que todos reciban los pedidos.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "razon_social": "Razón social", "cuit": "CUIT", "url_portal": "Link al portal"},
    sample={"nombre": "Carlos", "razon_social": "Materiales Sur", "cuit": "30-71234567-8", "url_portal": "https://proveedores.ziguu.com"},
))

E.append(dict(
    id="factura-pendiente", actor="Proveedor", name="Falta la factura", priority=REC,
    to="Proveedor con OC entregada sin factura",
    trigger="Pasaron X días desde la entrega (remito) y no hay factura cargada para la OC.",
    subject="Cargá la factura de la OC {{numero}} para cobrar",
    preheader="{{empresa_compradora}} la necesita para programar el pago.",
    tag="OC {{numero}}", reason=R_PROV,
    body=[
        kicker("Facturación"),
        h1("Falta tu factura para cobrar"),
        p("Hola {{nombre}}, la OC <strong>{{numero}}</strong> figura entregada pero todavía no tiene factura. {{empresa_compradora}} la necesita para programar el pago."),
        kv([("OC", "{{numero}}", True), ("Entregada", "{{entregada}}", False), ("Total", "{{total}}", True)]),
        button("Cargar factura", "{{url_factura}}"),
        spacer(8),
        p("Podés subir el PDF de la factura electrónica: Ziguu la lee y la vincula sola.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Comprador", "numero": "Nº OC", "entregada": "Fecha de entrega", "total": "Total",
          "url_factura": "Link"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "numero": "0001-00000871", "entregada": "17/12 · remito 0004-00002211",
            "total": "$ 541.300,00", "url_factura": "https://proveedores.ziguu.com/oc/871/factura"},
))

E.append(dict(
    id="incidente-entrega", actor="Proveedor", name="Incidente en una entrega", priority=REC,
    to="Proveedor (copia al comprador)",
    trigger="La obra o el comprador registra un incidente (faltante, rotura, demora) sobre una OC.",
    subject="Incidente en la OC {{numero}}: {{tipo}}",
    preheader="{{empresa_compradora}} reportó un problema. Respondé desde tu portal.",
    tag="OC {{numero}}", reason=R_PROV,
    body=[
        kicker("Incidente · {{obra}}"),
        h1("Reportaron un problema con tu entrega"),
        alert("danger", "{{tipo}}", "{{detalle}}"),
        kv([("OC", "{{numero}}", True), ("Ítem", "{{item}}", False), ("Reportó", "{{reporto}}", False), ("Fecha", "{{fecha}}", False)]),
        button("Responder incidente", "{{url_incidente}}"),
    ],
    vars={"numero": "Nº OC", "tipo": "Tipo", "detalle": "Descripción", "item": "Ítem afectado", "reporto": "Quién reportó",
          "fecha": "Fecha", "obra": "Obra", "empresa_compradora": "Comprador", "url_incidente": "Link"},
    sample={"numero": "0001-00000871", "tipo": "Faltante en la entrega", "detalle": "Llegaron 2.300 ladrillos de los 2.500 del remito 0004-00002211.",
            "item": "Ladrillo hueco 18", "reporto": "Jefe de obra · Torre Norte", "fecha": "17/12 11:20", "obra": "Torre Norte",
            "empresa_compradora": "Grupo Canter", "url_incidente": "https://proveedores.ziguu.com/incidentes/19"},
))

E.append(dict(
    id="nueva-consulta", actor="Proveedor", name="Nueva consulta / mensaje", priority=REC,
    to="Proveedor o comprador (sirve en los dos sentidos)",
    trigger="Alguien escribe una consulta en un pedido u OC.",
    subject="{{autor}} te escribió sobre el Pedido #{{pedido}}",
    preheader="«{{extracto}}»",
    tag="Pedido #{{pedido}}", reason="Recibís este correo porque participás del Pedido #{{pedido}} en Ziguu.",
    body=[
        kicker("Consulta · Pedido #{{pedido}}"),
        h1("Tenés un mensaje nuevo"),
        quote("{{autor}} · {{empresa_autor}} · {{fecha}}", "{{mensaje}}"),
        button("Responder", "{{url_conversacion}}"),
    ],
    vars={"autor": "Quién escribe", "empresa_autor": "Su empresa", "pedido": "Nº", "fecha": "Fecha", "mensaje": "Texto completo",
          "extracto": "Primeras ~80 letras", "url_conversacion": "Link"},
    sample={"autor": "Ignacio", "empresa_autor": "Grupo Canter", "pedido": "214", "fecha": "14/12 10:05",
            "mensaje": "Carlos, ¿el ladrillo hueco 18 lo tenés en 12×18×33? Si es así, ¿podés entregar la mitad el jueves y el resto el lunes?",
            "extracto": "Carlos, ¿el ladrillo hueco 18 lo tenés en 12×18×33?", "url_conversacion": "https://proveedores.ziguu.com/c/214/consultas"},
))

E.append(dict(
    id="resumen-comision", actor="Proveedor", name="Resumen mensual de comisión", priority=ACT,
    to="Proveedor con OCs en el mes (admin de su cuenta)",
    trigger="Día 1 de cada mes, si la comisión de proveedores está activada.",
    subject="Tu resumen de {{mes}} en Ziguu: {{ocs}} órdenes por {{vendido}}",
    preheader="{{#bonificado}}Este mes está bonificado: no tenés que pagar nada.{{/bonificado}}{{^bonificado}}Comisión {{a_pagar}} · vence el {{vence}}.{{/bonificado}}",
    tag="{{mes}}", reason=R_PROV2,
    body=[
        kicker("Resumen de {{mes}}"),
        h1("Vendiste {{vendido}} con Ziguu"),
        stats([("{{ocs}}", "órdenes de compra"), ("{{clientes}}", "clientes"), ("{{ganados}}", "ítems ganados")]),
        kv([("Ventas por Ziguu", "{{vendido}}", True), ("Comisión ({{tasa}})", "{{comision}}", True),
            ("Bonificación", "{{bonificacion}}", True), ("A pagar", "{{a_pagar}}", True)]),
        "{{#bonificado}}" + alert("ok", "Este mes es sin cargo", "Estás en los meses bonificados: no tenés que pagar nada.") + "{{/bonificado}}",
        "{{^bonificado}}" + alert("warn", "Vence el {{vence}}", "Si no está pagado en los primeros 5 días del mes, se pausa el acceso a pedidos nuevos.") + "{{/bonificado}}",
        button("Ver detalle", "{{url_cuenta}}"),
    ],
    vars={"mes": "Mes", "ocs": "OCs", "clientes": "Compradores distintos", "ganados": "Ítems ganados", "vendido": "Total vendido",
          "tasa": "% comisión", "comision": "Comisión", "bonificacion": "Bonificación", "a_pagar": "A pagar", "bonificado": "true si a pagar = 0",
          "vence": "Vencimiento (día 5)", "url_cuenta": "Link a cuenta Ziguu"},
    sample={"mes": "noviembre", "ocs": "6", "clientes": "2", "ganados": "19", "vendido": "$ 8.420.000", "tasa": "0,75%",
            "comision": "$ 63.150", "bonificacion": "− $ 63.150", "a_pagar": "$ 0", "bonificado": True, "vence": "05/12",
            "url_cuenta": "https://proveedores.ziguu.com/cuenta"},
))

E.append(dict(
    id="acceso-pausado", actor="Proveedor", name="Acceso pausado por pago", priority=ACT,
    to="Proveedor con comisión impaga después del día 5",
    trigger="Día 6 del mes con saldo pendiente (comisión activada).",
    subject="Pausamos los pedidos nuevos de tu cuenta",
    preheader="Saldo pendiente {{saldo}}. Pagalo y se reactiva al instante.",
    tag="Cuenta", reason=R_PROV2,
    body=[
        kicker("Tu cuenta"),
        h1("Pausamos los pedidos nuevos"),
        p("Hola {{nombre}}, la comisión de {{mes}} venció el {{vence}} y sigue pendiente. Mientras tanto no vas a recibir pedidos de cotización nuevos. Tus órdenes de compra en curso siguen igual."),
        stat("{{saldo}}", "Saldo pendiente", None),
        button("Pagar y reactivar", "{{url_pagar}}"),
        spacer(8),
        p("¿Ya pagaste? Respondé este correo con el comprobante y lo reactivamos.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Nombre", "mes": "Mes", "vence": "Vencimiento", "saldo": "Saldo", "url_pagar": "Link de pago"},
    sample={"nombre": "Carlos", "mes": "noviembre", "vence": "05/12", "saldo": "$ 63.150", "url_pagar": "https://proveedores.ziguu.com/cuenta/pagar"},
))

GROUPS = ["Cuenta y acceso", "Comprador", "Proveedor"]

# ============ NUEVOS (14/12, segunda vuelta) ============

E.append(dict(
    id="oc-rechazada", actor="Comprador", name="OC rechazada o modificada", priority=IMP,
    to="Comprador que emitió la OC",
    trigger="El proveedor rechaza la OC o propone cambios (precio, cantidad, fecha) desde su portal.",
    subject="{{proveedor}} {{accion}} la OC {{numero}}",
    preheader="{{motivo_corto}}. El siguiente mejor precio es de {{siguiente}}.",
    tag="OC {{numero}}", reason=R_COMPRA,
    body=[
        kicker("{{obra}} · Pedido #{{pedido}}"),
        h1("{{proveedor}} {{accion}} tu orden"),
        quote("Motivo de {{proveedor}}", "{{motivo}}"),
        table("cambios", [("Ítem", "left", None), ("Pediste", "right", None), ("Propone", "right", None)],
              ["{{item}}", "{{antes}}", '<span class="z-accent" style="color:@@accent@@;font-weight:600">{{ahora}}</span>']),
        alert("info", "Tenés una alternativa", "En la comparativa el siguiente mejor precio es de <strong>{{siguiente}}</strong> ({{diferencia}} más). Podés pasarle la OC con un clic."),
        button("Aceptar cambios", "{{url_aceptar}}", secondary=("Pasar a {{siguiente}}", "{{url_reasignar}}")),
    ],
    vars={"proveedor": "Proveedor", "accion": "«rechazó» o «propuso cambios en»", "numero": "Nº OC", "obra": "Obra", "pedido": "Nº pedido",
          "motivo": "Texto del proveedor", "motivo_corto": "Resumen para el preheader", "cambios": "Lista: item, antes, ahora (vacía si rechazó)",
          "siguiente": "Siguiente mejor proveedor en la matriz", "diferencia": "Diferencia $ o %", "url_aceptar": "Link aceptar",
          "url_reasignar": "Link reasignar OC"},
    sample={"proveedor": "Corralón Norte", "accion": "propuso cambios en", "numero": "0001-00000872", "obra": "Torre Norte", "pedido": "214",
            "motivo": "Del cemento tenemos 200 bolsas para el jueves; las otras 100 llegan el martes. Si las querés todas juntas, sale $ 6.620.",
            "motivo_corto": "Cambia fecha y precio del cemento", "empresa": "Grupo Canter",
            "cambios": [{"item": "Cemento 25 kg · entrega", "antes": "17/12", "ahora": "17/12 y 22/12"},
                        {"item": "Cemento 25 kg · precio", "antes": "$ 6.480", "ahora": "$ 6.620"}],
            "siguiente": "Sanitarios Oeste", "diferencia": "$\u00a042.000", "url_aceptar": "https://ziguu.com/oc/872/aceptar",
            "url_reasignar": "https://ziguu.com/oc/872/reasignar"},
))

E.append(dict(
    id="invitacion-proveedor", actor="Proveedor", name="Invitación al portal", priority=IMP,
    to="Proveedor que un comprador cargó en su maestro",
    trigger="El comprador agrega un proveedor (uno por uno o por importación masiva) y ese CUIT todavía no tiene cuenta.",
    subject="{{empresa_compradora}} te sumó como proveedor en Ziguu",
    preheader="Recibí sus pedidos de cotización y órdenes de compra en un solo lugar. Sin instalar nada.",
    tag="Portal de proveedores", reason=R_PROV,
    body=[
        kicker("Portal de proveedores"),
        h1("{{empresa_compradora}} quiere comprarte por Ziguu"),
        p("Hola {{nombre}}, <strong>{{empresa_compradora}}</strong> te agregó como proveedor. Desde ahora sus pedidos de cotización te llegan por WhatsApp y por acá, y cotizás desde el celular en minutos."),
        kv([("Razón social", "{{razon_social}}", False), ("CUIT", "{{cuit}}", True), ("Rubro", "{{rubro}}", False)]),
        p("Ya cargamos tus datos. Solo confirmá y elegí una contraseña.", size=14, muted=True, mb=8),
        button("Activar mi cuenta gratis", "{{url_alta}}"),
        spacer(8),
        p("Si alguien de tu empresa ya tiene cuenta, te sumamos a esa misma: no se duplica. ¿Los datos no son tuyos? Respondé este correo y lo corregimos.", size=13, muted=True, mb=0),
    ],
    vars={"nombre": "Contacto", "empresa_compradora": "Comprador que lo invitó", "razon_social": "Razón social precargada",
          "cuit": "CUIT", "rubro": "Rubro", "url_alta": "Link de alta precargada (token)"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "razon_social": "Materiales Sur S.R.L.", "cuit": "30-71234567-8",
            "rubro": "Corralón · materiales gruesos", "url_alta": "https://proveedores.ziguu.com/alta?t=ms71"},
))

E.append(dict(
    id="pedido-cancelado", actor="Proveedor", name="Pedido cancelado", priority=REC,
    to="Proveedores que recibieron el pedido",
    trigger="El comprador cancela un pedido abierto.",
    subject="{{empresa_compradora}} canceló el Pedido #{{pedido}}",
    preheader="No hace falta que cotices. {{#motivo}}Motivo: {{motivo}}{{/motivo}}",
    tag="Pedido #{{pedido}}", reason=R_PROV,
    body=[
        kicker("Pedido #{{pedido}} · {{obra}}"),
        h1("Este pedido se canceló"),
        p("Hola {{nombre}}, {{empresa_compradora}} canceló el pedido de {{items_total}} ítems para {{obra}}. No hace falta que cotices{{#cotizaste}} y tu cotización queda guardada en tu portal{{/cotizaste}}."),
        "{{#motivo}}" + quote("Motivo", "{{motivo}}") + "{{/motivo}}",
        button("Ver mis pedidos abiertos", "{{url_portal}}"),
    ],
    vars={"nombre": "Nombre", "empresa_compradora": "Comprador", "pedido": "Nº", "obra": "Obra", "items_total": "Ítems",
          "cotizaste": "true si ya había cotizado", "motivo": "Motivo (opcional)", "url_portal": "Link"},
    sample={"nombre": "Carlos", "empresa_compradora": "Grupo Canter", "pedido": "214", "obra": "Torre Norte", "items_total": "5",
            "cotizaste": True, "motivo": "Se reprogramó el hormigonado para febrero.", "url_portal": "https://proveedores.ziguu.com"},
))

E.append(dict(
    id="recordatorio-entrega", actor="Proveedor", name="Recordatorio de entrega", priority=REC,
    to="Proveedor con entrega al día siguiente (copia al jefe de obra)",
    trigger="Día hábil anterior a la fecha de entrega de una OC confirmada.",
    subject="Mañana entregás la OC {{numero}} en {{obra}}",
    preheader="{{direccion}} · {{horario}} · {{items_cant}} ítems.",
    tag="OC {{numero}}", reason=R_PROV,
    body=[
        kicker("Entrega de mañana"),
        h1("Mañana te esperan en {{obra}}"),
        kv([("Día", "{{fecha}}", False), ("Horario de recepción", "{{horario}}", False), ("Dirección", "{{direccion}}", False),
            ("Recibe", "{{recibe}}", False)]),
        table("items", [("Ítem", "left", None), ("Cantidad", "right", None)], ["{{item}}", "{{cant}}"]),
        "{{#indicaciones}}" + alert("info", "Indicaciones de la obra", "{{indicaciones}}") + "{{/indicaciones}}",
        button("Confirmar entrega", "{{url_oc}}", secondary=("Avisar demora", "{{url_demora}}")),
    ],
    vars={"numero": "Nº OC", "obra": "Obra", "fecha": "Fecha", "horario": "Horario", "direccion": "Dirección", "recibe": "Quién recibe y teléfono",
          "items": "Lista: item, cant", "items_cant": "Cantidad de ítems", "indicaciones": "Indicaciones (opcional)", "url_oc": "Link",
          "url_demora": "Link para avisar demora"},
    sample={"numero": "0001-00000871", "obra": "Torre Norte", "fecha": "jueves 17/12", "horario": "8 a 12 h", "direccion": "Av. Colón 4200, Córdoba",
            "recibe": "Jefe de obra · 351 555-0142", "items_cant": "2", "indicaciones": "Entrar por calle lateral. Descarga con autoelevador propio.",
            "items": [{"item": "Malla 15×15 Ø4,2", "cant": "40 paneles"}, {"item": "Ladrillo hueco 18", "cant": "2.500 u."}],
            "url_oc": "https://proveedores.ziguu.com/oc/871", "url_demora": "https://proveedores.ziguu.com/oc/871/demora"},
))

# ---- Datos de la red (dependen de Bases y condiciones) ----
NOTA_RED = "Promedio anónimo de todas las empresas que compran con Ziguu en tu zona. Nadie ve los precios ni los proveedores de otra empresa."
for e in E:
    if e["id"] == "resumen-semanal":
        i = e["body"].index(next(b for b in e["body"] if "Ver el tablero" in b))
        e["body"].insert(i, network("Cómo se movieron los precios este mes", "red_precios", NOTA_RED))
        e["vars"]["red_precios"] = "Lista: label (material), valor (variación %). Datos agregados de la red"
        e["sample"]["red_precios"] = [{"label": "Cemento 25 kg", "valor": "+4,1%"}, {"label": "Hierro 8 mm × 12 m", "valor": "−2,3%"},
                                      {"label": "Ladrillo hueco 18", "valor": "+1,2%"}]
    if e["id"] == "resultado-sin-adjudicar":
        i = e["body"].index(next(b for b in e["body"] if "Ver mis cotizaciones" in b))
        e["body"].insert(i, network("Lo más pedido en tu zona este mes", "red_demanda",
                                    "Pedidos de todas las empresas de Ziguu en {{zona}}. Si cotizás rápido y completo, ganás más."))
        e["vars"]["red_demanda"] = "Lista: label (material), valor (cantidad pedida). Datos agregados de la red"
        e["vars"]["zona"] = "Zona del proveedor"
        e["sample"]["red_demanda"] = [{"label": "Cemento 25 kg", "valor": "4.800 bolsas"}, {"label": "Hierro 8 mm × 12 m", "valor": "2.100 barras"},
                                      {"label": "Ladrillo hueco 18", "valor": "38.000 u."}]
        e["sample"]["zona"] = "Córdoba"

# ---- Reglas de envío ----
HL = "Lunes a sábado de 8 a 20 h (Córdoba); fuera de ese horario queda para las 8:00 del día siguiente."
INM = "Inmediato, a cualquier hora."
RULES = {
    "invitacion-empresa": (INM, "Una por empresa. Si además va por WhatsApp, el correo sale igual porque trae el código.", False),
    "invitacion-equipo": (INM, "Una por usuario; se puede reenviar a mano desde Usuarios.", False),
    "verificar-email": (INM, "Siempre por correo, nunca se agrupa.", False),
    "bienvenida-comprador": (INM, "Una sola vez, después del alta.", False),
    "recuperar-contrasena": (INM, "Siempre por correo, nunca se agrupa.", False),
    "contrasena-cambiada": (INM, "Siempre por correo, nunca se agrupa.", False),
    "nuevo-inicio-sesion": (INM, "Máximo 1 por dispositivo nuevo.", False),
    "cotizacion-recibida": (HL, "Solo la primera cotización de cada pedido avisa al toque; las siguientes se juntan en un aviso cada 2 h. Cuando responden todos va «Comparativa lista» en su lugar. Si el comprador tiene Ziguu abierto, no se manda.", True),
    "comparativa-lista": (HL, "Una vez por pedido.", True),
    "pedido-sin-respuesta": (HL, "Una vez por pedido, 24 h antes del cierre.", True),
    "oc-emitidas": (INM, "Uno por tanda de OC del mismo pedido.", False),
    "oc-confirmada": (HL, "Confirmaciones del mismo pedido se juntan en ventanas de 1 h.", True),
    "oc-rechazada": (INM, "Uno por OC. También avisa en la app.", False),
    "factura-con-diferencias": (HL, "Si la factura vino en un lote, va dentro de «Lote procesado» y no por separado.", True),
    "facturas-lote": (INM, "Al terminar de leer el lote.", True),
    "alerta-auditor": (HL, "Resumen diario a las 8:00 con todas las alertas; solo las facturas duplicadas avisan al momento.", True),
    "acopio-saldo": (HL, "Una vez al bajar del 20%, otra al 5% y 15 días antes de que venza.", True),
    "resumen-semanal": ("Lunes 8:00.", "Solo si hubo actividad la semana anterior.", True),
    "solicitud-cotizacion": (HL, "Sale junto con el WhatsApp (canal principal). Pedidos cargados fuera de horario salen a las 8:00.", False),
    "recordatorio-cotizacion": (HL, "WhatsApp primero; por correo solo si el WhatsApp no se leyó en 2 h. Máximo 2 por pedido. No se manda si ya abrió el link.", True),
    "cotizacion-enviada": (INM, "Si cotizó respondiendo por WhatsApp (PDF o foto), se confirma por WhatsApp y no por correo.", False),
    "puja-superada": (HL, "Máximo 1 cada 6 h por pedido, juntando todos los ítems superados.", True),
    "oc-recibida": (INM, "Junto con el WhatsApp. Lleva el PDF de la OC adjunto.", False),
    "resultado-sin-adjudicar": (HL, "Una vez, al cerrar el pedido.", True),
    "bienvenida-proveedor": (INM, "Una sola vez, al validar el CUIT.", False),
    "invitacion-proveedor": (HL, "Una por CUIT aunque el comprador cargue 2 vendedores; si el CUIT ya tiene cuenta no se manda y se vincula solo. Las importaciones masivas salen en tandas de 50 por hora.", False),
    "factura-pendiente": (HL, "A los 3 días de la entrega y otra vez a los 7. Después, solo en el portal.", True),
    "incidente-entrega": (INM, "Junto con el WhatsApp. Copia al comprador.", False),
    "nueva-consulta": (HL, "Solo si no la leyó en la app o el portal en 10 minutos; los mensajes del mismo hilo se juntan.", True),
    "pedido-cancelado": (INM, "Junto con el WhatsApp, solo a quienes recibieron el pedido.", False),
    "recordatorio-entrega": ("Día hábil anterior a la entrega, 8:00.", "Al proveedor, con copia al jefe de obra.", True),
    "resumen-comision": ("Día 1 de cada mes, 9:00.", "Solo con la comisión de proveedores activada.", False),
    "acceso-pausado": ("Día 6 de cada mes, 9:00.", "Solo con la comisión activada y saldo impago.", False),
}
ATTACH = {"oc-recibida": "PDF de la OC (oc-{{numero}}.pdf)", "oc-emitidas": "Opcional: Excel del importador Bejerman"}
for e in E:
    e["cuando"], e["regla"], e["baja"] = RULES[e["id"]]
    e["adjuntos"] = ATTACH.get(e["id"], "")
    if e["baja"]:
        e["vars"]["url_baja"] = "Link para desactivar este tipo de aviso (y header List-Unsubscribe)"
        e["sample"]["url_baja"] = "https://ziguu.com/perfil/avisos?off=" + e["id"]

ORDER = ["invitacion-empresa", "invitacion-equipo", "verificar-email", "bienvenida-comprador", "recuperar-contrasena", "contrasena-cambiada",
         "nuevo-inicio-sesion", "cotizacion-recibida", "comparativa-lista", "pedido-sin-respuesta", "oc-emitidas", "oc-confirmada", "oc-rechazada",
         "factura-con-diferencias", "facturas-lote", "alerta-auditor", "acopio-saldo", "resumen-semanal", "invitacion-proveedor",
         "bienvenida-proveedor", "solicitud-cotizacion", "recordatorio-cotizacion", "cotizacion-enviada", "puja-superada", "pedido-cancelado",
         "oc-recibida", "resultado-sin-adjudicar", "recordatorio-entrega", "factura-pendiente", "incidente-entrega", "nueva-consulta",
         "resumen-comision", "acceso-pausado"]
assert sorted(ORDER) == sorted(e["id"] for e in E), set(ORDER) ^ set(e["id"] for e in E)
E.sort(key=lambda e: ORDER.index(e["id"]))
