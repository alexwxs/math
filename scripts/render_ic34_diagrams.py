"""Diagrams for Integral Calculus (III) and (IV)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content" / "year12" / "media"


def _clean(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#333")
    ax.spines["bottom"].set_color("#333")


def render_ftc_area():
    """Area A(x) from a to x, with a thin strip used to see A'(x)=f(x)."""
    t = np.linspace(0.35, 4.15, 400)
    f = lambda z: 1.05 + 0.42 * np.sin(1.15 * z) + 0.06 * z

    a, x0, h, b = 0.85, 2.15, 0.48, 3.55
    fig, ax = plt.subplots(figsize=(5.6, 3.35))
    xs = np.linspace(a, x0, 200)
    ax.fill_between(xs, f(xs), color="#c5d4e8", zorder=1)
    strip = np.linspace(x0, x0 + h, 40)
    ax.fill_between(strip, f(strip), color="#8eabc9", zorder=2)
    ax.plot(t, f(t), color="#1a1a1a", lw=1.8, zorder=3)

    for xpos in (a, x0, x0 + h, b):
        ax.plot([xpos, xpos], [0, f(xpos)], color="#666", lw=0.7, ls="--", zorder=2)

    ax.annotate(
        "",
        xy=(4.35, 0),
        xytext=(0.15, 0),
        arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.9),
        zorder=4,
    )
    ax.annotate(
        "",
        xy=(0.2, 2.35),
        xytext=(0.2, -0.15),
        arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.9),
        zorder=4,
    )

    ax.text(4.28, -0.22, r"$x$", fontsize=11)
    ax.text(0.32, 2.22, r"$y$", fontsize=11)
    ax.text(3.15, f(3.15) + 0.12, r"$y=f(x)$", fontsize=11)
    ax.text((a + x0) / 2 - 0.15, 0.28, r"$A(x)$", fontsize=11, color="#1a3a5c")
    ax.text(x0 + 0.08, 0.22, r"$h$", fontsize=10, color="#1a3a5c")

    ax.text(a, -0.28, r"$a$", ha="center", fontsize=11)
    ax.text(x0, -0.28, r"$x$", ha="center", fontsize=11)
    ax.text(x0 + h, -0.28, r"$x{+}h$", ha="center", fontsize=11)
    ax.text(b, -0.28, r"$b$", ha="center", fontsize=11)

    ax.set_xlim(0.05, 4.55)
    ax.set_ylim(-0.55, 2.5)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    fig.tight_layout()
    dest = OUT / "ic3_ex1_q2_area.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def render_f_graph():
    """Printed graph of y=f(x) on [0, 9] for Integral Calculus (IV), Exercise 2 Q2."""
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot([0, 2, 3, 9], [2, -2, -2, 4], color="#1a1a1a", lw=2.0, zorder=3)
    ax.axhline(0, color="#222", lw=0.9, zorder=1)
    ax.axvline(0, color="#222", lw=0.9, zorder=1)
    ax.annotate(
        "",
        xy=(10.15, 0),
        xytext=(9.3, 0),
        arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.9),
        zorder=2,
    )
    ax.annotate(
        "",
        xy=(0, 5.15),
        xytext=(0, 4.35),
        arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.9),
        zorder=2,
    )
    ax.set_xticks([0, 1, 2, 3, 5, 9])
    ax.set_yticks([-2, 2, 4])
    ax.tick_params(labelsize=10)
    ax.set_xlim(-0.7, 10.4)
    ax.set_ylim(-3.3, 5.4)
    ax.set_aspect("equal", adjustable="box")
    ax.text(9.85, -0.55, r"$x$", fontsize=12)
    ax.text(0.22, 4.85, r"$y$", fontsize=12)
    ax.text(6.15, 2.15, r"$y=f(x)$", fontsize=12)
    _clean(ax)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    fig.tight_layout()
    dest = OUT / "ic4_ex2_q2_f.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def render_reflection():
    """y=f(x) and its reflection y=f(a-x) on [0, a]."""
    a = 4.0
    x = np.linspace(0, a, 400)
    # Positive and not symmetric about x=a/2.
    f = 0.15 * (x + 0.8) * (5.4 - x)
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    ax.fill_between(x, f, color="#d5e3f2", zorder=1)
    ax.plot(x, f, color="#1a1a1a", lw=1.8, label=r"$y=f(x)$", zorder=3)
    ax.plot(a - x, f, color="#1a1a1a", lw=1.6, ls="--", label=r"$y=f(a-x)$", zorder=3)
    ax.axvline(a / 2, color="#888", lw=0.7, ls=":", zorder=2)
    ax.axhline(0, color="#222", lw=0.8)
    ax.set_xlim(-0.25, 4.7)
    ax.set_ylim(-0.35, 2.15)
    ax.set_xticks([0, a / 2, a])
    ax.set_xticklabels([r"$0$", r"$\frac{a}{2}$", r"$a$"])
    ax.set_yticks([])
    ax.text(3.35, 1.55, r"$y=f(x)$", fontsize=11)
    ax.text(0.15, 1.55, r"$y=f(a-x)$", fontsize=11)
    ax.text(2.05, 1.95, r"mirror line", fontsize=8, color="#555", ha="center")
    _clean(ax)
    fig.tight_layout()
    dest = OUT / "ic4_ex3_q1_reflect.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def render_areas():
    """Signed areas of f on [-a,a], and y=f(-x) copied onto [0,a]."""
    a = 2.0
    x = np.linspace(-a, a, 500)
    f = 1.05 + 0.48 * np.sin(0.95 * x + 0.55)
    fig, ax = plt.subplots(figsize=(5.6, 3.35))
    left = x <= 0
    right = x >= 0
    ax.fill_between(
        x[left], f[left], color="#f3d2c4", hatch="///", edgecolor="#c47a5a", linewidth=0.0, zorder=1
    )
    ax.fill_between(x[right], f[right], color="#d5e3f2", zorder=1)
    ax.plot(x, f, color="#1a1a1a", lw=1.8, zorder=3)
    # Reflection of the left-hand graph onto x>0.
    xp = np.linspace(0, a, 250)
    ax.plot(xp, 1.05 + 0.48 * np.sin(0.95 * (-xp) + 0.55), color="#1a1a1a", lw=1.4, ls="--", zorder=3)
    ax.axhline(0, color="#222", lw=0.8)
    ax.axvline(0, color="#888", lw=0.6, ls=":")
    ax.set_xlim(-2.45, 2.55)
    ax.set_ylim(-0.25, 2.05)
    ax.set_xticks([-a, 0, a])
    ax.set_xticklabels([r"$-a$", r"$0$", r"$a$"])
    ax.set_yticks([])
    ax.text(-1.45, 0.28, r"$\int_{-a}^{0} f$", fontsize=10, color="#8a4b32")
    ax.text(0.72, 0.28, r"$\int_{0}^{a} f$", fontsize=10, color="#1a3a5c")
    ax.text(-1.85, 1.62, r"$y=f(x)$", fontsize=11)
    # Dashed curve is y=f(-x); keep the label beside that curve, not the solid one.
    y_dash = 1.05 + 0.48 * np.sin(0.95 * (-1.45) + 0.55)
    ax.annotate(
        r"$y=f(-x)$",
        xy=(1.45, y_dash),
        xytext=(1.15, 0.72),
        fontsize=11,
        arrowprops=dict(arrowstyle="->", color="#444", lw=0.7),
    )
    _clean(ax)
    fig.tight_layout()
    dest = OUT / "ic4_ex3_q2_areas.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    render_ftc_area()
    render_f_graph()
    render_reflection()
    render_areas()


if __name__ == "__main__":
    main()
