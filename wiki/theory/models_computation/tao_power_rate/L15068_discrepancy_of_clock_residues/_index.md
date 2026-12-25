---
name: theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues
desc: |
  A lattice criterion decides when the two clocks modulo
  a varying quotient become uniform. Periodization gives
  the error even when uniformity fails.
tags: []
sources: []
id: L15068
statement: |
  In L15067 let Lambda be any finite index sublattice
  of Z^2. For both conventions, the law of (t,j) mod
  Lambda, with or without Y, approaches uniform times
  the observed mass (by site if kept) in first norm
  iff the shortest nonzero dual length after the
  scaling D_v below tends to infinity. In all cases
  the error is the discrepancy of the periodized
  densities up to o(1), uniformly in Lambda.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L14159, L15067]
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_proof|_proof]]: Spread over the original grid and group by cosets. The
phase law for a finite set is singular. The law of the
limiting overshoot has no real Fourier zeros.

***

**Both clocks may be reduced on a lattice that changes with
the cutoff.** The size of the discrepancy follows from the
density in the two scaled coordinates.

## Statement

Use the sampling laws, parameters, entry site $Y$, clocks
$(t,j)$ and densities $f_y$ of [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]].
Let $\Lambda\subseteq\mathbb Z^2$ be any finite index
sublattice and $G=\mathbb Z^2/\Lambda$. Put
$$
 D_v(n,h)=(n/\sqrt v,n-\theta h),\quad
 L=D_v\Lambda,\quad
 \ell=\min_{(r,s)\in\Lambda^*\setminus\{0\}}
     \sqrt{v(r+s/\theta)^2+s^2/\theta^2}.
$$
The dual uses the ordinary dot product. On a fundamental
domain $E$ of $L$ write
$$
 D_L(f)=\int_E\left|\sum_{a\in L}f(w+a)-\frac{\int f}{|E|}\right|dw.
$$
Set $p=\sum_y p_y$. Uniformly in $\Lambda$,
$$
 \sum_y\sum_{g\in G}\left|\Pr(Y=y,(t,j)\bmod\Lambda=g)-p_y/|G|\right|
     =\sum_y p_y D_L(f_y)+o(1),
$$
$$
 \sum_{g\in G}\left|\Pr(t<\infty,(t,j)\bmod\Lambda=g)-p/|G|\right|
     =D_L\left(\sum_y p_y f_y\right)+o(1).
$$
In the growing interval the first right side simplifies
to $D_L(\varphi_c\otimes q)+o(1)$. Each expression tends
to zero exactly when $\ell\to\infty$.

## Standing

[[../library/freund_2026_delayed_parity/clocks|Freund]]
gives the criterion including the growing threshold and
the fixed finite case. The formula uses the local law with
labels to estimate the discrepancy. For the closed support use
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]. The entrance law is from
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]].

## How to verify

See `clock_discrepancy` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
For the necessity direction discard the site before taking
absolute values.

## Roadmap

Uniformity passes to the subprobability after continuing
from the site. Conditioning costs the reciprocal of the
retained mass. For a varying subset the converse can fail.
