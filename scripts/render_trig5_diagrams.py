"""Diagrams for Calculus of Trigonometric Functions (V)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content" / "year12" / "media"


def render_f_sketch(k: float = 3.0) -> None:
    x = np.linspace(0, np.pi / 2 - 1e-4, 400)
    y = 1 / (1 + np.tan(x) ** k)
    fig, ax = plt.subplots(figsize=(4.6, 3.2))
    ax.plot(x, y, color="#1a1a1a", lw=1.8)
    ax.plot([0], [1], "o", color="#1a1a1a", ms=4)
    ax.plot([np.pi / 4], [0.5], "o", color="#1a1a1a", ms=4)
    ax.plot([np.pi / 2], [0], "o", color="#1a1a1a", ms=4)
    ax.axhline(0.5, color="#888", ls=":", lw=0.7)
    ax.axvline(np.pi / 4, color="#888", ls=":", lw=0.7)
    ax.set_xlim(0, np.pi / 2)
    ax.set_ylim(-0.05, 1.15)
    ax.set_xticks([0, np.pi / 4, np.pi / 2])
    ax.set_xticklabels([r"$0$", r"$\pi/4$", r"$\pi/2$"])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.set_title(r"$y=\dfrac{1}{1+(\tan x)^k}$", fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    dest = OUT / "trig5_ex1_q1.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


def render_cycloid(r: float = 1.0) -> None:
    theta = np.linspace(0, 2 * np.pi, 400)
    x = r * (theta - np.sin(theta))
    y = r * (1 - np.cos(theta))
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    ax.plot(x, y, color="#1a1a1a", lw=1.8)
    ax.plot([0, np.pi * r, 2 * np.pi * r], [0, 2 * r, 0], "o", color="#1a1a1a", ms=4)
    ax.annotate(r"$(0,0)$", xy=(0, 0), xytext=(0.15, -0.35), fontsize=9)
    ax.annotate(
        r"$(\pi r,2r)$",
        xy=(np.pi * r, 2 * r),
        xytext=(np.pi * r - 0.6, 2 * r + 0.25),
        fontsize=9,
    )
    ax.annotate(
        r"$(2\pi r,0)$",
        xy=(2 * np.pi * r, 0),
        xytext=(2 * np.pi * r - 1.2, -0.35),
        fontsize=9,
    )
    ax.axhline(0, color="#888", lw=0.7)
    ax.set_aspect("equal")
    ax.set_xlim(-0.3, 2 * np.pi * r + 0.4)
    ax.set_ylim(-0.5, 2.5 * r)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.set_title(r"Cycloid (one arch)", fontsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    dest = OUT / "trig5_ex3_q2_cycloid.png"
    fig.savefig(dest, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", dest)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    render_f_sketch()
    render_cycloid()
