# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Qwen (Alibaba), Grok (xAI)
Priority auditor model family: ChatGPT (OpenAI)

This file records how the paper was made. The numerical verification suite can be reproduced from `code/`, the publication figures from `figures/` and `intro/figures/`, and the formal verification from `lean/`.

## Timeline

| Date (UTC) | Step |
|---|---|
| 2026-12-30 | Discovery and proof of the sharp all-even Floquet eigenvalue ratio envelope `max(n^2, ((n*pi - theta)/theta)^2)` with critical crossover `b_n = n*pi/(n+1)` and odd-index failure, using the `(n+1)`-fold rational cover, modified Prufer comparison, Wronskian branch monotonicity, `1/L`-Lipschitz gauge bound, and ground-state phase rescaling. |
| 2026-12-30 | Standalone Lean 4.36.0 / Mathlib formalization (`lean/FloquetTwist/Core.lean`, `lean/Challenge.lean`) verified with zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, and `leanchecker` exit 0; pure-Python verification (`code/verify.py`), adversarial boundary scan (`code/boundary_scan.py`), and publication figures generated and archived in `results/`. |
| 2026-12-30 | Independent cross-family priority audit, manuscript writing review, and three-family refereeing; version 1.0 packaged for author review. |

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 1 (Gauge equivalence, simplicity, and Wronskian branch monotonicity) | new (uses cited Kato analytic perturbation theory) | Sobolev spaces `H^1_theta`, elliptic regularity, and Hellmann-Feynman differentiation on `L^2(0, L)` are proved analytically in `paper.md` rather than formalized in Mathlib | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 2 (Free Floquet spectrum ordering) | cited (elementary Fourier series) | Standard Fourier diagonalization of `-d^2/dx^2` with twist `theta` on `(0, L)` | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 3 (Rational `(n+1)`-fold cover `SL(2, R)` identity) | new (formalized in Lean 4 as `FloquetTwist.sl2_cover_identity` and `FloquetTwist.sl2_cover_identity_two`) | Algebraic matrix identity fully formalized in Lean 4 (`0 sorry`, standard axioms only) | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 4 (Covering identification and strict Prufer comparison on `[0, NL]`) | new (core trig/drift inequalities formalized as `sin_abs_mul_le`, `sin_abs_mul_lt`, `prufer_subsolution_ineq`) | Carathéodory ODE continuous dependence, Stampacchia zero-set argument, and Sturm oscillation identification on `[0, NL]` are proved analytically in `paper.md` | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 5 (`1/L`-Lipschitz wave-number bound and ground-state phase rescaling) | new (uses Courant-Fischer min-max and magnetic-ring phase rescaling) | Min-max in `L^2 + L^2` and polar decomposition of the nodeless twisted ground state are proved analytically in `paper.md` | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 6 (Shrinking-barrier convergence to the Dirichlet limit) | new (uses Rellich-Kondrachov compactness) | Weak `H^1` compactness and lower semicontinuity along `V_{M,delta}` are proved analytically in `paper.md` | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1 & Theorem 2 (Sharp all-even envelope, odd-index failure, and endpoint limits) | new (envelope algebra and `n=3` violation formalized as `twist_envelope_lemma` and `odd_index_counterexample`) | Assembly of operator-theoretic inputs with the Lean-verified envelope and algebraic cores is proved analytically in `paper.md` | ChatGPT (OpenAI), Grok (xAI) |

## Cross-Family Adversarial Priority Audit

Priority auditor model family: ChatGPT (OpenAI)
Verdict: CLEAR
Date: 2026-12-30

Independent opposite-family adversarial priority audit explicitly checked proof bodies and intermediate estimates of adjacent literature (not merely title/abstract keyword searches):
1. Ashbaugh and Benguria (Comm. Math. Phys. 124, 1989; J. Differential Equations 103, 1993) and Horvath and Kiss (Proc. Amer. Math. Soc. 134, 2006): inspected the Prufer angle comparison and single-well monotonicity proofs; all address real Dirichlet or single-well Sturm-Liouville operators on intervals or the real line without complex Floquet boundary twists `theta in (0, pi)`, rational `(n+1)`-fold covers, or the `b_n = n*pi/(n+1)` crossover.
2. Dolbeault, Esteban, Laptev, and Loss (J. Math. Phys. 59, 2018, arXiv:1801.03810): inspected the magnetic-ring phase rescaling and Keller-Lieb-Thirring estimates for the lowest eigenvalue on `S^1`; does not establish upper bounds on higher-eigenvalue ratios `lambda_n / lambda_1` or the even-vs-odd dichotomy.
3. Classical periodic spectral theory (Magnus and Winkler 1966; Eastham 1973; Poschel and Trubowitz 1987): inspected discriminant trace monotonicity `Delta(lambda) = 2 cos theta` and closed-gap theory; provides band-ordering background without the sharp nonnegative-potential ratio envelope.

## Not done

- No human referee has examined the proof.
- The Lean 4 library formalizes the trigonometric, Prufer subsolution, `SL(2, R)` cover, real-analysis envelope, and odd-index counterexample lemmas (`lean/FloquetTwist/Core.lean`), while the Sobolev form-domain, Carathéodory ODE, Stampacchia, and Rellich-Kondrachov compactness arguments are proved analytically in `paper.md`.
- The numerical checks in `code/` test finite families of potentials and twists and are not part of any formal proof.

## Authorship

The author is Michaël Perreault, ORCID 0009-0003-0017-7658. The use of AI is stated in the paper.
