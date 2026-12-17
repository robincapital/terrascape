"""Round 2 Terrascape marks: concept-led. Usage: python3 make_logos2.py OUTDIR"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import logo_lib as L
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T, C, AQ, BR, INK = "#0b4a55", "#f0683a", "#35c2d0", "#d9a441", "#10262b"
H8 = L.font(L.HANKEN, wght=800); H7 = L.font(L.HANKEN, wght=700); H6 = L.font(L.HANKEN, wght=600)

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')
def save(n, s): open(os.path.join(OUT, n), "w").write(s)

# ---------- 1. Column to path: T stem flows into an S-shaped garden path ----------
def ts_mark(fg, ac):
    return (f'<path d="M12 50 L60 12 L108 50" fill="none" stroke="{fg}" stroke-width="13" stroke-linejoin="miter" stroke-miterlimit="10"/>'  # roof
            f'<path d="M57.5 46 C 30 64, 78 88, 40 114 L 80 114 C 106 88, 46 64, 62.5 46 Z" fill="{fg}"/>'  # walkway in perspective, S-shaped
            f'<rect x="14" y="114" width="92" height="6" fill="{ac}"/>')        # ground
wd, ww = L.text(H8, "TERRASCAPE", 46, 0, 0, track=3)
sd, sw = L.text(H6, "BUILDERS", 15, 0, 0, track=9)
def lock1(fg, ac, sub):
    x0 = 150
    w1, _ = L.text(H8, "TERRASCAPE", 46, x0, 70, track=3)
    w2, _ = L.text(H6, "BUILDERS", 15, x0 + 2, 100, track=9)
    return ts_mark(fg, ac) + f'<path d="{w1}" fill="{fg}"/><path d="{w2}" fill="{sub}"/>', x0 + ww + 6
b, w = lock1(T, C, C); save("ts-path-light.svg", svg(w, 122, b, "TerraScape Builders, Column to path"))
b, w = lock1("#ffffff", C, "#9fe3ea"); save("ts-path-reverse.svg", svg(w, 122, b, "TerraScape Builders, Column to path"))
save("ts-path-icon.svg", svg(120, 122, ts_mark(T, C), "TerraScape Builders icon"))

# ---------- 2. Section cut: SCAPE stands on the grade line, TERRA is cut into the ground ----------
def lock2(fg, ground, cut, ac):
    _, tw = L.text(H8, "TERRA", 62, 0, 0, track=3)
    _, sw2 = L.text(H8, "SCAPE", 62, 0, 0, track=3)
    pad = 18; W = pad + tw + 10 + sw2 + pad
    te, _ = L.text(H8, "TERRA", 62, pad, 140, track=3)
    sc, _ = L.text(H8, "SCAPE", 62, pad + tw + 10, 74, track=3)
    bl, _ = L.text(H6, "BUILDERS", 13, W - pad, 140, track=8, anchor="end")
    body = (f'<rect x="0" y="84" width="{W:.0f}" height="72" fill="{ground}"/>'
            f'<rect x="0" y="80" width="{W:.0f}" height="6" fill="{ac}"/>'
            f'<path d="{sc}" fill="{fg}"/><path d="{te}" fill="{cut}"/><path d="{bl}" fill="{cut}" opacity=".85"/>')
    return body, W
b, W = lock2(T, T, "#ffffff", C); save("section-light.svg", svg(W, 156, b, "TerraScape Builders, Section cut"))
b, W = lock2("#ffffff", "#ffffff", T, C); save("section-reverse.svg", svg(W, 156, b, "TerraScape Builders, Section cut"))
def sec_icon():
    t_, _ = L.text(H8, "T", 60, 34, 112, anchor="middle")
    s_, _ = L.text(H8, "S", 60, 86, 54, anchor="middle")
    return (f'<rect x="0" y="62" width="120" height="58" fill="{T}"/><rect x="0" y="58" width="120" height="6" fill="{C}"/>'
            f'<path d="{s_}" fill="{T}"/><path d="{t_}" fill="#fff"/>')
save("section-icon.svg", svg(120, 120, sec_icon(), "TerraScape Builders icon"))

# ---------- 3. Site plan: an aerial view of a lot, like the drone photos ----------
def plan(lot, house, pool, path, bg="none"):
    return (f'<rect x="2" y="2" width="116" height="116" rx="16" fill="{lot}"/>'
            f'<path d="M18 18 H76 V44 H46 V78 H18 Z" fill="{house}"/>'                  # L-shaped house footprint
            f'<rect x="56" y="54" width="18" height="34" rx="2" fill="{pool}"/>'         # pool
            f'<path d="M102 18 C102 46 84 50 84 70 S102 92 102 104" fill="none" stroke="{path}" stroke-width="7" stroke-linecap="round"/>'  # S walkway
            f'<rect x="18" y="94" width="44" height="8" rx="4" fill="{path}"/>')         # hedge row
def lock3(fg, lot, house, pool, path, sub):
    x0 = 148
    w1, _ = L.text(H7, "TerraScape", 54, x0, 68, track=0)
    w2, ww3 = L.text(H6, "BUILDERS", 15, x0 + 3, 100, track=9)
    _, wt = L.text(H7, "TerraScape", 54, 0, 0)
    return plan(lot, house, pool, path) + f'<path d="{w1}" fill="{fg}"/><path d="{w2}" fill="{sub}"/>', x0 + wt + 8
b, w = lock3(T, T, C, AQ, "#ffffff", C); save("siteplan-light.svg", svg(w, 120, b, "TerraScape Builders, Site plan"))
b, w = lock3("#ffffff", "#ffffff", C, AQ, T, "#9fe3ea"); save("siteplan-reverse.svg", svg(w, 120, b, "TerraScape Builders, Site plan"))
save("siteplan-icon.svg", svg(120, 120, plan(T, C, AQ, "#ffffff"), "TerraScape Builders icon"))
print(sorted(os.listdir(OUT)))
