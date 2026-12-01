#!/usr/bin/env python3
"""Draw the fit-section diagram for Coffee Hat 58 (PNG, mm-true)."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Polygon

import coffee_hat_58mm as ch

OUT = Path(__file__).resolve().parent / "renders" / "fit_section.png"
P = ch.DEFAULT

# --- typography ---------------------------------------------------------
CJK = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FP_TITLE = FontProperties(fname=CJK, size=18, weight="bold")
FP_SUB = FontProperties(fname=CJK, size=10.5)
FP_BODY = FontProperties(fname=CJK, size=9.2)
FP_SMALL = FontProperties(fname=CJK, size=8.2)
FP_DIM = FontProperties(fname=CJK, size=9.0)
FP_NOTE = FontProperties(fname=CJK, size=7.8)

INK = "#34271d"
MUTED = "#7a6857"
ACCENT = "#a85a3c"
LID = "#eadfc9"
LID_EDGE = "#5a4635"
STEEL = "#cbc7bf"
STEEL_EDGE = "#625d55"
COFFEE = "#6d4a33"
COFFEE_DARK = "#4a2f20"
BG = "#f7f2e8"


def arc(cx, cz, r, a0, a1, n=40):
    a = np.linspace(math.radians(a0), math.radians(a1), n)
    return [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in a]


def lid_section():
    """Closed (x, z) polygon of the lid, z = 0 at the basket rim."""
    right = [(0.0, 2.4), (34.0, 2.4), (34.5, 1.9), (34.5, 0.0),
             (30.05, 0.0)]
    right += arc(30.05, -1.0, 1.0, 90, 180)
    right += [(29.05, -1.5), (28.55, -2.0), (27.35, -2.0), (27.05, -1.7),
              (27.05, -0.8)]
    right += arc(27.85, -0.8, 0.8, 180, 90)
    right += [(27.85, 0.0), (0.0, 0.0)]
    left = [(-x, z) for x, z in reversed(right[1:-1])]
    return right + left


def basket_section():
    """Thin-walled basket with a wide 70 mm lip, in section."""
    return [
        (-35.0, 0.0), (-35.0, -1.2), (-29.75, -1.2), (-29.3, -18.6),
        (-28.1, -21.4), (0.0, -22.0), (28.1, -21.4), (29.3, -18.6),
        (29.75, -1.2), (35.0, -1.2), (35.0, 0.0),
        (29.25, 0.0), (29.25, -1.2), (28.85, -18.5), (27.7, -21.0),
        (0.0, -21.5), (-27.7, -21.0), (-28.85, -18.5), (-29.25, -1.2),
    ]


def dim_h(ax, x1, x2, z, label, *, text_z=None, fs=FP_DIM):
    ax.annotate("", xy=(x1, z), xytext=(x2, z),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.85,
                                shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.text((x1 + x2) / 2, (text_z if text_z is not None else z + 0.45),
            label, ha="center", va="bottom", color=INK, fontproperties=fs)


def dim_v(ax, x, z1, z2, label, *, text_x=None, fs=FP_DIM):
    ax.annotate("", xy=(x, z1), xytext=(x, z2),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.85,
                                shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.text((text_x if text_x is not None else x + 1.0), (z1 + z2) / 2,
            label, ha="left", va="center", color=INK, fontproperties=fs)


def leader(ax, xy, xytext, text, *, ha="left", va="center", fs=FP_BODY, color=INK):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va,
                fontproperties=fs, color=color,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7,
                                shrinkA=2, shrinkB=2,
                                connectionstyle="arc3,rad=0"))


def main():
    fig, ax = plt.subplots(figsize=(13.2, 9.0))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_aspect("equal")
    ax.set_xlim(-46, 46)
    ax.set_ylim(-26.4, 11.7)
    ax.axis("off")

    # --- basket (context) ------------------------------------------------
    ax.add_patch(Polygon(basket_section(), closed=True, facecolor=STEEL,
                         edgecolor=STEEL_EDGE, lw=0.95, joinstyle="round",
                         zorder=2))

    # --- coffee bed (illustrative) --------------------------------------
    xs = np.linspace(-28.3, 28.3, 120)
    top = -15.7 - 0.3 * (xs / 28.3) ** 2
    ax.fill_between(xs, -21.2, top, color=COFFEE, zorder=3, lw=0)
    ax.plot(xs, top, color=COFFEE_DARK, lw=0.7, alpha=0.7, zorder=4)
    rng = np.random.default_rng(7)
    for _ in range(85):
        x = rng.uniform(-27.0, 27.0)
        y = rng.uniform(-21.0, float(-15.85 - 0.3 * (x / 28.3) ** 2))
        ax.add_patch(plt.Circle((x, y), rng.uniform(0.07, 0.16),
                                color=COFFEE_DARK, alpha=0.5, lw=0, zorder=4))

    # --- lid -------------------------------------------------------------
    ax.add_patch(Polygon(lid_section(), closed=True, facecolor=LID,
                         edgecolor=LID_EDGE, lw=1.35, joinstyle="round",
                         zorder=6))
    # contact highlight on the rim
    ax.plot([-34.5, -30.05], [0.03, 0.03], color="#b9a78e", lw=1.1, zorder=7)
    ax.plot([30.05, 34.5], [0.03, 0.03], color="#b9a78e", lw=1.1, zorder=7)

    # --- title -----------------------------------------------------------
    ax.text(-45.0, 11.2, "Coffee Hat 58", color=INK, fontproperties=FP_TITLE,
            va="top")
    ax.text(-45.0, 9.0, "58 mm 咖啡手柄防尘盖  ·  配合剖面 / fit section",
            color=MUTED, fontproperties=FP_SUB, va="top")

    # --- dimensions ------------------------------------------------------
    # lid diameter
    ax.plot([-34.5, -34.5], [2.4, 3.35], color=MUTED, lw=0.55, ls=(0, (2, 2)))
    ax.plot([34.5, 34.5], [2.4, 3.35], color=MUTED, lw=0.55, ls=(0, (2, 2)))
    dim_h(ax, -34.5, 34.5, 3.45, "φ69.0 盖体 / lid", text_z=3.65)

    # plate thickness
    ax.plot([34.5, 37.3], [0.0, 0.0], color=MUTED, lw=0.55, ls=(0, (2, 2)))
    ax.plot([34.5, 37.3], [2.4, 2.4], color=MUTED, lw=0.55, ls=(0, (2, 2)))
    dim_v(ax, 37.65, 0.0, 2.4, "2.4", text_x=38.2)

    # coffee clearance
    ax.annotate("", xy=(11.0, -15.7), xytext=(11.0, -2.0),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.85,
                                shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.text(12.0, -8.8, "13.7 mm 咖啡余量", ha="left", va="center",
            color=INK, fontproperties=FP_SMALL)

    # --- callouts --------------------------------------------------------
    leader(ax, (34.15, 2.2), (26.6, 5.4), "0.5 × 45° 倒角", ha="left")

    leader(ax, (34.9, -0.35), (36.0, -2.1),
           "70 mm 粉碗唇边 / basket lip", ha="left", va="top", fs=FP_SMALL)
    leader(ax, (29.2, -0.22), (36.0, -5.6),
           "单边间隙 0.2–0.3 mm\n(58.5–58.7 内径)", ha="left", va="top")
    leader(ax, (28.75, -1.95), (36.0, -9.9),
           "φ58.1 定位唇 / spigot\n2 mm 入篮，不压粉", ha="left", va="top")

    leader(ax, (-33.8, 0.02), (-41.0, -3.7),
           "坐在粉碗唇边\nseats on the rim", ha="left", va="top")
    leader(ax, (-29.4, -10.5), (-40.0, -13.4),
           "58 mm 粉碗（示意）\nbasket, illustrative", ha="left",
           fs=FP_SMALL, color=MUTED)
    leader(ax, (8.0, -17.0), (16.2, -13.2),
           "咖啡粉床（示意）\ncoffee bed", ha="left", fs=FP_SMALL, color=MUTED)

    # --- scale bar -------------------------------------------------------
    ax.plot([-43.2, -33.2], [-24.3, -24.3], color=INK, lw=2.0,
            solid_capstyle="butt")
    for xx in (-43.2, -38.2, -33.2):
        ax.plot([xx, xx], [-24.3, -24.85], color=INK, lw=0.9)
    ax.text(-38.2, -23.65, "10 mm", ha="center", va="bottom", color=INK,
            fontproperties=FP_SMALL)

    # --- notes -----------------------------------------------------------
    ax.text(45.0, -25.4,
            "尺寸单位 mm · 粉碗与咖啡床仅为示意\n"
            "顶面咖啡杯图标，深 1.1 mm\n"
            "Fit for 58.5–58.7 mm basket bores · 70 mm lip",
            ha="right", va="bottom", color=MUTED, fontproperties=FP_NOTE,
            linespacing=1.5)

    fig.subplots_adjust(left=0.015, right=0.985, top=0.985, bottom=0.015)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=200, facecolor=BG, bbox_inches='tight', pad_inches=0.22)
    plt.close(fig)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
