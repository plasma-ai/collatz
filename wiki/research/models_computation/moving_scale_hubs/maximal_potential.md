---
name: research/models_computation/moving_scale_hubs/maximal_potential
title: "Complete maximal potential and pooled credit"
desc: "An optimal scalar bank, exact source identities, and the open complete-cut estimate with its correctly quantified record consequences."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Complete maximal potential and pooled credit

***

The target remains boundedness of every positive ordinary integer orbit.
The [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|scalar-credit identity]]
replaces repeated positive variation by a complete maximum; it does not bound
that maximum. All retained arguments have author-recorded standing.

## Whole-target sketch

Use \(T(n)=n/2\) on even integers and \((3n+1)/2\) on odd integers.
For \(R=2^k,H=R^3\), let \(N(R,H)\) count distinct sources \(1\le n<R\)
that eventually reach \([H,\infty)\). The
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|complete-climber consumer]]
has the following chain.

1. One hypothetical unbounded ordinary orbit contains a fixed fertile odd
   point \(w\). It reaches every finite height; the same root is used at
   every scale.
2. The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|uniform boxed floor]]
   gives \(N(R,H)\ge c_wR^{21/32}\) for all finite \(H\), once
   \(R\ge128w\), with \(c_w=2^{-46-21/32}w^{-21/32}\).
3. The [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|adaptive arithmetic-cell schedule]]
   carries each original source to its first upper exit or first visit to
   its internal cycle minimum. It retains frozen exit potential and kills
   cycle sources. All extracted cells contract, the first-block potential
   satisfies \(Q_1<R^{5/4}\), and the complete low residual costs at most
   \(2R^{27/20}\).
4. The complete maximum
   \(A(R)=\max_{j\ge1}(Q_j-Q_1)_+\) obeys
   \(R^{3/4}N(R,R^3)\le Q_1+A(R)\) and
   \(A(R)\le D_{\rm hi}(R)+2R^{27/20}\).
5. **[GAP]** Prove [[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|the complete maximal estimate]]
   \(A(R)=o(R^{45/32})\) on cofinal dyadic scales.
   This would contradict step 2. The stronger eventual
   \(A=O(R^{11/8})\) would give \(N=O(R^{5/8})\) and \(M(n)=O(n^{63})\).
   Neither upper bound is proved or refuted. The original
   [[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|residual supplier]]
   remains open as a sufficient alternative.

The scalar bank deposits a cell's net saving, pools all past savings, and
charges only what that bank cannot pay. It allows transfers between sources
and uses same-stage savings before charges, with no future borrowing. Its
minimal unpaid total is exactly \(A\). Conservation reads
\(D_{\rm net}=Q_{\rm final}-Q_1+\mathit{Unused}\) for zero initial
credit. This necessary identity is not an impossibility proof for a new
arithmetic upper estimate. An unbounded orbit also need not form one
synchronous packet at a stage: other tails and different source clocks remain.

## Actual original integers through a merger

At \(R=32768\), choose the smallest remaining original source identifiers
whenever a cell extracts part of a packet. The stage-2 residual at 175
then consists exactly of 23558, 23563 and 23595. All follow
\(175,263,395,593,890,445,668,334\).

At stage 3 the total mass at 334 is 76. The selected cells, as
\((a,M,b,\text{common weight})\), are

\[
(325,3,4,1),\ (325,3,3,1),\ (307,9,2,7),\
(325,9,2,5),\ (331,3,1,9),\ (334,3,1,37).
\]

They remove 60 units and leave 16. All three named sources remain in this
residual and reach 319 after eight steps, with negative quarter-power change.
Each is followed through its entire later schedule to its cycle stop. A
different permissible identity assignment can send zero through three of
these sources into the residual; the aggregate counts 76,60,16 are invariant.
Fractional proportional labels are not literal subsets of original integers.

The [[research/models_computation/moving_scale_hubs/evidence/_index|complete finite evidence]]
certifies \(A=0\) for the real quarter potential at ternary-plus
\(k=5,8,10,12,15\) and ternary-minus \(k=10\). At \(k=5\) the
aggregate positive variation is nonzero, so the scalar maximum removes a
genuinely different charge. The quinary \(k=10\) control, using no ternary
cells, has 855 finite upper exits and 168 cycle stops. None of these finite
observations supplies an asymptotic estimate.

## Quantifiers and the qualified larger floor

[[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|The record-transfer theorem]]
preserves the scale quantifier when there is a fixed power gap:
\(N(R,R^\kappa)\le CR^\rho\), \(0\le\rho<21/32\), gives record
exponent \(\kappa(21/32)/(21/32-\rho)\). Cofinal hypotheses give cofinal
record scales; eventual hypotheses give eventual bounds. Conversely, existence
of a polynomial record bound yields zero complete counts at a sufficiently
larger height exponent, with the same quantifier. This does not give a
diagonal bound for \(E(a)\).

A critical cofinal little-o bound only gives a record cutoff tending to
infinity; the displayed transfer can make that cutoff logarithmic in \(R\).
It supplies no particular polynomial record rate.

There is a distinct qualified consumer. The
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|published fixed-root predecessor floor]]
has statement-checked, proof-not-verified standing and an unspecified
root-dependent threshold. If this interface is accepted as a premise, one
fixed fertile root \(w\) on an unbounded orbit has at least
\((R/2)^{21/25}\) predecessors below \(R/2\) eventually. They all count
as climbers, even if they had earlier high excursions. Thus the cofinal
bound \(A=o(R^{159/100})\) would suffice. It does not require a uniform
threshold over moving roots, and supplies no such uniform record result.

For this qualified variant, all live potential at values at most
\(R^{9/4}\) is bounded by \(R^{25/16}=o(R^{159/100})\). The exact
remaining statistic is the stage maximum of potential at larger live
values plus all frozen exit potential. Its upper bound is still open.
No unrefereed linear predecessor floor is used.

## Next arithmetic obligation

At a first stage exceeding a proposed potential level, estimate the total
weight of the actual histories reaching that cut. Their lengths differ and
their suffixes are not independent. Cell coverage alone does not give the
needed estimate. The [[research/models_computation/moving_scale_hubs/peak_recursion|native peak majorant]]
retains joint entry and already paid peak information, but has its own
unpaid ceiling transfer. An independent alternative is the
[[research/models_computation/moving_scale_hubs/spatial_escape|complete spatial escape-mask identity]],
which retains the literal odd-image residue progression. Both upper suppliers
remain open, with no strictly weaker keystone classification claimed.
