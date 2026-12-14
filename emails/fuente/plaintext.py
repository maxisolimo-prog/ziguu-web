"""Convierte una plantilla HTML (con etiquetas Mustache intactas) en su versión de texto plano."""
import re
from html.parser import HTMLParser

BLOCK = {"p", "h2", "div", "table"}


def _tidy(c):
    c = c.strip()
    lines = [l.strip() for l in c.split("\n") if l.strip()]
    if len(lines) == 2 and len(lines[0]) <= 12:
        return lines[0] + " " + lines[1]
    if 0 < len(lines) <= 3:
        return "\n".join(lines)
    return c


class _P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = []
        self.stack = []          # filas abiertas: {"cells": [...], "cur": lista o None}
        self.skip = 0
        self.hidden = 0
        self.href = None
        self.atext = []

    def buf(self):
        for f in reversed(self.stack):
            if f["cur"] is not None:
                return f["cur"]
        return self.root

    def emit(self, t):
        (self.atext if self.href is not None else self.buf()).append(t)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        st = (a.get("style") or "").replace(" ", "")
        if tag in ("head", "style", "title"):
            self.skip += 1
            return
        if self.hidden:
            if tag == "div":
                self.hidden += 1
            return
        if tag == "div" and "display:none" in st:
            self.hidden = 1
            return
        if tag == "a":
            self.href, self.atext = a.get("href", ""), []
        elif tag == "br":
            self.emit("\n")
        elif tag == "h1":
            self.emit("\n\n")
        elif tag == "tr":
            self.stack.append({"cells": [], "cur": None})
        elif tag == "td" and self.stack:
            self.stack[-1]["cur"] = []
        elif tag in BLOCK:
            self.emit("\n")

    def handle_endtag(self, tag):
        if tag in ("head", "style", "title"):
            self.skip -= 1
            return
        if self.hidden:
            if tag == "div":
                self.hidden -= 1
            return
        if tag == "a" and self.href is not None:
            text = re.sub(r"\s+", " ", "".join(self.atext)).strip().replace(" →", "")
            href, self.href = self.href, None
            if text:
                self.emit(text if text == href else text + ": " + href)
        elif tag == "td" and self.stack and self.stack[-1]["cur"] is not None:
            f = self.stack[-1]
            f["cells"].append("".join(f["cur"]))
            f["cur"] = None
        elif tag == "tr" and self.stack:
            f = self.stack.pop()
            cells = [_tidy(c) for c in f["cells"]]
            cells = [c for c in cells if c and c != " "]
            if any("\n" in c for c in cells):
                self.buf().append("\n" + "\n".join(cells) + "\n")
            elif cells:
                self.buf().append("\n" + "  ·  ".join(re.sub(r"\s+", " ", c) for c in cells) + "\n")
        elif tag == "h1":
            self.emit("\n" + "=" * 24 + "\n")
        elif tag in BLOCK:
            self.emit("\n")

    def handle_data(self, d):
        if self.skip or self.hidden:
            return
        self.emit(d)


def to_text(html):
    p = _P()
    p.feed(html)
    t = "".join(p.root).replace(" ", " ").replace(" ", "").replace("͏", "")
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in t.split("\n")]
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    for _ in range(3):
        t = re.sub(r"(  ·  [^\n]*)\n\n(?=[^\n]*  ·  )", r"\1\n", t)
    # Las secciones Mustache quedan en su propia línea; se las pega a la fila siguiente/anterior para que no dejen líneas vacías.
    t = re.sub(r"(\{\{[#^][^}]+\}\})\n+", r"\1", t)
    t = re.sub(r"\n+(\{\{/[^}]+\}\})", r"\n\1", t)
    return t + "\n"
