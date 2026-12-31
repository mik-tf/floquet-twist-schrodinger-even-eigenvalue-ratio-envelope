---
title: "Sharp Even-Index Eigenvalue Ratio Envelope for Floquet-Twisted One-Dimensional Schrödinger Operators with Nonnegative Potentials"
description: "For one-dimensional Floquet-twisted Schrödinger operators with nonnegative bounded periodic potentials and no symmetry assumptions, we prove the sharp upper bound max(n^2, ((n*pi - theta)/theta)^2) for every even index n >= 2 and twist theta in (0, pi), with exact crossover at n*pi/(n+1) and failure for all odd indices."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Even-index Floquet eigenvalue ratio envelope"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Consider the one-dimensional Floquet-twisted Schrödinger operator $H_{V,\theta} = -d^2/dx^2 + V$ on a circle of length $L > 0$, subject to quasi-periodic boundary conditions $u(L) = e^{i\theta} u(0)$ and $u'(L) = e^{i\theta} u'(0)$ with twist $\theta \in (0, \pi)$ and any real nonnegative potential $V \in L^\infty(0, L)$ (with no symmetry assumption on $V$). Ordering the simple positive eigenvalues as $0 < \lambda_1(V; \theta) < \lambda_2(V; \theta) < \cdots$, we prove that for every even integer $n \ge 2$ and every $\theta \in (0, \pi)$,
$$\sup_{V \ge 0} \frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} = \max\left\{n^2,\; \left(\frac{n\pi - \theta}{\theta}\right)^2\right\},$$
exhibiting an exact regime crossover at $b_n = n\pi / (n + 1)$. For $\theta \in (0, b_n]$, the sharp upper bound $((n\pi - \theta)/\theta)^2$ is attained if and only if $V = 0$ almost everywhere. For $\theta \in (b_n, \pi)$, the bound $\lambda_n / \lambda_1 < n^2$ is strict for every bounded $V \ge 0$ and is asymptotically approached by smooth localized barriers $V_{M,\delta}$ growing to $+\infty$ on a shrinking arc. The proof combines a rational $(n+1)$-fold covering at $\theta = b_n$ where $M(\lambda)^{n+1} = I$ lifts the modified Prüfer angle continuously without closed-gap ambiguity, integer sine domination $|\sin(nt)| \le n|\sin t|$ in a scalar Prüfer subsolution comparison, Wronskian branch monotonicity above $b_n$, and a $1/L$-Lipschitz gauge estimate paired with ground-state phase rescaling below $b_n$. We also prove that the envelope fails for every odd index $n = 2m + 1 \ge 3$ already at $V = 0$, and record the anti-periodic $\theta \to \pi^-$ and small-twist $\theta \to 0^+$ limits.

**Keywords.** Floquet-Bloch theory, Sturm-Liouville operators, eigenvalue ratios, Prüfer angle, quasi-periodic boundary conditions, rational cover.

**MSC 2020.** 34L15 (primary); 34B08, 47E05, 81Q10 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822372](https://doi.org/10.5281/zenodo.25822372). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Problem and motivation {#sec.motivation}

For the one-dimensional Dirichlet Schrödinger operator $-d^2/dx^2 + V$ on $(0, L)$ with a nonnegative potential $V \ge 0$, Ashbaugh and Benguria [AB89; AB93] proved the sharp eigenvalue ratio inequality $\lambda_n^{\mathrm{Dir}}(V) / \lambda_1^{\mathrm{Dir}}(V) \le n^2$ for every $n \ge 1$, with equality for $n \ge 2$ only when $V = 0$ almost everywhere. Subsequent works by Horváth and Kiss [HK06] extended ratio bounds to single-well potentials on the real line and on finite intervals. On a circle of circumference $L > 0$, replacing Dirichlet conditions by Floquet-twisted (quasi-periodic) boundary conditions
$$u(L) = e^{i\theta} u(0), \qquad u'(L) = e^{i\theta} u'(0), \qquad \theta \in (0, \pi),$$
introduces a magnetic flux parameter $\theta$ that breaks time-reversal symmetry of individual eigenfunctions and couples the ratio problem to the geometry of the spectral bands of Hill's equation [MW66; Eas73; PT87]. When $V = 0$, the eigenvalues are $((2m\pi \pm \theta)/L)^2$ ($m \ge 0$), so for even $n \ge 2$ the free ratio $((n\pi - \theta)/\theta)^2$ diverges as $\theta \to 0^+$ and falls strictly below $n^2$ for $\theta > b_n := n\pi / (n + 1)$. Conversely, pinching the ring by an intense localized nonnegative barrier on an arc of width $\delta \to 0^+$ decouples the two ends of the arc and converts the circle into an effective Dirichlet interval of length $L - O(\delta)$, driving $\lambda_n / \lambda_1 \to n^2$ regardless of $\theta$.

This mechanism suggests that for every even $n \ge 2$, the sharp supremum over all nonnegative bounded periodic potentials $V \ge 0$ might be the upper envelope of the free spectrum and the Dirichlet-barrier limit, with a phase transition at $\theta = b_n$. The purpose of this paper is to prove that this envelope formula holds unconditionally for every even $n \ge 2$ and every $\theta \in (0, \pi)$, with **no symmetry assumption** on $V$, while establishing why it fails for all odd indices $n \ge 3$.

## Main results {#sec.results}

Let $L > 0$ and $\theta \in (0, \pi)$. For any real-valued potential $V \in L^\infty(0, L)$ satisfying $V(x) \ge 0$ almost everywhere (extended $L$-periodically to $\mathbb{R}$), define the self-adjoint operator $H_{V,\theta}$ in $L^2(0, L)$ via the closed, densely defined, nonnegative quadratic form
$$q_{V,\theta}(u) = \int_0^L \left(|u'(x)|^2 + V(x)|u(x)|^2\right) dx, \qquad u \in H^1_\theta(0, L) := \left\{u \in H^1(0, L) : u(L) = e^{i\theta} u(0)\right\}.$$
Because $\theta \in (0, \pi)$ excludes constant functions from $H^1_\theta(0, L)$, the operator $H_{V,\theta}$ has compact resolvent and strictly positive, simple discrete eigenvalues
$$0 < \lambda_1(V; \theta) < \lambda_2(V; \theta) < \lambda_3(V; \theta) < \cdots.$$
Set $k_j(V; \theta) := \sqrt{\lambda_j(V; \theta)} > 0$ and define the critical crossover twist
$$b_n := \frac{n\pi}{n + 1} \in (0, \pi).$$

```{=latex}
\begin{theorem}[Sharp even-index Floquet ratio envelope]\label{thm:main}
```

Let $L > 0$, let $n \ge 2$ be an even integer, and let $\theta \in (0, \pi)$. Then
$$\sup_{\substack{V \in L^\infty(0, L) \\ V \ge 0 \text{ a.e.}}} \frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} = \max\left\{n^2,\; \left(\frac{n\pi - \theta}{\theta}\right)^2\right\},$$
with exact transition at $b_n = n\pi / (n + 1)$:
1. If $\theta \in (0, b_n]$, then $\lambda_n(V; \theta) / \lambda_1(V; \theta) \le ((n\pi - \theta)/\theta)^2$, with equality if and only if $V = 0$ almost everywhere on $(0, L)$.
2. If $\theta \in (b_n, \pi)$, then $\lambda_n(V; \theta) / \lambda_1(V; \theta) < n^2$ strictly for every $V \in L^\infty(0, L)$ with $V \ge 0$ a.e., and there exists a diagonal sequence of smooth $L$-periodic nonnegative potentials $V_k \in C^\infty(\mathbb{R}/L\mathbb{Z})$ ($V_k \ge 0$) such that $\lim_{k \to \infty} \lambda_n(V_k; \theta) / \lambda_1(V_k; \theta) = n^2$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.main
label: PROVED
-->

In contrast to the even-index theorem, for each odd index $n = 2m + 1 \ge 3$ the candidate formula $\max\{n^2, ((n\pi - \theta)/\theta)^2\}$ fails on $(\pi/2, \pi)$ (while holding at $\theta = \pi/2$, where $2$-cell anti-periodic shooting gives $M^2 = -I_2$ on $[0, 2L]$ and the sharp bound $(2n - 1)^2$, attained if and only if $V = 0$ a.e.), and the barrier-Dirichlet limit $n^2$ is already exceeded by the zero potential $V = 0$ across the entire interval $(0, \pi)$.

```{=latex}
\begin{theorem}[Odd-index failure and endpoint limits]\label{thm:odd}
```

Let $L > 0$ and $\theta \in (0, \pi)$.
1. For every odd integer $n = 2m + 1 \ge 3$ and every $\theta \in (0, \pi)$, the free operator ($V = 0$) satisfies
   $$\frac{\lambda_n(0; \theta)}{\lambda_1(0; \theta)} = \left(\frac{(n - 1)\pi + \theta}{\theta}\right)^2 > n^2,$$
   and for every $\theta \in (\pi/2, \pi)$ this free ratio also strictly exceeds $((n\pi - \theta)/\theta)^2$. Hence $\sup_{V \ge 0} \lambda_n(V; \theta)/\lambda_1(V; \theta) > \max\{n^2, ((n\pi - \theta)/\theta)^2\}$ on $(\pi/2, \pi)$ and strictly exceeds $n^2$ on all of $(0, \pi)$, whereas at $\theta = \pi/2$, $\lambda_n(V; \pi/2)/\lambda_1(V; \pi/2) \le (2n - 1)^2$ with equality if and only if $V = 0$ a.e.
2. For every even integer $n \ge 2$ and every $V \in L^\infty(0, L)$ with $V \ge 0$ a.e., the anti-periodic limit $\theta \to \pi^-$ satisfies $\lambda_n(V; \pi)/\lambda_1(V; \pi) \le n^2$ and $\lim_{\theta \to \pi^-} \sup_{V \ge 0} \lambda_n(V; \theta)/\lambda_1(V; \theta) = n^2$, while as $\theta \to 0^+$ the supremum blows up as $(n\pi / \theta)^2 (1 + o(1))$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.odd
label: PROVED
-->

Figure \ref{fig:envelope} displays both regimes of Theorem \ref{thm:main} for $n = 2$ (alongside asymmetric smooth and discontinuous potentials and a high localized barrier) as well as the even envelopes for $n = 4, 6$ contrasted against the odd $n = 3$ free-spectrum violation of Theorem \ref{thm:odd}.

![Left: sharp envelope $\max\{4, ((2\pi-\theta)/\theta)^2\}$ for $n=2$ on $L=2$ with crossover at $b_2=2\pi/3$, showing $V=0$ above $b_2$, two asymmetric potentials (bump and step) strictly below the envelope, and a $C^1$ cubic-Hermite barrier ($M=8000$, $\delta=0.06$) tracking $4$. Right: normalized envelopes for even $n=4, 6$ versus the odd $n=3$ free ratio $\lambda_3(0;\theta)/(9\lambda_1(0;\theta))$, which exceeds $1$ on all of $(0,\pi)$ and exceeds the candidate envelope for $\theta>\pi/2$.\label{fig:envelope}](figures/fig1_envelope_crossover.png){width=96%}

<!-- audio-description
Figure 1 has two panels. The left panel plots lambda_2 / lambda_1 versus Floquet twist theta from 0.45 to pi for n = 2. A vertical dotted line at b_2 = 2 pi / 3 separates the light-blue shaded free-attained regime (theta <= b_2) from the light-orange shaded barrier-saturated regime (theta > b_2). The thick black envelope equals ((2 pi - theta)/theta)^2 up to b_2 and stays flat at 4 above b_2. Asymmetric bump and step curves lie strictly below the envelope, while a C^1 cubic-Hermite barrier with height M = 8000 lies tightly along 4. The right panel plots (lambda_n / lambda_1) / n^2 for theta in [0.75, pi]: the even n = 4 and n = 6 envelopes drop to 1 at b_4 = 4 pi / 5 and b_6 = 6 pi / 7, whereas the solid orange odd n = 3 free curve stays strictly above 1 across (0, pi) and lies above the dotted candidate curve for theta > pi / 2.
-->

The proof of Theorem \ref{thm:main} avoids any symmetric rearrangement or closed-gap ambiguity and proceeds in five elementary steps: (i) passing to the $(n+1)$-fold rational cover $[0, (n+1)L]$ at $\theta = b_n$, where the real $\mathrm{SL}(2, \mathbb{R})$ monodromy matrix satisfies $M^{n+1} = I$ and homotopy along $sV$ ($s \in [0, 1]$) locks $\lambda_1(V; b_n)$ and $\lambda_n(V; b_n)$ to the exact Dirichlet eigenvalues $\mu_n^{\mathrm{Dir}}$ and $\mu_{n^2}^{\mathrm{Dir}}$; (ii) comparing the modified Prüfer angles $\phi_{k_1}$ and $\phi_{nk_1}$ via $|\sin(nt)| \le n|\sin t|$ to obtain $k_n(V; b_n) \le n k_1(V; b_n)$ with strict inequality for $V \not\equiv 0$; (iii) proving strict monotonicity of $k_1$ and $k_n$ in $\theta$ via a Wronskian Hellmann-Feynman identity to deduce strictness for $\theta > b_n$; (iv) pairing a gauge-change $1/L$-Lipschitz estimate on $k_n$ with a magnetic-ring phase rescaling inequality $k_1(t)/t \ge k_1(b_n)/b_n$ (as in Dolbeault, Esteban, Laptev, and Loss [DELL18]) to close $(0, b_n]$; and (v) establishing asymptotic convergence of the ratio to $n^2$ via shrinking barriers using Rellich compactness.

# Spectral preliminaries and monotonicity {#sec.prelim}

Throughout the paper, $L > 0$ is fixed and $V \in L^\infty(0, L)$ is real-valued with $V \ge 0$ a.e., extended $L$-periodically to $\mathbb{R}$. By standard Sobolev embedding $H^1(0, L) \hookrightarrow C([0, L])$, the form domain $H^1_\theta(0, L)$ is closed in $H^1(0, L)$ and compactly embedded in $L^2(0, L)$. By elliptic regularity for $-u'' + Vu = \lambda u$ with $V \in L^\infty$, every eigenfunction $u$ of $H_{V,\theta}$ belongs to $H^2(0, L) \hookrightarrow C^1([0, L])$ and satisfies the periodic extension $u(x + L) = e^{i\theta} u(x)$ in $H^2_{\mathrm{loc}}(\mathbb{R}) \cap C^1(\mathbb{R})$.

```{=latex}
\begin{lemma}[Gauge equivalence, simplicity, and branch monotonicity]\label{lem:mono}
```

Let $\theta \in (0, \pi)$ and $V \in L^\infty(0, L)$ with $V \ge 0$ a.e.
1. Under the unitary gauge map $U_\theta : L^2(0, L) \to L^2(0, L)$, $(U_\theta u)(x) = e^{-i\theta x / L} u(x)$, the operator $H_{V,\theta}$ is unitarily equivalent to
   $$\widetilde{H}_{V,\theta} = \left(-i\frac{d}{dx} + \frac{\theta}{L}\right)^2 + V$$
   on the $\theta$-independent form domain $H^1_{\mathrm{per}}(0, L) = \{v \in H^1(0, L) : v(L) = v(0)\}$, with quadratic form $\widetilde{q}_{V,\theta}(v) = \int_0^L (|(-i v' + (\theta/L)v)|^2 + V|v|^2)\,dx$.
2. Every eigenvalue $\lambda_j(V; \theta)$ ($j \ge 1$) is positive and simple, and $\theta \mapsto \lambda_j(V; \theta)$ is real-analytic on $(0, \pi)$.
3. For every $s \in [0, 1]$, $(s, \theta) \mapsto \lambda_j(sV; \theta)$ is jointly continuous on $[0, 1] \times (0, \pi)$. Moreover, $k_1(V; \theta)$ is strictly increasing on $(0, \pi)$, while for every even $n \ge 2$, $k_n(V; \theta)$ is strictly decreasing on $(0, \pi)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.mono
label: PROVED
-->

*Proof.* (1) If $u \in H^1_\theta(0, L)$, then $v(x) = e^{-i\theta x/L} u(x)$ satisfies $v(L) = e^{-i\theta} u(L) = u(0) = v(0)$ and $u'(x) = e^{i\theta x/L} (v'(x) + i(\theta/L)v(x)) = i e^{i\theta x/L} (-i v'(x) + (\theta/L)v(x))$, which gives $\widetilde{q}_{V,\theta}(v) = q_{V,\theta}(u)$ and the stated unitary equivalence.

(2) Let $\Phi(x; \lambda) \in \mathrm{SL}(2, \mathbb{R})$ be the fundamental matrix of $-y'' + V y = \lambda y$ satisfying $\Phi(0; \lambda) = I_2$, and set $M(\lambda) := \Phi(L; \lambda) \in \mathrm{SL}(2, \mathbb{R})$. A nonzero solution $u$ satisfies $u(x + L) = e^{i\theta} u(x)$ if and only if $(u(0), u'(0))^T$ is an $e^{i\theta}$-eigenvector of $M(\lambda)$; a nontrivial eigenvector with eigenvalue $e^{i\theta}$ exists if and only if $\Delta(\lambda) := \mathrm{tr} M(\lambda) = 2\cos\theta$. Because $\theta \in (0, \pi)$, $e^{i\theta} \notin \mathbb{R}$, so $e^{i\theta} \neq e^{-i\theta}$ are distinct eigenvalues of the $2 \times 2$ real matrix $M(\lambda)$. Hence the eigenspace is one-dimensional, so every eigenvalue $\lambda_j(V; \theta)$ is simple. If $\lambda_1(V; \theta) = 0$, then $q_{V,\theta}(u_1) = 0$ would imply $u_1' \equiv 0$, so $u_1$ would be a nonzero constant; then $u_1(L) = e^{i\theta} u_1(0)$ gives $e^{i\theta} = 1$, contradicting $\theta \in (0, \pi)$. Simplicity and real-analytic dependence of $\widetilde{H}_{V,\theta}$ on $\theta \in (0, \pi)$ imply real-analyticity of each $\theta \mapsto \lambda_j(V; \theta)$ by Kato perturbation theory [RS78].

(3) Joint continuity of $\lambda_j(sV; \theta)$ on $[0, 1] \times (0, \pi)$ follows directly from the Courant-Fischer min-max formula for $\widetilde{q}_{sV,\theta}$, since for any $v \in H^1_{\mathrm{per}}(0, L)$ with $\|v\|_{L^2} = 1$,
$$\left|\widetilde{q}_{sV,\theta}(v) - \widetilde{q}_{s'V,\theta}(v)\right| \le |s - s'| \|V\|_\infty,$$
and $\widetilde{q}_{sV,\theta}$ varies continuously with $\theta$ uniformly on bounded form-norm balls. Let $u_j \in H^1_\theta(0, L)$ be a normalized eigenfunction for $\lambda_j(sV; \theta)$ and $v_j = U_\theta u_j$. Differentiating the eigenvalue equation $\lambda_j = \widetilde{q}_{sV,\theta}(v_j)$ by the Hellmann-Feynman formula gives
$$\begin{aligned}
\frac{\partial \lambda_j}{\partial \theta}(sV; \theta) &= \frac{2}{L} \mathrm{Re} \int_0^L \overline{v_j}\left(-i v_j' + \frac{\theta}{L} v_j\right) dx \\
&= \frac{2}{L} \mathrm{Im} \int_0^L \overline{u_j(x)} u_j'(x)\,dx = \frac{1}{i L} \int_0^L \left(\overline{u_j} u_j' - u_j \overline{u_j}'\right) dx.
\end{aligned}$$
Since $sV$ and $\lambda_j$ are real, $\overline{u_j}$ solves the same differential equation $-y'' + sV y = \lambda_j y$ as $u_j$. Hence the Wronskian $W(\overline{u_j}, u_j) := \overline{u_j} u_j' - u_j \overline{u_j}'$ has derivative zero a.e. and is therefore constant on $[0, L]$, giving $\partial_\theta \lambda_j(sV; \theta) = W(\overline{u_j}, u_j)(0) / i$. If $W(\overline{u_j}, u_j)(0) = 0$, then $u_j$ and $\overline{u_j}$ are linearly dependent, so $\overline{u_j} = c u_j$ for some constant $c \in \mathbb{C}$. If $u_j(0) \neq 0$, comparing the boundary identity at $L$ and $0$ gives $e^{-i\theta} \overline{u_j(0)} = c e^{i\theta} u_j(0) = e^{i\theta} \overline{u_j(0)}$ and dividing by $\overline{u_j(0)}$ forces $e^{-i\theta} = e^{i\theta}$; if $u_j(0) = 0$, then $u_j'(0) \neq 0$ (since $u_j \not\equiv 0$), and comparing derivatives yields $e^{-i\theta} \overline{u_j'(0)} = c e^{i\theta} u_j'(0) = e^{i\theta} \overline{u_j'(0)}$, again forcing $e^{-i\theta} = e^{i\theta}$, contradicting $\theta \in (0, \pi)$. Thus $\partial_\theta \lambda_j(sV; \theta) \neq 0$ for every $(s, \theta) \in [0, 1] \times (0, \pi)$. Moreover, for any two twists $0 < t_1 < t_2 < \pi$, the difference $\lambda_j(sV; t_2) - \lambda_j(sV; t_1)$ cannot vanish for any $s \in [0, 1]$ (since $\Delta(\lambda_j(sV; t_1); s) = 2\cos t_1 \neq 2\cos t_2 = \Delta(\lambda_j(sV; t_2); s)$). By continuity in $s \in [0, 1]$, the sign of $\lambda_j(V; t_2) - \lambda_j(V; t_1)$ matches the sign at $s = 0$. At $s = 0$, $\lambda_1(0; \theta) = (\theta/L)^2$ is strictly increasing on $(0, \pi)$, while for even $n \ge 2$, $\lambda_n(0; \theta) = ((n\pi - \theta)/L)^2$ is strictly decreasing on $(0, \pi)$. Hence $k_1(V; \theta)$ is strictly increasing and $k_n(V; \theta)$ is strictly decreasing on $(0, \pi)$. $\square$

We next record the free ($V = 0$) spectrum explicitly, as it anchors both the rational cover homotopy at $\theta = b_n$ and the odd-index counterexamples of Theorem \ref{thm:odd}.

```{=latex}
\begin{lemma}[Free Floquet spectrum]\label{lem:free}
```

For $V = 0$ and $\theta \in (0, \pi)$, the eigenvalues of $H_{0,\theta}$ in strictly increasing order are $\lambda_j(0; \theta) = k_j(0; \theta)^2$, where
$$k_{2m-1}(0; \theta) = \frac{2(m-1)\pi + \theta}{L}, \qquad k_{2m}(0; \theta) = \frac{2m\pi - \theta}{L} \qquad (m = 1, 2, \dots).$$
In particular, for every even $n \ge 2$, $k_n(0; \theta) = (n\pi - \theta)/L$, while for every odd $n \ge 3$, $k_n(0; \theta) = ((n - 1)\pi + \theta)/L$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.free
label: PROVED
-->

*Proof.* Under the gauge map $U_\theta$ of Lemma \ref{lem:mono}(1), $\widetilde{H}_{0,\theta}$ acts on $H^1_{\mathrm{per}}(0, L)$ in the orthonormal Fourier basis $e_r(x) = L^{-1/2} e^{2\pi i r x / L}$ ($r \in \mathbb{Z}$) with eigenvalues $((2\pi r + \theta)/L)^2$. Since $\theta \in (0, \pi)$, the numbers $|2\pi r + \theta|$ are ordered strictly as $\theta < 2\pi - \theta < 2\pi + \theta < 4\pi - \theta < 4\pi + \theta < \cdots$, matching $r = 0, -1, 1, -2, 2, \dots$ and giving the stated formulas for $k_{2m-1}$ and $k_{2m}$. $\square$

# Rational cover and Prüfer comparison at the crossover twist {#sec.cover}

In this section we establish the core inequality $k_n(V; b_n) \le n k_1(V; b_n)$ at the crossover twist $b_n = n\pi / (n + 1)$, with strict inequality whenever $V \neq 0$ on a set of positive measure. The first step is an exact algebraic identity for $\mathrm{SL}(2, \mathbb{R})$ monodromy matrices.

```{=latex}
\begin{lemma}[Rational $(n+1)$-fold cover identity]\label{lem:sl2}
```

Let $n \ge 2$ be an even integer and let $M \in \mathrm{SL}(2, \mathbb{R})$ satisfy $\mathrm{tr} M = 2\cos(n\pi / (n + 1))$. Then $M^{n+1} = I_2$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.sl2
label: PROVED
-->

*Proof.* Set $\theta = b_n = n\pi / (n + 1) \in [\frac{2\pi}{3}, \pi)$, so $\sin\theta > 0$. By the Cayley-Hamilton identity for $2 \times 2$ matrices with $\det M = 1$ and $\mathrm{tr} M = 2\cos\theta$,
$$M^2 = (2\cos\theta) M - I_2.$$
We verify by induction on $k \ge 0$ that
$$(\sin\theta) M^{k+1} = \sin((k + 1)\theta) M - \sin(k\theta) I_2.$$
For $k = 0$ both sides equal $(\sin\theta) M$. Assuming the formula for $k$, multiplying on the right by $M$ and substituting $M^2 = (2\cos\theta) M - I_2$ gives
$$\begin{aligned}
(\sin\theta) M^{k+2} &= \left(2\sin((k+1)\theta)\cos\theta - \sin(k\theta)\right) M - \sin((k+1)\theta) I_2 \\
&= \sin((k+2)\theta) M - \sin((k+1)\theta) I_2,
\end{aligned}$$
using $\sin((k+2)\theta) + \sin(k\theta) = 2\sin((k+1)\theta)\cos\theta$. Setting $k = n$ yields $\sin((n+1)\theta) = \sin(n\pi) = 0$ and $\sin(n\theta) = \sin(n\pi - \theta) = -\cos(n\pi)\sin\theta = -\sin\theta$ because $n$ is even. Thus $(\sin\theta) M^{n+1} = (\sin\theta) I_2$, and dividing by $\sin\theta > 0$ gives $M^{n+1} = I_2$. (This identity is formalized in Lean 4 as `FloquetTwist.sl2_cover_identity` and explicitly for $n = 2$ as `FloquetTwist.sl2_cover_identity_two`.) $\square$

We now lift the periodic problem on $[0, L]$ to the $(n+1)$-fold Dirichlet problem on $[0, NL]$, where $N := n + 1$, using continuous dependence of the modified Prüfer angle. For any $k > 0$ and $s \in [0, 1]$, let $y_{k,s} \in C^1([0, NL])$ be the unique solution of the initial-value problem
$$-y'' + sV(x) y = k^2 y, \qquad y(0) = 0, \qquad y'(0) = 1.$$
Define the modified Prüfer angle $\phi_{k,s} \in H^1(0, NL)$ uniquely by $\phi_{k,s}(0) = 0$ and
$$k y_{k,s}(x) = r_{k,s}(x) \sin\phi_{k,s}(x), \qquad y_{k,s}'(x) = r_{k,s}(x) \cos\phi_{k,s}(x), \qquad r_{k,s}(x) := \sqrt{k^2 y_{k,s}(x)^2 + y_{k,s}'(x)^2} > 0.$$
Differentiating $\tan\phi_{k,s} = k y_{k,s} / y_{k,s}'$ where $y_{k,s}' \neq 0$ (and $\cot\phi_{k,s} = y_{k,s}' / (k y_{k,s})$ where $y_{k,s} \neq 0$) and substituting $y_{k,s}'' = (sV - k^2) y_{k,s}$ shows that $\phi_{k,s}$ is absolutely continuous on $[0, NL]$ and satisfies the Carathéodory differential equation
$$\phi_{k,s}'(x) = k - \frac{sV(x)}{k}\sin^2\phi_{k,s}(x) \qquad \text{for a.e. } x \in [0, NL]. \tag{1}$$

```{=latex}
\begin{lemma}[Covering identification and strict Prüfer comparison]\label{lem:prufer}
```

Let $n \ge 2$ be even, $N = n + 1$, and $b_n = n\pi / (n + 1)$. Let $\mu_1^{\mathrm{Dir}}(V) < \mu_2^{\mathrm{Dir}}(V) < \cdots$ denote the Dirichlet eigenvalues of $-y'' + Vy = \mu y$ on $(0, NL)$. Then:
1. $\lambda_1(V; b_n) = \mu_n^{\mathrm{Dir}}(V)$ and $\lambda_n(V; b_n) = \mu_{n^2}^{\mathrm{Dir}}(V)$, equivalently $\phi_{k_1(V; b_n), 1}(NL) = n\pi$ and $\phi_{k_n(V; b_n), 1}(NL) = n^2\pi$.
2. For all $k > 0$, $\phi_{k,1}(NL)$ is strictly increasing in $k$.
3. We have $k_n(V; b_n) \le n k_1(V; b_n)$, with equality if and only if $V = 0$ almost everywhere on $(0, L)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.prufer
label: PROVED
-->

*Proof.* (1) Fix $j \in \{1, n\}$ and set $k_j(s) := \sqrt{\lambda_j(sV; b_n)} > 0$ for $s \in [0, 1]$. By Lemma \ref{lem:mono}(3), $s \mapsto k_j(s)$ is continuous on $[0, 1]$. For each $s \in [0, 1]$, the single-cell monodromy matrix $M(\lambda_j(sV; b_n); s) \in \mathrm{SL}(2, \mathbb{R})$ has trace $2\cos b_n$, so Lemma \ref{lem:sl2} gives $M(\lambda_j(sV; b_n); s)^{n+1} = I_2$. By $L$-periodicity of $sV$, $(y_{k_j(s),s}(NL), y_{k_j(s),s}'(NL))^T = M(\lambda_j(sV; b_n); s)^{n+1} (0, 1)^T = (0, 1)^T$. In particular $y_{k_j(s),s}(NL) = 0$, so $\sin\phi_{k_j(s),s}(NL) = 0$ and $\phi_{k_j(s),s}(NL) / \pi \in \mathbb{Z}$ for every $s \in [0, 1]$. By continuous dependence of solutions of the linear Carathéodory system on $(k, s)$ and continuity of $s \mapsto k_j(s)$, the function $s \mapsto \phi_{k_j(s),s}(NL) / \pi$ is continuous on $[0, 1]$ and integer-valued, hence constant on $[0, 1]$. At $s = 0$, equation (1) gives $\phi_{k_j(0),0}(NL) = k_j(0) NL$. By Lemma \ref{lem:free}, $k_1(0) = b_n / L = n\pi / (NL)$ and $k_n(0) = (n\pi - b_n) / L = n^2\pi / (NL)$, so $\phi_{k_1(0),0}(NL) = n\pi$ and $\phi_{k_n(0),0}(NL) = n^2\pi$. Evaluating at $s = 1$ yields $\phi_{k_1(V; b_n),1}(NL) = n\pi$ and $\phi_{k_n(V; b_n),1}(NL) = n^2\pi$. Since by Sturm oscillation theory $\mu = \mu_r^{\mathrm{Dir}}(V)$ if and only if $\phi_{\sqrt{\mu},1}(NL) = r\pi$, claim (1) follows.

(2) Let $0 < k < \tilde{k}$ and write $\phi = \phi_{k,1}$, $\tilde{\phi} = \phi_{\tilde{k},1}$, and $w(x) := \tilde{\phi}(x) - \phi(x)$. Then $w(0) = 0$ and by (1) for a.e. $x \in [0, NL]$,
$$\begin{aligned}
w'(x) &= (\tilde{k} - k) + V(x)\left(\frac{\sin^2\phi(x)}{k} - \frac{\sin^2\tilde{\phi}(x)}{\tilde{k}}\right) \\
&= (\tilde{k} - k)\left(1 + \frac{V(x)}{k\tilde{k}}\sin^2\phi(x)\right) - \frac{V(x)}{\tilde{k}} a(x) w(x),
\end{aligned}$$
where $a(x) := (\sin^2\tilde{\phi}(x) - \sin^2\phi(x))/(\tilde{\phi}(x) - \phi(x))$ if $\tilde{\phi}(x) \neq \phi(x)$ and $a(x) := \sin(2\phi(x))$ otherwise. Since $|a(x)| \le 1$ and $V \in L^\infty$ with $V \ge 0$ a.e., the integrating factor $I(x) := \exp(\int_0^x (V(t)/\tilde{k}) a(t)\,dt) > 0$ gives
$$(I(x) w(x))' = I(x)(\tilde{k} - k)\left(1 + \frac{V(x)}{k\tilde{k}}\sin^2\phi(x)\right) \ge I(x)(\tilde{k} - k) > 0 \qquad \text{a.e.},$$
so $w(NL) > 0$, proving $\phi_{\tilde{k},1}(NL) > \phi_{k,1}(NL)$.

(3) Write $k := k_1(V; b_n) > 0$, $\phi_k := \phi_{k,1}$, $\phi_{nk} := \phi_{nk,1}$, and $\psi(x) := n\phi_k(x)$. Note that $\psi(0) = \phi_{nk}(0) = 0$ and $\psi(NL) = n(n\pi) = n^2\pi$ by (1). By integer sine domination $|\sin(nt)| \le n|\sin t|$ for all $n \ge 1$ and $t \in \mathbb{R}$ (formalized in Lean 4 as `FloquetTwist.sin_abs_mul_le`), squaring yields $\sin^2(nt) \le n^2\sin^2 t$. Since $V(x) \ge 0$ a.e. and $k > 0$,
$$\psi'(x) = nk - \frac{nV(x)}{k}\sin^2\phi_k(x) \le nk - \frac{V(x)}{nk}\sin^2\psi(x) \qquad \text{a.e.}$$
(formalized as `FloquetTwist.prufer_subsolution_ineq`). Putting $w_n(x) := \phi_{nk}(x) - \psi(x)$ and
$$g(x) := \frac{V(x)}{nk}\left(n^2\sin^2\phi_k(x) - \sin^2(n\phi_k(x))\right) \ge 0,$$
together with the Lipschitz slope quotient
$$a_n(x) := \begin{cases} \dfrac{\sin^2\phi_{nk}(x) - \sin^2\psi(x)}{\phi_{nk}(x) - \psi(x)}, & \phi_{nk}(x) \neq \psi(x), \\ \sin(2\psi(x)), & \phi_{nk}(x) = \psi(x), \end{cases}$$
we have $|a_n(x)| \le 1$ and $w_n'(x) + (V(x)/(nk)) a_n(x) w_n(x) = g(x) \ge 0$ a.e., with $w_n(0) = 0$. Setting $I_n(x) := \exp(\int_0^x (V(t)/(nk)) a_n(t)\,dt) > 0$, we integrate to obtain
$$\phi_{nk}(NL) - n^2\pi = w_n(NL) = \frac{1}{I_n(NL)} \int_0^{NL} I_n(x) g(x)\,dx \ge 0.$$
By (2) and $\phi_{k_n(V; b_n),1}(NL) = n^2\pi$, it follows that $k_n(V; b_n) \le n k_1(V; b_n)$.

Finally, suppose $k_n(V; b_n) = n k_1(V; b_n)$. Then $\phi_{nk}(NL) = n^2\pi$, so $\int_0^{NL} I_n(x) g(x)\,dx = 0$. Because $I_n > 0$ and $g \ge 0$ a.e., we must have $g(x) = 0$ a.e. on $[0, NL]$. For $n \ge 2$, the strict inequality $|\sin(nt)| < n|\sin t|$ holds whenever $\sin t \neq 0$ (`FloquetTwist.sin_abs_mul_lt`): indeed, $|\sin(nt)| \le |\sin((n-1)t)||\cos t| + |\cos((n-1)t)||\sin t| \le (n-1)|\sin t||\cos t| + |\sin t| < n|\sin t|$ since $|\cos t| < 1$ and $n - 1 \ge 1$. Moreover, on the measurable set $E := \{x \in [0, NL] : \sin\phi_k(x) = 0\}$, $\phi_k(x) \in \pi\mathbb{Z}$ implies by Stampacchia's lemma that $\phi_k'(x) = 0$ a.e. on $E$, whereas (1) gives $\phi_k'(x) = k > 0$ a.e. on $E$; hence $|E| = 0$. Thus $n^2\sin^2\phi_k(x) - \sin^2(n\phi_k(x)) > 0$ a.e. on $[0, NL]$, forcing $V(x) = 0$ a.e. on $[0, NL]$. Conversely, if $V = 0$ a.e., Lemma \ref{lem:free} gives $k_n(0; b_n) = n k_1(0; b_n)$. $\square$

As an explicit numerical illustration of Lemma \ref{lem:prufer} on the $3$-fold cover $[0, 6]$ for the asymmetric trigonometric potential of Section \ref{sec.numerics}, the left panel of Figure \ref{fig:prufer} shows the subsolution angle climbing to four half-turns while the doubled-frequency solution exits strictly above it at $7.36$ half-turns.

![Left: lifted Prüfer angles on the $3$-fold cover $[0, 6]$ at $\theta = b_2 = 2\pi/3$ for the smooth asymmetric trigonometric potential of Section \ref{sec.numerics}; $2\phi_{k_1}(x)/\pi$ (solid blue) and $\phi_{k_2}(x)/\pi$ (dash-dotted green) both end at $n^2 = 4$, while $\phi_{2k_1}(x)/\pi$ (solid vermilion) stays strictly above $2\phi_{k_1}(x)/\pi$ and exits at $7.36\pi > 4\pi$ (clipped at $4.9\pi$). Right: wave numbers $k_1(V; \theta)$ (strictly increasing) and $k_2(V; \theta)$ (strictly decreasing), together with the $1/L$-Lipschitz cone $k_2(b_2) + |\theta - b_2|/L$ (dashed black) and the phase-rescaling lower bound $(\theta/b_2)k_1(b_2)$ (dotted orange) below $b_2$.\label{fig:prufer}](figures/fig2_cover_prufer_comparison.png){width=96%}

<!-- audio-description
Figure 2 has two panels. The left panel plots lifted Prufer angles divided by pi over the 3-fold cover coordinate x from 0 to 6 for n = 2 at theta = b_2 = 2 pi / 3. The subsolution 2 phi_{k_1}/pi (solid blue) and the true second mode phi_{k_2}/pi (dash-dotted green) both start at 0 and meet at height 4 at x = 6, while phi_{2 k_1}/pi (solid vermilion) climbs strictly above both and leaves the top frame at 4.9 pi on its way to 7.36 pi. The right panel plots wave numbers k_1 and k_2 versus twist theta from 0.35 to pi - 0.05: k_2 decreases monotonically beneath the symmetric V-shaped 1/L-Lipschitz upper bound centered at b_2, and k_1 increases monotonically while remaining above the dotted orange ray (theta / b_2) k_1(b_2) on theta <= b_2.
-->

Alongside the rational-cover gap, the right panel of Figure \ref{fig:prufer} shows how the wave numbers vary continuously with the twist parameter relative to the linear cone and the ray through the origin. We formalize these two one-dimensional variation bounds next and combine them with branch monotonicity to complete the main theorem.

# Twist estimates and proof of Theorems 1 and 2 {#sec.proofs}

To extend the sharp bound $k_n(V; b_n) \le n k_1(V; b_n)$ from $\theta = b_n$ to all $\theta \in (0, \pi)$, we establish two complementary estimates for $\theta < b_n$ and combine them with the branch monotonicity of Lemma \ref{lem:mono}(3).

```{=latex}
\begin{lemma}[Lipschitz wave-number bound and phase rescaling]\label{lem:twist}
```

Let $L > 0$ and $V \in L^\infty(0, L)$ with $V \ge 0$ a.e.
1. For every $j \ge 1$ and all $t, b \in (0, \pi)$,
   $$|k_j(V; t) - k_j(V; b)| \le \frac{|t - b|}{L}.$$
2. On $(0, \pi)$, the function $t \mapsto k_1(V; t) / t$ is nonincreasing: for all $0 < t < b < \pi$,
   $$\frac{k_1(V; t)}{t} \ge \frac{k_1(V; b)}{b}.$$
3. For every $b \in (0, \pi)$, $k_1(V; b) \ge b / L$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.twist
label: PROVED
-->

*Proof.* (1) By Lemma \ref{lem:mono}(1), for any $v \in H^1_{\mathrm{per}}(0, L)$ with $\|v\|_{L^2} = 1$, define $T_b v := ((-i v' + (b/L)v), \sqrt{V} v) \in L^2(0, L) \oplus L^2(0, L)$ and $E := (((t - b)/L) v, 0)$. Then $\widetilde{q}_{V, b}(v) = \|T_b v\|^2$, $\widetilde{q}_{V, t}(v) = \|T_b v + E\|^2$, and $\|E\| = |t - b|/L$. By the triangle inequality in $L^2 \oplus L^2$,
$$\sqrt{\widetilde{q}_{V,t}(v)} = \|T_b v + E\| \le \|T_b v\| + \|E\| = \sqrt{\widetilde{q}_{V,b}(v)} + \frac{|t - b|}{L}.$$
Applying the Courant-Fischer min-max principle over $j$-dimensional subspaces $S \subset H^1_{\mathrm{per}}(0, L)$ gives
$$k_j(V; t) = \inf_{\dim S = j} \sup_{v \in S,\, \|v\|_2 = 1} \sqrt{\widetilde{q}_{V,t}(v)} \le \inf_{\dim S = j} \sup_{v \in S,\, \|v\|_2 = 1} \left(\sqrt{\widetilde{q}_{V,b}(v)} + \frac{|t - b|}{L}\right) = k_j(V; b) + \frac{|t - b|}{L}.$$
Interchanging $t$ and $b$ yields $|k_j(V; t) - k_j(V; b)| \le |t - b|/L$.

(2) Fix $0 < t < b < \pi$ and let $u_1 \in H^1_t(0, L) \cap C^1([0, L])$ be a normalized ground-state eigenfunction for $\lambda_1(V; t)$. We first check that $u_1$ has no zeros on $[0, L]$. Indeed, if $u_1(x_0) = 0$ for some $x_0 \in [0, L]$, then since $\overline{u_1}$ solves the same real second-order equation $-y'' + V y = \lambda_1 y$ and vanishes at $x_0$, $\overline{u_1}$ must be a scalar multiple $c u_1$ of $u_1$. Evaluating $(u_1, u_1')$ at $L$ and $0$ yields $e^{-it} = e^{it}$ as in Lemma \ref{lem:mono}(3), contradicting $t \in (0, \pi)$.

Because $u_1$ never vanishes on $[0, L]$, it admits a $C^1$ polar representation $u_1(x) = r(x) e^{i\psi(x)}$ with $r(x) = |u_1(x)| > 0$, $r(L) = r(0)$, and $\psi \in C^1([0, L]; \mathbb{R})$ satisfying $\psi(L) - \psi(0) = t + 2\pi m$ for some integer $m \in \mathbb{Z}$. Moreover, $|u_1'(x)|^2 = r'(x)^2 + r(x)^2 \psi'(x)^2$. If $m \neq 0$, then since $t \in (0, \pi)$, we have $|t + 2\pi m| > t$ (for $m \ge 1$, $t + 2\pi m > 2\pi > t$; for $m \le -1$, $|t + 2\pi m| = 2\pi |m| - t \ge 2\pi - t > \pi > t$). Replacing $\psi$ by $\widetilde{\psi}(x) := \frac{t}{t + 2\pi m}\psi(x)$ would produce a trial function $r(x) e^{i\widetilde{\psi}(x)} \in H^1_t(0, L)$ of unit $L^2$-norm with strictly smaller energy (since $\int_0^L r^2 \psi'^2\,dx > 0$ by $\psi(L) - \psi(0) \neq 0$), contradicting the minimality of $u_1$. Hence $m = 0$ and $\psi(L) - \psi(0) = t$.

Now define the phase-rescaled trial function $w(x) := r(x) \exp(i (b/t) \psi(x))$ (compare [DELL18]). Since $r(L) = r(0)$ and $(b/t)(\psi(L) - \psi(0)) = b$, we have $w \in H^1_b(0, L)$ and $\|w\|_{L^2} = \|r\|_{L^2} = 1$. Because $b > t > 0$ gives $(b/t)^2 > 1$, and both $r'^2 \ge 0$ and $V r^2 \ge 0$ a.e., we estimate
$$\lambda_1(V; b) \le \int_0^L \left(r'^2 + \left(\frac{b}{t}\right)^2 r^2 \psi'^2 + V r^2\right) dx \le \left(\frac{b}{t}\right)^2 \int_0^L \left(r'^2 + r^2 \psi'^2 + V r^2\right) dx = \left(\frac{b}{t}\right)^2 \lambda_1(V; t).$$
Taking square roots yields $k_1(V; b) \le (b/t) k_1(V; t)$, i.e., $k_1(V; t)/t \ge k_1(V; b)/b$.

(3) Since $V \ge 0$ a.e., $q_{V,b}(u) \ge q_{0,b}(u)$ for all $u \in H^1_b(0, L)$, so min-max and Lemma \ref{lem:free} give $k_1(V; b) \ge k_1(0; b) = b / L$. $\square$

We also prove the shrinking-barrier convergence to the Dirichlet spectrum on $(0, L)$, which establishes sharpness of the constant $n^2$ for $\theta \in (b_n, \pi)$.

```{=latex}
\begin{lemma}[Barrier convergence to the Dirichlet limit]\label{lem:barrier}
```

Let $L > 0$ and $\theta \in (0, \pi)$. For $\delta \in (0, L/4)$ and $M > 0$, let $\chi_\delta \in C^\infty(\mathbb{R}/L\mathbb{Z})$ satisfy $0 \le \chi_\delta \le 1$, $\chi_\delta(x) = 0$ on $[\delta, L - \delta]$, and $\chi_\delta(x) = 1$ on $[0, \delta/2] \cup [L - \delta/2, L]$, and set $V_{M,\delta} := M \chi_\delta \ge 0$. Then for every $j \ge 1$,
$$\left(\frac{j\pi}{L - \delta}\right)^2 \le \liminf_{M \to \infty} \lambda_j(V_{M,\delta}; \theta) \le \limsup_{M \to \infty} \lambda_j(V_{M,\delta}; \theta) \le \left(\frac{j\pi}{L - 2\delta}\right)^2.$$
In particular, $\lim_{\delta \to 0^+} \lim_{M \to \infty} \lambda_n(V_{M,\delta}; \theta) / \lambda_1(V_{M,\delta}; \theta) = n^2$ for every $n \ge 1$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.barrier
label: PROVED
-->

*Proof of Lemma \ref{lem:barrier}.* Every function $u \in H^1_0(\delta, L - \delta)$ extended by $0$ to $(0, L)$ belongs to $H^1_\theta(0, L)$ and satisfies $V_{M,\delta} u \equiv 0$. By min-max, $\lambda_j(V_{M,\delta}; \theta) \le \lambda_j^{\mathrm{Dir}}(\delta, L - \delta) = (j\pi / (L - 2\delta))^2$ uniformly in $M > 0$, proving the upper bound.

For the lower bound, fix $\delta \in (0, L/4)$ and let $u_{r,M} \in H^1_\theta(0, L)$ ($r = 1, \dots, n$) be $L^2$-orthonormal eigenfunctions of $H_{V_{M,\delta}, \theta}$ for $\lambda_r(V_{M,\delta}; \theta)$. Because
$$\int_0^L |u_{r,M}'|^2\,dx + M \int_{[0, \delta/2] \cup [L - \delta/2, L]} |u_{r,M}|^2\,dx \le \lambda_r(V_{M,\delta}; \theta) \le \left(\frac{r\pi}{L - 2\delta}\right)^2,$$
the family $\{u_{r,M}\}_{M \ge 1}$ is bounded in $H^1(0, L)$. Along any sequence $M_\ell \to \infty$ realizing $\liminf_{M \to \infty} \lambda_j(V_{M,\delta}; \theta)$ for a fixed $j \in \{1, \dots, n\}$, extracting nested subsequences successively for $r = 1, \dots, j$ gives a common subsequence converging weakly in $H^1(0, L)$, strongly in $L^2(0, L)$ (by Rellich-Kondrachov compactness), and uniformly on $[0, L]$ (by the Arzelà-Ascoli theorem in one dimension) to limits $u_1, \dots, u_j \in H^1(0, L)$ that remain $L^2$-orthonormal. Since $\int_{[0,\delta/2]\cup[L-\delta/2,L]} |u_{r,M}|^2\,dx \le C/M \to 0$, each $u_r$ vanishes on $[0, \delta/2] \cup [L - \delta/2, L]$, so $u_r \in H^1_0(\delta/2, L - \delta/2)$. For any unit vector $c = (c_1, \dots, c_j) \in \mathbb{C}^j$, the combination $u^{(c)} := \sum_{r=1}^j c_r u_r \in H^1_0(\delta/2, L - \delta/2)$ has unit $L^2$-norm and, by weak lower semicontinuity along $u_M^{(c)} := \sum_{r=1}^j c_r u_{r,M}$, satisfies
$$\int_0^L |(u^{(c)})'|^2\,dx \le \liminf_{\ell \to \infty} \int_0^L |(u_{M_\ell}^{(c)})'|^2\,dx \le \liminf_{\ell \to \infty} \lambda_j(V_{M_\ell,\delta}; \theta).$$
Because $\{u_1, \dots, u_j\}$ are $L^2$-orthonormal, their span is $j$-dimensional, so min-max on $(\delta/2, L - \delta/2)$ (of length $L - \delta$) yields $\liminf_{M \to \infty} \lambda_j(V_{M,\delta}; \theta) \ge \lambda_j^{\mathrm{Dir}}(\delta/2, L - \delta/2) = (j\pi / (L - \delta))^2$. Since $M \mapsto \lambda_j(V_{M,\delta}; \theta)$ is nondecreasing in $M$ and bounded above, $\lim_{M \to \infty} \lambda_j(V_{M,\delta}; \theta)$ exists for every $j \ge 1$. Combining the $j = n$ and $j = 1$ bounds gives
$$n^2 \left(\frac{L - 2\delta}{L - \delta}\right)^2 \le \lim_{M \to \infty} \frac{\lambda_n(V_{M,\delta}; \theta)}{\lambda_1(V_{M,\delta}; \theta)} \le n^2 \left(\frac{L - \delta}{L - 2\delta}\right)^2,$$
which converges to $n^2$ as $\delta \to 0^+$. Choosing $M_k$ sufficiently large for $\delta_k = L / (4k + 4)$ gives the diagonal smooth sequence $V_k := V_{M_k, \delta_k} \in C^\infty(\mathbb{R}/L\mathbb{Z})$ whose eigenvalue ratio $\lambda_n(V_k; \theta)/\lambda_1(V_k; \theta)$ converges to $n^2$. $\square$

*Proof of Theorem \ref{thm:main}.* Let $n \ge 2$ be even and put $b := b_n = n\pi / (n + 1)$. We apply the abstract envelope lemma formalized in Lean 4 (`twist_envelope_lemma` in `FloquetTwist.Core`) to $f(\theta) := k_1(V; \theta)$ and $g(\theta) := k_n(V; \theta)$ on $(0, \pi)$, whose hypotheses hold by Lemmas \ref{lem:mono}, \ref{lem:prufer}, and \ref{lem:twist}.

*Case 1 ($\theta \in (b, \pi)$).* By Lemma \ref{lem:mono}(3) and Lemma \ref{lem:prufer}(3),
$$k_n(V; \theta) < k_n(V; b) \le n k_1(V; b) < n k_1(V; \theta),$$
so $\lambda_n(V; \theta) / \lambda_1(V; \theta) = (k_n(V; \theta) / k_1(V; \theta))^2 < n^2$ strictly for every $V \in L^\infty(0, L)$ with $V \ge 0$ a.e. Sharpness $\sup_{V \ge 0} \lambda_n / \lambda_1 = n^2$ follows from Lemma \ref{lem:barrier}.

*Case 2 ($\theta \in (0, b]$).* By Lemma \ref{lem:twist}(1) and Lemma \ref{lem:prufer}(3),
$$k_n(V; \theta) \le k_n(V; b) + \frac{b - \theta}{L} \le n k_1(V; b) + \frac{b - \theta}{L}.$$
  Since $1/L \le k_1(V; b) / b$ by Lemma \ref{lem:twist}(3) and $b - \theta \ge 0$, we obtain
  $$k_n(V; \theta) \le \left(n + \frac{b - \theta}{b}\right) k_1(V; b) = \frac{(n + 1)b - \theta}{b} k_1(V; b) = (n\pi - \theta) \frac{k_1(V; b)}{b},$$
  because $(n + 1)b = n\pi$. Applying Lemma \ref{lem:twist}(2) ($k_1(V; b)/b \le k_1(V; \theta)/\theta$ since $\theta \le b$) gives
  $$k_n(V; \theta) \le \frac{n\pi - \theta}{\theta} k_1(V; \theta), \qquad \text{so} \qquad \frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} \le \left(\frac{n\pi - \theta}{\theta}\right)^2.$$
  If $V$ is not almost everywhere zero, then $k_n(V; b) < n k_1(V; b)$ strictly by Lemma \ref{lem:prufer}(3), which makes the second inequality in the chain strict and hence gives
  $$\frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} < \left(\frac{n\pi - \theta}{\theta}\right)^2 \qquad \text{for all } \theta \in (0, b].$$
  Conversely, $V = 0$ attains $((n\pi - \theta)/\theta)^2$ by Lemma \ref{lem:free}. Finally, $((n\pi - \theta)/\theta)^2 \ge n^2$ if and only if $\theta \le b_n$. $\square$

*Proof of Theorem \ref{thm:odd}.* (1) Let $n = 2m + 1 \ge 3$ be odd and $\theta \in (0, \pi)$. By Lemma \ref{lem:free},
$$\frac{\lambda_n(0; \theta)}{\lambda_1(0; \theta)} = \left(\frac{(n - 1)\pi + \theta}{\theta}\right)^2.$$
Since $\theta < \pi$ and $n - 1 \ge 2 > 0$, we have $(n - 1)\pi + \theta > (n - 1)\theta + \theta = n\theta$, so $((n - 1)\pi + \theta)/\theta > n$. Moreover, for $\theta \in (\pi/2, \pi)$, $(n - 1)\pi + \theta - (n\pi - \theta) = 2\theta - \pi > 0$, so $((n - 1)\pi + \theta)/\theta > (n\pi - \theta)/\theta$. Squaring both positive inequalities establishes the failure claims of part (1) (formalized for $n = 3$ in Lean 4 as `FloquetTwist.odd_index_counterexample`). At $\theta = \pi/2$, $\mathrm{tr}\,M(\lambda; s) = 2\cos(\pi/2) = 0$ and $\det M(\lambda; s) = 1$, so Cayley-Hamilton gives $M(\lambda; s)^2 = -I_2$ for every eigenvalue $\lambda = \lambda_j(sV; \pi/2)$. Extending $V$ $L$-periodically to $[0, 2L]$, the shooting solution starting from $(0, 1)^T$ ends at $M(\lambda; s)^2(0, 1)^T = (0, -1)^T$, forcing $\phi_{k_j(s), s}(2L) \in \pi(2\mathbb{Z} + 1)$ for every $s \in [0, 1]$. By continuity in $s$ and Lemma \ref{lem:free} at $s = 0$ ($k_1(0) = \pi/(2L)$ and $k_n(0) = (2n - 1)\pi/(2L)$), we obtain $\phi_{k_1(V;\pi/2), 1}(2L) = \pi$ and $\phi_{k_n(V;\pi/2), 1}(2L) = (2n - 1)\pi$. Setting $q := 2n - 1 \ge 5$ and $\psi(x) := q \phi_{k_1, 1}(x)$ on $[0, 2L]$, the same integrating-factor comparison as in Lemma \ref{lem:prufer}(2)-(3) (using $|\sin(qt)| \le q|\sin t|$, strict for $\sin t \neq 0$, and Stampacchia's lemma on $\{\sin\phi_{k_1, 1} = 0\}$) yields $\phi_{q k_1, 1}(2L) \ge q\pi = \phi_{k_n, 1}(2L)$ with equality if and only if $V = 0$ a.e. Monotonicity of $k \mapsto \phi_{k, 1}(2L)$ gives $k_n(V; \pi/2) \le (2n - 1)k_1(V; \pi/2)$, i.e., $\lambda_n/\lambda_1 \le (2n - 1)^2$ with equality iff $V = 0$ a.e.

(2) Fix an even integer $n \ge 2$ and $V \in L^\infty(0, L)$ with $V \ge 0$ a.e. Under Lemma \ref{lem:mono}(1), the quadratic form $\widetilde{q}_{V,\theta}$ converges continuously (and in norm-resolvent sense) to the anti-periodic form $\widetilde{q}_{V,\pi}$ as $\theta \to \pi^-$. Hence $\lambda_j(V; \theta) \to \lambda_j(V; \pi)$ for every $j \ge 1$ (including $j = 1, n$). Passing to the limit $\theta \to \pi^-$ in Theorem \ref{thm:main} (for $\theta \in (b_n, \pi)$) yields $\lambda_n(V; \pi)/\lambda_1(V; \pi) \le n^2$. Conversely, applying Lemma \ref{lem:barrier} at $\theta = \pi - \epsilon$ and letting $\epsilon \to 0^+$ shows $\lim_{\theta \to \pi^-} \sup_{V \ge 0} \lambda_n(V; \theta)/\lambda_1(V; \theta) = n^2$. Finally, as $\theta \to 0^+$, Theorem \ref{thm:main} gives
$$\sup_{V \ge 0} \frac{\lambda_n(V; \theta)}{\lambda_1(V; \theta)} = \left(\frac{n\pi - \theta}{\theta}\right)^2 = \left(\frac{n\pi}{\theta}\right)^2 \left(1 - \frac{\theta}{n\pi}\right)^2 = \left(\frac{n\pi}{\theta}\right)^2 (1 + o(1)).$$
This completes the proof. $\square$

# Lean 4 formalization and numerical verification {#sec.numerics}

The algebraic, trigonometric, matrix-cover, and real-analytic core of Theorems \ref{thm:main} and \ref{thm:odd} is formalized in Lean 4 (`v4.36.0`) on Mathlib in the module `FloquetTwist.Core` (`lean/FloquetTwist/Core.lean`), paired with a compact 65-line statement-only interface (`lean/Challenge.lean`) verified against the compiled library by exact statement-signature matching and `lake env leanchecker` (see `results/lean_build.txt`). Table \ref{tab:lean} summarizes the seven audited Lean declarations, each depending strictly on the standard axioms `[propext, Classical.choice, Quot.sound]` with zero `sorry` and zero `native_decide`.

: Audited Lean 4 declarations in `FloquetTwist.Core` and `lean/Challenge.lean` (all verified with `leanchecker` and standard axioms only). \label{tab:lean}

| Declaration | Paper role | Mathematical content formalized |
|:--|:--|:--|
| `sin_abs_mul_le` | Lemma \ref{lem:prufer}(3) | Integer sine domination $\|\sin(nt)\| \le n\|\sin t\|$ for all $n \in \mathbb{N}, t \in \mathbb{R}$ |
| `sin_abs_mul_lt` | Lemma \ref{lem:prufer}(3) | Strictness $\|\sin(nt)\| < n\|\sin t\|$ for $n \ge 2$ when $\sin t \neq 0$ |
| `prufer_subsolution_ineq` | Lemma \ref{lem:prufer}(3) | Pointwise Prüfer ODE subsolution drift comparison for $V \ge 0, k > 0, n \ge 1$ |
| `sl2_cover_identity_two` | Lemma \ref{lem:sl2} ($n=2$) | Explicit $n=2$ identity $M^3 = I$ via $M^2 + M + I = 0$ ($\det M = 1$, $\mathrm{tr}\,M = -1$) |
| `sl2_cover_identity` | Lemma \ref{lem:sl2} (all even $n$) | Chebyshev recurrence proving $M^{n+1} = I$ for even $n \ge 2$ at $\mathrm{tr} M = 2\cos b_n$ |
| `twist_envelope_lemma` | Theorem \ref{thm:main} | Real-analysis envelope, strictness above $b_n$, and strictness below $b_n$ under strictness at $b_n$ |
| `odd_index_counterexample` | Theorem \ref{thm:odd}(1) | Free $n = 3$ violation above $9$ on $(0, \pi)$ and above $((3\pi-\theta)/\theta)^2$ on $(\pi/2, \pi)$ |

Independently of the formal proof, the pure-Python suite in `code/` (`verify.py` and `boundary_scan.py`, using only NumPy and `mpmath`, with zero SciPy dependencies) tests Theorems \ref{thm:main} and \ref{thm:odd} across smooth asymmetric, discontinuous step, two-step, Cantor-type, and random trigonometric potentials on $[0, L]$ ($L = 2.0$ and $L = 3.5$), using Fourier spectral diagonalization ($161$ modes on a $1024$-point grid for the main sweep, $201$ modes for the rational cover, and $361$ modes on a $2048$-point grid for the $C^1$ cubic-Hermite barrier $s^2(3-2s)$) alongside fourth-order Runge-Kutta monodromy and Prüfer integration. Table \ref{tab:numerics} reports the rational-cover, Prüfer, barrier, and boundary-scan results archived in `results/`.

: Numerical verification summary for `L = 2.0` (`results/verify.txt` and `results/boundary_scan.txt`), covering the non-symmetric smooth trigonometric potential $V_{\mathrm{trig}}(x) = 3.8 + 1.4\sin(\pi x) + 0.9\cos(\pi x) + 1.1\cos(2\pi x) + 0.6\sin(3\pi x)$ and $C^1$ cubic-Hermite barrier $V_{M,\delta}$ at $\theta_* = (b_n + \pi)/2$. \label{tab:numerics}

| Even $n$ | $b_n$ | $\|M(\lambda_1)^{n+1} - I\|$ | $\phi_{nk_1}(NL)/\pi$ | $k_n(b_n)/k_1(b_n)$ | Barrier ratio$/n^2$ |
|---:|---:|---:|---:|---:|---:|
| $2$ | $2.094395$ | $< 10^{-9}$ | $7.359734$ | $1.341369$ | $0.9997$ |
| $4$ | $2.513274$ | $< 10^{-9}$ | $27.802606$ | $2.410825$ | $0.9997$ |
| $6$ | $2.692794$ | $< 10^{-9}$ | $60.110743$ | $3.658810$ | $0.9996$ |

The 50-digit `mpmath` check confirms $\|M^{n+1} - I\|_{\max} \le 2.78 \times 10^{-49}$ across $n \in \{2, 4, 6, 8, 10\}$. Across all $11$ test potentials (including discontinuous steps and random trigonometric polynomials) and both lengths $L \in \{2.0, 3.5\}$, zero violations of Theorem \ref{thm:main} occur, $V = 0$ saturates $((n\pi - \theta)/\theta)^2$ on $(0, b_n]$ to relative error $3.95 \times 10^{-16}$, and every nontrivial $V \ge 0$ remains strictly below the envelope (Figure \ref{fig:cloud}). Furthermore, the adversarial boundary scan (`results/boundary_scan.txt`) confirms that dropping $V \ge 0$ yields an immediate violation ($\lambda_2/\lambda_1 = 43.5677 > 4.6243$ for a negative square well of depth $-2.5$ at $\theta = b_2 - 0.1$) and dropping even parity gives $\lambda_3(0)/\lambda_1(0) = 12.3431 > 9$ at $\theta = 2.50$.

![Left: normalized ratios $(\lambda_n / \lambda_1) / n^2$ at $\theta = b_n$ for $n \in \{2, 4, 6\}$ across seven asymmetric smooth and discontinuous potentials $V \ge 0$, all lying strictly below the $V = 0$ exact bound $1.0$. Right: convergence of $(\lambda_n / \lambda_1) / n^2$ toward the Dirichlet ceiling $1.0$ at $\theta = (b_n + \pi)/2$ along a shrinking $C^1$ cubic-Hermite barrier sequence $(\delta, M)$ from $(0.20, 200)$ to $(0.05, 10^4)$, reaching $0.9997$ ($n=2,4$) and $0.9996$ ($n=6$).\label{fig:cloud}](figures/fig3_barrier_convergence_and_cloud.png){width=96%}

<!-- audio-description
Figure 3 has two panels. The left panel shows grouped bar charts of (lambda_n / lambda_1) / n^2 at theta = b_n for n = 2 (blue), n = 4 (green), and n = 6 (vermilion) across seven asymmetric and discontinuous nonnegative potentials: asymmetric bump, skew trigonometric, double well, quadratic ramp, single step, two-step, and Cantor-type steps. Every bar sits strictly below the dashed horizontal line at 1.0, ranging from about 0.30 to 0.83. The right panel plots (lambda_n / lambda_1) / n^2 at theta = (b_n + pi)/2 across five barrier steps from (delta, M) = (0.20, 200) to (0.05, 10000); all three curves (n = 2, 4, 6) climb monotonically toward the dashed Dirichlet ceiling 1.0, reaching 0.9997, 0.9997, and 0.9996.
-->

Together, the left and right panels of Figure \ref{fig:cloud} confirm that asymmetric and discontinuous nonnegative potentials stay strictly below the crossover bound at $b_n$, whereas pinching the circle with taller, narrower barriers drives the ratio steadily toward the Dirichlet ceiling $n^2$.

# Concluding remarks {#sec.concluding}

Theorem \ref{thm:main} settles the sharp upper envelope $\sup_{V \ge 0} \lambda_n(V; \theta) / \lambda_1(V; \theta)$ on $(0, \pi)$ for every even index $n \ge 2$ and every bounded nonnegative potential without symmetry assumptions, showing that the $V = 0$ curve and the Dirichlet barrier limit meet cleanly at $b_n = n\pi / (n + 1)$. Three boundaries define the scope of these results: odd indices $n \ge 3$ violate the formula already at $V = 0$ (Theorem \ref{thm:odd}), sign-indefinite potentials violate the envelope because $\lambda_1$ can drop arbitrarily close to zero, and higher-dimensional magnetic torus or waveguide analogs lie outside the one-dimensional Prüfer comparison framework used here.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/floquet-twist-schrodinger-even-eigenvalue-ratio-envelope (DOI: 10.5281/zenodo.25822372).

The Lean 4 formalization (`lean/FloquetTwist.lean`, `lean/FloquetTwist/Core.lean`, `lean/AxiomsCheck.lean`, and `lean/Challenge.lean`), the Python verification suite (`code/verify.py`, `code/boundary_scan.py`, and `code/run_all.py`), the figure generators (`figures/make_figures.py` and `intro/figures/make_figures.py`), and the archived outputs (`results/verify.txt`, `results/boundary_scan.txt`, `results/lean_build.txt`, and `results/SHA256SUMS`) accompany this manuscript.

To replay the Python suite and Lean 4 checks locally (with Lean v4.36.0 and Python 3 with `numpy`, `mpmath`, and `matplotlib`):
```bash
(cd lean && lake build && lake env lean AxiomsCheck.lean \
  && lake env leanchecker FloquetTwist.Core)
OMP_NUM_THREADS=1 python3 -B code/run_all.py
```

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose Dirichlet Sturm-Liouville eigenvalue ratio theorem in *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials* [AB89], together with the magnetic-ring phase rescaling analysis of Jean Dolbeault, Maria J. Esteban, Ari Laptev, and Michael Loss in *Magnetic rings* [DELL18], is the starting point of the Floquet-twisted ratio envelope proved here.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean 4 formalization, figures, literature search, refereeing and drafting.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh and R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[AB93]** M. S. Ashbaugh and R. D. Benguria, *Eigenvalue ratios for Sturm-Liouville operators*, J. Differential Equations **103** (1993), no. 1, 205-219, doi:10.1006/jdeq.1993.1047.
- **[DELL18]** J. Dolbeault, M. J. Esteban, A. Laptev, and M. Loss, *Magnetic rings*, J. Math. Phys. **59** (2018), no. 5, 051504, doi:10.1063/1.5022121, arXiv:1801.03810.
- **[Eas73]** M. S. P. Eastham, *The Spectral Theory of Periodic Differential Equations*, Scottish Academic Press, Edinburgh, 1973.
- **[HK06]** M. Horváth and M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators with single-well potentials*, Proc. Amer. Math. Soc. **134** (2006), no. 5, 1425-1434, doi:10.1090/S0002-9939-05-08100-1.
- **[MW66]** W. Magnus and S. Winkler, *Hill's Equation*, Interscience Tracts in Pure and Applied Mathematics **20**, John Wiley & Sons, New York, 1966.
- **[PT87]** J. Pöschel and E. Trubowitz, *Inverse Spectral Theory*, Pure and Applied Mathematics **130**, Academic Press, Boston, 1987.
- **[RS78]** M. Reed and B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press, New York, 1978.
