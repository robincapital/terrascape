"""Round 4: wordmark-only logos for Terra Scape Builders and Design. Usage: make_logos4.py OUTDIR"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import logo_lib as L
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T, C, INK, BR = "#0b4a55", "#f0683a", "#10262b", "#d9a441"

def cap(f): return f["OS/2"].sCapHeight / f["head"].unitsPerEm
def nat(f, s, size): return L.text(f, s, size, 0, 0)[1]
def fit(f, s, size, x, y, width):
    """Set s so it spans exactly width (by tracking)."""
    tr = (width - nat(f, s, size)) / (len(s) - 1)
    return L.text(f, s, size, x, y, track=tr)[0]
def svg(w, h, body, title):
    return L.svg(round(w, 1), round(h, 1), body, title)
def save(n, s): open(os.path.join(OUT, n), "w").write(s)

ARCH = L.font(L.ARCHIVO, wght=800, wdth=125)
BIG = L.font("BigShouldersDisplay%5Bwght%5D.ttf", wght=800)
BLACK = L.font("ArchivoBlack-Regular.ttf")
FR = L.font(L.FRAUNCES, wght=700, opsz=144, SOFT=0, WONK=0)
HK = L.font(L.HANKEN, wght=600)
HK7 = L.font(L.HANKEN, wght=700)
SUB = "BUILDERS AND DESIGN"

def block(mode):
    """A. Stacked block: TERRA over SCAPE, justified to one width, coral rule, subline."""
    fg, acc, sub = (T, C, INK) if mode == "light" else ("#fff", C, "#cfeff2")
    s, x, W = 64, 10, 300
    ch = cap(ARCH) * s
    y1 = 10 + ch; y2 = y1 + 10 + ch
    a = fit(ARCH, "TERRA", s, x, y1, W); b = fit(ARCH, "SCAPE", s, x, y2, W)
    ry = y2 + 12
    c = fit(HK7, SUB, 15, x, ry + 8 + 10 + cap(HK7) * 15, W)
    body = f'<path d="{a}" fill="{fg}"/><path d="{b}" fill="{fg}"/><rect x="{x}" y="{ry}" width="{W}" height="6" fill="{acc}"/><path d="{c}" fill="{sub}"/>'
    return svg(x * 2 + W, ry + 18 + cap(HK7) * 15 + 10, body, "Terra Scape Builders and Design")

def twotone(mode):
    """B. Condensed industrial type, two-tone, subline set to the full width."""
    fg, acc, sub = (T, C, INK) if mode == "light" else ("#fff", C, "#cfeff2")
    s, x = 96, 10
    ch = cap(BIG) * s; y = 10 + ch
    p1, w1 = L.text(BIG, "TERRA", s, x, y, track=1)
    p2, w2 = L.text(BIG, "SCAPE", s, x + w1 + 18, y, track=1)
    W = w1 + 18 + w2
    c = fit(HK7, SUB, 16, x, y + 18 + cap(HK7) * 16, W)
    body = f'<path d="{p1}" fill="{fg}"/><path d="{p2}" fill="{acc}"/><path d="{c}" fill="{sub}"/>'
    return svg(x * 2 + W, y + 18 + cap(HK7) * 16 + 10, body, "Terra Scape Builders and Design")

def plate(mode):
    """C. Heavy name over a coral plate with the subline knocked out, like a site sign."""
    fg = T if mode == "light" else "#fff"
    knock = "#fff" if mode == "light" else T
    s, x = 58, 10
    ch = cap(BLACK) * s; y = 10 + ch
    p, W = L.text(BLACK, "TERRA SCAPE", s, x, y, track=1)
    py = y + 10; ph = 30
    c = fit(HK7, SUB, 15, x + 14, py + ph / 2 + cap(HK7) * 15 / 2, W - 28)
    body = f'<path d="{p}" fill="{fg}"/><rect x="{x}" y="{py}" width="{W}" height="{ph}" fill="{C}"/><path d="{c}" fill="{knock}"/>'
    return svg(x * 2 + W, py + ph + 10, body, "Terra Scape Builders and Design")

def serif(mode):
    """D. Sharp heavy serif with a hairline rule and spaced subline."""
    fg, acc, sub = (T, C, INK) if mode == "light" else ("#fff", BR, "#cfeff2")
    s, x = 76, 10
    ch = cap(FR) * s; y = 12 + ch
    p, W = L.text(FR, "Terra Scape", s, x, y, track=0)
    ry = y + 16
    c = fit(HK, SUB, 14, x, ry + 12 + cap(HK) * 14, W)
    body = f'<path d="{p}" fill="{fg}"/><rect x="{x}" y="{ry}" width="{W}" height="2" fill="{acc}"/><path d="{c}" fill="{sub}"/>'
    return svg(x * 2 + W, ry + 12 + cap(HK) * 14 + 10, body, "Terra Scape Builders and Design")

def mono(f, k, fill=T, txt="#fff"):
    """Square TS monogram for favicon and hard hat (letters only, no imagery)."""
    tr = -2 if f is FR else 0
    w0 = L.text(f, "TS", 100, 0, 0, track=tr)[1]
    size = min(60, 100 * 64 / w0)
    w = L.text(f, "TS", size, 0, 0, track=tr)[1]
    p, _ = L.text(f, "TS", size, 50 - w / 2, 50 + cap(f) * size / 2, track=tr)
    return svg(100, 100, f'<rect width="100" height="100" rx="12" fill="{fill}"/><path d="{p}" fill="{txt}"/>', "Terra Scape monogram")

for k, fn, mf in (("block", block, ARCH), ("twotone", twotone, BIG), ("plate", plate, BLACK), ("serif", serif, FR)):
    for m in ("light", "reverse"):
        save(f"wm-{k}-{m}.svg", fn(m))
    save(f"wm-{k}-icon.svg", mono(mf, k))
print("ok")
