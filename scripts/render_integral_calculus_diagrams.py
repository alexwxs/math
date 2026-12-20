"""Diagrams for Integral Calculus (I) and (II)."""

from __future__ import annotations

import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

MEDIA = pathlib.Path(r"D:\source codes\04-other-code\math\content\year12\media")


def _save(fig: plt.Figure, name: str) -> None:
    MEDIA.mkdir(parents=True, exist_ok=True)
    out = MEDIA / name
    fig.savefig(out, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", out)


def _math_axes(ax: plt.Axes) -> None:
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.spines["left"].set_color("#222")
    ax.spines["bottom"].set_color("#222")
    ax.tick_params(axis="both", colors="#222", labelsize=10)


def beam() -> None:
    b = 2.0
    k = 0.18
    x = np.linspace(-b, b, 400)
    y = k * (b**2 * x**2 / 2 - x**4 / 12) - 5 * k * b**4 / 12
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.plot(x, y, color="#1a1a1a", lw=2.2)
    ax.plot([-b, b], [0, 0], "o", color="#1a1a1a", ms=5, zorder=3)
    _math_axes(ax)
    ax.set_xlim(-3.1, 3.4)
    ax.set_ylim(-1.55, 0.75)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(2.15, 0.08, r"$(b,0)$", fontsize=12)
    ax.text(-2.95, 0.08, r"$(-b,0)$", fontsize=12)
    ax.text(0.12, 0.08, r"$0$", fontsize=12)
    ax.text(3.15, -0.08, r"$x$", fontsize=12)
    ax.text(0.12, 0.72, r"$y$", fontsize=12)
    ax.plot([0], [y[len(y) // 2]], "o", color="#1a1a1a", ms=3.5)
    fig.tight_layout()
    _save(fig, "int1_beam.png")


def ex2_sketch() -> None:
    def f(x: np.ndarray) -> np.ndarray:
        return x**2 / 2 + 8 / x - 1

    xl = np.linspace(-6.2, -0.18, 600)
    xr = np.linspace(0.18, 6.2, 600)
    xa = np.linspace(-6.2, 6.2, 400)
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.plot(xa, xa**2 / 2 - 1, color="#888", lw=1.1, ls="--", label=r"$y=\dfrac{1}{2}x^{2}-1$")
    ax.plot(xl, f(xl), color="#1a1a1a", lw=2.0)
    ax.plot(xr, f(xr), color="#1a1a1a", lw=2.0)
    ax.axvline(0, color="#c45c26", lw=1.0, ls=":")
    poi = -(16 ** (1 / 3))
    ax.plot([2], [5], "o", color="#1a1a1a", ms=5)
    ax.plot([poi], [-1], "o", color="#1a1a1a", ms=5)
    ax.annotate(r"$(2,5)$ min", xy=(2, 5), xytext=(3.1, 7.2), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"$(-2\sqrt[3]{2},\,-1)$ infl.", xy=(poi, -1), xytext=(-6.0, -6.5),
                fontsize=11, arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.text(0.15, 10.5, r"$x=0$", color="#c45c26", fontsize=11)
    _math_axes(ax)
    ax.set_xlim(-6.5, 6.8)
    ax.set_ylim(-12, 16)
    ax.set_xlabel(r"$x$", loc="right")
    ax.set_ylabel(r"$y$", loc="top", rotation=0)
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    _save(fig, "int1_ex2_sketch.png")


def ex3_sketch() -> None:
    def f(x: np.ndarray) -> np.ndarray:
        u = x + 5
        return (25 / 66) * np.sign(u) * np.abs(u) ** (11 / 5) - 5 * x - 25

    x = np.linspace(-16, 8, 1200)
    y = f(x)
    u = 6 ** (5 / 6)
    v = (66 / 5) ** (5 / 6)
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    ax.plot(x, y, color="#1a1a1a", lw=2.0)
    pts = {
        (-5 - u, 30 / 11 * u): r"max",
        (-5 + u, -30 / 11 * u): r"min",
        (-5, 0): r"infl.",
    }
    for (px, py), _lab in pts.items():
        ax.plot([px], [py], "o", color="#1a1a1a", ms=4.5)
    ax.annotate(r"$(-9.45,\,12.14)$", xy=(-5 - u, 30 / 11 * u), xytext=(-15.2, 16),
                fontsize=10, arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"$(-0.55,\,-12.14)$", xy=(-5 + u, -30 / 11 * u), xytext=(1.2, -16),
                fontsize=10, arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"$(-5,0)$", xy=(-5, 0), xytext=(-9.2, 6.5), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.plot([-5 - v, -5 + v], [0, 0], "o", color="#1a1a1a", ms=3.5)
    _math_axes(ax)
    ax.set_xlim(-16.5, 9)
    ax.set_ylim(-22, 24)
    ax.set_xlabel(r"$x$", loc="right")
    ax.set_ylabel(r"$y$", loc="top", rotation=0)
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    _save(fig, "int1_ex3_sketch.png")


def _fp_q1(x: np.ndarray) -> np.ndarray:
    """Worksheet shape: touch at -2, min -1 at 0, cross at 2, pole at 3."""
    y = np.empty_like(x, dtype=float)
    left = x <= -2
    mid = (x > -2) & (x <= 0)
    low = (x > 0) & (x <= 2)
    rise = (x > 2) & (x < 3)
    right = x > 3
    y[left] = -0.12 * (x[left] + 2) ** 2
    y[mid] = -0.5 * (1 - np.cos(np.pi * (x[mid] + 2) / 2))
    y[low] = -1 + x[low] ** 2 / 4
    y[rise] = (x[rise] - 2) / (3 - x[rise])
    y[right] = 0.75 / (x[right] - 3)
    y[~(left | mid | low | rise | right)] = np.nan
    return y


def q1_graphs() -> None:
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    xl = np.linspace(-4.6, 2.92, 800)
    xr = np.linspace(3.12, 5.4, 300)
    ax.plot(xl, _fp_q1(xl), color="#1a1a1a", lw=2.0)
    ax.plot(xr, _fp_q1(xr), color="#1a1a1a", lw=2.0)
    ax.axvline(3, color="#1a1a1a", lw=1.0, ls="--")
    _math_axes(ax)
    ax.set_xlim(-5.1, 6.0)
    ax.set_ylim(-1.8, 4.2)
    ax.set_xticks([])
    ax.set_yticks([])
    for t, lab in [(-2, "-2"), (-1, "-1"), (2, "2"), (3, "3"), (4, "4")]:
        ax.plot([t], [0], marker="|", color="#222", ms=8)
        ax.text(t, -0.22, lab, ha="center", va="top", fontsize=11)
    ax.plot([0], [-1], "o", color="#1a1a1a", ms=3.5)
    ax.text(0.12, -1.05, r"$-1$", ha="left", va="top", fontsize=11)
    ax.text(5.7, -0.18, r"$x$", fontsize=12)
    ax.text(0.12, 3.9, r"$y$", fontsize=12)
    ax.set_title(r"$y=f'(x)$", fontsize=13)
    fig.tight_layout()
    _save(fig, "int2_ex3_q1_fprime.png")

    # Representative antiderivative, discontinuous at x=3.
    def integrate_branch(xs: np.ndarray, y0_at: float, y0: float) -> np.ndarray:
        ys = _fp_q1(xs)
        d = np.diff(xs)
        area = np.concatenate([[0.0], np.cumsum(0.5 * (ys[1:] + ys[:-1]) * d)])
        i0 = int(np.argmin(np.abs(xs - y0_at)))
        return y0 + area - area[i0]

    left_x = np.unique(np.concatenate([
        np.linspace(-4.4, 2.4, 500),
        3 - np.geomspace(0.6, 0.004, 180),
    ]))
    right_x = 3 + np.geomspace(0.004, 2.4, 220)
    left_y = integrate_branch(left_x, 2.0, -1.2)
    right_y = integrate_branch(right_x, right_x[-1], 1.6)
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.plot(left_x, left_y, color="#1a1a1a", lw=2.0)
    ax.plot(right_x, right_y, color="#1a1a1a", lw=2.0)
    ax.axvline(3, color="#c45c26", lw=1.0, ls="--")
    i_flat = int(np.argmin(np.abs(left_x + 2)))
    i_min = int(np.argmin(np.abs(left_x - 2)))
    ax.plot([left_x[i_flat]], [left_y[i_flat]], "o", color="#1a1a1a", ms=4.5)
    ax.plot([2], [left_y[i_min]], "o", color="#1a1a1a", ms=4.5)
    ax.annotate("horizontal inflexion", xy=(left_x[i_flat], left_y[i_flat]),
                xytext=(-4.6, 2.6), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"local min at $x=2$", xy=(2, left_y[i_min]),
                xytext=(-1.3, -3.6), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.text(3.12, 4.3, r"$x=3$", color="#c45c26", fontsize=11)
    _math_axes(ax)
    ax.set_xlim(-5.0, 5.8)
    ax.set_ylim(-4.6, 5.4)
    ax.text(5.45, 0.25, r"$x$", fontsize=12)
    ax.text(0.12, 4.9, r"$y$", fontsize=12)
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    _save(fig, "int2_ex3_q1_fsketch.png")


def q2_graphs() -> None:
    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    xl = np.linspace(-3.2, 0, 50)
    xr = np.linspace(0, 3.2, 50)
    ax.plot(xl, -(xl + 1), color="#1a1a1a", lw=2.0)
    ax.plot(xr, -(xr - 1), color="#1a1a1a", lw=2.0)
    ax.plot([0], [-1], "o", color="#1a1a1a", ms=7, zorder=3)
    ax.plot([0], [1], "o", ms=7, mfc="white", mec="#1a1a1a", mew=1.6, zorder=3)
    _math_axes(ax)
    ax.set_xlim(-3.6, 3.8)
    ax.set_ylim(-2.4, 2.6)
    ax.set_xticks([])
    ax.set_yticks([])
    for t, lab in [(-1, "-1"), (1, "1")]:
        ax.plot([t], [0], marker="|", color="#222", ms=8)
        ax.text(t, -0.22, lab, ha="center", va="top", fontsize=11)
    ax.text(0.12, -0.18, r"$0$", fontsize=11)
    ax.text(3.5, -0.18, r"$x$", fontsize=12)
    ax.text(0.12, 2.35, r"$y$", fontsize=12)
    ax.text(1.15, 0.85, r"$y=f'(x)$", fontsize=12)
    fig.tight_layout()
    _save(fig, "int2_ex3_q2_fprime.png")

    x_l = np.linspace(-3.2, 0, 200)
    x_r = np.linspace(0, 3.2, 200)
    # f'(x) = -(x+1) on the left and -(x-1) on the right, f(0)=2.
    y_l = -(x_l**2) / 2 - x_l + 2
    y_r = -(x_r**2) / 2 + x_r + 2
    fig, ax = plt.subplots(figsize=(6.2, 4.3))
    ax.plot(x_l, y_l, color="#1a1a1a", lw=2.0)
    ax.plot(x_r, y_r, color="#1a1a1a", lw=2.0)
    ax.plot([-1, 0, 1], [2.5, 2, 2.5], "o", color="#1a1a1a", ms=5)
    ax.annotate(r"$(-1,\,2.5)$", xy=(-1, 2.5), xytext=(-2.8, 3.3), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"$(0,2)$ corner", xy=(0, 2), xytext=(0.55, 0.55), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.annotate(r"$(1,\,2.5)$", xy=(1, 2.5), xytext=(1.5, 3.3), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    _math_axes(ax)
    ax.set_xlim(-3.5, 3.6)
    ax.set_ylim(-1.5, 4.2)
    ax.set_xlabel(r"$x$", loc="right")
    ax.set_ylabel(r"$y$", loc="top", rotation=0)
    ax.set_title(r"$y=f(x)$ with $f(0)=2$", fontsize=13)
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    _save(fig, "int2_ex3_q2_fsketch.png")


def q3_graphs() -> None:
    def fp(x: np.ndarray) -> np.ndarray:
        y = np.empty_like(x, dtype=float)
        left = x < 0
        y[left] = -1 + 0.62 * (1 - np.exp(x[left]))
        y[~left] = (1 + 1.5 * x[~left]) * np.exp(-0.55 * x[~left])
        return y

    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    xl = np.linspace(-4.2, -0.02, 300)
    xr = np.linspace(0.0, 5.5, 400)
    ax.plot(xl, fp(xl), color="#1a1a1a", lw=2.0)
    ax.plot(xr, fp(xr), color="#1a1a1a", lw=2.0)
    ax.plot([0], [-1], "o", color="#1a1a1a", ms=5)
    ax.plot([0], [1], "o", color="#1a1a1a", ms=5)
    _math_axes(ax)
    ax.set_xlim(-4.6, 6.1)
    ax.set_ylim(-1.7, 2.0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.plot([1], [0], marker="|", color="#222", ms=8)
    ax.text(1, -0.18, r"$1$", ha="center", va="top", fontsize=11)
    ax.text(0.12, -0.16, r"$0$", fontsize=11)
    ax.text(0.12, 1.02, r"$1$", fontsize=11)
    ax.text(-0.55, -1.08, r"$-1$", fontsize=11, ha="right")
    ax.text(5.8, -0.16, r"$x$", fontsize=12)
    ax.text(0.12, 1.8, r"$y$", fontsize=12)
    ax.text(2.5, 1.15, r"$y=f'(x)$", fontsize=12)
    fig.tight_layout()
    _save(fig, "int2_ex3_q3_fprime.png")

    xs_l = np.linspace(-4.2, 0, 400)
    xs_r = np.linspace(0, 9.0, 600)
    def cum(xs: np.ndarray) -> np.ndarray:
        ys = fp(xs)
        d = np.diff(xs)
        return np.concatenate([[0.0], np.cumsum(0.5 * (ys[1:] + ys[:-1]) * d)])

    # f(0) = -0.7, continuous, corner at the origin side.
    y_l = -0.7 + cum(xs_l) - cum(xs_l)[-1]
    y_r = -0.7 + cum(xs_r)
    fig, ax = plt.subplots(figsize=(6.2, 4.3))
    ax.plot(xs_l, y_l, color="#1a1a1a", lw=2.0)
    ax.plot(xs_r, y_r, color="#1a1a1a", lw=2.0)
    ax.plot([0], [-0.7], "o", color="#1a1a1a", ms=5)
    # horizontal asymptote hint on the right
    tail = y_r[-1]
    ax.axhline(tail, color="#888", lw=1.0, ls="--")
    ax.annotate(r"$f(0)<0$", xy=(0, -0.7), xytext=(1.3, -1.7), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax.text(6.3, tail + 0.25, "flattens", color="#555", fontsize=10)
    _math_axes(ax)
    ax.set_xlim(-4.6, 9.4)
    ax.set_ylim(-2.4, tail + 1.1)
    ax.text(8.9, 0.25, r"$x$", fontsize=12)
    ax.text(0.15, tail + 0.7, r"$y$", fontsize=12)
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    _save(fig, "int2_ex3_q3_fsketch.png")


if __name__ == "__main__":
    beam()
    ex2_sketch()
    ex3_sketch()
    q1_graphs()
    q2_graphs()
    q3_graphs()
