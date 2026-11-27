---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/phase_restrictions
desc: "Exact shadow phases and conditional fixed-ratio embeddings isolate the missing same-integer fractional restriction."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/phase_restrictions

For a hypothetical divergent positive integer source, L6000 gives
$Z=\lim\theta_n<\infty$ and $\lambda_n\to\infty$. Put
$e_n=\lambda_n(Z-\theta_n)$. Then exactly

$$
Z\lambda_n=x_n+e_n,\qquad
e_{n+1}=(3^{\epsilon_n}e_n-\epsilon_n)/2,\qquad
\{Z\lambda_n\}=\{e_n\},\qquad
e_n=\frac13\sum_{\substack{k\ge n\\x_k\ {\rm odd}}}
\frac{\lambda_n}{\lambda_k}.                                \tag{1}
$$

The fractional equality uses the ordinary integer $x_n$. At a finite horizon
$H$, replace $Z$ by $\theta_H$, stop the sum at $k<H$, and retain terminal
$e_{H,H}=0$. A bounded source has $\theta_H\to\infty$, so its finite version
is not an approximation to a finite limiting center.

Let $M_n=\min_{k\ge n}x_k$. L6000 applied to tail prefixes gives

$$
0\le e_n/x_n\le \exp\bigl((K/3)M_n^{-1/40}\bigr)-1\longrightarrow0,
\qquad K=\frac8{1-2^{-1/40}}.
$$

This relative estimate does not imply $e_n<1$ or confine its fractional part.
Even at a future-minimum time it permits error of order $x_n^{39/40}$.

A simple exclusion test is available. For $\xi>0$, let
$y_n=\xi3^{o_n}/2^n\to\infty$ with arbitrary increments
$o_{n+1}-o_n\in\{0,1\}$. Its fractional parts cannot eventually stay in
$[0,1/3)$. Indeed write $y_n=k_n+f_n$. If $k_n$ were odd, either next
multiplier would give fractional part at least $1/2$: multiplication by
$3/2$ cannot wrap because $f_n<1/3$. Hence $k_n$ is even and
$k_{n+1}=3^{\epsilon_n}k_n/2$. Repetition forces $2^L\mid k_n$ for every
$L$, so $k_n=0$, a contradiction. The endpoint is strict:
$(3/2)(1+1/3)=2$.

What is missing is a source-specific arithmetic condition forcing the actual
shadow into such a forbidden set. Formula (1), relative error, and singleton
support do not establish one. Finite-prefix confinement is already false:
at source 27 and $H=22$, fractional errors range above $0.94$; at $H=55$
one exceeds $0.96$. These are convergent finite samples and do not refute an
asymptotic assertion restricted to divergence.

For the changing all-odd source $m=2^H-1$,
$e_{n,H}=1-(2/3)^{H-n}$. Its first $H-10$ phases concentrate near 1.
This obstructs a translation-uniform escape time. The infinite formal shadow
$e_n=1$ has no positive integer all-odd realizer.
For the minus cycle 5,7,10 the exact shadow has $Z=0,e_n=-x_n$; it fails
the plus positivity and $\xi>0$ hypotheses.

The fixed-ratio generalized Z-number condition in Flatto, Lagarias and
Pollington, *Acta Arithmetica* 70 (1995), introduction equation (1.4), is
$0\le\{\xi(P/Q)^k\}<1/Q$ for every $k$.
[The publisher's source](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/70/2/108521/on-the-range-of-fractional-parts-p-q)
concerns a fixed ratio. No fixed-ratio spread theorem is used as a premise
for the variable product in (1).
[[theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_index|The elementary integer-part construction]]
does give precise implications: a band realizer for 9/8 or 2187/2048 yields
one divergent integer orbit in the respective two-block family, so L529
implies emptiness of both sets. No converse or implication to the original
Mahler 3/2 question is established. This is not an asserted survey of the
present literature status of those two particular ratios.

The first tests construct 40 and 80 blocks respectively, using both digits,
and verify the actual source residues and complete endpoint formulas.
Their finite initial congruence solutions change with length. The tested
interface is usable conditionally; it supplies neither an infinite band
realizer nor an unconditional exclusion.
