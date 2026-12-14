"""Genera emails/README.md a partir de catalogo.json. Uso: python3 make_readme.py <carpeta_emails>"""
import json, sys
d = sys.argv[1]
c = json.load(open(f"{d}/catalogo.json"))
n = len(c["emails"])
rows = []
for g in c["groups"]:
    rows.append(f"\n### {g}\n\n| Archivo | Correo | Para | Dispara | Horario | Regla de envío | Asunto | Prioridad |\n|---|---|---|---|---|---|---|---|")
    for e in c["emails"]:
        if e["actor"] == g:
            extra = (" Adjunto: " + e["adjuntos"] + "." if e["adjuntos"] else "") + (" Con baja." if e["baja"] else "")
            rows.append(f"| `{e['id']}` | {e['name']} | {e['to']} | {e['trigger']} | {e['cuando']} | {e['regla']}{extra} | `{e['subject_tpl']}` | {e['priority']} |")
B = "{{"; E = "}}"
open(f"{d}/README.md", "w").write(f"""# Correos transaccionales de Ziguu

{n} correos con la estética de la web (negro violáceo, degradé magenta → coral → naranja, Space Grotesk / Inter / JetBrains Mono). Cada uno viene en tres versiones:

- `plantillas/oscuro/<id>.html`: **versión recomendada**, siempre oscura como la web; los modos oscuros de Gmail/Outlook no la rompen.
- `plantillas/claro/<id>.html`: alternativa clara; en Apple Mail, iOS y Outlook Mac pasa sola a oscuro.
- `plantillas/texto/<id>.txt`: versión en texto plano. **Mandala siempre** como parte `text/plain` del mismo correo (multipart/alternative): baja la chance de caer en spam.

Otros archivos:

- `catalogo.json`: por correo, destinatario, qué lo dispara, horario, regla de envío, adjuntos, si lleva baja, asunto, preheader y variables.
- `preview/index.html`: vista previa navegable con datos de ejemplo (`python3 -m http.server` dentro de `emails/`).
- `assets/logo-ziguu.png`: logo (240×120, se muestra a 104×52). Subilo a una URL pública y pasala como `assets_url`.
- `fuente/`: el generador. `pip install chevron` y `python3 build.py <salida> <salida_preview>`; después `python3 make_readme.py <salida>`. Si cambiás un componente, se regeneran todas.

## Cómo usarlas

Plantillas **Mustache** (Handlebars, mustache.js, chevron, etc.): `{B}variable{E}` texto escapado, `{B}#lista{E}…{B}/lista{E}` filas repetidas, `{B}#cond{E}…{B}/cond{E}` y `{B}^cond{E}…{B}/cond{E}` bloques opcionales. Variables comunes: `assets_url`, `url_app` (Ziguu o el portal), `url_preferencias`, `url_ayuda` y, en los avisos que lo llevan, `url_baja`.

## Reglas de envío (resumen)

1. **Horario laboral**: los avisos que no son urgentes salen de lunes a sábado de 8 a 20 h (Córdoba); fuera de horario quedan en cola para las 8:00. Seguridad, accesos y OC salen al momento.
2. **WhatsApp primero**: para el proveedor, WhatsApp es el canal principal. Si ya abrió el link o respondió por WhatsApp, no se le manda el mismo aviso por correo; los recordatorios por correo van solo si el WhatsApp no se leyó en 2 h.
3. **Agrupar**: nunca un correo por evento cuando pueden ser muchos (cotizaciones recibidas cada 2 h, confirmaciones de OC cada 1 h, superaciones de precio cada 6 h, alertas del auditor en un resumen diario, facturas de un lote en un solo correo). Si el usuario tiene la app abierta, no se manda el aviso de cotización.
4. **Baja**: los avisos marcados con baja llevan el enlace en el pie y además los headers `List-Unsubscribe: <{B}url_baja{E}>, <mailto:baja@ziguu.com>` y `List-Unsubscribe-Post: List-Unsubscribe=One-Click` (Gmail y Yahoo los exigen). Seguridad, accesos, OC y facturación no llevan baja.
5. **Remitente**: `Ziguu <avisos@ziguu.com>` con SPF, DKIM y DMARC en el dominio. Reply-To al comprador o proveedor que corresponda (consultas, OC) o a soporte.
6. **Adjuntos**: la OC al proveedor lleva el PDF adjunto además del link.

## Datos de la red

`resumen-semanal` y `resultado-sin-adjudicar` traen un bloque «En la red Ziguu» con datos agregados y anónimos (variación de precios por material, demanda por zona). Depende de que las Bases y condiciones habiliten compartir datos agregados entre empresas; si no están listas, mandá la lista vacía y el bloque igual se ve sin filas, o sacalo de la plantilla.

## Compatibilidad

Tablas y CSS en línea, máximo 600 px. Botones con VML redondeado para Outlook de Windows y degradé en el resto. Las fuentes de Google cargan en Apple Mail/iOS; en Gmail y Outlook caen a Arial. Antes de salir, probarlas en Gmail (web y app), Outlook y Apple Mail.

Reglas de producto: a un proveedor nunca se le muestran precios ni nombres de otros proveedores (solo posición y % de distancia). Los correos de comisión solo se usan cuando se active la comisión de proveedores.

## Catálogo
{chr(10).join(rows)}
""")
