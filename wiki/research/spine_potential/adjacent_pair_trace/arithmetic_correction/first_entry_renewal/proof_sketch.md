---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/proof_sketch
desc: "A complete conditional no-divergence sketch, with the surviving fixed-source boundary and the exact open supplier marked."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/proof_sketch

***

## Target, input, and actual integer source

Use \(T(n)=n/2\) at even \(n\) and \((3n+1)/2\) at odd \(n\).
Write \(x_s=T^s(n)\), \(A_s=3^{O_s}/2^s\), and
\(L_s(n)=x_s/A_s\). A hypothetical divergent orbit has distinct positive
integer states. The
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|finite-prefix bound L6000 controls its reciprocal carry]]:
with \(K=8/(1-2^{-1/40})\), \(B=e^{K/3}\),
\(n\leq L_s(n)\leq Bn\). Thus \(L(n)=\lim L_s(n)<\infty\).
This is a consumed author-recorded premise, not an independently verified
input or an assertion for the five-multiplier map.

Let \(\mathcal D\) be the class of positive sources whose trajectories
eventually merge with this orbit. Since \(y\leq L(y)\), its minimum
completion is attained in a finite source interval. Choose \(n\) attaining
that minimum when using the clock normalization below. For \(y\in\mathcal D\),
put \(\Theta(y)=L(n)/L(y)\); then
\(L(n)/(By)\leq\Theta(y)\leq L(n)/y\).

The
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|attained inverse-clock calculus L6008 normalizes a minimum-completion backbone]]
gives \(\kappa(x_s)=A_s\geq1\). Indeed every ancestor's clock to
\(x_s\) is \(A_sL(n)/L(y)\leq A_s\), with equality for \(n\).
The empty word supplies the inequality \(A_s\geq1\). This minimization
is not needed by the trace or moment equivalences below.

## Exact renewal and its remaining mass

For each edge, let \(B_s\) be the sources entering the backbone for the
first time through its other predecessor \(z_s\). A noncyclic endpoint
has disjoint backbone, root, and side parts. The stopped identity and its
boundary terms are
[[theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_index|proved in L7550]]. Every summand is one positive integer
with its actual first entrance and full inverse conductor.

The
[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|fresh-side budget L6009 bounds the largest clock in each side basin]]:

```text
beta_s = max_(y in B_s) Theta(y),
#{s: beta_s >= epsilon} <= 32 (L/epsilon)^(999/1000),
sum_s beta_s^(1999/2000) <= 63968 L^(1999/2000).
```

For harmonic source weight \(a(y)=1/y\), the actual side mass is
\(F_s=\Theta(z_s)G_1(z_s)=\beta_sG_1(z_s)/\kappa(z_s)\).
The multiplicity factor cannot be removed. The all-depth normalized mass
has the positive limit
\(C_\mathcal D=\sum_{y\in\mathcal D}\Theta(y)/y\geq1/n\).
It is summable, so the empty-word source does not force fresh arrivals.
Fixed discount tends to zero, while discount \(e^{-t/N}\) leaves
\(e^{-t}C_\mathcal D\). These three limits keep unequal arrival times
of the same original source distinct.

[GAP 1, unknown] A lower count or mass of actual new entrances that
contradicts L6009's upper head budget is not supplied. The corrected
far-entrance test in [failed closures](failed_closures.md) does not prove
or refute such a supplier. Generic predecessor density counts inherited
sources and is insufficient by itself.

## Keeping a synchronous pair instead

For an odd source \(n\), its distinct positive partner \(b=3n+1\)
has \(T(b)=T(n)\). At every equal later time their clocks are
\(A_M\) and \(A_M/3\). Thus the square off-diagonal
\(R_M=S_M^2-D_M\) satisfies \(R_M(x_M)\geq2A_M^2/3\).
[[theory/models_computation/pair_trace/L7554_synchronous_moment_consumer/_index|L7554 proves this retained-pair consumer]].
At record height \(X=x_M\), L6000 gives
\(M+1<8X^{39/40}\). Therefore the open bound

```text
(Q) sum_(ceil(X/2)<=x<=X) R_M(x) <= C X(M+1),
    X>=2, 1<=M, M+1<=8X^(39/40), with one absolute C,
```

would contradict divergence. It also implies maximum orbit height at
most \((12CB^2)^{40}n^{80}\) after enlarging \(C\) to at least 1.
That uniform polynomial conclusion is stronger than the qualitative
objective; no converse is known here.

[[theory/models_computation/pair_trace/L7551_coupled_square_transport/_index|L7551 proves the exact critical square identity and coupled recursions]].
A complete ternary period gives \(E_{M+1}=E_M+C_M(3,1)/2\).
The positive-interval recursion retains the integer interval and all
congruence restrictions. This builds the transport identity, but neither
a complete-period average nor its nonnegative coefficients bound the
integer boundary at polynomial record times.

[GAP 2, unknown] A positive-interval bound (Q), or a sufficient bound on
its reachable coupled states with their full weights, remains unproved.
The naive pair closure and disjoint rectangle tiling are false; their
counterexamples do not refute (Q).

## Removing the quantitative burden

Keep the source weights \(1/y\) and define \(W_M,V_M,U_M\) as in
L7554. Its uniform source tails prove the exact equivalences

```text
no divergent positive orbit
  iff sup_M X^(-2) sum_(x in I_X) D_M(x) -> 0
  iff sup_(M>=1) X^(-2) sum_(x in I_X) U_M(x) -> 0,
I_X = {ceil(X/2),...,X}.
```

They remain equivalent with the record-time restriction. These qualitative
limits impose no stated polynomial rate. On a hypothetical divergent
backbone, only sources of phase \(d-j=0\) enter the synchronous sums.
Their limit retains \(n\) and \(3n+1\), with a positive off-diagonal
boundary at least \(2/[3n(3n+1)]\). L6009 does not assert its vanishing.

## The normalized trace and the final open link

[[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 retains each original source in a substochastic trace]]:
\(\mu_M(x)=D_M(x)/x^2\), \(H_M=\sum_x\mu_M(x)\). Its exact loss is

```text
H_M-H_(M+1) = sum_(u odd) mu_M(u) (6u+1)/(3u+1)^2.
```

Uniform source tails are at most \(1/Y\), and every finite endpoint set
has mass tending to zero. The exact boundary is
\(\lim H_M=\sum_{y\text{ divergent}}L(y)^{-2}\).
Thus a positive surviving boundary contains a fixed positive integer;
there is no remainder created solely by sources moving with the cutoff.

[GAP 3, equivalent to the target; unknown] Prove that for every
\(\epsilon>0\) there exists \(X\) such that
\(\sup_M\sum_{x>X}\mu_M(x)<\epsilon\), starting from the single
measure \(\mu_0(y)=1/y^2\). Together with local vanishing this would
force \(H_M\to0\), hence no divergence. Conversely no divergence
implies this tightness, so it is not a weaker keystone.

Strict positive loss is not a proof of absorption: a divergent source
would have positive loss product \([y/L(y)]^2\). A general operator-norm
contraction is false, witnessed by mass at \(2^M\), but that moving-source
witness does not refute decay from the fixed initial measure.

## Post-mortem and possible new input

Exact renewal removes the double counting but leaves inherited mass.
The local dual repairs have actual noncyclic counterfamilies; discount
has the wrong limiting order; the coupled recursion leaves an integer
sampling problem; the geometric tiling fails at depth four; and aggregate
flux has a computable but noncoercive loss. The qualitative reformulation
removes an unnecessary quantitative burden without reducing the hard
arithmetic problem.

No concrete candidate estimate or potential survives these tests here.
A new arithmetic estimate for fixed positive sources is needed. One
possible tool question is a weighted potential on reachable affine pairs
with their moving integer intervals. Its first tests must keep successful
singletons, the overlapping sources 19 and 56 at endpoint 11, and the
persistent phase-zero pair. These tests are already reproduced in the
shared evidence. They specify a boundary a successor must pay; they are
not a construction of a potential or a proof that every such method fails.
