# Sharp Even-Index Eigenvalue Ratio Envelope for Floquet-Twisted One-Dimensional Schrödinger Operators with Nonnegative Potentials

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822372](https://doi.org/10.5281/zenodo.25822372))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822372.svg)](https://doi.org/10.5281/zenodo.25822372)

Consider the one-dimensional Floquet-twisted Schrödinger operator $-d^2/dx^2 + V$ on a circle of length $L > 0$, subject to quasi-periodic boundary conditions $u(L) = e^{i\theta} u(0)$ and $u'(L) = e^{i\theta} u'(0)$ with twist $\theta \in (0, \pi)$ and any real nonnegative bounded periodic potential $V \ge 0$ (with no symmetry assumption). This paper proves the sharp eigenvalue ratio envelope for every even index $n \ge 2$, identifies its exact crossover at $b_n = n\pi/(n+1)$, and proves that the bound fails for every odd index $n \ge 3$.

## Main results

- **Sharp all-even Floquet ratio envelope (Theorem 1).** For every even integer $n \ge 2$ and every $\theta \in (0, \pi)$,
  $$\sup_{V \ge 0} \frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} = \max\left\{n^2,\; \left(\frac{n\pi - \theta}{\theta}\right)^2\right\},$$
  with critical crossover $b_n = n\pi / (n + 1)$. For $\theta \in (0, b_n]$, equality holds if and only if $V = 0$ almost everywhere. For $\theta \in (b_n, \pi)$, the inequality $\lambda_n / \lambda_1 < n^2$ is strict for every $V \in L^\infty(0, L)$ with $V \ge 0$ a.e. and is asymptotically approached by localized barriers growing on a shrinking arc.
- **Odd-index failure and endpoint limits (Theorem 2).** For every odd integer $n = 2m + 1 \ge 3$, the free operator ($V = 0$) satisfies $\lambda_n(0; \theta)/\lambda_1(0; \theta) = (((n-1)\pi + \theta)/\theta)^2 > n^2$ on all of $(0, \pi)$ and strictly exceeds $((n\pi - \theta)/\theta)^2$ on $(\pi/2, \pi)$. For even $n \ge 2$, the anti-periodic limit $\theta \to \pi^-$ yields $\lambda_n(V; \pi)/\lambda_1(V; \pi) \le n^2$.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `floquet-twist-schrodinger-even-eigenvalue-ratio-envelope.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | a plain-language companion introduction |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (`lean/FloquetTwist/Core.lean`, `lean/Challenge.lean`) |
| `code/` | pure-Python verification and boundary-scan scripts (NumPy + `mpmath`) |
| `figures/`, `intro/figures/` | publication figures in PNG and PDF formats |
| `results/` | archived verification outputs, Lean build log, and `SHA256SUMS` |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```bash
pip install -r code/requirements.txt
make check      # pure-Python verification and boundary-hypothesis scan
make figures    # redraws paper and intro figures
make pdf        # builds paper and intro PDFs via mdtexpdf
make lean       # needs elan; builds Lean 4 project and runs leanchecker
```

The Lean 4 project (`lean/`) builds cleanly (`lake build`, exit 0) with zero `sorry`, zero `native_decide`, and strictly standard axioms `[propext, Classical.choice, Quot.sound]` across all 7 audited declarations in `lean/AxiomsCheck.lean` and `lean/Challenge.lean`, verified externally by `lake env leanchecker FloquetTwist.Core`. The pure-Python checks in `code/` test the 50-digit matrix-cover identity, Prüfer angle comparison, asymmetric smooth and discontinuous potentials, and boundary hypotheses on finite grids and do not replace any analytic proof.

## Cite as

Michaël Perreault, *Sharp Even-Index Eigenvalue Ratio Envelope for Floquet-Twisted One-Dimensional Schrödinger Operators with Nonnegative Potentials*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The accompanying code and Lean project are licensed under the MIT License (`LICENSE`).
