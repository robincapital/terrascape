"""Build Terrascape logo options as true-vector SVGs (text outlined to paths)."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FD = "/tmp/fonts/"
OUT = None

_cache = {}
def font(file, **axes):
    key = (file, tuple(sorted(axes.items())))
    if key not in _cache:
        f = TTFont(FD + file)
        _cache[key] = instantiateVariableFont(f, axes) if axes else f
    return _cache[key]

HANKEN = "HankenGrotesk%5Bwght%5D.ttf"
ARCHIVO = "Archivo%5Bwdth,wght%5D.ttf"
FRAUNCES = "Fraunces%5BSOFT,WONK,opsz,wght%5D.ttf"

def text(f, s, size, x, y, track=0.0, anchor="start"):
    """Return (svg path d, width) for string s set at baseline y."""
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    sc = size / upm
    names = [cmap[ord(c)] for c in s]
    adv = [f["hmtx"][n][0] * sc for n in names]
    width = sum(adv) + track * (len(s) - 1)
    cx = x - (width / 2 if anchor == "middle" else width if anchor == "end" else 0)
    pen = SVGPathPen(gs)
    for n, a in zip(names, adv):
        tp = TransformPen(pen, (sc, 0, 0, -sc, cx, y))
        gs[n].draw(tp)
        cx += a + track
    return pen.getCommands(), width

GREEN, TERRA, BRONZE, INK = "#0b4a55", "#f0683a", "#d9a441", "#10262b"

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')

def save(name, s):
    open(os.path.join(OUT, name), "w").write(s)

