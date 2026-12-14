"""Genera las plantillas de correo de Ziguu (oscuro y claro) y la vista previa.
Uso: python3 build.py <carpeta_repo_emails> <carpeta_preview>"""
import json, os, sys, shutil, chevron
from components import layout
from emails import E, GROUPS, COMMON_VARS, COMMON_SAMPLE

repo, prev = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
catalog = []
for pal in ("oscuro", "claro"):
    os.makedirs(f"{repo}/plantillas/{pal}", exist_ok=True)
    os.makedirs(f"{prev}/emails/{pal}", exist_ok=True)
    for e in E:
        tpl = layout(pal, e["subject"], e["preheader"], e["tag"], "\n".join(e["body"]), e["reason"])
        open(f"{repo}/plantillas/{pal}/{e['id']}.html", "w").write(tpl)
        data = dict(COMMON_SAMPLE)
        if e["actor"] == "Proveedor":
            data["url_app"] = "https://proveedores.ziguu.com"
        data.update(e["sample"])
        data["assets_url"] = "../../assets"
        open(f"{prev}/emails/{pal}/{e['id']}.html", "w").write(chevron.render(tpl, data))
for e in E:
    data = dict(COMMON_SAMPLE); data.update(e["sample"])
    catalog.append(dict(id=e["id"], actor=e["actor"], name=e["name"], priority=e["priority"], to=e["to"], trigger=e["trigger"],
                        subject_tpl=e["subject"], subject=chevron.render(e["subject"], data),
                        preheader=chevron.render(e["preheader"], data),
                        vars={**e["vars"], **COMMON_VARS}))
os.makedirs(f"{repo}/assets", exist_ok=True); os.makedirs(f"{prev}/assets", exist_ok=True)
for d in (f"{repo}/assets", f"{prev}/assets"):
    shutil.copy(f"{here}/logo-ziguu.png", d)
json.dump(dict(groups=GROUPS, emails=catalog), open(f"{repo}/catalogo.json", "w"), ensure_ascii=False, indent=1)
json.dump(dict(groups=GROUPS, emails=catalog), open(f"{prev}/catalogo.json", "w"), ensure_ascii=False)
print(len(E), "correos")
tpl = open(f"{here}/preview_index.html").read()
open(f"{prev}/index.html", "w").write(tpl.replace("__CATALOG__", json.dumps(dict(groups=GROUPS, emails=catalog), ensure_ascii=False)))
# Vista previa con datos de ejemplo también en el repo
shutil.copytree(f"{prev}/emails", f"{repo}/preview/emails", dirs_exist_ok=True)
shutil.copytree(f"{prev}/assets", f"{repo}/preview/assets", dirs_exist_ok=True)
shutil.copy(f"{prev}/index.html", f"{repo}/preview/index.html")
