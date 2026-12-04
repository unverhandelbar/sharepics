"""Sharepic: Fortschreibung der Economist-Grafik "Unshakable pessimism" (IEA) bis Dez. 2026.
Methodik wie Vorlage: rote Ist-Linie + aktuelle Jahresprognose; graue Linien = WEO-Szenario mit
bestehenden Politiken (untere Schätzung), Start im Erscheinungsjahr auf der roten Linie,
Punkte = Ø jährlicher Zubau der Periode, eingezeichnet am Periodenende.
Aufruf: python3 grafik.py -> grafik/ee_prognosen.png (2160x2700), .svg und .pdf
"""
import csv
import os
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

for f in fm.findSystemFonts():
    if "Inter" in f:
        fm.fontManager.addfont(f)
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]

BG, INK, MUTED, GRID = "#ECE9E1", "#1A1A1A", "#5F5F5F", "#CFCBC2"
RED, GRAY = "#D7263D", "#A9A49A"
HIER = os.path.dirname(os.path.abspath(__file__))
D = lambda f: os.path.join(HIER, "daten", f)
G = lambda f: os.path.join(HIER, "grafik", f)

ist = [(int(r["jahr"]), float(r["zubau_gw"])) for r in csv.DictReader(open(D("daten_ist.csv")))]
reihen = defaultdict(list)
for r in csv.DictReader(open(D("daten_prognosen.csv"))):
    reihen[(r["reihe"], r["typ"])].append((float(r["jahr"]), float(r["zubau_gw"])))

fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor=BG)
ax = fig.add_axes([0.07, 0.18, 0.80, 0.63], facecolor=BG)

# Graue Prognoselinien: Vorlage (digitalisiert) + Fortschreibung (WEO 2024-2026), gleiche Gestaltung
for (name, typ), pts in reihen.items():
    if typ in ("fruehere_prognose", "fortschreibung_weo") and not name.startswith("pruef") and name != "weo2026":  # WEO 2026 bewusst nicht dargestellt
        x, y = zip(*pts)
        ls = (0, (3, 2)) if name == "weo2026" else "-"   # WEO 2026 startet auf Prognosewert -> gestrichelt
        ax.plot(x, y, color=GRAY, lw=2.4, zorder=2, solid_capstyle="round", ls=ls)
        ax.scatter(x[1:], y[1:], s=48, color=GRAY, zorder=3, edgecolor=BG, linewidth=1.5)

# Rote Linie: Ist bis 2025 + Prognose 2026
x, y = zip(*ist)
p26 = reihen[("prognose2026", "aktuelle_jahresprognose")][0]
ax.plot(x, y, color=RED, lw=3.6, zorder=5)
ax.plot([x[-1], p26[0]], [y[-1], p26[1]], color=RED, lw=3.6, zorder=5, ls=(0, (2, 1.5)))  # Prognose 2026 gestrichelt
ax.scatter(list(x) + [p26[0]], list(y) + [p26[1]], s=60, color=RED, zorder=6, edgecolor=BG, linewidth=1.5)

# Jahreszahlen links an den jüngsten Prognosen (Erscheinungsjahr)
for txt, x0, y0, ha in [("2022", 2021.5, 362, "right"), ("2023", 2022.5, 580, "right"),
                        ("2024", 2023.4, 712, "right"), ("2025", 2024.4, 828, "right")]:
    ax.text(x0, y0, txt, fontsize=16, color=MUTED, fontweight="bold", ha=ha, va="center", zorder=8)

ax.text(2026.3, 692, "Prognose 2026", fontsize=17, color=RED, fontweight="bold", ha="left", va="top")
ax.text(2016.5, 470, "Ist", fontsize=26, color=RED, fontweight="bold", ha="center")
ax.text(2033.5, 470, "Prognosen†", fontsize=26, color=MUTED, fontweight="bold", ha="center")

ax.set_xlim(1999, 2041.5)
ax.set_ylim(0, 900)
ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2025, 2030, 2035, 2040])
ax.set_xticklabels(["2000", "", "10", "", "20", "", "30", "", "40"])
ax.set_yticks(range(0, 901, 100))
ax.yaxis.tick_right()
ax.tick_params(axis="y", labelsize=20, colors=INK, length=0, pad=6)
ax.tick_params(axis="x", labelsize=20, colors=INK, length=6, width=1.5, color=INK, pad=6)
ax.grid(axis="y", color=GRID, lw=1.2)
for s in ["top", "left", "right"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(INK)
ax.spines["bottom"].set_linewidth(2)

fig.patches.append(plt.Rectangle((0.07, 0.968), 0.09, 0.012, transform=fig.transFigure, color=RED))
fig.text(0.07, 0.915, "Unbeirrbarer Pessimismus", fontsize=36, fontweight="bold", color=INK)
fig.text(0.07, 0.835, "Erneuerbare Energien weltweit*,\njährlicher Kapazitätszubau, GW",
         fontsize=24, color=INK, linespacing=1.3)
fig.text(0.07, 0.122, "* Solar, Wind, Wasserkraft, Bioenergie, Geothermie, Meeresenergie\n"
         "† Szenario bestehender Politiken, untere Schätzung (2020–24 STEPS, 2025 CPS); ohne WEO 2026",
         fontsize=15, color=MUTED, va="top", linespacing=1.45)
fig.text(0.07, 0.045, "Daten: IEA (CC BY 4.0, WEO-Annex CC BY-NC-SA 4.0), Vorlage The Economist 2024; eigene Berechnung · Grafik: Dr. Florian Rauser, CC BY-NC 4.0",
         fontsize=10.2, color=INK, va="bottom")
fig.text(0.07, 0.022, "Daten, Methodik & Quellen: github.com/unverhandelbar/sharepics", fontsize=10.2, color=INK, va="bottom")

fig.savefig(G("ee_prognosen.png"), facecolor=BG, dpi=200)
fig.savefig(G("ee_prognosen.svg"), facecolor=BG)
fig.savefig(G("ee_prognosen.pdf"), facecolor=BG)
