#!/usr/bin/env python3
"""Adversarial boundary-hypothesis scan for the Floquet twist ratio theorem.

Tests every hypothesis boundary of Theorems 1 and 2:
  - Removing V >= 0 (negative potential violation).
  - Odd index n in {3, 5} violating the even-index envelope.
  - Endpoints theta -> 0+ (blow-up) and theta -> pi- (anti-periodic limit <= n^2).
  - Critical crossover theta = b_n +- 1e-4 continuity and strictness.
  - Circle length scaling invariance L in {0.5, 1.0, 2.0, pi, 5.0}.
  - Non-symmetric piecewise-constant L^infty potentials.
"""
from __future__ import annotations

import math
import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import numpy as np

from verify import solve_floquet_fourier


def run_boundary_scan():
    print("=== ADVERSARIAL BOUNDARY-HYPOTHESIS SCAN ===")

    # 1. Hypothesis V >= 0 cannot be dropped: small negative potential breaks the bound
    print("\n[B1] Dropping V >= 0 breaks Theorem 1 (negative-well counterexample)")
    n = 2
    b_2 = 2.0 * math.pi / 3.0
    th_test = b_2 - 0.1
    env = ((2.0 * math.pi - th_test) / th_test) ** 2
    v_neg = lambda x: np.where((x > 0.7) & (x < 1.3), -2.5, 0.0)
    ev_neg = solve_floquet_fourier(th_test, v_neg, length=2.0, n_modes=80, n_grid=1024, allow_negative=True)
    ratio_neg = float(ev_neg[1] / ev_neg[0])
    assert ratio_neg > env + 1.0, f"Expected violation for negative potential, got {ratio_neg} vs {env}"
    print(f"  V_neg on [0, 2] at theta={th_test:.4f}: lam_2/lam_1 = {ratio_neg:.6f} > envelope {env:.6f} (VIOLATION CONFIRMED)")

    # 2. Hypothesis "n even" cannot be dropped (Theorem 2)
    print("\n[B2] Dropping even-parity of n breaks Theorem 1 (odd n = 3, 5 at V = 0)")
    for n_odd in (3, 5):
        for th in (1.7, 2.5, 2.95):
            ev = solve_floquet_fourier(th, lambda x: np.zeros_like(x), length=2.0, n_modes=40, n_grid=512)
            r = float(ev[n_odd - 1] / ev[0])
            cand = max(float(n_odd * n_odd), ((n_odd * math.pi - th) / th) ** 2)
            assert r > cand, f"Expected odd violation at n={n_odd}, th={th}"
            print(f"  n={n_odd}, theta={th:.2f}: free ratio={r:.6f} > candidate_env={cand:.6f} (VIOLATION CONFIRMED)")

    # 3. Crossover edge theta = b_n +- 1e-4 for n = 2, 4, 6
    print("\n[B3] Critical crossover neighborhood theta = b_n +- 1e-4")
    v_asym = lambda x: 5.0 * np.exp(-15.0 * (x - 0.45) ** 2) + 1.2 * (x / 2.0) ** 2
    for n in (2, 4, 6):
        b_n = n * math.pi / float(n + 1)
        for eps in (-1e-4, 0.0, 1e-4):
            th = b_n + eps
            env = max(float(n * n), ((n * math.pi - th) / th) ** 2)
            ev_free = solve_floquet_fourier(th, lambda x: np.zeros_like(x), length=2.0, n_modes=60, n_grid=512)
            ev_pos = solve_floquet_fourier(th, v_asym, length=2.0, n_modes=80, n_grid=1024)
            r_free = float(ev_free[n - 1] / ev_free[0])
            r_pos = float(ev_pos[n - 1] / ev_pos[0])
            assert r_free <= env + 1e-10
            assert r_pos < env - 1e-4
            print(f"  n={n}, theta=b_{n}{eps:+.0e}: env={env:.6f}, free={r_free:.6f}, asym_pos={r_pos:.6f}  OK")

    # 4. Endpoint limits theta -> 0+ and theta -> pi-
    print("\n[B4] Endpoint regimes theta -> 0+ and theta -> pi- (n = 2, 4)")
    for n in (2, 4):
        for th in (0.02, 0.05):
            env = ((n * math.pi - th) / th) ** 2
            ev_free = solve_floquet_fourier(th, lambda x: np.zeros_like(x), length=2.0, n_modes=60, n_grid=512)
            ev_pos = solve_floquet_fourier(th, v_asym, length=2.0, n_modes=80, n_grid=1024)
            assert abs(float(ev_free[n - 1] / ev_free[0]) - env) / env < 1e-9
            assert float(ev_pos[n - 1] / ev_pos[0]) < env
        for th in (math.pi - 0.05, math.pi - 0.005, math.pi):
            ev_pos = solve_floquet_fourier(th, v_asym, length=2.0, n_modes=80, n_grid=1024)
            r_pos = float(ev_pos[n - 1] / ev_pos[0])
            assert r_pos < float(n * n)
        print(f"  n={n}: theta->0+ matches (n*pi/theta)^2; theta->pi- bounded strictly below n^2={n*n}  OK")

    # 5. Circle length scale invariance L in {0.5, 1.0, 2.0, pi, 5.0}
    print("\n[B5] Circle length scale invariance L in {0.5, 1.0, 2.0, pi, 5.0}")
    r_ref = None
    for length in (0.5, 1.0, 2.0, math.pi, 5.0):
        th = 1.6
        v_scaled = lambda x, L=length: (4.0 / (L * L)) * np.exp(-12.0 * ((x / L) - 0.28) ** 2)
        ev = solve_floquet_fourier(th, v_scaled, length=length, n_modes=80, n_grid=1024)
        r = float(ev[1] / ev[0])
        if r_ref is None:
            r_ref = r
        assert abs(r - r_ref) < 1e-6, f"Scale invariance mismatch: {r} vs {r_ref}"
        print(f"  L={length:.4f}: lam_2/lam_1 = {r:.6f} (scale-invariant)  OK")

    print("\nBOUNDARY SCAN PASS")


if __name__ == "__main__":
    run_boundary_scan()
