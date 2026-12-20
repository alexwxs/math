"""Diagrams for Geometrical Applications of Integration (I)–(III)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Rectangle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content" / "year12" / "media"

CURVE = "#1a1a1a"
FILL = "#d6e6f5"
FILL2 = "#f6e3c4"
AXIS = "#333333"


def _save(fig: plt.Figure, name: str) -> None:
    dest = OUT / name
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def _axes(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(AXIS)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(colors=AXIS, labelsize=9)


def render_sqrt_rectangles() -> None:
    """Lower rectangles for y = sqrt(x) on [1, n], drawn for n = 5."""
    n = 5
    fig, ax = plt.subplots(figsize=(5.4, 3.5))
    xs = np.linspace(0, n + 0.35, 500)
    for k in range(1, n):
        ax.add_patch(
            Rectangle(
                (k, 0),
                1,
                np.sqrt(k),
                facecolor=FILL,
                edgecolor=CURVE,
                lw=0.9,
                zorder=2,
            )
        )
    ax.plot(xs, np.sqrt(xs), color=CURVE, lw=1.9, zorder=3)
    ax.annotate(r"$y=\sqrt{x}$", xy=(3.2, np.sqrt(3.2)), xytext=(3.55, 2.15), fontsize=11)
    _axes(ax)
    ax.set_xlim(-0.3, n + 0.55)
    ax.set_ylim(-0.15, 2.7)
    ax.set_xticks(range(0, n + 1))
    ax.set_xticklabels(["0", "1", "2", "3", "4", r"$n$"])
    ax.set_yticks([0, 1, 2])
    ax.set_xlabel(r"$x$", loc="right")
    ax.set_ylabel(r"$y$", loc="top", rotation=0)
    ax.set_title(r"Rectangles below $y=\sqrt{x}$ on $1\leq x\leq n$", fontsize=11)
    fig.tight_layout()
    _save(fig, "geom1_ex1_q1.png")


def render_cubic_parabola() -> None:
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    xs = np.linspace(-2.4, 2.4, 600)
    cubic = xs**3 - 4 * xs
    para = 4 - xs**2
    ax.plot(xs, cubic, color=CURVE, lw=1.7, label=r"$y=x(x-2)(x+2)$")
    ax.plot(xs, para, color="#1d4e89", lw=1.7, label=r"$y=4-x^2$")
    x1 = np.linspace(-2, -1, 200)
    ax.fill_between(x1, x1**3 - 4 * x1, 4 - x1**2, color=FILL2, zorder=0)
    x2 = np.linspace(-1, 2, 300)
    ax.fill_between(x2, 4 - x2**2, x2**3 - 4 * x2, color=FILL, zorder=0)
    ax.plot([-2, -1, 2], [0, 3, 0], "o", color=CURVE, ms=4, zorder=4)
    ax.annotate("$(-2,0)$", xy=(-2, 0), xytext=(-2.55, 0.7), fontsize=8)
    ax.annotate("$(-1,3)$", xy=(-1, 3), xytext=(-1.55, 3.55), fontsize=8)
    ax.annotate("$(2,0)$", xy=(2, 0), xytext=(2.08, 0.45), fontsize=8)
    _axes(ax)
    ax.axhline(0, color="#888", lw=0.6)
    ax.axvline(0, color="#888", lw=0.6)
    ax.set_xlim(-2.6, 2.7)
    ax.set_ylim(-6, 6)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    ax.set_title("Enclosed region", fontsize=11)
    fig.tight_layout()
    _save(fig, "geom1_ex2_q1.png")


def render_parabolic_segment() -> None:
    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    xs = np.linspace(-1.6, 2.4, 400)
    ax.plot(xs, xs**2, color=CURVE, lw=1.8, zorder=3)
    ax.plot(xs, xs + 2, color="#1d4e89", lw=1.5, zorder=3)
    chord_x = np.linspace(-1, 2, 200)
    ax.fill_between(chord_x, chord_x + 2, chord_x**2, color=FILL, zorder=1)
    t = 0.7
    ax.plot([-1, t, 2], [1, t**2, 4], color="#9a3412", lw=1.2, zorder=4)
    ax.plot([-1, 2], [1, 4], "o", color=CURVE, ms=4.5, zorder=5)
    ax.plot([t], [t**2], "o", color="#9a3412", ms=4.5, zorder=5)
    ax.annotate(r"$A(-1,1)$", xy=(-1, 1), xytext=(-1.55, 1.55), fontsize=9)
    ax.annotate(r"$B(2,4)$", xy=(2, 4), xytext=(2.08, 4.15), fontsize=9)
    ax.annotate(r"$P(t,t^2)$", xy=(t, t**2), xytext=(t + 0.15, t**2 - 0.55), fontsize=9)
    ax.annotate(r"$y=x^2$", xy=(1.35, 1.55), fontsize=10)
    ax.annotate(r"$y=x+2$", xy=(-1.55, 0.15), fontsize=10, color="#1d4e89")
    _axes(ax)
    ax.axhline(0, color="#888", lw=0.6)
    ax.axvline(0, color="#888", lw=0.6)
    ax.set_xlim(-1.9, 2.8)
    ax.set_ylim(-0.4, 5.2)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom1_ex2_q2.png")


def render_inverse_area() -> None:
    a = 2.0
    xs = np.linspace(0, a, 400)
    f = xs**2 / a
    finv = np.sqrt(a * xs)
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    ax.plot(xs, f, color=CURVE, lw=1.8, zorder=3)
    ax.plot(xs, finv, color="#1d4e89", lw=1.8, zorder=3)
    ax.plot([0, a + 0.35], [0, a + 0.35], color="#666", ls="--", lw=1.0, zorder=2)
    ax.fill_between(xs, finv, f, color=FILL, zorder=1)
    ax.plot([a, a], [0, a], color="#888", ls=":", lw=0.9)
    ax.plot([0, a], [0, a], "o", color=CURVE, ms=4, zorder=4)
    ax.annotate(r"$y=f(x)$", xy=(1.45, 1.45**2 / a), xytext=(1.55, 0.55), fontsize=10)
    ax.annotate(r"$y=f^{-1}(x)$", xy=(0.7, np.sqrt(a * 0.7)), xytext=(0.15, 1.7), fontsize=10, color="#1d4e89")
    ax.annotate(r"$y=x$", xy=(0.35, 0.55), fontsize=9, color="#555")
    ax.annotate(r"$P$", xy=(a, a), xytext=(a + 0.08, a + 0.02), fontsize=11)
    ax.annotate(r"$O$", xy=(0, 0), xytext=(-0.22, -0.28), fontsize=10)
    _axes(ax)
    ax.set_xlim(-0.35, a + 0.7)
    ax.set_ylim(-0.4, a + 0.7)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xticks([0, a])
    ax.set_xticklabels(["0", r"$a$"])
    ax.set_yticks([0, a])
    ax.set_yticklabels(["0", r"$a$"])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom1_ex3_q2.png")


def render_parabola_region() -> None:
    a = 2.2
    fig, ax = plt.subplots(figsize=(4.6, 3.6))
    xs = np.linspace(0, a, 300)
    ax.fill_between(xs, 0, xs**2, color=FILL, zorder=1)
    ax.plot(xs, xs**2, color=CURVE, lw=1.8, zorder=3)
    ax.plot([a, a], [0, a**2], color=CURVE, lw=1.1, zorder=3)
    ax.plot([a], [a**2], "o", color=CURVE, ms=4.5)
    ax.annotate(r"$P(x_P,x_P^2)$", xy=(a, a**2), xytext=(a - 1.15, a**2 + 0.25), fontsize=10)
    ax.annotate(r"$y=x^2$", xy=(0.7, 0.9), fontsize=11)
    _axes(ax)
    ax.set_xlim(-0.2, a + 0.8)
    ax.set_ylim(-0.3, a**2 + 0.8)
    ax.set_xticks([0, a])
    ax.set_xticklabels(["0", r"$x_P$"])
    ax.set_yticks([])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom2_ex1_q1.png")


def render_quartic_sketch() -> None:
    fig, ax = plt.subplots(figsize=(5.4, 3.6))
    xs = np.linspace(-1.35, 1.35, 500)
    ys = xs**2 * (1 - xs**2)
    ax.plot(xs, ys, color=CURVE, lw=1.9, zorder=3)
    ax.axhline(0.25, color="#1d4e89", ls="--", lw=1.0, zorder=2)
    b = 1 / np.sqrt(2)
    ax.fill_between(np.linspace(-b, b, 300), np.linspace(-b, b, 300) ** 2 * (1 - np.linspace(-b, b, 300) ** 2), 0.25, color=FILL2, zorder=1)
    ax.fill_between(np.linspace(-1, 1, 400), 0, np.linspace(-1, 1, 400) ** 2 * (1 - np.linspace(-1, 1, 400) ** 2), color=FILL, alpha=0.85, zorder=0)
    for x, y in ((-1, 0), (0, 0), (1, 0), (-b, 0.25), (b, 0.25)):
        ax.plot([x], [y], "o", color=CURVE, ms=4, zorder=4)
    ax.annotate(r"$(-1,0)$", xy=(-1, 0), xytext=(-1.32, -0.08), fontsize=8)
    ax.annotate(r"$(1,0)$", xy=(1, 0), xytext=(1.05, -0.08), fontsize=8)
    ax.annotate(r"$(0,0)$", xy=(0, 0), xytext=(0.06, -0.08), fontsize=8)
    ax.annotate(
        r"$\left(-\frac{\sqrt{2}}{2},\frac{1}{4}\right)$",
        xy=(-b, 0.25),
        xytext=(-1.55, 0.34),
        fontsize=8,
    )
    ax.annotate(
        r"$\left(\frac{\sqrt{2}}{2},\frac{1}{4}\right)$",
        xy=(b, 0.25),
        xytext=(b + 0.02, 0.34),
        fontsize=8,
    )
    ax.annotate(r"$y=\frac{1}{4}$", xy=(1.05, 0.25), xytext=(1.05, 0.27), fontsize=9, color="#1d4e89")
    ax.annotate(r"$y=x^2(1-x^2)$", xy=(-0.2, 0.12), fontsize=10)
    _axes(ax)
    ax.axhline(0, color="#888", lw=0.6)
    ax.axvline(0, color="#888", lw=0.6)
    ax.set_xlim(-1.6, 1.7)
    ax.set_ylim(-0.12, 0.48)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom2_ex2_q1.png")


def render_square() -> None:
    a = 4.0
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    square = Polygon([(0, 0), (a, 0), (a, a), (0, a)], closed=True, fill=False, edgecolor=CURVE, lw=1.4)
    ax.add_patch(square)
    xs = np.linspace(0, a, 400)
    f = a * (0.38 + 0.18 * np.sin(2 * np.pi * xs / a))
    ax.fill_between(xs, 0, f, color=FILL, zorder=1)
    ax.fill_between(xs, f, a, color=FILL2, zorder=1)
    ax.plot(xs, f, color="#9a3412", lw=1.8, zorder=3)
    m = (0, f[0])
    n = (a, f[-1])
    ax.plot(*m, "o", color=CURVE, ms=4, zorder=4)
    ax.plot(*n, "o", color=CURVE, ms=4, zorder=4)
    ax.annotate(r"$O(0,0)$", xy=(0, 0), xytext=(-0.15, -0.45), fontsize=9)
    ax.annotate(r"$A(a,0)$", xy=(a, 0), xytext=(a - 0.2, -0.45), fontsize=9)
    ax.annotate(r"$B$", xy=(a, a), xytext=(a + 0.08, a + 0.05), fontsize=11)
    ax.annotate(r"$C$", xy=(0, a), xytext=(-0.35, a + 0.05), fontsize=11)
    ax.annotate(r"$M$", xy=m, xytext=(-0.45, m[1]), fontsize=11)
    ax.annotate(r"$N$", xy=n, xytext=(a + 0.1, n[1]), fontsize=11)
    ax.annotate(r"$y=f(x)$", xy=(1.15, f[115]), xytext=(0.35, 2.55), fontsize=10, color="#9a3412")
    ax.annotate(r"$MNAO$", xy=(2.0, 0.55), fontsize=9, color="#1d4e89")
    ax.annotate(r"$MNBC$", xy=(1.6, 3.2), fontsize=9, color="#9a3412")
    ax.set_xlim(-0.8, a + 0.9)
    ax.set_ylim(-0.8, a + 0.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"Square $OABC$ and $y=f(x)$", fontsize=11)
    fig.tight_layout()
    _save(fig, "geom2_ex3_q1.png")


def render_frustum() -> None:
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    R, r, h = 1.6, 0.7, 2.2
    top = h
    ax.plot([0, 0], [-0.15, top + 0.35], color="#888", lw=0.8)
    body = Polygon(
        [(-R, 0), (R, 0), (r, top), (-r, top)],
        closed=True,
        facecolor=FILL,
        edgecolor=CURVE,
        lw=1.5,
    )
    ax.add_patch(body)
    ax.plot([-R, R], [0, 0], color=CURVE, lw=1.2)
    ax.plot([-r, r], [top, top], color=CURVE, lw=1.2)
    ax.annotate("", xy=(R + 0.55, 0), xytext=(R + 0.55, top), arrowprops=dict(arrowstyle="<->", color=AXIS))
    ax.text(R + 0.65, top / 2, r"$a$", fontsize=12, va="center")
    ax.annotate("", xy=(0, -0.35), xytext=(R, -0.35), arrowprops=dict(arrowstyle="<->", color=AXIS))
    ax.text(R / 2, -0.62, r"$R$", fontsize=12, ha="center")
    ax.annotate("", xy=(0, top + 0.28), xytext=(r, top + 0.28), arrowprops=dict(arrowstyle="<->", color=AXIS))
    ax.text(r / 2, top + 0.45, r"$r$", fontsize=12, ha="center")
    ax.plot([R, r], [0, top], color="#9a3412", lw=1.6)
    ax.annotate(r"slant", xy=((R + r) / 2, top / 2), xytext=(R + 0.15, top * 0.62), fontsize=9, color="#9a3412")
    ax.set_xlim(-2.3, 2.8)
    ax.set_ylim(-1.0, top + 0.9)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Right conical frustum (cross-section)", fontsize=11)
    fig.tight_layout()
    _save(fig, "geom2_ex3_q2.png")


def render_log_area() -> None:
    fig, ax = plt.subplots(figsize=(5.0, 3.8))
    xs = np.linspace(0.25, 3.6, 500)
    log = np.log(xs + 1)
    other = (1 - xs) / xs
    ax.plot(xs, log, color=CURVE, lw=1.8, zorder=3)
    ax.plot(xs, other, color="#1d4e89", lw=1.8, zorder=3)
    shade = np.linspace(1, 3, 300)
    ax.fill_between(shade, np.log(shade + 1), (1 - shade) / shade, color=FILL, zorder=1)
    ax.plot([1, 1], [0, np.log(2)], color=CURVE, lw=0.9)
    ax.plot([3, 3], [(1 - 3) / 3, np.log(4)], color=CURVE, lw=0.9)
    ax.annotate(r"$y=\log_e(x+1)$", xy=(2.4, np.log(3.4)), xytext=(2.15, 1.35), fontsize=10)
    ax.annotate(r"$y=\frac{1-x}{x}$", xy=(2.6, (1 - 2.6) / 2.6), xytext=(2.5, -0.85), fontsize=10, color="#1d4e89")
    _axes(ax)
    ax.axhline(0, color="#888", lw=0.6)
    ax.axvline(0, color="#888", lw=0.6)
    ax.set_xlim(-0.2, 3.9)
    ax.set_ylim(-1.3, 1.8)
    ax.set_xticks([0, 1, 3])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom3_ex2_q1.png")


def render_sine_parabola() -> None:
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    xs = np.linspace(0, 2.35, 500)
    ax.plot(xs, xs**2, color=CURVE, lw=1.7, zorder=3)
    ax.plot(np.linspace(0, 2.15, 400), np.sin(np.pi * np.linspace(0, 2.15, 400) / 2), color="#1d4e89", lw=1.8, zorder=3)
    left = np.linspace(0, 1, 250)
    ax.fill_between(left, left**2, np.sin(np.pi * left / 2), color=FILL, zorder=1)
    right = np.linspace(1, 2, 250)
    ax.fill_between(right, 0, np.sin(np.pi * right / 2), color=FILL, zorder=1)
    ax.plot([0, 1, 2], [0, 1, 0], "o", color=CURVE, ms=4, zorder=4)
    ax.annotate(r"$y=x^2$", xy=(1.35, 1.9), fontsize=11)
    ax.annotate(r"$y=\sin\frac{\pi}{2}x$", xy=(1.35, 0.55), fontsize=11, color="#1d4e89")
    _axes(ax)
    ax.axhline(0, color="#888", lw=0.6)
    ax.axvline(0, color="#888", lw=0.6)
    ax.set_xlim(-0.25, 2.55)
    ax.set_ylim(-0.35, 2.6)
    ax.set_xticks([0, 1, 2])
    ax.set_yticks([0, 1])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    fig.tight_layout()
    _save(fig, "geom3_ex2_q2.png")


def main() -> None:
    render_sqrt_rectangles()
    render_cubic_parabola()
    render_parabolic_segment()
    render_inverse_area()
    render_parabola_region()
    render_quartic_sketch()
    render_square()
    render_frustum()
    render_log_area()
    render_sine_parabola()


if __name__ == "__main__":
    main()
