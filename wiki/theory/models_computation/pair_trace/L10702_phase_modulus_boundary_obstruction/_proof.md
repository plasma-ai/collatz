---
name: theory/models_computation/pair_trace/L10702_phase_modulus_boundary_obstruction/_proof
desc: "Large ternary resonances and reflected minus-map phases obstruct a supplier based only on Fourier magnitudes."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10702_phase_modulus_boundary_obstruction/_proof

***

This is an author-recorded proof of two limits on absolute phase estimates.
Use L10697's normalized canonical moment $M_n(k)$ and $p=c/(1+c)<4/7$.

First take $n=128$, $k=3^{80}<2^{128}$. A sector with $o\le79$ has
denominator $3^{o+1}$ dividing $k$, so its character equals one. The remaining
mass has real part at least minus itself. Hence

$$
\operatorname{Re}M_{128}(3^{80})
\ge2\Pr_p\{\operatorname{Bin}(128,p)\le79\}-1
\ge2\sum_{j=0}^{79}\binom{128}{j}\frac{4^j3^{128-j}}{7^{128}}-1
>\frac23.
$$

The last rational lower bound exceeds 0.7444305600. Monotonicity in $p$
follows by coupling each Bernoulli variable with the same uniform variable.
Thus small bounds for fixed frequencies cannot be made uniform through the
dyadic resolution window by this calculation. At physical cutoff $z=2$,
however, every resonant sector above has the exact mask $R_o=0$, since
$2\cdot3^{79}<2^{128}$. The signed mask, not a small moment, removes it.

Second, for shortcut $3x-1$ use canonical root $(1,3)$ and odd child
$(2^{-1}(3r-1)\bmod3q,3q)$. The map $(r,q)\mapsto(q-r,q)$ conjugates each
plus child from root $(2,3)$ to its minus counterpart. Both weights are
unchanged. The minus phase measure is the reflection $t\mapsto1-t$ of the
plus measure, and its Fourier moments are their complex conjugates.
Their absolute values, including the coalesced absolute bounds, agree.

The all-odd plus atom is at $1-1/q$, the minus atom at $1/q$, with
$q=3^{n+1}$ and common weight $a^n$. At fixed cutoff $z=2$ and $n\ge1$ the
plus atom is excluded and the minus atom included. The native minus cycle
$5,7,10$ independently gives the unbounded canonical-anchor density
$(9/8)^{5k/4}/7$ at anchor 7 and time $3k$. Thus absolute Fourier magnitudes
alone cannot supply a positive-boundary estimate that excludes minus cycles.
This does not prohibit using them together with a proved plus-specific
endpoint condition. L10697 supplies exact endpoint factors, not their
remaining all-depth bound.
