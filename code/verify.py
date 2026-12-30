#!/usr/bin/env python3
"""Pure-Python numerical verification for the sharp even-index Floquet eigenvalue ratio envelope.

Uses only NumPy and mpmath (no SciPy dependency). Verifies:
  1. Free spectrum ordering and exact odd-vs-even dichotomy (Theorem 2).
  2. Rational (n+1)-fold cover SL(2, R) identity ||M^(n+1) - I|| and shooting nodal counts.
  3. Pointwise Prufer angle comparison n * phi_k <= phi_{n*k} on [0, (n+1)L] for V >= 0.
  4. Broad asymmetric and discontinuous L^infty potential suite across n in {2, 4, 6, 8} and theta in (0, pi).
  5. Twist monotonicity, 1/L-Lipschitz bound, and phase-rescaling k_1(t)/t monotonicity.
  6. Shrinking-barrier convergence to the Dirichlet ratio n^2 for theta > b_n.
"""
from __future__ import annotations

import math
import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import numpy as np
import mpmath as mp


def solve_floquet_fourier(
    theta: float, v_func, length: float = 2.0, n_modes: int = 90, n_grid: int = 1024, allow_negative: bool = False
):
    """Solve -u'' + V(x) u = lam u on [0, length] with u(length) = e^{i theta} u(0) by Fourier-Galerkin."""
    m = np.arange(-n_modes, n_modes + 1, dtype=np.float64)
    k_vals = (theta + 2.0 * math.pi * m) / length
    kinetic = np.diag(k_vals ** 2)

    xg = np.linspace(0.0, length, n_grid, endpoint=False)
    vg = np.asarray(v_func(xg), dtype=np.float64)
    if (not allow_negative) and np.any(vg < -1e-12):
        raise ValueError(f"Potential must be nonnegative; got min={np.min(vg)}")

    # Matrix element <e_m, V e_p> = (1/length) int_0^length V(x) exp(2 pi i (p - m) x / length) dx
    phase = np.exp(1j * (2.0 * math.pi / length) * np.outer(xg, m))
    v_mat = (phase.conj().T @ (vg[:, None] * phase)) / float(n_grid)
    h_mat = kinetic.astype(np.complex128) + v_mat
    h_mat = 0.5 * (h_mat + h_mat.conj().T)
    evals = np.linalg.eigvalsh(h_mat)
    return np.real(evals)


def transfer_monodromy_rk4(lam: float, v_func, length: float = 2.0, n_steps: int = 1600):
    """Compute real 2x2 monodromy matrix M(lam) on [0, length] and lifted Prufer angle."""
    h = length / float(n_steps)
    # State columns: y1 (init [1, 0]), y2 (init [0, 1])
    y = np.eye(2, dtype=np.float64)
    for step in range(n_steps):
        x0 = step * h
        xm = x0 + 0.5 * h
        x1 = x0 + h
        v0 = float(v_func(np.array([x0]))[0])
        vm = float(v_func(np.array([xm]))[0])
        v1 = float(v_func(np.array([x1]))[0])

        def rhs(vval, state):
            return np.array([state[1], (vval - lam) * state[0]], dtype=np.float64)

        k1 = rhs(v0, y)
        k2 = rhs(vm, y + 0.5 * h * k1)
        k3 = rhs(vm, y + 0.5 * h * k2)
        k4 = rhs(v1, y + h * k3)
        y = y + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return y


def integrate_prufer_rk4(k: float, v_func, total_length: float, n_steps: int = 4000):
    """Integrate phi'(x) = k - (V(x)/k) sin^2(phi(x)) with phi(0) = 0 on [0, total_length]."""
    h = total_length / float(n_steps)
    xs = np.linspace(0.0, total_length, n_steps + 1)
    phis = np.zeros(n_steps + 1, dtype=np.float64)
    phi = 0.0
    for i in range(n_steps):
        x0 = xs[i]
        xm = x0 + 0.5 * h
        x1 = xs[i + 1]
        v0 = float(v_func(np.array([x0]))[0])
        vm = float(v_func(np.array([xm]))[0])
        v1 = float(v_func(np.array([x1]))[0])

        def rhs(vval, p):
            s = math.sin(p)
            return k - (vval / k) * (s * s)

        k1 = rhs(v0, phi)
        k2 = rhs(vm, phi + 0.5 * h * k1)
        k3 = rhs(vm, phi + 0.5 * h * k2)
        k4 = rhs(v1, phi + h * k3)
        phi = phi + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        phis[i + 1] = phi
    return xs, phis


def build_potentials(length: float = 2.0):
    """Non-symmetric smooth and discontinuous L^infty nonnegative potentials on [0, length]."""
    return [
        ("zero", lambda x: np.zeros_like(x, dtype=np.float64)),
        ("asymmetric_bump", lambda x: 9.0 * np.exp(-12.0 * ((x / length) - 0.31) ** 2)),
        ("skew_trig", lambda x: 4.5 * (1.05 + 0.55 * np.sin(2.0 * np.pi * x / length) + 0.35 * np.cos(4.0 * np.pi * x / length))),
        ("double_asymmetric_well", lambda x: 14.0 * (np.exp(-28.0 * ((x / length) - 0.22) ** 2) + 0.45 * np.exp(-35.0 * ((x / length) - 0.74) ** 2))),
        ("quadratic_ramp", lambda x: 7.0 * (x / length) ** 2 + 1.5 * (x / length)),
        ("piecewise_step_asym", lambda x: np.where((x / length > 0.13) & (x / length < 0.59), 16.0, 0.0)),
        ("two_step_discont", lambda x: np.where(x / length < 0.25, 3.0, np.where(x / length < 0.70, 0.5, 11.0))),
        ("cantor_like_steps", lambda x: np.where((np.floor(8.0 * x / length).astype(int) % 3) == 1, 10.0, np.where((np.floor(16.0 * x / length).astype(int) % 5) == 2, 4.0, 0.0))),
    ]


def verify_all():
    print("=================================================================")
    print("FLOQUET TWIST EVEN-INDEX RATIO ENVELOPE: NUMERICAL VERIFICATION")
    print("=================================================================")

    # 1. High-precision mpmath check of SL(2, R) rational cover M^(n+1) = (-1)^n I
    mp.mp.dps = 50
    print("\n[1] 50-digit mpmath SL(2, R) cover identity M^(n+1) = I (even n)")
    for n in (2, 4, 6, 8, 10):
        b_n = mp.mpf(n) * mp.pi / mp.mpf(n + 1)
        a = mp.mpf("0.73")
        d = 2 * mp.cos(b_n) - a
        b = mp.mpf("1.41")
        c = (a * d - 1) / b
        mat = mp.matrix([[a, b], [c, d]])
        mpow = mat ** (n + 1)
        err = max(abs(mpow[0, 0] - 1), abs(mpow[0, 1]), abs(mpow[1, 0]), abs(mpow[1, 1] - 1))
        assert err < mp.mpf("1e-46"), f"SL(2,R) cover error too large for n={n}: {err}"
        print(f"  n={n:2d}: b_n={float(b_n):.8f}, ||M^{n+1} - I||_max = {float(err):.3e}  OK")

    # 2. Theorem 1 envelope check across n in {2, 4, 6, 8}, L = 2.0 and L = 3.5
    print("\n[2] Sharp envelope check across even n in {2, 4, 6, 8} and 8 asymmetric/step V >= 0")
    rng = np.random.default_rng(20261230)
    max_rel_deficit_v0 = 0.0
    for length in (2.0, 3.5):
        pots = build_potentials(length)
        # Add 3 random positive trigonometric polynomials
        for r_idx in range(3):
            coeffs = rng.uniform(0.0, 4.0, 5)
            phases = rng.uniform(0.0, 2.0 * math.pi, 5)
            pots.append((
                f"rand_trig_{r_idx}",
                lambda x, c=coeffs, p=phases, L=length: np.sum(
                    [cj * (1.0 + np.cos(2.0 * (m + 1) * np.pi * x / L + pj)) for m, (cj, pj) in enumerate(zip(c, p))],
                    axis=0,
                ),
            ))

        for n in (2, 4, 6, 8):
            b_n = n * math.pi / float(n + 1)
            thetas = [0.25, 0.5 * b_n, 0.9 * b_n, b_n, 0.5 * (b_n + math.pi), math.pi - 0.15]
            worst_n = 0.0
            for th in thetas:
                env = max(float(n * n), ((n * math.pi - th) / th) ** 2)
                for pname, pfunc in pots:
                    ev = solve_floquet_fourier(th, pfunc, length=length, n_modes=80, n_grid=1024)
                    ratio = float(ev[n - 1] / ev[0])
                    if pname == "zero":
                        if th <= b_n + 1e-12:
                            rel_err = abs(ratio - env) / env
                            max_rel_deficit_v0 = max(max_rel_deficit_v0, rel_err)
                            assert rel_err < 1e-10, f"V=0 did not saturate at n={n}, th={th}: {ratio} vs {env}"
                        else:
                            assert ratio < env - 1e-6, f"V=0 should be strictly below n^2 above b_n"
                    else:
                        assert ratio < env - 1e-5, f"Strictness/bound violated for {pname}, n={n}, th={th}: {ratio} vs {env}"
                    worst_n = max(worst_n, ratio / env)
            if abs(length - 2.0) < 1e-12:
                print(f"  L={length:.1f}, n={n}: max observed (ratio/envelope) across 11 potentials x 6 twists = {worst_n:.6f} <= 1.0  OK")
    print(f"  V=0 saturation max relative error across L in {{2.0, 3.5}}, n in {{2..8}}: {max_rel_deficit_v0:.3e}  OK")

    # 3. Rational cover ODE monodromy + Prufer comparison on [0, (n+1)L]
    print("\n[3] Rational cover monodromy & Prufer comparison at theta = b_n (L = 2.0)")
    length = 2.0
    v_test = lambda x: (
        3.8
        + 1.4 * np.sin(2.0 * np.pi * x / length)
        + 0.9 * np.cos(2.0 * np.pi * x / length)
        + 1.1 * np.cos(4.0 * np.pi * x / length)
        + 0.6 * np.sin(6.0 * np.pi * x / length)
    )
    for n in (2, 4, 6):
        b_n = n * math.pi / float(n + 1)
        ev = solve_floquet_fourier(b_n, v_test, length=length, n_modes=100, n_grid=1024)
        lam1, lamn = float(ev[0]), float(ev[n - 1])
        k1, kn = math.sqrt(lam1), math.sqrt(lamn)

        m1 = transfer_monodromy_rk4(lam1, v_test, length=length)
        mn = transfer_monodromy_rk4(lamn, v_test, length=length)
        err_tr1 = abs(np.trace(m1) - 2.0 * math.cos(b_n))
        err_trn = abs(np.trace(mn) - 2.0 * math.cos(b_n))
        err_pow1 = np.linalg.norm(np.linalg.matrix_power(m1, n + 1) - np.eye(2))
        err_pown = np.linalg.norm(np.linalg.matrix_power(mn, n + 1) - np.eye(2))
        assert err_tr1 < 1e-8 and err_trn < 1e-7
        assert err_pow1 < 1e-9 and err_pown < 1e-6

        total_len = (n + 1) * length
        _, phi_k1 = integrate_prufer_rk4(k1, v_test, total_len, n_steps=4000)
        _, phi_nk1 = integrate_prufer_rk4(n * k1, v_test, total_len, n_steps=4000)
        _, phi_kn = integrate_prufer_rk4(kn, v_test, total_len, n_steps=4000)

        err_end_1 = abs(phi_k1[-1] - n * math.pi)
        err_end_n = abs(phi_kn[-1] - (n * n) * math.pi)
        min_pointwise_gap = float(np.min(phi_nk1 - n * phi_k1))
        end_excess = float(phi_nk1[-1] - n * n * math.pi)
        assert err_end_1 < 1e-6, f"phi_k1 endpoint mismatch: {err_end_1}"
        assert err_end_n < 1e-5, f"phi_kn endpoint mismatch: {err_end_n}"
        assert min_pointwise_gap >= -1e-12, f"Prufer pointwise subsolution failed: {min_pointwise_gap}"
        assert end_excess > 1e-2, f"Strict Prufer gap failed: {end_excess}"
        print(
            f"  n={n}: ||M(lam1)^{n+1}-I||<1e-9, phi_k1(NL)/pi={phi_k1[-1]/math.pi:.6f} (={n}), "
            f"phi_kn(NL)/pi={phi_kn[-1]/math.pi:.6f} (={n*n}), phi_{{nk1}}(NL)/pi={phi_nk1[-1]/math.pi:.6f} > {n*n}, "
            f"k_n/k_1={kn/k1:.6f} < {n}  OK"
        )

    # 4. Monotonicity, 1/L-Lipschitz, and phase-rescaling k_1(t)/t monotonicity
    print("\n[4] Twist monotonicity, 1/L-Lipschitz bound, and phase-rescaling k_1(t)/t check")
    thetas_dense = np.linspace(0.2, math.pi - 0.15, 25)
    for n in (2, 4):
        b_n = n * math.pi / float(n + 1)
        k1s, kns = [], []
        for th in thetas_dense:
            ev = solve_floquet_fourier(float(th), v_test, length=length, n_modes=80, n_grid=1024)
            k1s.append(math.sqrt(float(ev[0])))
            kns.append(math.sqrt(float(ev[n - 1])))
        k1s = np.array(k1s)
        kns = np.array(kns)
        assert np.all(np.diff(k1s) > 0), "k_1 must be strictly increasing in theta"
        assert np.all(np.diff(kns) < 0), "k_n must be strictly decreasing in theta"
        ratios_k1_t = k1s / thetas_dense
        assert np.all(np.diff(ratios_k1_t) <= 1e-12), "k_1(t)/t must be nonincreasing in theta"

        ev_b = solve_floquet_fourier(b_n, v_test, length=length, n_modes=80, n_grid=1024)
        k1_b = math.sqrt(float(ev_b[0]))
        kn_b = math.sqrt(float(ev_b[n - 1]))
        lip_violation = np.max(np.abs(kns - kn_b) - np.abs(thetas_dense - b_n) / length)
        assert lip_violation <= 1e-10, f"Lipschitz bound violated: {lip_violation}"
        print(
            f"  n={n}: dk1/dt>0, dkn/dt<0, d(k1/t)/dt<=0, max(|kn(t)-kn(bn)| - |t-bn|/L) = {lip_violation:.3e} <= 0  OK"
        )

    # 5. Shrinking C^1 cubic-Hermite barrier convergence to Dirichlet ratio n^2 for theta > b_n
    print("\n[5] Shrinking C^1 cubic-Hermite barrier convergence toward n^2 for theta > b_n")
    for n in (2, 4, 6):
        b_n = n * math.pi / float(n + 1)
        th = 0.5 * (b_n + math.pi)
        ratios = []
        for delta, amp in ((0.20, 200.0), (0.15, 450.0), (0.10, 1200.0), (0.07, 3500.0), (0.05, 10000.0)):
            # C^1 cubic-Hermite periodic barrier supported near x = 0 / L (centered at 0 mod length)
            def v_barrier(x, d=delta, m_amp=amp, L=length):
                dist = np.minimum(x, L - x)
                s = np.clip(1.0 - dist / d, 0.0, 1.0)
                return m_amp * (s * s * (3.0 - 2.0 * s))

            ev = solve_floquet_fourier(th, v_barrier, length=length, n_modes=180, n_grid=2048)
            ratios.append(float(ev[n - 1] / ev[0]))
        assert all(ratios[i] < ratios[i + 1] for i in range(len(ratios) - 1))
        assert ratios[-1] < float(n * n)
        print(f"  n={n}, theta={th:.4f}: barrier sequence -> {ratios[-1]:.6f} (ratio/n^2 = {ratios[-1]/(n*n):.4f}, target n^2 = {n*n})  OK")

    # 6. Theorem 2: Odd-index failure at V = 0 (and sharpness at theta = pi/2)
    print("\n[6] Theorem 2 odd-index failure at V = 0 (and theta = pi/2 check)")
    for n_odd in (3, 5, 7):
        for th in (0.4, 1.0, 0.5 * math.pi + 0.1, 2.5, math.pi - 0.1):
            ev = solve_floquet_fourier(th, lambda x: np.zeros_like(x), length=2.0, n_modes=40, n_grid=512)
            r_obs = float(ev[n_odd - 1] / ev[0])
            r_exact = (((n_odd - 1) * math.pi + th) / th) ** 2
            env_cand = max(float(n_odd * n_odd), ((n_odd * math.pi - th) / th) ** 2)
            assert abs(r_obs - r_exact) < 1e-10
            assert r_exact > n_odd * n_odd
            if th > 0.5 * math.pi:
                assert r_exact > env_cand + 1e-6
        ev_half = solve_floquet_fourier(0.5 * math.pi, v_test, length=length, n_modes=80, n_grid=1024)
        r_half = float(ev_half[n_odd - 1] / ev_half[0])
        assert r_half < float((2 * n_odd - 1) ** 2) - 1e-6
        print(f"  odd n={n_odd}: free ratio ((n-1)pi+th)^2/th^2 > n^2 on (0, pi), > candidate on (pi/2, pi), and V_trig at pi/2 gives {r_half:.4f} < {(2*n_odd-1)**2}  OK")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    verify_all()
