---
name: theory/g0_cycles/L2840_cyclic_residue_phase_identity
desc: "A linear cyclic-residue weight is exactly the full return lift and preserves the unresolved M divisibility."
tags: []
sources: []
id: L2840
statement: |
  Let w=(w_0,...,w_(n-1)) be positive, K=sum(w),
  Delta=2^K-3^n>0, d positive odd and L=2^(K+1). Let r_i
  be the least positive odd itinerary residue of the i-th rotation
  of w modulo L, with cyclic indices. Then
  k_i=(2^w_i*r_(i+1)-3*r_i-d)/L is integral. Put
  c_i=3^(n-1-i)*2^(sum_(j<i)w_j) and W=sum_i c_i*k_i.
  Then Delta*r_0=d*rho(w)+L*W. For x*=d*rho(w)/Delta and
  p*=(x*-r_0)/L one has W=-Delta*p*. If n=2t,K=2a,
  D=2^a-3^t,M=2^a+3^t, and the cut is oriented so that
  F=rho(e)+2^h*rho(f), then D divides dF if and only if
  2D divides R-r_0, where R is the canonical endpoint after w.
  In that case lambda=(R-r_0)/(2D) is integral,
  p*=lambda/M and W=-D*lambda. The formal source is a positive
  ordinary cycle if and only if M divides lambda.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2840_cyclic_residue_phase_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2840_cyclic_residue_phase_identity/_proof|_proof]]: A linear cyclic-residue weight is exactly the full return lift and preserves the unresolved M divisibility.

***

For a positive word $v$ of length $s$, set
$\rho(v)=\sum_{i=0}^{s-1}3^{s-1-i}2^{\sum_{j<i}v_j}$.
An itinerary residue prescribes positive odd iterates and exact valuations;
each length-$n$, total-$K$ word has one odd start class modulo $2^{K+1}$.

The cyclic carries $k_i$ differ from the inverse-insertion additions
$\gamma$. On an actual ordinary source $x_i=r_i+Lp_i$ they satisfy
$k_i=3p_i-2^{w_i}p_{i+1}$ with $p_i\ge0$. Their linear weighted sum
therefore tests the conductor; it has no proved nonzero or target
count consequence. The proof is self-contained, using the ordinary
residue convention of L2830.

[[theory/g0_cycles/L2843_even_even_zero_full_carries/_index|L2843 bounds the full candidate and forces every ordinary unit source to have zero full carries]].
In the even-even unit domain its source criterion is therefore exactly
$\lambda=0$. This case remains unexcluded; positive-degree weights
in these carries cannot supply a nonzero source term.

**Standing.** Complete author-recorded arithmetic proof, tier 0. The [proof](_proof.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated cyclic-residue lift identity is closed at author standing (tier 0; no independent review or Lean formalization). Excluding the zero-full-carry case $\lambda = 0$ in the even-even unit domain within [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
