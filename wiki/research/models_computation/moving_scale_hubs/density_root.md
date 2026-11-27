---
name: research/models_computation/moving_scale_hubs/density_root
title: "The density root and signed spatial blocks"
desc: "A persistent positive residue charge has linear canonical cost, giving a floor-free boundedness consumer; signed blocks retain local cancellation."
created: 2026-10-27T10:16:26Z
updated: 2026-10-27T11:32:01Z
---

# The density root and signed spatial blocks

***

The target is boundedness of every positive integer Collatz orbit. The
[[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|density-root consumer]]
gives the following complete conditional argument, at author-recorded standing.

1. A hypothetical unbounded set has a nonempty invariant ordinary-integer mask.
2. Its exact spatial recurrence forces a positive residue charge at some fixed
   auxiliary state. Otherwise optional stopping and the upper boundary bound
   make the entire mask empty.
3. The finite-height escape masks stabilize at that state. Two exact reciprocal
   barriers and finite accessibility from state 2 amplify its persistent charge
   to \(U_+(R-1,R^3)\ge c/R\) for all sufficiently large \(R\).
4. **[GAP]** Prove the
   [[theory/models_computation/moving_scale_hubs/L5978_critical_spatial_cost_bound/_index|cofinal upper bound \(U_+=o(1/R)\)]].
   It contradicts step 3 and would establish boundedness.

This consumer does not use the boxed or published predecessor floor. Those
remain inputs to the separate
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|complete-climber consumer]];
their density-complementarity threshold is not required by this positive-cost
argument. The stronger
[[theory/models_computation/moving_scale_hubs/L5976_positive_spatial_cost_bound/_index|exponent-43/32 spatial estimate]]
would also suffice. No upper estimate is supplied here, and no strict-weakness
or keystone classification follows.

## What lower-scale stopping actually costs

For the auxiliary chain, \(1/(x+1)\) is superharmonic and \(1/x\)
is subharmonic. If \(2Y\le x<H\), its probability of entering
\([Y,2Y)\) before reaching \(H\) is between
\(Y(1/x-1/H)\) and \(2Y/(x+1)\). Consequently the total canonical
coefficient of this first entry,

\[
W(x,Y,H)=g(x)\mathbb E_x
\left[\frac{\mathbf1_{\mathrm{lower\ exit}}}{g(X_\sigma)}\right],
\]

satisfies

\[
\frac{x+1}{2(2Y-1)}(1-x/H)
\le W(x,Y,H)\le\frac{2x}{Y+1}.
\]

Thus a constant upper boundary value \(F(2Y)\) incurs a multiplier of
order \(x/Y\), when \(H\ge2x\). This proves the obstruction to
that particular one-sided scalar induction. It does not forbid an estimate
using signed cancellation or additional arithmetic.

One must retain the entry weights. An estimate on the positive Green sum
does not, merely by this passage bound, imply a pointwise sign condition at
almost all states of every smaller scale. The invariant full mask also has
nonzero lower boundary; it is not an escape mask with killed low cycles.

## Retaining cancellation inside a spatial block

Fix a finite ceiling \(H\). Let \(P\) be the auxiliary kernel with
absorbing boundary, \(K\) its restriction to interior states, and
\(h(x)=F(x)/g(x)\). Its one-step signed reward is
\(r=h-Ph=\Delta(b)/(3g)\). For a positive integer \(m\), define

\[
r_m=h-P^m h=\sum_{i=0}^{m-1}K^i r,\qquad
U_{m,+}=\sum_{j\ge0}K^{mj}(r_m)_+.
\]

Boundary rewards are zero. The stopped chain has finite mean, so these
finite-state resolvents converge. With the same terminal term \(B_H\),

\[
h=B_H+U_{m,+}-U_{m,-},\qquad
0\le U_{m,+}\le U_{1,+}.
\]

For every positive integer \(k\),
\(U_{km,+}\le U_{m,+}\), since
\((\sum_{i<k}K^{mi}r_m)_+\le\sum_{i<k}K^{mi}(r_m)_+\).
This is a valid way to retain negative charges before taking a positive part.
It is not an independent law for an orbit or a renewed parity distribution.

The improvement has a limit: at fixed \(H\), put
\(v=h-B_H\). Then \(r_m=v-K^m v\) and \(K^m\to0\), so
\(U_{m,+}\to v_+\). Very long blocks recover the signed complete-count
criterion. That finite-ceiling limit cannot be exchanged with growing \(R\)
without a uniform estimate. A bound on the actual complete block cost remains
an arithmetic obligation; the block identity alone proves none.

Both signs use ordinary integer masks. Bounded cycles are killed by the
eventual-height condition once the ceiling exceeds their maxima. The
quinary quadratic coefficients fail to normalize, so no quinary conclusion
is imported from these identities.

The [[theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_index|fixed-block consumer]]
preserves the order-\(1/R\) obstruction for every fixed \(m\), with
an explicit phase-alignment argument. Its
[[research/models_computation/moving_scale_hubs/signed_cancellation|signed-exit continuation]]
groups actual forward mergers before charging and identifies a finite
cancellation-certificate formulation of the remaining upper problem.
The [[research/models_computation/moving_scale_hubs/predecessor_density|predecessor-density comparison]]
separately derives a size-order identity and preserves the distinction
between natural density, finite counts and the complete Green estimate.
