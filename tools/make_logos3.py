"""Round 3: refined aerial mark. Hip roof + kidney pool, softer shapes."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import logo_lib as L
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T, C, C2, AQ, INK = "#0b4a55", "#f0683a", "#c94f26", "#35c2d0", "#10262b"
H7 = L.font(L.HANKEN, wght=700); H6 = L.font(L.HANKEN, wght=600)
def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')
def save(n, s): open(os.path.join(OUT, n), "w").write(s)

def roof(fill, line, ox=0, oy=0):
    o = lambda x, y: f"{x+ox} {y+oy}"
    return (f'<path d="M{o(18,20)} H{82+ox} V{46+oy} H{44+ox} V{74+oy} H{18+ox} Z" fill="{fill}" stroke="{fill}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{o(31,33)} L{o(69,33)} M{o(69,33)} L{o(82,20)} M{o(69,33)} L{o(82,46)} M{o(31,33)} L{o(31,61)} '
            f'M{o(31,61)} L{o(18,74)} M{o(31,61)} L{o(44,74)} M{o(44,46)} L{o(31,33)} M{o(31,33)} L{o(18,20)}" '
            f'fill="none" stroke="{line}" stroke-width="2.6" stroke-linecap="round"/>')
def palm(cx, cy, r, fill):
    import math
    out = []
    for i in range(7):
        a = i * 2 * math.pi / 7
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        nx, ny = -math.sin(a) * r * .32, math.cos(a) * r * .32
        out.append(f'<path d="M{cx} {cy} Q{(cx+x2)/2+nx:.1f} {(cy+y2)/2+ny:.1f} {x2:.1f} {y2:.1f} Q{(cx+x2)/2-nx*.2:.1f} {(cy+y2)/2-ny*.2:.1f} {cx} {cy} Z" fill="{fill}"/>')
    return "".join(out)
def pool(dx, dy, fill, edge):
    # kidney-shaped pool with a coping edge
    d = (f"M{dx+6} {dy+10} C{dx+6} {dy-2} {dx+30} {dy-4} {dx+38} {dy+6} "
         f"C{dx+44} {dy+14} {dx+50} {dy+12} {dx+54} {dy+18} C{dx+60} {dy+28} {dx+50} {dy+40} {dx+34} {dy+38} "
         f"C{dx+22} {dy+37} {dx+18} {dy+30} {dx+12} {dy+28} C{dx+4} {dy+25} {dx+6} {dy+18} {dx+6} {dy+10} Z")
    return f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="4" stroke-linejoin="round"/>'

G = "#2f8f5b"
def mark(variant, mode="light"):
    lot = T if mode == "light" else "#ffffff"
    edge = "#ffffff" if mode == "light" else T
    if variant == "circle":
        return (f'<circle cx="60" cy="60" r="58" fill="{lot}"/>' + roof(C, C2, 4, 6) + pool(50, 60, AQ, edge) + palm(34, 96, 13, "#7fd19b" if mode=="light" else G))
    if variant == "open":
        return roof(C, C2, 0, 0) + pool(48, 56, AQ, "none") + palm(28, 96, 15, G)
O6 = L.font("Outfit%5Bwght%5D.ttf", wght=600)
A7 = L.font(L.ARCHIVO, wght=700, wdth=125)
F6 = L.font(L.FRAUNCES, wght=600, opsz=72, SOFT=100, WONK=0)
fonts = {"outfit": (O6, 56, 0, 4), "archivo": (A7, 36, 2, 5), "fraunces": (F6, 56, 0, 4)}
combos = [("circle", "outfit"), ("circle", "fraunces"), ("circle", "archivo"), ("open", "outfit")]
for v, fk in combos:
    f, size, tr, subtr = fonts[fk]
    for mode, fg, sub in (("light", T, C), ("reverse", "#ffffff", "#9fe3ea")):
        x0 = 146
        w1, wt = L.text(f, "Terra Scape", size, x0, 70, track=tr)
        w2, wt2 = L.text(H6, "BUILDERS AND DESIGN", 14, x0 + 3, 100, track=subtr)
        save(f"aerial-{v}-{fk}-{mode}.svg", svg(x0 + max(wt, wt2 + 3) + 8, 122, mark(v, mode) + f'<path d="{w1}" fill="{fg}"/><path d="{w2}" fill="{sub}"/>', f"Terra Scape Builders and Design, aerial {v}, {fk}"))
for v in ("circle", "open"):
    save(f"aerial-{v}-icon.svg", svg(120, 122, mark(v), "Terra Scape Builders and Design icon"))
print("ok")
