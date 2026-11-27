---
name: research/spine_potential/fixed_source_phase_discrepancy/phase_corrector
desc: "Exact selected-source phase and quadratic identities preserve the singleton boundary; a general source-dependent energy bound remains open."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# research/spine_potential/fixed_source_phase_discrepancy/phase_corrector

***

The source conventions are those of
[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_index|L7500's homogeneous split]].
For $N=2^k$ let $I_N=(N,2N]$, $t=k+2$, $H>t$, and
$J=\lfloor(H-t)/4\rfloor$. Put $\tau_m=\min\{u\ge1:T^u(m)<m\}$.
For $\tau_m>t$, let $q_m$ be $t$ plus the first
$1\le j\le J$ with $x_{t+j}\le x_t$, or $t+J$ if none exists.
For $J=0$ use $q_m=t$.
Define $\sigma_m$ by the first coefficient dip and select

$$
R^*=\{m\in I_N:\tau_m>t,\ \tau_m>q_m,\ \sigma_m>q_m\}.
$$

For coefficient state $(o,u)$, $P^0_l(o,u)$ is the probability that
$l$ fair continuation letters stay above the absolute boundary
$3^{o+o_j}\ge2^{u+j}$, including the initial state.
Write

$$
C_N(H)=\#\{m\in I_N:\sigma_m>H\},\qquad
\mu_0(H)=\sum_{m\in R^*}P^0_{H-q_m}(o_{q_m},q_m).
$$

L7500's comparison with the reference in
[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000]]
gives exponential decay of $\mu_0$ for fixed $N$.

## Phase and Walsh identities

For each selected $m$, put

$$
\begin{aligned}
M_u&=1_{\sigma_m>u}P^0_{H-u}(o_u,u),\\
D_u&=P^0_{H-u-1}(o_u+1,u+1)-P^0_{H-u-1}(o_u,u+1),\\
d_u&=1_{\sigma_m>u}(\epsilon_u-\tfrac12)D_u,\qquad
\epsilon_u=1_{x_u\ {\rm odd}}.
\end{aligned}
$$

The fair recurrence gives $M_{u+1}-M_u=d_u$ on either actual branch.
This is a pathwise evaluation of a fair-tree martingale; it is not a
martingale under the deterministic actual-source measure. Since
$M_H=1_{\sigma_m>H}$,

$$
C_N(H)-\mu_0
=-\frac12\sum_{m\in R^*}\sum_{u=q_m}^{H-1}
 1_{\sigma_m>u}D_u
 \exp\!\left(\frac{2\pi i(3^{o_u}m+B_u)}{2^{u+1}}\right). \tag{1}
$$

Sources outside $R^*$ cannot survive through $H$: coefficient survival
implies actual survival on each prefix because the carry is positive.
Thus no omitted source contributes to the terminal count.

For the selected Walsh identity the cube has dimension $H-q_m$.
Its vertices are $m+2^{q_m}h\bmod2^H$. The mean of the survival
indicator on that cube is $M_{q_m}$ by the parity bijection, and the
original source is its zero vertex. At that vertex each Walsh character
equals one, so $f(0)-\widehat f(\varnothing)
=\sum_{S\ne\varnothing}\widehat f(S)$. This does not discard arithmetic:
it resides in the coefficients. The all-one vertex is congruent to
$m-2^{q_m}\pmod {2^H}$. Using the common earlier cut $t$ instead
requires adding the actual cut correction.

When source cylinders are singletons their endpoint terms persist.
The decomposition into $(1-M_q)$ from survivors and $-M_q$ from killed
sources shows that the total negative contribution is at most $\mu_0$.
It proves that a vanishing bound forces extinction, as in
[[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501]].
It does not prove that all cross-source or ordered norm arguments are
impossible.

## Energy and its exact correction

Let $E_N(H)=\sum_{m\in R^*}\sum_{u=q_m}^{H-1}d_u^2$.
For fixed $N$, either inequality

$$
E_N(H)\le K_N\mu_0(H)
\quad\text{or}\quad
E_N(H)\le K'_N\mu_0(H)^2 \tag{2}
$$

with a finite source-dependent constant for all $H>t$ is equivalent to
finite $\sigma_m$ for all original sources.
If a source survives forever, Cauchy--Schwarz in its telescope yields
$E_N(H)\ge(1-M_q)^2/(H-q_m)\ge(1-\mu_0)^2/H$ once $\mu_0<1$.
This contradicts either exponentially decaying right side in (2).

Conversely, if $S=\max_{m\in I_N}\sigma_m<\infty$, a live actual
prefix from $q_m$ is one fair prefix, so
$M_u\le2^{u-q_m}M_{q_m}$ and $|d_u|\le M_u$.
The finite geometric sum gives
$E_m\le4^S M_{q_m}^2$. Therefore
$E_N\le4^S\mu_0^2$. Since $M_q\le1$, it also gives
$E_N\le4^S\mu_0$. Zero reference mass forces every associated increment
to vanish. This proof supplies no constant without knowing extinction.

For $V(M)=M(1-M)$ the exact quadratic telescope is

$$
E_N(H)=\sum_{m\in R^*}M_q(1-M_q)+\Xi_N(H),\qquad
\Xi_N(H)=\sum_{m\in R^*}\sum_{u=q_m}^{H-1}(1-2M_u)d_u. \tag{3}
$$

The proposed sign $\Xi_N(H)\le0$ is
[[theory/models_computation/pair_trace/L7755_selected_quadratic_sign/_index|refuted by L7755's exact positive rational]]:

| $N,H$ | $C_N(H)$ | $\mu_0(H)$ | $\Xi_N(H)$, rounded |
| --- | --- | --- | --- |
| $16,22$ | 2 | $5199/8192$ | $-0.01121470$ |
| $16,55$ | 2 | $3035157975289/2^{46}$ | $0.67549545$ |
| $16,58$ | 1 | $42181813873511/2^{50}$ | $0.86350520$ |
| $16,100$ | 0 | $9782098292993210131552993/2^{91}$ | $0.02022907$ |

The retained evidence calculates exact fractions and checks the signs.
The ratios $E/\mu_0>16$ and $>24$ at horizons 55 and 58 refute a unit
constant, not an unspecified $K_{16}$. A positive correction even after
extinction also prevents identifying it with the terminal survivor count.
The remaining input in this formulation is an actual-source estimate on
the ordered phase correction in units of the killed fair mass.
