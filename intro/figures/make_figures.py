#!/usr/bin/env python3
"""Generate companion introduction figure (Okabe-Ito palette)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "code"))
from verify import solve_floquet_fourier  # noqa: E402

OI_BLUE = "#0072B2"
OI_VERMILION = "#D55E00"
OI_GREEN = "#009E73"
OI_ORANGE = "#E69F00"
OI_SKY = "#56B4E9"
OI_BLACK = "#000000"

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main():
    out_dir = Path(__file__).resolve().parent
    length = 2.0
    thetas = np.linspace(0.5, math.pi - 0.06, 48)
    b2 = 2.0 * math.pi / 3.0

    env = np.maximum(4.0, ((2.0 * math.pi - thetas) / thetas) ** 2)
    r_free = ((2.0 * math.pi - thetas) / thetas) ** 2
    v_ramp = lambda x: 7.0 * (x / length) ** 2 + 1.5 * (x / length)
    def v_barrier(x, delta=0.06, amp=8000.0):
        dist = np.minimum(x, length - x)
        s = np.clip(1.0 - dist / delta, 0.0, 1.0)
        return amp * (s * s * (3.0 - 2.0 * s))

    r_ramp = np.array([float(solve_floquet_fourier(float(t), v_ramp, length, 64, 512)[1] /
                             solve_floquet_fourier(float(t), v_ramp, length, 64, 512)[0]) for t in thetas])
    r_bar = np.array([float(solve_floquet_fourier(float(t), v_barrier, length, 140, 1024)[1] /
                            solve_floquet_fourier(float(t), v_barrier, length, 140, 1024)[0]) for t in thetas])

    fig, ax = plt.subplots(figsize=(6.8, 4.2), dpi=300)
    ax.axvspan(thetas[0], b2, color=OI_SKY, alpha=0.12, label="Empty ring maximizes ratio ($\\theta \\leq 2\\pi/3$)")
    ax.axvspan(b2, math.pi, color=OI_ORANGE, alpha=0.12, label="Pinch barrier approaches $4$ ($\\theta > 2\\pi/3$)")
    ax.axvline(b2, color=OI_BLACK, linestyle=":", linewidth=1.1)

    ax.plot(thetas, env, color=OI_BLACK, linewidth=2.3, label="Sharp envelope $\\max\\{4, ((2\\pi-\\theta)/\\theta)^2\\}$")
    ax.plot(thetas[thetas > b2], r_free[thetas > b2], color=OI_BLUE, linestyle="--", linewidth=1.5, label="Empty ring ($V=0$) for $\\theta > 2\\pi/3$")
    ax.plot(thetas, r_ramp, color=OI_VERMILION, linewidth=1.7, label="Asymmetric ramp potential")
    ax.plot(thetas, r_bar, color=OI_GREEN, linewidth=1.8, label="Pinched $C^1$ barrier ($M = 8000$)")

    ax.annotate("Crossover $\\theta = 2\\pi/3$", xy=(b2, 4.0), xytext=(2.20, 7.2),
                arrowprops=dict(arrowstyle="->", color=OI_BLACK, lw=1.0), fontsize=9)
    ax.set_xlabel("Twist angle $\\theta$")
    ax.set_ylabel("Ratio $\\lambda_2 / \\lambda_1$")
    ax.set_title("Sharp transition between empty-ring and pinched-ring regimes ($n=2$)")
    ax.set_xlim(0.5, math.pi)
    ax.set_ylim(0.5, 19.0)
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.3)

    fig.tight_layout()
    fig.savefig(out_dir / "fig1_twist_envelope_intro.png", dpi=300)
    fig.savefig(out_dir / "fig1_twist_envelope_intro.pdf")
    plt.close(fig)
    print("Generated intro figure (PNG + PDF)")


if __name__ == "__main__":
    main()
