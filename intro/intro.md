---
title: "Twisting a quantum ring: sharp eigenvalue ratios for every even harmonic"
description: "A plain-language introduction to the paper: how threading a magnetic twist through a quantum ring creates a sharp phase transition between the empty ring and a pinched barrier for every even harmonic."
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
header_title: "Twisting a quantum ring"
---

**Abstract.** A quantum particle moving on a circular loop of wire threaded by a magnetic flux experiences a phase twist $\theta$ each time it completes a turn. Adding any repulsive potential hill $V \ge 0$ along the loop shifts all the vibration energies upward, raising the question of how large the ratio $\lambda_n / \lambda_1$ between the $n$-th energy level and the lowest energy can become. On a clamped straight segment, Mark Ashbaugh and Rafael Benguria proved in 1989 that this ratio never exceeds $n^2$. On a twisted ring, two competing extremes take turns: at small twist, the empty ring ($V = 0$) makes $\lambda_n / \lambda_1$ huge, while at larger twist, an intense localized barrier pinches the ring into an effective straight segment with ratio $n^2$. This text explains a sharp envelope theorem proving that for every even index $n \ge 2$, the supremum of $\lambda_n / \lambda_1$ over all nonnegative potentials is $\max\{n^2, ((n\pi - \theta)/\theta)^2\}$ with an exact switch at $\theta = n\pi/(n+1)$, while every odd index $n \ge 3$ breaks this rule. It accompanies a research paper that contains the complete proofs.

**Keywords.** Quantum ring; Floquet boundary conditions; eigenvalue ratios; magnetic twist; Prüfer angle.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822372](https://doi.org/10.5281/zenodo.25822372). This text is licensed under CC BY 4.0.*

# The ring, the twist, and the clamped segment {#sec.ring}

Imagine a quantum particle confined to a circular ring of length $L$, or equivalently a vibrating loop whose wave picks up a phase factor $e^{i\theta}$ whenever it travels once around the circle:
$$u(L) = e^{i\theta} u(0), \qquad u'(L) = e^{i\theta} u'(0).$$
The angle $\theta \in (0, \pi)$ is called the Floquet twist; physically it represents a magnetic flux passing through the center of the loop without touching the wire itself. When $\theta$ is small, the wave is almost periodic, so the lowest state can spread out nearly uniformly and carry very little energy ($\lambda_1 \approx (\theta/L)^2$), while higher oscillations sit at full integer wavelengths around the loop.

When we add a repulsive potential $V(x) \ge 0$ along the loop, every energy level rises, but in different proportions. On a straight segment with clamped ends ($u(0) = u(L) = 0$), Mark Ashbaugh and Rafael Benguria proved in 1989 [AB89] that no nonnegative potential can raise the ratio $\lambda_n / \lambda_1$ above its flat-potential value $n^2$. On a twisted ring, however, the empty ring ($V = 0$) has ratio $((n\pi - \theta)/\theta)^2$ for even $n \ge 2$, which exceeds $n^2$ whenever $\theta < n\pi/(n+1)$ and drops below $n^2$ whenever $\theta > n\pi/(n+1)$. Conversely, placing a tall narrow barrier on a short arc pinches the wave away from that arc and forces the ring to behave like a clamped interval of length nearly $L$, pushing $\lambda_n / \lambda_1$ back up toward $n^2$.

# The sharp crossover at $b_n = n\pi/(n+1)$ {#sec.crossover}

The research paper proves that these two mechanisms form the exact upper envelope for every even harmonic $n \ge 2$ and every bounded nonnegative potential $V \ge 0$, without assuming any left-right symmetry on $V$.

![Ratio $\lambda_2 / \lambda_1$ on a circle of length $L = 2$ as a function of twist angle $\theta \in (0.5, \pi)$. Up to the crossover $\theta = 2\pi/3$ (light-blue region), the empty ring ($V = 0$) gives the sharp bound $((2\pi-\theta)/\theta)^2$ and every positive potential lies strictly lower. Beyond $2\pi/3$ (light-orange region), the empty ring drops below $4$, while a localized $C^1$ barrier ($M = 8000$) climbs right up to the Dirichlet ceiling $4$.\label{fig:intro}](figures/fig1_twist_envelope_intro.png){width=84%}

<!-- audio-description
Figure 1 plots lambda_2 / lambda_1 against the twist angle theta from 0.5 to pi for n = 2. A vertical dotted line at theta = 2 pi / 3 marks the crossover between the light-blue empty-ring regime on the left and the light-orange pinched-barrier regime on the right. The thick black envelope equals ((2 pi - theta)/theta)^2 on the left and stays flat at 4 on the right. An asymmetric ramp potential lies strictly below the envelope across the entire range, while a tall pinched barrier of height 8000 stays just beneath 4.
-->

Figure 1 illustrates this transition for $n = 2$. At $\theta = 0.5$, the empty ring starts near $133$, well above the asymmetric ramp potential (near $4.2$) and the pinched barrier (near $4$). As $\theta$ grows past $b_2 = 2\pi/3$, the empty ring curve falls below $4$, and the barrier curve becomes the tight ceiling. Note that for every bounded $V \ge 0$, the bound $n^2$ above $b_n$ is strictly never attained; it is only approached in the limit of infinitely tall, shrinking barriers.

# Three ingredients behind the proof {#sec.ingredients}

At first glance, comparing eigenvalues on a twisted ring looks much harder than on a clamped interval, because complex quasi-periodic waves have no zeros and cannot be broken into real nodal arcs directly. The proof bridges this gap in three steps:

1. **Unrolling to a rational cover.** Exactly at the crossover angle $b_n = n\pi / (n + 1)$, repeating the loop $n + 1$ times yields a $2 \times 2$ transfer matrix $M$ satisfying $M^{n+1} = I$. Because $M^{n+1}$ returns every state to itself, the $1$-st and $n$-th twisted eigenvalues on the single loop coincide with exact clamped (Dirichlet) eigenvalues on the $(n+1)$-fold interval, matching indices $n$ and $n^2$ continuously as the potential is turned on from $0$ to $V$.
2. **Comparing Prüfer angles.** On that $(n+1)$-fold interval, the trigonometric inequality $|\sin(nt)| \le n|\sin t|$ ensures that $n$ times the phase angle of the lower mode grows slower than the phase angle of a wave at $n$ times the frequency, locking $k_n(V; b_n) \le n k_1(V; b_n)$ strictly whenever $V$ is nontrivial.
3. **Splitting left and right of $b_n$.** Above $b_n$, the ground frequency increases with $\theta$ while every even frequency decreases, making $\lambda_n / \lambda_1 < n^2$ immediate. Below $b_n$, a gauge shift bounds how fast $k_n$ can rise as $\theta$ drops, while rescaling the phase of the nodeless ground state (a method familiar from magnetic rings [DELL18]) keeps $k_1(\theta)/\theta$ bounded from below, closing the entire interval $(0, b_n]$.

Together with the empty-ring spectrum through the crossover and the shrinking-barrier limit above it, these three steps establish the sharp even-index envelope unconditionally for all twists $0 < \theta < \pi$ without symmetry assumptions on the potential.

# Why odd harmonics break the rule {#sec.odd}

One might expect the same envelope to hold for every integer $n \ge 2$, but odd indices $n = 2m + 1 \ge 3$ violate it systematically. In the empty ring ($V = 0$), the eigenvalues alternate between modes rotating with the twist and modes rotating against it. Even harmonics belong to the downward-moving branch $k_n = (n\pi - \theta)/L$, which shrinks as $\theta$ increases toward $\pi$. Odd harmonics belong to the upward-moving branch $k_n = ((n-1)\pi + \theta)/L$, so at $V = 0$ the ratio $\lambda_3(0)/\lambda_1(0) = ((2\pi + \theta)/\theta)^2$ already exceeds $9$ on all of $(0, \pi)$ and exceeds $((3\pi - \theta)/\theta)^2$ on $(\pi/2, \pi)$.

# Scope {#sec.scope}

The theorem covers one-dimensional Floquet-twisted Schrödinger operators with any real bounded nonnegative periodic potential and any even index $n \ge 2$. Odd indices, sign-indefinite potentials (where a negative well can pull $\lambda_1$ toward zero and make $\lambda_n / \lambda_1$ arbitrarily large), and higher-dimensional magnetic domains lie outside its scope.

# How the work is verified {#sec.verify}

Every theorem and lemma is proved analytically in the accompanying research paper. Seven core algebraic, trigonometric, matrix-cover, and real-analytic lemmas are formalized in Lean 4 on Mathlib (`lean/`) with zero `sorry` and standard axioms only, checked by `lake env leanchecker` and exact statement-signature matching. Pure-Python scripts (`code/`) check the $50$-digit matrix-cover identity, Prüfer angle comparison, asymmetric and discontinuous test potentials, boundary hypotheses, and shrinking-barrier convergence.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose Dirichlet Sturm-Liouville eigenvalue ratio theorem in *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials* [AB89], together with the magnetic-ring phase rescaling analysis of Jean Dolbeault, Maria J. Esteban, Ari Laptev, and Michael Loss in *Magnetic rings* [DELL18], led us to the Floquet-twisted ratio envelope on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Sharp Even-Index Eigenvalue Ratio Envelope for Floquet-Twisted One-Dimensional Schrödinger Operators with Nonnegative Potentials*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full statements, proofs, Lean 4 formalization, verification scripts, and figures.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh and R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[DELL18]** J. Dolbeault, M. J. Esteban, A. Laptev, and M. Loss, *Magnetic rings*, J. Math. Phys. **59** (2018), no. 5, 051504, doi:10.1063/1.5022121, arXiv:1801.03810.
- **[HK06]** M. Horváth and M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators with single-well potentials*, Proc. Amer. Math. Soc. **134** (2006), no. 5, 1425-1434, doi:10.1090/S0002-9939-05-08100-1.
