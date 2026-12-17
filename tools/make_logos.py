"""Build Terrascape logo options as true-vector SVGs (text outlined to paths)."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FD = "/tmp/fonts/"
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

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

H7 = font(HANKEN, wght=700); H6 = font(HANKEN, wght=600); H5 = font(HANKEN, wght=500)
A8 = font(ARCHIVO, wght=800, wdth=100); A5 = font(ARCHIVO, wght=500, wdth=100)
F6 = font(FRAUNCES, wght=600, opsz=72, SOFT=0, WONK=0)

def variants(key, icon, word, sub, w, h, iw, ih, title):
    """Write light, reverse (on dark) and icon-only files for one option."""
    for mode in ("light", "reverse"):
        c = dict(main=GREEN, acc=TERRA, sub=TERRA, ink=INK, bg=None) if mode == "light" else \
            dict(main="#ffffff", acc="#ff8a5c", sub="#9fe3ea", ink="#ffffff", bg=None)
        save(f"terrascape-{key}-{mode}.svg", svg(w, h, icon(c, mode) + word(c) + sub(c), title))
    save(f"terrascape-{key}-icon.svg", svg(iw, ih, icon(dict(main=GREEN, acc=TERRA, ink=INK), "light"), title + " icon"))

# ---------- Option A: Roofline T ----------
def a_icon(c, mode):
    box = GREEN if mode == "light" else "#ffffff"
    fg = "#ffffff" if mode == "light" else GREEN
    return (f'<rect x="0" y="0" width="120" height="120" rx="18" fill="{box}"/>'
            f'<path d="M20 60 L60 25 L100 60" fill="none" stroke="{fg}" stroke-width="11" stroke-linecap="square" stroke-linejoin="miter"/>'
            f'<rect x="54" y="47" width="12" height="47" fill="{fg}"/>'
            f'<rect x="28" y="94" width="64" height="7" fill="{TERRA}"/>')
d_a, wa = text(H7, "TERRASCAPE", 50, 148, 74, track=4)
d_as, _ = text(H6, "BUILD  ·  RENOVATE  ·  MAINTAIN", 14.5, 150, 106, track=3.1)
variants("a-roofline", a_icon,
         lambda c: f'<path d="{d_a}" fill="{c["ink"] if c["ink"]!=INK else GREEN}"/>',
         lambda c: f'<path d="{d_as}" fill="{c["sub"]}"/>',
         int(148 + wa + 8), 120, 120, 120, "Terrascape logo option A, Roofline")

# ---------- Option B: Horizon ----------
def b_icon(c, mode):
    ring = GREEN if mode == "light" else "#ffffff"
    inner = "#ffffff" if mode == "light" else GREEN
    return (f'<circle cx="60" cy="60" r="58" fill="{ring}"/>'
            f'<clipPath id="bclip-{mode}"><circle cx="60" cy="60" r="58"/></clipPath>'
            f'<g clip-path="url(#bclip-{mode})">'
            f'<circle cx="60" cy="76" r="22" fill="{TERRA}"/>'
            f'<path d="M24 64 L60 34 L96 64" fill="none" stroke="{inner}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M0 82 C20 74 40 74 60 82 S100 90 120 82 L120 120 L0 120 Z" fill="{ring}"/>'
            f'<path d="M6 84 C24 77 42 77 60 84 S98 91 114 84" fill="none" stroke="{inner}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M14 98 C30 92 46 92 60 98 S92 104 106 98" fill="none" stroke="{inner}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
            f'</g>')
d_b, wb = text(H6, "terrascape", 62, 144, 70, track=-0.5)
d_bs, _ = text(H5, "Construction · Renovation · Grounds", 16, 147, 102, track=0.6)
variants("b-horizon", b_icon,
         lambda c: f'<path d="{d_b}" fill="{c["main"]}"/>',
         lambda c: f'<path d="{d_bs}" fill="{c["sub"]}"/>',
         int(144 + wb + 8), 120, 120, 120, "Terrascape logo option B, Horizon")

# ---------- Option C: Civic shield ----------
d_cm, _ = text(F6, "T", 58, 50, 86, anchor="middle")
def c_icon(c, mode):
    sh = GREEN if mode == "light" else "#ffffff"
    fg = "#ffffff" if mode == "light" else GREEN
    return (f'<path d="M4 6 H96 V62 C96 92 72 108 50 118 C28 108 4 92 4 62 Z" fill="{sh}"/>'
            f'<path d="M12 14 H88 V61 C88 86 68 100 50 109 C32 100 12 86 12 61 Z" fill="none" stroke="{BRONZE}" stroke-width="2.5"/>'
            f'<path d="M28 36 L50 22 L72 36" fill="none" stroke="{TERRA}" stroke-width="6" stroke-linejoin="miter"/>'
            f'<path d="{d_cm}" fill="{fg}"/>')
d_c, wc = text(F6, "Terrascape", 54, 124, 62, track=0.5)
d_cs, wcs = text(H6, "LICENSED GENERAL CONTRACTOR  ·  SOUTH FLORIDA", 12.5, 126, 101, track=2.2)
wC = max(wc, wcs)
variants("c-civic", c_icon,
         lambda c: f'<path d="{d_c}" fill="{c["main"]}"/><rect x="126" y="76" width="{wC:.0f}" height="2" fill="{BRONZE}"/>',
         lambda c: f'<path d="{d_cs}" fill="{c["sub"] if c["sub"]!=TERRA else INK}"/>',
         int(124 + wC + 8), 120, 100, 120, "Terrascape logo option C, Civic shield")

# ---------- Option D: Barrel tile ----------
def arch(x, y, r, col, t=8):
    # one clay barrel tile seen end-on
    return (f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y} L{x+r-t} {y} A{r-t} {r-t} 0 0 0 {x-r+t} {y} Z" fill="{col}"/>')
def d_icon(c, mode):
    g = GREEN if mode == "light" else "#ffffff"
    out = [arch(x, 112, 19, g) for x in (21, 60, 99)]
    out += [arch(x, 82, 19, g) for x in (40.5, 79.5)]
    out += [arch(60, 52, 19, TERRA)]
    return "".join(out)
d_d, wd = text(A8, "TERRASCAPE", 52, 138, 72, track=1)
d_ds, wds = text(A5, "Licensed GC  ·  Residential  ·  Commercial  ·  Municipal", 14.5, 140, 102, track=0.4)
variants("d-tile", d_icon,
         lambda c: f'<path d="{d_d}" fill="{c["main"]}"/>',
         lambda c: f'<path d="{d_ds}" fill="{c["sub"] if c["sub"]!=TERRA else INK}"/>',
         int(138 + max(wd, wds + 2) + 8), 120, 120, 120, "Terrascape logo option D, Barrel tile")

print("\n".join(sorted(os.listdir(OUT))))
