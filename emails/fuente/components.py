# Componentes de los correos de Ziguu.
# Los colores van como tokens @@nombre@@ y se resuelven por paleta al construir.
# Las variables de contenido usan Mustache: {{var}}, {{#lista}}...{{/lista}}, {{^cond}}...{{/cond}}.

GRAD = "linear-gradient(90deg,#E62A64,#EF4141,#F4802E)"
F_DISPLAY = "'Space Grotesk',Arial,Helvetica,sans-serif"
F_BODY = "Inter,Arial,Helvetica,sans-serif"
F_MONO = "'JetBrains Mono',Consolas,'Courier New',monospace"

PALETTES = {
    "oscuro": dict(bg="#12090F", card="#1D1017", card2="#26161F", line="#3A2730",
                   ink="#F4F1E8", body="#D6D0C6", muted="#A0949A", kicker="#F4802E",
                   accent="#F4802E", warn="#F4802E", danger="#E62A64", ok="#22C55E", info="#A0949A",
                   btn2ink="#F4F1E8"),
    "claro": dict(bg="#F4F1E8", card="#FFFFFF", card2="#FAF7F0", line="#E7E1D4",
                  ink="#12090F", body="#3F343A", muted="#74686E", kicker="#C81E55",
                  accent="#D2401F", warn="#D9661A", danger="#C81E55", ok="#15803D", info="#74686E",
                  btn2ink="#12090F"),
}

# En la variante clara, los clientes que soportan prefers-color-scheme (Apple Mail, iOS, Outlook Mac)
# muestran la paleta oscura cuando el usuario tiene modo oscuro.
DARK_OVERRIDE = """
@media (prefers-color-scheme: dark){
 .z-bg{background:#12090F !important}
 .z-card{background:#1D1017 !important;border-color:#3A2730 !important}
 .z-card2{background:#26161F !important;border-color:#3A2730 !important}
 .z-line{border-color:#3A2730 !important}
 .z-ink{color:#F4F1E8 !important}
 .z-body{color:#D6D0C6 !important}
 .z-muted{color:#A0949A !important}
 .z-kicker,.z-accent{color:#F4802E !important}
 .z-btn2{color:#F4F1E8 !important;border-color:#3A2730 !important}
 .z-bar{background:#3A2730 !important}
}
"""


def resolve(html, pal):
    for k, v in PALETTES[pal].items():
        html = html.replace("@@" + k + "@@", v)
    return html


def esc_attr(s):
    return s.replace('"', "&quot;")


# ---------- bloques ----------

def kicker(text):
    return ('<p class="z-kicker" style="margin:0 0 12px;font-family:' + F_BODY + ';font-size:13px;font-weight:600;'
            'letter-spacing:.04em;color:@@kicker@@">' + text + '</p>')


def h1(text):
    return ('<h1 class="z-ink z-h1" style="margin:0 0 16px;font-family:' + F_DISPLAY + ';font-size:30px;line-height:1.12;'
            'font-weight:700;letter-spacing:-.02em;color:@@ink@@">' + text + '</h1>')


def p(text, size=16, muted=False, mb=16):
    cls, col = ("z-muted", "@@muted@@") if muted else ("z-body", "@@body@@")
    return ('<p class="' + cls + '" style="margin:0 0 ' + str(mb) + 'px;font-family:' + F_BODY + ';font-size:' + str(size) +
            'px;line-height:1.6;color:' + col + '">' + text + '</p>')


def h2(text):
    return ('<h2 class="z-ink" style="margin:28px 0 12px;font-family:' + F_DISPLAY + ';font-size:18px;line-height:1.3;'
            'font-weight:600;color:@@ink@@">' + text + '</h2>')


def spacer(h=8):
    return '<div style="height:' + str(h) + 'px;line-height:' + str(h) + 'px;font-size:0">&nbsp;</div>'


def _vml_width(label):
    return 64 + int(len(label.replace('{{', '').replace('}}', '')) * 9.2) + 20


def button(label, url, secondary=None):
    w = _vml_width(label)
    # Outlook de Windows no entiende border-radius ni degradés: le damos un botón VML redondeado de color sólido.
    out = ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 8px"><tr><td>'
           '<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="' + url + '" '
           'style="height:46px;v-text-anchor:middle;width:' + str(w) + 'px" arcsize="50%" stroke="f" fillcolor="#EF4141"><w:anchorlock/>'
           '<center style="color:#12090F;font-family:Arial,sans-serif;font-size:16px;font-weight:bold">' + label + ' &rarr;</center></v:roundrect><![endif]-->'
           '<!--[if !mso]><!--><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
           '<td align="center" bgcolor="#EF4141" style="border-radius:999px;background:#EF4141;background-image:' + GRAD + '">'
           '<a href="' + url + '" style="display:inline-block;padding:15px 30px;font-family:' + F_DISPLAY + ';font-size:16px;'
           'font-weight:600;line-height:1;color:#12090F;text-decoration:none;border-radius:999px">' + label + ' &rarr;</a></td></tr></table><!--<![endif]-->'
           '</td>')
    if secondary:
        out += ('<td width="10" style="font-size:0">&nbsp;</td><td align="center" class="z-line" style="border:1px solid @@line@@;border-radius:999px">'
                '<a href="' + secondary[1] + '" class="z-btn2" style="display:inline-block;padding:14px 22px;font-family:' + F_DISPLAY + ';'
                'font-size:15px;font-weight:500;line-height:1;color:@@btn2ink@@;text-decoration:none;border-radius:999px">' + secondary[0] + '</a></td>')
    return out + '</tr></table>'


def link_line(text, url):
    return p('Si el botón no funciona, copiá este enlace en tu navegador:<br><a href="' + url + '" style="color:@@accent@@;word-break:break-all" class="z-accent">' + url + '</a>', size=13, muted=True, mb=0)


def gradline(h=4):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td height="' + str(h) + '" bgcolor="#EF4141" style="height:' + str(h) + 'px;background:#EF4141;background-image:' + GRAD +
            ';font-size:0;line-height:0">&nbsp;</td></tr></table>')


def panel(inner, pad="20px 22px", mb=20):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 ' + str(mb) + 'px">'
            '<tr><td class="z-card2" style="padding:' + pad + ';background:@@card2@@;border:1px solid @@line@@;border-radius:14px">'
            + inner + '</td></tr></table>')


def stat(value, label, sub=None, green=False):
    """Número grande: ahorro, totales."""
    col = "@@ok@@" if green else "@@accent@@"
    s = ('<p class="z-muted" style="margin:0 0 6px;font-family:' + F_BODY + ';font-size:13px;color:@@muted@@">' + label + '</p>'
         '<p class="' + ("" if green else "z-accent") + '" style="margin:0;font-family:' + F_MONO + ';font-size:30px;line-height:1.15;font-weight:600;'
         'letter-spacing:-.02em;color:' + col + '">' + value + '</p>')
    if sub:
        s += '<p class="z-muted" style="margin:6px 0 0;font-family:' + F_BODY + ';font-size:13px;color:@@muted@@">' + sub + '</p>'
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px">'
            '<tr><td height="3" bgcolor="#EF4141" style="height:3px;background:#EF4141;background-image:' + GRAD + ';font-size:0;line-height:0;border-radius:14px 14px 0 0">&nbsp;</td></tr>'
            '<tr><td class="z-card2" style="padding:20px 22px;background:@@card2@@;border:1px solid @@line@@;border-top:0;border-radius:0 0 14px 14px">'
            + s + '</td></tr></table>')


def stats(items):
    """Fila de 2-3 cifras. items = [(valor, etiqueta)]."""
    w = str(int(100 / len(items)))
    cells = ''
    for i, (v, l) in enumerate(items):
        cells += ('<td class="z-st" width="' + w + '%" valign="top" style="padding:' + ('0 0 0 10px' if i else '0') + '">'
                  '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                  '<td class="z-card2" style="padding:16px 18px;background:@@card2@@;border:1px solid @@line@@;border-radius:14px">'
                  '<p class="z-ink" style="margin:0 0 4px;font-family:' + F_MONO + ';font-size:22px;font-weight:600;color:@@ink@@">' + v + '</p>'
                  '<p class="z-muted" style="margin:0;font-family:' + F_BODY + ';font-size:13px;line-height:1.4;color:@@muted@@">' + l + '</p>'
                  '</td></tr></table></td>')
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px"><tr>'
            + cells + '</tr></table>')


def pill(value):
    return ('<span style="display:inline-block;padding:3px 9px;border-radius:999px;background:#22C55E;color:#0B1F12;'
            'font-family:' + F_MONO + ';font-size:13px;font-weight:600;white-space:nowrap">' + value + '</span>')


def table(section, cols, row_cells, foot=None):
    """Tabla de ítems. cols = [(titulo, align, width)], row_cells = [html por columna] (usa vars de la sección)."""
    th = ''
    for t, a, w in cols:
        th += ('<td class="z-muted" align="' + a + '"' + (' width="' + w + '"' if w else '') + ' style="padding:0 6px 10px;font-family:' + F_BODY +
               ';font-size:12px;font-weight:500;color:@@muted@@">' + t + '</td>')
    tds = ''
    for (t, a, w), c in zip(cols, row_cells):
        tds += ('<td class="z-line z-ink" align="' + a + '" valign="middle" style="padding:11px 6px;border-top:1px solid @@line@@;font-family:' +
                (F_MONO if a == 'right' else F_BODY) + ';font-size:14px;line-height:1.4;color:@@ink@@">' + c + '</td>')
    out = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px;border-collapse:collapse">'
           '<tr>' + th + '</tr>{{#' + section + '}}<tr>' + tds + '</tr>{{/' + section + '}}')
    if foot:
        out += ('<tr><td class="z-line z-ink" colspan="' + str(len(cols) - 1) + '" style="padding:13px 6px 0;border-top:1px solid @@line@@;font-family:' + F_DISPLAY +
                ';font-size:15px;font-weight:600;color:@@ink@@">' + foot[0] + '</td><td class="z-line z-ink" align="right" style="padding:13px 6px 0;border-top:1px solid @@line@@;'
                'font-family:' + F_MONO + ';font-size:16px;font-weight:600;color:@@ink@@;white-space:nowrap">' + foot[1] + '</td></tr>')
    return out + '</table>'


def kv(rows):
    """Lista clave/valor. rows = [(etiqueta, valor, mono)]."""
    out = ''
    for i, (k, v, mono) in enumerate(rows):
        bt = '' if i == 0 else 'border-top:1px solid @@line@@;'
        out += ('<tr><td class="z-line z-muted" style="padding:10px 0;' + bt + 'font-family:' + F_BODY + ';font-size:14px;color:@@muted@@">' + k + '</td>'
                '<td class="z-line z-ink" align="right" style="padding:10px 0;' + bt + 'font-family:' + (F_MONO if mono else F_BODY) +
                ';font-size:14px;font-weight:500;color:@@ink@@">' + v + '</td></tr>')
    return panel('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + out + '</table>', pad="8px 20px")


def alert(kind, title, text):
    col = {"warn": "@@warn@@", "danger": "@@danger@@", "ok": "@@ok@@", "info": "@@info@@"}[kind]
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px"><tr>'
            '<td width="4" bgcolor="' + col + '" style="width:4px;background:' + col + ';border-radius:4px 0 0 4px;font-size:0">&nbsp;</td>'
            '<td class="z-card2" style="padding:14px 18px;background:@@card2@@;border:1px solid @@line@@;border-left:0;border-radius:0 12px 12px 0">'
            '<p class="z-ink" style="margin:0 0 4px;font-family:' + F_DISPLAY + ';font-size:15px;font-weight:600;color:@@ink@@">' + title + '</p>'
            '<p class="z-body" style="margin:0;font-family:' + F_BODY + ';font-size:14px;line-height:1.55;color:@@body@@">' + text + '</p>'
            '</td></tr></table>')


def code(var):
    return panel('<p class="z-ink" align="center" style="margin:0;font-family:' + F_MONO + ';font-size:34px;font-weight:600;letter-spacing:10px;'
                 'color:@@ink@@;text-align:center">' + var + '</p>', pad="22px 16px")


def progress(pct_var, label):
    return ('<p class="z-muted" style="margin:0 0 8px;font-family:' + F_BODY + ';font-size:13px;color:@@muted@@">' + label + '</p>'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 22px"><tr>'
            '<td class="z-bar" bgcolor="@@line@@" style="background:@@line@@;border-radius:999px;font-size:0;line-height:0">'
            '<table role="presentation" width="{{' + pct_var + '}}%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td height="8" bgcolor="#EF4141" style="height:8px;background:#EF4141;background-image:' + GRAD + ';border-radius:999px;font-size:0;line-height:0">&nbsp;</td>'
            '</tr></table></td></tr></table>')


def steps(items):
    out = ''
    for i, (t, d) in enumerate(items, 1):
        out += ('<tr><td width="40" valign="top" style="padding:0 0 18px">'
                '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="28" height="28" align="center" bgcolor="#EF4141" '
                'style="width:28px;height:28px;border-radius:999px;background:#EF4141;background-image:' + GRAD + ';font-family:' + F_DISPLAY +
                ';font-size:14px;font-weight:700;color:#12090F">' + str(i) + '</td></tr></table></td>'
                '<td valign="top" style="padding:3px 0 18px"><p class="z-ink" style="margin:0 0 2px;font-family:' + F_DISPLAY + ';font-size:16px;font-weight:600;color:@@ink@@">' + t + '</p>'
                '<p class="z-body" style="margin:0;font-family:' + F_BODY + ';font-size:14px;line-height:1.55;color:@@body@@">' + d + '</p></td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 12px">' + out + '</table>'


def quote(author, text):
    return panel('<p class="z-muted" style="margin:0 0 6px;font-family:' + F_BODY + ';font-size:13px;color:@@muted@@">' + author + '</p>'
                 '<p class="z-ink" style="margin:0;font-family:' + F_BODY + ';font-size:15px;line-height:1.6;color:@@ink@@">' + text + '</p>')


BAJA = ('<br><a href="{{url_baja}}" class="z-muted" style="color:@@muted@@;text-decoration:underline">'
        'Dejar de recibir este tipo de aviso</a>')


def network(title, section, note):
    """Bloque 'En la red': datos agregados y anónimos de todas las empresas de Ziguu."""
    rows = ('{{#' + section + '}}<tr><td class="z-line z-ink" style="padding:9px 0;border-top:1px solid @@line@@;font-family:' + F_BODY +
            ';font-size:14px;color:@@ink@@">{{label}}</td><td class="z-line z-ink" align="right" style="padding:9px 0;border-top:1px solid @@line@@;'
            'font-family:' + F_MONO + ';font-size:14px;font-weight:600;color:@@ink@@;white-space:nowrap">{{valor}}</td></tr>{{/' + section + '}}')
    inner = ('<p class="z-kicker" style="margin:0 0 4px;font-family:' + F_BODY + ';font-size:12px;font-weight:600;letter-spacing:.04em;color:@@kicker@@">EN LA RED ZIGUU</p>'
             '<p class="z-ink" style="margin:0 0 8px;font-family:' + F_DISPLAY + ';font-size:17px;font-weight:600;color:@@ink@@">' + title + '</p>'
             '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rows + '</table>'
             '<p class="z-muted" style="margin:10px 0 0;font-family:' + F_BODY + ';font-size:12px;line-height:1.5;color:@@muted@@">' + note + '</p>')
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px">'
            '<tr><td height="3" bgcolor="#EF4141" style="height:3px;background:#EF4141;background-image:' + GRAD + ';font-size:0;line-height:0;border-radius:14px 14px 0 0">&nbsp;</td></tr>'
            '<tr><td class="z-card2" style="padding:18px 22px;background:@@card2@@;border:1px solid @@line@@;border-top:0;border-radius:0 0 14px 14px">'
            + inner + '</td></tr></table>')


# ---------- layout base ----------

def layout(pal, subject, preheader, tag, body, reason, baja=True):
    """Envoltorio común: header con logo, tarjeta con línea degradé, pie."""
    css = """
body{margin:0;padding:0;width:100% !important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}
table{mso-table-lspace:0;mso-table-rspace:0}
img{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic}
a{text-decoration:none}
a[x-apple-data-detectors]{color:inherit !important;text-decoration:none !important}
@media (max-width:620px){
 .z-wrap{padding:16px 10px !important}
 .z-pad{padding:28px 20px !important}
 .z-h1{font-size:25px !important}
 .z-col{display:block !important;width:100% !important;padding:0 0 10px !important}
 .z-hide{display:none !important}
 .z-st td{padding:12px 12px !important}
 .z-st p{font-size:12px !important}
 .z-st p:first-child{font-size:19px !important}
}
"""
    if pal == "claro":
        css += DARK_OVERRIDE
    scheme = "dark" if pal == "oscuro" else "light dark"
    html = """<!DOCTYPE html>
<html lang="es-AR" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no,address=no,email=no,date=no">
<meta name="color-scheme" content="SCHEME">
<meta name="supported-color-schemes" content="SCHEME">
<title>SUBJECT</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>
<style>*{font-family:Arial,Helvetica,sans-serif !important}</style><![endif]-->
<!--[if !mso]><!--><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet"><!--<![endif]-->
<style>CSS</style>
</head>
<body class="z-bg" style="margin:0;padding:0;background:@@bg@@">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:@@bg@@;opacity:0">PREHEADER&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" class="z-bg" bgcolor="@@bg@@" style="background:@@bg@@">
<tr><td align="center" class="z-wrap" style="padding:32px 16px">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px">
<tr><td style="padding:0 4px 20px">
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
  <td valign="middle"><a href="{{url_app}}"><img src="{{assets_url}}/logo-ziguu.png" width="104" height="52" alt="Ziguu" style="display:block;width:104px;height:52px;font-family:'Space Grotesk',Arial,sans-serif;font-size:26px;font-weight:700;color:#EF4141"></a></td>
  <td valign="middle" align="right" class="z-muted" style="font-family:'JetBrains Mono',Consolas,monospace;font-size:12px;color:@@muted@@">TAG</td>
 </tr></table>
</td></tr>
<tr><td class="z-card" style="background:@@card@@;border:1px solid @@line@@;border-radius:20px;overflow:hidden">
 <div style="border-radius:19px;overflow:hidden">GRADLINE
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td class="z-pad" style="padding:36px 40px 36px">
BODY
 </td></tr></table></div>
</td></tr>
<tr><td align="center" style="padding:26px 24px 8px">
 <p class="z-muted" style="margin:0 0 10px;font-family:Inter,Arial,sans-serif;font-size:13px;line-height:1.6;color:@@muted@@">
  <a href="{{url_app}}" class="z-muted" style="color:@@muted@@;text-decoration:underline">Abrir Ziguu</a> &nbsp;·&nbsp;
  <a href="{{url_preferencias}}" class="z-muted" style="color:@@muted@@;text-decoration:underline">Avisos por correo</a> &nbsp;·&nbsp;
  <a href="{{url_ayuda}}" class="z-muted" style="color:@@muted@@;text-decoration:underline">Ayuda</a>BAJA
 </p>
 <p class="z-muted" style="margin:0 0 10px;font-family:Inter,Arial,sans-serif;font-size:12px;line-height:1.6;color:@@muted@@">REASON</p>
 <p class="z-muted" style="margin:0;font-family:'Space Grotesk',Arial,sans-serif;font-size:12px;line-height:1.6;color:@@muted@@">Ziguu · Un pedido, muchos proveedores, un ganador por ítem.<br>Un producto de temacy.</p>
</td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
"""
    for k, v in [("SCHEME", scheme), ("SUBJECT", subject), ("CSS", css), ("PREHEADER", preheader), ("TAG", tag),
                 ("GRADLINE", gradline(4)), ("BAJA", BAJA if baja else ""), ("BODY", body), ("REASON", reason)]:
        html = html.replace(k, v)
    return resolve(html, pal)
