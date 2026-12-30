#!/usr/bin/env python3
"""Generate publication-quality PNG and PDF figures for paper.md (Okabe-Ito palette)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
from verify import build_potentials, integrate_prufer_rk4, solve_floquet_fourier  # noqa: E402

# Okabe-Ito palette
OI_BLUE = "#0072B2"
OI_VERMILION = "#D55E00"
OI_GREEN = "#009E73"
OI_PURPLE = "#CC79A7"
OI_ORANGE = "#E69F00"
OI_SKY = "#56B4E9"
OI_BLACK = "#000000"

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(out_dir: Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    length = 2.0
    thetas = np.linspace(0.45, math.pi - 0.06, 48)
    b2 = 2.0 * math.pi / 3.0

    # Left panel: n = 2 envelope, V = 0, asymmetric potentials, and high barrier
    env2 = np.maximum(4.0, ((2.0 * math.pi - thetas) / thetas) ** 2)
    r_v0 = ((2.0 * math.pi - thetas) / thetas) ** 2

    v_asym = lambda x: 9.0 * np.exp(-12.0 * ((x / length) - 0.31) ** 2)
    v_step = lambda x: np.where((x / length > 0.13) & (x / length < 0.59), 16.0, 0.0)
    def v_barrier(x, delta=0.06, amp=8000.0):
        dist = np.minimum(x, length - x)
        s = np.clip(1.0 - dist / delta, 0.0, 1.0)
        return amp * (s * s * (3.0 - 2.0 * s))

    r_asym = np.array([float(solve_floquet_fourier(float(t), v_asym, length, 64, 512)[1] /
                             solve_floquet_fourier(float(t), v_asym, length, 64, 512)[0]) for t in thetas])
    r_step = np.array([float(solve_floquet_fourier(float(t), v_step, length, 64, 512)[1] /
                             solve_floquet_fourier(float(t), v_step, length, 64, 512)[0]) for t in thetas])
    r_bar = np.array([float(solve_floquet_fourier(float(t), v_barrier, length, 140, 1024)[1] /
                            solve_floquet_fourier(float(t), v_barrier, length, 140, 1024)[0]) for t in thetas])

    ax1.axvspan(thetas[0], b2, color=OI_SKY, alpha=0.10, label="Free-attained regime $\\theta \\leq b_2$")
    ax1.axvspan(b2, math.pi, color=OI_ORANGE, alpha=0.10, label="Barrier-saturated regime $\\theta > b_2$")
    ax1.axvline(b2, color=OI_BLACK, linestyle=":", linewidth=1.1)

    ax1.plot(thetas, env2, color=OI_BLACK, linewidth=2.3, label="Sharp envelope $\\max\\{4, ((2\\pi-\\theta)/\\theta)^2\\}$")
    ax1.plot(thetas[thetas > b2], r_v0[thetas > b2], color=OI_BLUE, linestyle="--", linewidth=1.5, label="$V = 0$ above $b_2$")
    ax1.plot(thetas, r_asym, color=OI_VERMILION, linewidth=1.7, label="Asymmetric bump $V \\geq 0$")
    ax1.plot(thetas, r_step, color=OI_PURPLE, linestyle="-.", linewidth=1.6, label="Asymmetric step $V \\geq 0$")
    ax1.plot(thetas, r_bar, color=OI_GREEN, linewidth=1.8, label="$C^1$ cubic barrier ($M=8000, \\delta=0.06$)")

    ax1.annotate("$b_2 = 2\\pi/3$", xy=(b2, 4.0), xytext=(2.25, 7.2),
                 arrowprops=dict(arrowstyle="->", color=OI_BLACK, lw=1.0), fontsize=9)
    ax1.set_xlabel("Floquet twist $\\theta$")
    ax1.set_ylabel("$\\lambda_2(V; \\theta) / \\lambda_1(V; \\theta)$")
    ax1.set_title("Even index $n = 2$: sharp crossover at $b_2 = 2\\pi/3$")
    ax1.set_xlim(0.45, math.pi)
    ax1.set_ylim(0.5, 22.0)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Right panel: normalized ratios (lam_n / lam_1) / n^2 for n = 4, 6 vs odd n = 3 violation
    th2 = np.linspace(0.75, math.pi - 0.05, 60)
    for n, col, ls in ((4, OI_BLUE, "-"), (6, OI_GREEN, "--")):
        b_n = n * math.pi / float(n + 1)
        env_norm = np.maximum(1.0, (((n * math.pi - th2) / th2) ** 2) / (n * n))
        ax2.plot(th2, env_norm, color=col, linestyle=ls, linewidth=2.0, label=f"Even $n={n}$ envelope / ${n}^2$ ($b_{n}={n}\\pi/{n+1}$)")
        ax2.axvline(b_n, color=col, linestyle=":", linewidth=1.0, alpha=0.8)

    r3_free_norm = (((2.0 * math.pi + th2) / th2) ** 2) / 9.0
    r3_cand_norm = np.maximum(1.0, (((3.0 * math.pi - th2) / th2) ** 2) / 9.0)
    ax2.plot(th2, r3_free_norm, color=OI_VERMILION, linewidth=2.1, label="Odd $n=3$ free ($V=0$) / $9$")
    ax2.plot(th2, r3_cand_norm, color=OI_PURPLE, linestyle=":", linewidth=1.8, label="Candidate $\\max\\{9, ((3\\pi-\\theta)/\\theta)^2\\}/9$")
    ax2.axhline(1.0, color=OI_BLACK, linestyle="-", linewidth=0.9, alpha=0.6)
    ax2.annotate("Odd $n=3$ exceeds both $1$\nand candidate for $\\theta > \\pi/2$",
                 xy=(1.78, (((2.0 * math.pi + 1.78) / 1.78) ** 2) / 9.0),
                 xytext=(0.80, 1.45),
                 arrowprops=dict(arrowstyle="->", color=OI_VERMILION, lw=1.0), fontsize=8.5, color=OI_VERMILION)
    ax2.set_xlabel("Floquet twist $\\theta$")
    ax2.set_ylabel("Normalized ratio $(\\lambda_n / \\lambda_1) / n^2$")
    ax2.set_title("Even $n=4,6$ envelopes versus odd $n=3$ failure")
    ax2.set_xlim(0.75, math.pi)
    ax2.set_ylim(0.85, 3.6)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(out_dir / "fig1_envelope_crossover.png", dpi=300)
    fig.savefig(out_dir / "fig1_envelope_crossover.pdf")
    plt.close(fig)


def make_fig2(out_dir: Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    length = 2.0
    v_test = lambda x: (
        3.8
        + 1.4 * np.sin(2.0 * math.pi * x / length)
        + 0.9 * np.cos(2.0 * math.pi * x / length)
        + 1.1 * np.cos(4.0 * math.pi * x / length)
        + 0.6 * np.sin(6.0 * math.pi * x / length)
    )
    b2 = 2.0 * math.pi / 3.0
    ev_b2 = solve_floquet_fourier(b2, v_test, length=length, n_modes=90, n_grid=1024)
    k1_b = math.sqrt(float(ev_b2[0]))
    k2_b = math.sqrt(float(ev_b2[1]))

    total_len = 3.0 * length
    xs, phi_k1 = integrate_prufer_rk4(k1_b, v_test, total_len, n_steps=3000)
    _, phi_2k1 = integrate_prufer_rk4(2.0 * k1_b, v_test, total_len, n_steps=3000)
    _, phi_k2 = integrate_prufer_rk4(k2_b, v_test, total_len, n_steps=3000)

    ax1.plot(xs, (2.0 * phi_k1) / math.pi, color=OI_BLUE, linewidth=2.0, label="$2\\phi_{k_1}(x)/\\pi$ (subsolution)")
    ax1.plot(xs, phi_k2 / math.pi, color=OI_GREEN, linestyle="-.", linewidth=1.9, label="$\\phi_{k_2}(x)/\\pi$ (ends at $n^2=4$)")
    ax1.plot(xs, phi_2k1 / math.pi, color=OI_VERMILION, linewidth=2.0, label="$\\phi_{2k_1}(x)/\\pi$ (strictly above $2\\phi_{k_1}$)")
    ax1.axhline(4.0, color=OI_BLACK, linestyle=":", linewidth=1.0)
    ax1.axvline(2.0, color=OI_SKY, linestyle="--", linewidth=0.9, alpha=0.8)
    ax1.axvline(4.0, color=OI_SKY, linestyle="--", linewidth=0.9, alpha=0.8)
    ax1.annotate(f"$\\phi_{{2k_1}}(6)/\\pi = {phi_2k1[-1]/math.pi:.2f} > 4$",
                 xy=(6.0, phi_2k1[-1] / math.pi), xytext=(3.1, 4.35),
                 arrowprops=dict(arrowstyle="->", color=OI_VERMILION, lw=1.0), fontsize=8.5, color=OI_VERMILION)
    ax1.set_xlabel("3-fold cover coordinate $x \\in [0, 6]$")
    ax1.set_ylabel("Lifted Prüfer angle / $\\pi$")
    ax1.set_title("3-fold cover Prüfer comparison ($n=2, \\theta = b_2$)")
    ax1.set_xlim(0.0, 6.2)
    ax1.set_ylim(0.0, 4.9)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Right panel: twist monotonicity, 1/L-Lipschitz cone, and k_1(t)/t
    th_grid = np.linspace(0.35, math.pi - 0.1, 35)
    k1s = np.array([math.sqrt(float(solve_floquet_fourier(float(t), v_test, length, 70, 512)[0])) for t in th_grid])
    k2s = np.array([math.sqrt(float(solve_floquet_fourier(float(t), v_test, length, 70, 512)[1])) for t in th_grid])
    lip_upper = k2_b + np.abs(th_grid - b2) / length

    ax2.plot(th_grid, k2s, color=OI_GREEN, linewidth=2.0, label="$k_2(V; \\theta)$ (strictly decreasing)")
    ax2.plot(th_grid, lip_upper, color=OI_BLACK, linestyle="--", linewidth=1.4, label="$k_2(b_2) + |\\theta - b_2|/L$ ($1/L$-Lipschitz bound)")
    ax2.plot(th_grid, k1s, color=OI_BLUE, linewidth=2.0, label="$k_1(V; \\theta)$ (strictly increasing)")
    ax2.plot(th_grid, (th_grid / b2) * k1_b, color=OI_ORANGE, linestyle=":", linewidth=1.8, label="$(\\theta / b_2) k_1(b_2)$ (phase-rescale lower bound)")
    ax2.axvline(b2, color=OI_BLACK, linestyle=":", linewidth=1.0)
    ax2.annotate("$b_2 = 2\\pi/3$", xy=(b2, k2_b), xytext=(b2 + 0.18, k2_b + 0.55),
                 arrowprops=dict(arrowstyle="->", color=OI_BLACK, lw=1.0), fontsize=8.5)
    ax2.set_xlabel("Floquet twist $\\theta$")
    ax2.set_ylabel("Wave number $k_j = \\sqrt{\\lambda_j}$")
    ax2.set_title("Twist monotonicity, $1/L$-Lipschitz, and phase rescaling")
    ax2.set_xlim(0.35, math.pi - 0.05)
    ax2.set_ylim(0.15, 4.05)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(out_dir / "fig2_cover_prufer_comparison.png", dpi=300)
    fig.savefig(out_dir / "fig2_cover_prufer_comparison.pdf")
    plt.close(fig)


def make_fig3(out_dir: Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    length = 2.0
    pots = [p for p in build_potentials(length) if p[0] != "zero"]
    labels = ["Asym.\nbump", "Skew\ntrig.", "Double\nwell", "Quad.\nramp", "Single\nstep", "Two-\nstep", "Cantor\nsteps"]
    x_idx = np.arange(len(pots))
    width = 0.25

    for k_idx, (n, col) in enumerate(((2, OI_BLUE), (4, OI_GREEN), (6, OI_VERMILION))):
        b_n = n * math.pi / float(n + 1)
        vals = []
        for _, fn in pots:
            ev = solve_floquet_fourier(b_n, fn, length=length, n_modes=80, n_grid=1024)
            vals.append(float(ev[n - 1] / ev[0]) / float(n * n))
        ax1.bar(x_idx + (k_idx - 1) * width, vals, width=width, color=col, alpha=0.88, label=f"$n={n}$")

    ax1.axhline(1.0, color=OI_BLACK, linestyle="--", linewidth=1.2, label="$V=0$ exact bound ($1.0$)")
    ax1.set_xticks(x_idx)
    ax1.set_xticklabels(labels, fontsize=8.2)
    ax1.set_ylabel("$(\\lambda_n / \\lambda_1) / n^2$ at $\\theta = b_n$")
    ax1.set_title("Asymmetric & discontinuous $V \\geq 0$: strict gap below $1$")
    ax1.set_ylim(0.0, 1.24)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, ncol=3)

    # Right panel: shrinking barrier convergence toward n^2 at theta = (b_n + pi)/2
    configs = [(0.20, 200.0), (0.15, 450.0), (0.10, 1200.0), (0.07, 3500.0), (0.05, 10000.0)]
    step_labels = ["$(0.20, 200)$", "$(0.15, 450)$", "$(0.10, 1200)$", "$(0.07, 3500)$", "$(0.05, 10^4)$"]
    s_idx = np.arange(len(configs))
    for n, col, mk in ((2, OI_BLUE, "o"), (4, OI_GREEN, "s"), (6, OI_VERMILION, "^")):
        b_n = n * math.pi / float(n + 1)
        th = 0.5 * (b_n + math.pi)
        ratios = []
        for delta, amp in configs:
            def v_bar(x, d=delta, m_amp=amp):
                dist = np.minimum(x, length - x)
                s = np.clip(1.0 - dist / d, 0.0, 1.0)
                return m_amp * (s * s * (3.0 - 2.0 * s))
            ev = solve_floquet_fourier(th, v_bar, length=length, n_modes=180, n_grid=2048)
            ratios.append(float(ev[n - 1] / ev[0]) / float(n * n))
        ax2.plot(s_idx, ratios, marker=mk, color=col, linewidth=2.0, markersize=6,
                 label=f"$n={n}$ at $\\theta=(b_{n}+\\pi)/2$ (final ${ratios[-1]:.4f}$)")

    ax2.axhline(1.0, color=OI_BLACK, linestyle="--", linewidth=1.2, label="Dirichlet ceiling ($1.0$)")
    ax2.set_xticks(s_idx)
    ax2.set_xticklabels(step_labels, fontsize=8.0)
    ax2.set_xlabel("Barrier parameter $(\\delta, M)$")
    ax2.set_ylabel("Normalized ratio $(\\lambda_n / \\lambda_1) / n^2$")
    ax2.set_title("Barrier convergence to Dirichlet limit for $\\theta > b_n$")
    ax2.set_ylim(0.55, 1.05)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(out_dir / "fig3_barrier_convergence_and_cloud.png", dpi=300)
    fig.savefig(out_dir / "fig3_barrier_convergence_and_cloud.pdf")
    plt.close(fig)


def main():
    out_dir = Path(__file__).resolve().parent
    make_fig1(out_dir)
    make_fig2(out_dir)
    make_fig3(out_dir)
    print("Generated all 3 paper figures (PNG + PDF)")


if __name__ == "__main__":
    main()
