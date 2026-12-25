---
name: research/spine_potential/pointwise_slack/segments
desc: |
  A uniform finite-segment supplier, its complete consumer, and the limits of quantitative confinement.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/pointwise_slack/segments

[[research/spine_potential/pointwise_slack/_index|Path model and sketch]]

## Source-independent supplier and complete consumer

This page treats the unprofiled stronger supplier U at its exact scope.
Its single-cycle repetition consequence and the separate one-source
profile alternative are in the
[[research/spine_potential/pointwise_slack/profiles|supplier scope analysis]].
The alternative cannot reuse a profile-dependent constant at changing
segment sources and does not inherit this geometric consumer.

Use the path notation on the owner page, and put a=log2(3),
theta=a-1, rho=.049, delta=.01 and eps=.02. All logs are base two.
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
asks for k0 and B0 independent of the source and length such that
every finite floor segment with D_i,K_i>=k0 satisfies

```text
Nseg-log m_start-sum_seg log C_i
  <= delta*(Nseg+log m_end)+eps*Nseg+B0.             (U)
```

This statement is open. Its consumer chooses h=k0 in the target,
whose cutoff is existential. It does not infer D_i tending to infinity
from K_i tending to infinity. Start at a fixed nonzero clock b_0,
and choose successive indices minimally with b_(t+1)>=lambda*b_t,
where b_t=B_(j_t). At a completed endpoint b_r=N,

```text
sum_(t<r)b_t <= N/(lambda-1),
sum_(1<=t<=r)b_t <= lambda*N/(lambda-1), r=O(log N).
```

Arbitrary overshoots do not affect these geometric bounds. Sum U,
retaining the source of every segment and the ending bank of every
segment. The floors give

```text
rho*(N-b_0) <= (delta+eps)*(N-b_0)
  +sum_(t<r)log m_(j_t)+delta*sum_(1<=t<=r)log m_(j_t)+r*B0.
```

The single original envelope bounds the coefficient of N on the
right by delta+eps+theta*(1+delta*lambda)/(lambda-1). For lambda=60,
the integer comparison 3^306<2^485 gives theta<179/306. Subtracting
the resulting rational upper bound from rho gives
28313/9027000>0. This proves U implies the target exclusion. Indeed
this stronger supplier would exclude infinite envelope paths even
with clocks bounded above, provided every D,K is at least k0.

The source-dependent constant B_(M,c) in
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|the
original supplier T]] cannot be summed on new segment sources without
a separate uniform bound. Thus restricting T to segments does not
establish U.

## Cutoff obstruction

The counterexample refuting
[[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|L8844]]
is the source-one loop D=41,K=65,C=420491770248316829. It
satisfies the individual floor, and its repetitions have unbounded
excess over U before B0. Therefore k0<=41 is impossible. The
seven-edge floor cycle through bank one in
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0) makes every k0<=99 impossible in the same way. The clocks of
both repetitions are bounded, so neither refutes the target, and
neither refutes the existential large-cutoff U.

Finite greedy searches with bounded D ranges do not decide the
existential statement. A positive finite excess does not refute an
unknown additive B0, and failure to extend a greedy word does not
exclude other paths.

## Conditional quantitative arithmetic interface

This section specializes the statement of the published
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse--Ferretti
Theorem 3.1]] and its
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|definitions]].
The source's long proof is not rederived here. The discussion is
conditional on that published theorem, confers no source verification,
and supplies no dimension-uniform premise.

Let d=n+1, g=gcd(x_0,...,x_n), v=x/g, H=max v_i and
psi=Lambda+d log g. Use coordinate forms at infinity and three,
and the d prefix sums at two. Their local matrices have determinant
one; the union has at most 2d-1 rational forms of coefficient height
one. Unique valuation minima and the exact bank equations give

```text
product_(places 2,3,infinity; forms)|L(v)|_place
  = M*product C_i/(2^N*g^d)=2^(-psi).
```

Each local form value divided by the local max norm is at most one.
Their product is 2^(-psi)H^(-d). A failure of U with B0>=0 gives
psi>delta log H. When H>1 write the 3d nonnegative exponents of
these local ratios to base H as z_i. Then sum z_i>d+delta.
Round down on the grid q=delta/(6d). The rounded sum exceeds
d+delta/2, so it contains a nonnegative integer subvector summing to

```text
T=(d+delta/2)/q=600d^2+3d.
```

There are at most binomial(T+3d-1,3d-1) such exponent systems.
Each fixes a simultaneous system with total exponent -d-.005.
Conditional on the source theorem, above H>d^(200d) its subspace
count may be multiplied by this grid count. The forms, determinants
and rational field satisfy the stated source hypotheses.

Below that height the elementary bound is

```text
Lambda<=psi<=N<=log H+log d<=(200d+1)log d.
```

Here M/g and all C_i/g are positive integers, g divides m_n, and
2^N<=X/g<=dH. These bounds neither control the last exceptional
solution nor give eps*N in the slow-clock regime. K_i tending to
infinity does not force N/d to dominate log d. In the large-height
regime a count of exceptional spaces does not bound their normals
or their solution heights. Changing dimension at each prefix does
not produce one fixed covering list.

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 (tier 1, conditional on the published theorem) takes this specialization further at each fixed dimension]].
It counts the exponent profiles by their bounded variation, which makes
the number of covering spaces single-exponential in the dimension, and
it uses that number alone: windows at separated heights whose hop
lengths increase are linearly independent, so each space holds few of
them. It gives no bound for normals or solution heights, and none that
is uniform in the dimension.
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0) uses the same count of profiles for the fast crossings of a factor 16 in bit height]],
on windows that may contain shallow runs and long stretches of even
steps.

## Remaining link and controls

The uniform supplier remains open at the exceptional solutions and
their dimension dependence. The
[[research/spine_potential/pointwise_slack/relations|relation flag]]
retains ordinary integer kernels but shows why a global shortest
relation does not grow with later clocks. The
[[research/spine_potential/pointwise_slack/blocks|shared block map]]
pays boundaries explicitly but leaves a new arithmetic conversion
unproved. Neither result completes U.

Native minus changes the positivity of the affine sum. Native five
changes a, the unit prime, and the floor furnished by its dynamics.
The displayed positive margin for three cannot be transported while
leaving those hypotheses unchanged. All finite controls are ordinary
generalized integer paths, not asserted actual Collatz orbits.
