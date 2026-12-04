import subprocess

W, H = 1200, 1500
FONT = "Inter, 'Inter Display', sans-serif"

TEAL, PURPLE, CORAL, GRAY, AMBER = "#1D9E75", "#7F77DD", "#D85A30", "#888780", "#BA7517"
INK, INK2, INK3 = "#1F1E1C", "#52514E", "#898781"

left = [  # id, label, value, color
    ("GKV", "GKV-Beiträge", 286.3, TEAL),
    ("GUV", "Unfallvers.", 7.4, TEAL),
    ("GRV", "Rentenvers.", 6.4, TEAL),
    ("PKV", "PKV übrige", 31.8, "#AFA9EC"),
    ("PKB", "PKV Beamte", 13.0, PURPLE),
    ("BH", "Beihilfe", 23.0, PURPLE),
    ("OH", "Staat (Steuern)", 26.2, GRAY),
    ("BZ", "GKV-Zuschuss", 14.5, GRAY),
    ("PH", "Selbstzahler", 65.0, CORAL),
    ("SPV", "Pflegevers.", 64.7, AMBER),
]
right = [  # label, value, margin line, pflege?
    ("Krankenhäuser", 138.8, "Ergebnis −0,6 %", False),
    ("Arztpraxen", 71.2, "", False),
    ("Zahnarztpraxen", 32.1, "", False),
    ("Apotheken", 71.6, "Ergebnis 4,4 %*", False),
    ("Heilmittelpraxen", 23.5, "", False),
    ("Hilfsmittel, Optik", 23.5, "", False),
    ("Reha", 13.8, "", False),
    ("Rettung, ÖGD, Ausland", 17.1, "", False),
    ("Verwaltung", 24.9, "", False),
    ("Übrige Investitionen", 2.5, "", False),
    ("Ambulante Pflege", 37.4, "", True),
    ("Pflegeheime", 52.2, "", True),
    ("Pflegegeld u. Sonstiges", 29.5, "", True),
]
# modeled flows (Mrd. €), columns in order of `right`
F = {
 "GKV": [round(x*286.3/300.8,3) for x in [107.0,48.3,16.0,51.8,16.3,10.3,5.1,9.9,15.1,0,11.2,2.7,6.9]],
 "BZ":  [round(x*14.5/300.8,3) for x in [107.0,48.3,16.0,51.8,16.3,10.3,5.1,9.9,15.1,0,11.2,2.7,6.9]],
 "PH":  [3.4,5.2,8.1,9.6,3.1,8.9,1.1,0,0,0,5.0,17.7,2.8],
 "SPV": [0,0,0,0,0,1.1,0,0,2.4,0,18.6,26.3,16.3],
 "PKV": [round(x*31.8/44.8,2) for x in [10.6,10.6,5.6,6.0,1.9,2.1,0.5,0,4.3,0,0.9,1.4,0.9]],
 "PKB": [round(x*13.0/44.8,2) for x in [10.6,10.6,5.6,6.0,1.9,2.1,0.5,0,4.3,0,0.9,1.4,0.9]],
 "OH":  [9.3,0.9,0,0.4,0,0,0,6.6,1.0,2.5,1.2,3.2,1.1],
 "BH":  [6.4,4.9,2.4,3.5,1.4,1.0,0.5,0,0.5,0,0.5,0.9,0.9],
 "GUV": [2.1,1.4,0,0,0.7,0,1.0,0.6,1.0,0,0,0,0],
 "GRV": [0,0,0,0,0,0,5.5,0,0.5,0,0,0,0.3],
}

top, bottom = 230, 1365
xl0, xl1, xr0, xr1 = 300, 318, 580, 598
x30, x31 = 905, 921
pad_r, band_gap = 20, 26
total = sum(v for _, v, _, _ in right)
scale = (bottom - top - pad_r * (len(right) - 1) - band_gap) / total

# right node positions
ry = {}
y = top
for i, (lab, v, m, p) in enumerate(right):
    if p and not right[i - 1][3]:
        y += band_gap
    ry[i] = [y, y + v * scale]
    y += v * scale + pad_r
# left node positions (same scale, spread evenly)
ltot = sum(v for *_, v, _ in [(a, b, c, d) for a, b, c, d in left])
pad_l = (bottom - top - ltot * scale) / (len(left) - 1)
ly = {}
y = top
for lid, lab, v, c in left:
    ly[lid] = [y, y + v * scale]
    y += v * scale + pad_l

col = {lid: c for lid, _, _, c in left}
lorder = [l[0] for l in left]
# link offsets
lo = {lid: ly[lid][0] for lid in lorder}
ro = {j: ry[j][0] for j in range(len(right))}
paths = []
for j in range(len(right)):
    pass
link_list = []
for lid in lorder:
    for j in range(len(right)):
        v = F[lid][j]
        if v > 0:
            link_list.append((lid, j, v))
# source-side order: by target index; target-side order: by source order
src_off = {}
for lid in lorder:
    y0 = ly[lid][0]
    for (s, j, v) in sorted([l for l in link_list if l[0] == lid], key=lambda l: l[1]):
        src_off[(s, j)] = y0; y0 += v * scale
tgt_off = {}
for j in range(len(right)):
    y0 = ry[j][0]
    for (s, jj, v) in sorted([l for l in link_list if l[1] == j], key=lambda l: lorder.index(l[0])):
        tgt_off[(s, jj)] = y0; y0 += v * scale

out = []
a = out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
a('<style>.h{paint-order:stroke;stroke:#FBFAF7;stroke-width:6px;stroke-linejoin:round}</style>')
a(f'<rect width="{W}" height="{H}" fill="#FBFAF7"/>')
a(f'<text x="60" y="92" font-size="50" font-weight="600" fill="{INK}">Wohin fließen 538 Mrd. € für Gesundheit?</text>')
a(f'<text x="60" y="140" font-size="26" fill="{INK2}">Deutschland 2024 · wer zahlt → wer erhält · in Mrd. €</text>')
# legend
lx = 60
for lab, c in [("Sozialvers.", TEAL), ("PKV &amp; Beamte", PURPLE), ("Selbstzahler", CORAL), ("Staat", GRAY), ("Pflege", AMBER), ("Arzneimittel", "#D4537E"), ("Gebäude", "#378ADD")]:
    a(f'<rect x="{lx}" y="168" width="16" height="16" rx="3" fill="{c}"/>')
    a(f'<text x="{lx+24}" y="182" font-size="20" fill="{INK2}">{lab}</text>')
    lx += 24 + len(lab.replace("&amp;","&")) * 11.2 + 22
# pflege band
pf = [j for j, r in enumerate(right) if r[3]]
by0, by1 = ry[pf[0]][0] - 12, ry[pf[-1]][1] + 12
a(f'<rect x="{xr0-10}" y="{by0:.1f}" width="{W-xr0-30}" height="{by1-by0:.1f}" rx="10" fill="#FAEEDA"/>')
a(f'<text x="{W-52}" y="{by0+32:.1f}" font-size="20" font-weight="600" fill="#854F0B" text-anchor="end">Pflege</text>')
# links
for (s, j, v) in link_list:
    y0, y1 = src_off[(s, j)], tgt_off[(s, j)]
    h = v * scale
    mx = (xl1 + xr0) / 2
    c = col[s]
    d = (f"M{xl1},{y0:.2f} C{mx},{y0:.2f} {mx},{y1:.2f} {xr0},{y1:.2f} "
         f"L{xr0},{y1+h:.2f} C{mx},{y1+h:.2f} {mx},{y0+h:.2f} {xl1},{y0+h:.2f} Z")
    a(f'<path d="{d}" fill="{c}" fill-opacity="0.32"/>')
# nodes + labels
for lid, lab, v, c in left:
    y0, y1 = ly[lid]
    a(f'<rect x="{xl0}" y="{y0:.1f}" width="{xl1-xl0}" height="{max(2,y1-y0):.1f}" rx="2" fill="{c}"/>')
    cy = (y0 + y1) / 2
    a(f'<text x="{xl0-12}" y="{cy+8:.1f}" font-size="{22 if lid in ("OH","BZ") else 24}" text-anchor="end" fill="{INK}">{lab} <tspan font-weight="600">{round(v)}</tspan></text>')
for j, (lab, v, m, p) in enumerate(right):
    y0, y1 = ry[j]
    c = AMBER if p else "#5F5E5A"
    a(f'<rect x="{xr0}" y="{y0:.1f}" width="{xr1-xr0}" height="{y1-y0:.1f}" rx="2" fill="{c}"/>')
    cy = (y0 + y1) / 2
    if m:
        a(f'<text class="h" x="{xr1+12}" y="{cy-4:.1f}" font-size="24" fill="{INK}">{lab} <tspan font-weight="600">{round(v)}</tspan></text>')
        a(f'<text class="h" x="{xr1+12}" y="{cy+24:.1f}" font-size="20" fill="{INK2}">{m}</text>')
    else:
        a(f'<text class="h" x="{xr1+12}" y="{cy+8:.1f}" font-size="24" fill="{INK}">{lab} <tspan font-weight="600">{round(v)}</tspan></text>')

# --- third stage: split selected provider nodes
PINK = "#D4537E"; LP = "#ED93B1"
def split(name, parts, p3=12, ystart=None):
    ja = [r[0] for r in right].index(name)
    A = right[ja][1]
    h3 = A*scale + p3*(len(parts)-1)
    cy = (ry[ja][0]+ry[ja][1])/2
    y = (cy - h3/2) if ystart is None else ystart; yo = ry[ja][0]
    L, N = [], []
    for lab, sh, c in parts:
        v = A*sh; h = v*scale
        mx = (xr1 + x30)/2
        d = (f"M{xr1},{yo:.2f} C{mx},{yo:.2f} {mx},{y:.2f} {x30},{y:.2f} L{x30},{y+h:.2f} C{mx},{y+h:.2f} {mx},{yo+h:.2f} {xr1},{yo+h:.2f} Z")
        L.append(f'<path d="{d}" fill="{c}" fill-opacity="{0.45 if c in (PINK,LP) else (0.38 if c in ('#378ADD','#85B7EB') else 0.22)}"/>')
        N.append(f'<rect x="{x30}" y="{y:.1f}" width="{x31-x30}" height="{max(2,h):.1f}" rx="2" fill="{c}"/>')
        N.append(f'<text class="h" x="{x31+10}" y="{y+h/2+7:.1f}" font-size="21" fill="{INK}">{lab} <tspan font-weight="600">{round(v)}</tspan></text>')
        yo += h; y += h + p3
    return L, N, y - p3
G = "#5F5E5A"
L1, N1, e1 = split("Krankenhäuser", [("Bau &amp; Großgeräte", 0.0519, "#378ADD"), ("Gebäudebetrieb", 0.0614, "#85B7EB"), ("Personal", 0.5954, G), ("Arzneimittel", 0.0552, PINK), ("Medizinbedarf", 0.1215, G), ("Sonst. Sachkosten", 0.1145, G)], p3=11, ystart=200)
L3, N3, e3 = split("Arztpraxen", [("Inhaber-Reinertrag", 0.396, "#444441"), ("Personal", 0.350, G), ("Praxisbetrieb", 0.254, G)], p3=10, ystart=e1+26)
L4, N4, e4 = split("Zahnarztpraxen", [("Inhaber-Reinertrag", 0.326, "#444441"), ("Personal", 0.291, G), ("Zahntechnik, Material", 0.214, G), ("Praxisbetrieb", 0.170, G)], p3=14, ystart=e3+26)
L2, N2, e2 = split("Apotheken", [("Pharmaindustrie", 0.690, PINK), ("Mehrwertsteuer", 0.160, LP), ("Apotheken-Honorar", 0.122, LP), ("Großhandel", 0.028, LP)], ystart=e4+26)
GEB = (y_geb := None)
idx = next(i for i,l in enumerate(out) if l.startswith(f'<rect x="{xl0}"'))
out[idx:idx] = L1 + L2 + L3 + L4
out.extend(N1 + N2 + N3 + N4)
# Beamte note
yb0 = ly["PKB"][0]; yb1 = ly["BH"][1]


bx, by = 912, 952
a(f'<rect x="{bx}" y="{by}" width="256" height="162" rx="10" fill="#FBEAF0"/>')
a(f'<text x="{bx+16}" y="{by+34}" font-size="20" font-weight="600" fill="#72243E">Arzneimittel gesamt 85</text>')
for k,(t,v) in enumerate([("Apotheken","≈ 66"),("Kliniken","≈ 8–10"),("Praxen, Pflege","≈ 10")]):
    a(f'<text x="{bx+16}" y="{by+72+k*30}" font-size="19" fill="#72243E">{t}</text>')
    a(f'<text x="{bx+240}" y="{by+72+k*30}" font-size="19" font-weight="600" text-anchor="end" fill="#72243E">{v}</text>')
a(f'<text x="{bx+16}" y="{by+150}" font-size="15" fill="#993556">Endpreise inkl. MwSt. (Destatis)</text>')


def bracket(x, y0, y1, text, col):
    a(f'<path d="M{x+8},{y0:.1f} H{x} V{y1:.1f} H{x+8}" fill="none" stroke="{col}" stroke-width="2"/>')
    cy=(y0+y1)/2
    a(f'<text transform="translate({x-7},{cy:.1f}) rotate(-90)" font-size="17" font-weight="600" text-anchor="middle" fill="{col}">{text}</text>')
bracket(36, ly["PKV"][0], ly["PKB"][1], "PKV ≈ 45", "#534AB7")
bracket(36, ly["BH"][0], ly["BZ"][1], "Steuern ≈ 64", "#444441")

# footer
a(f'<line x1="60" y1="1402" x2="{W-60}" y2="1402" stroke="#E1E0D9" stroke-width="1.5"/>')
a(f'<text x="60" y="1436" font-size="16.5" fill="{INK3}">Daten: Destatis (dl-de/by-2-0), ABDA, DKG u. a.; eigene Berechnung, Ströme teils geschätzt · Grafik: Dr. Florian Rauser, CC BY-NC 4.0</text>')
a(f'<text x="60" y="1466" font-size="18" font-weight="600" fill="{INK2}">Daten, Methodik &amp; Quellen: github.com/unverhandelbar/sharepics</text>')
a('</svg>')
open("grafik/gesundheitsausgaben_2024_sankey.svg", "w").write("\n".join(out))
subprocess.run(["rsvg-convert", "-w", "1200", "-h", "1500", "-o", "grafik/gesundheitsausgaben_2024_sankey.png", "grafik/gesundheitsausgaben_2024_sankey.svg"], check=True)
subprocess.run(["rsvg-convert", "-f", "pdf", "-o", "grafik/gesundheitsausgaben_2024_sankey.pdf", "grafik/gesundheitsausgaben_2024_sankey.svg"], check=True)
import csv
with open("daten/zahler.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","name","mrd_eur"])
    for lid,lab,v,c in left: w.writerow([lid,lab,v])
with open("daten/einrichtungen.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["name","mrd_eur","pflege"])
    for lab,v,m,p in right: w.writerow([lab,v,p])
with open("daten/stroeme_geschaetzt.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["von","nach","mrd_eur"])
    names={l[0]:l[1] for l in left}
    for lid,row in F.items():
        for j,v in enumerate(row):
            if v>0: w.writerow([names[lid],right[j][0],round(v,2)])
print("ok")
