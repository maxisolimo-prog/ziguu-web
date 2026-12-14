"""Genera las plantillas de correo de Ziguu (oscuro, claro y texto plano) y la vista previa.
Uso: python3 build.py <carpeta_salida_emails> <carpeta_preview>   (requiere: pip install chevron)"""
import json, os, sys, shutil, chevron
from components import layout
from emails import E, GROUPS, COMMON_VARS, COMMON_SAMPLE
from plaintext import to_text

repo, prev = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))


def sample(e, assets):
    d = dict(COMMON_SAMPLE)
    if e["actor"] == "Proveedor":
        d["url_app"] = "https://proveedores.ziguu.com"
    d.update(e["sample"])
    d["assets_url"] = assets
    return d


catalog = []
for d in ("oscuro", "claro", "texto"):
    os.makedirs(f"{repo}/plantillas/{d}", exist_ok=True)
    os.makedirs(f"{prev}/emails/{d}", exist_ok=True)
for e in E:
    for pal in ("oscuro", "claro"):
        tpl = layout(pal, e["subject"], e["preheader"], e["tag"], "\n".join(e["body"]), e["reason"], baja=e["baja"])
        open(f"{repo}/plantillas/{pal}/{e['id']}.html", "w").write(tpl)
        open(f"{prev}/emails/{pal}/{e['id']}.html", "w").write(chevron.render(tpl, sample(e, "../../assets")))
    txt = to_text(tpl)
    open(f"{repo}/plantillas/texto/{e['id']}.txt", "w").write(txt)
    open(f"{prev}/emails/texto/{e['id']}.txt", "w").write(chevron.render(txt, sample(e, "https://ziguu.com/email")))
    data = sample(e, "")
    catalog.append(dict(id=e["id"], actor=e["actor"], name=e["name"], priority=e["priority"], to=e["to"], trigger=e["trigger"],
                        cuando=e["cuando"], regla=e["regla"], adjuntos=e["adjuntos"], baja=e["baja"],
                        subject_tpl=e["subject"], subject=chevron.render(e["subject"], data),
                        preheader_tpl=e["preheader"], preheader=chevron.render(e["preheader"], data),
                        vars={**e["vars"], **COMMON_VARS}))
cat = dict(groups=GROUPS, emails=catalog)
for d in (f"{repo}/assets", f"{prev}/assets"):
    os.makedirs(d, exist_ok=True)
    shutil.copy(f"{here}/logo-ziguu.png", d)
json.dump(cat, open(f"{repo}/catalogo.json", "w"), ensure_ascii=False, indent=1)
tpl = open(f"{here}/preview_index.html").read()
open(f"{prev}/index.html", "w").write(tpl.replace("__CATALOG__", json.dumps(cat, ensure_ascii=False)))
for sub in ("emails", "assets"):
    shutil.copytree(f"{prev}/{sub}", f"{repo}/preview/{sub}", dirs_exist_ok=True)
shutil.copy(f"{prev}/index.html", f"{repo}/preview/index.html")
print(len(E), "correos")
