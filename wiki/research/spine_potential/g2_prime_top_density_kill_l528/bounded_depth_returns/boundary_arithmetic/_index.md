---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic
title: Arithmetic at exact P5 past boundaries
desc: An exact rooted boundary family defeats fixed finite windows; runwise logarithmic bounds leave an explicit arbitrary-switch precision gap.
tags: []
sources: []
created: 2026-10-25T02:11:14Z
updated: 2026-10-26T05:59:18Z
---

# Arithmetic at exact P5 past boundaries

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence/_index|evidence/]]: Deterministic modular and literal checks, including the complete parameter cover through 10^19 required by the three-run corollary.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/finite_cover|finite_cover]]: Disjoint exact parameter cylinders and checked singleton exits cover all admissible a through 10^19, supplying the finite bridge in L1024.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/_index|general_boundaries/]]: An exact all-history reduction and simultaneous finite realization isolate the missing arithmetic estimate at the actual dyadic scale.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/separator_limits|separator_limits]]: Constant-word exclusions, marginal counts, explicit collision failures and surviving target height isolate the extra input needed for scale-dependent separation.

***

The whole target remains
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]:
no divergent orbit of one positive integer has a cofinal sequence
of present-dominated checkpoints of bounded depth. Its unrestricted
return argument is retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|bounded-depth returns]].
This page develops one arithmetic supplier inside its P5 alternative.
All new results have author standing; no independent review is claimed.

## The whole argument and the restricted consumer

Assume one positive integer has a divergent H2 orbit. With z=x+1,
an actual return, of arbitrary interior depths and gaps, satisfies
`2^L z'=3^O z+E`. Pulling every form to the same original integer
z_0 is essential. A nonzero integer `A z_0+B` divisible by 2^M
obeys `2^M<=z_0(|A|+|B|)`. Thus unbounded precision minus primitive
height, on the same nonzero forms, would give a contradiction.

The available forms and special-class suppliers are recorded in
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011]],
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020]]
and [[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|L1021]].
**Open:** align a sufficient height gain with nonvanishing on every
hypothetical fixed integer H2 orbit. Special formal-tape exclusions
are not coverage of that orbit.

For the P5 alternative let `D={z>=4:v_2(z) in {2,3}}`, and let
fut count complete depth blocks ending in D. Let past be the
maximum inverse odd count. Put

```text
b(z)=floor(log_2 z), L_b=b+1,
K_b=min{k:3^k>2^(b+1)}.
```

The full joint predicate is `fut(z)>=L_b` and `past(z)>=K_b`.
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016]]
provides the consumer: an infinite positive P5 orbit has joint
hits in every sufficiently large dyadic band. Cofinal empty full
joint bands, or a sublinear sum of their counts over bands, would
exclude that orbit.

The [exact inverse transitions](../joint_transitions.md) reduce
all-band joint emptiness to first-boundary hits. For a maximizing
predecessor u=g_d(z), put
`kappa=K_b(z)-K_b(u)`, which is zero or one. A first-boundary hit
has past surplus

```text
s=past(z)-K_b(z),  0<=s<d-kappa<=3.
```

Every full hit descends to such a full boundary hit. This is a
well-founded arithmetic reduction. It requires all possible
terminating boundary hits, including the finite base; cofinal
emptiness of boundary bands alone is not the required consumer.
The boundary is a subset of the past-surplus set, not the whole set.

## What the exact-root test establishes

[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
constructs

```text
a>=6, a=1 mod 5, k=3a+2,
Z_a=7(3^k-1)/22, R_a=(28*16^a-8)/11.
```

Whenever Z_a lies in D, its maximal inverse history is exactly
`3^a 2` from R_a, with past k and time 4a+3. It satisfies the
first-boundary inequality at its own band. Every prescribed finite
P5 future cylinder, including its terminal depth, occurs at
arbitrarily large parameters in this family. Exact finite futures
are unbounded even with this full root and boundary retained.

Consequently no bound on a fixed finite future window separates
all these states. The surviving family question is

```text
(Q)  fut(Z_a)<floor(log_2 Z_a)+1  for every admissible a.
```

The stronger `fut(Z_a)<4a` would suffice since Z_a>16^a.
Neither assertion is proved for all a with arbitrary switching.
The least parameter of a finite cylinder can remain unchanged as
that cylinder is refined; excluding eventual stabilization along
an infinite branch is an additional arithmetic obligation.

[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]]
repairs a direct logarithmic-form attempt by fixing its rational
target before each constant-depth run. It proves

```text
T_s+8 <=8[301(log(3a+3)+10)^2]^s
```

for every actual future prefix of s runs at the same a. A
[complete finite cover](finite_cover.md), combined with the
explicit large-parameter bound, shows that no prefix with at most
three runs reaches time 4a. It does not bound an arbitrary number
of switches. The direct completed-word application fails because
its target height already grows linearly with the future time;
[the separator analysis](separator_limits.md) makes that failure
and the marginal-counting failures precise.

## The remaining signed estimate

For prefix w of time T, odd count O and carry E, define

```text
c_d=3^d-2^(d+1), h_d=2^d,
alpha_(w,d)=1-22(c_d E+h_d 2^T)/(7c_d 3^O).
```

The runwise proof gives

```text
alpha_(w,2)-alpha_(w,3)=-(72/7)2^T/3^O,
alpha_(w d^m,d)=alpha_(w,d).
```

The target is constant during one run. At a switch, the old
evaluation has precision exactly T+3, and the next target cancels
its leading dyadic term. Its real height, however, pays the entire
preceding prefix. **Open:** bound the cumulative precision gain
relative to primitive height across an unbounded number of these
signed changes, using the same integer parameter throughout.

A concrete next test is to group two or more consecutive switches,
clear their full powers of three, and compute the resulting odd
content before estimating height. First compare all two-switch
words with the complementary-return cancellation mechanism of
L1020. A valid repair must improve the cumulative charge; merely
reapplying the one-run bound gives its already known product.
This is an unproved construction to test, not an assumed supplier.

## Scope, controls, and post-mortem

The family removes a simple-root obstruction but does not cover all
P5 boundary histories. Even a proof of (Q) needs a further coverage
argument for all such histories. Even an all-P5 exclusion needs a
separate theorem for arbitrary H2 excursions. A shallow pd
subsequence does not bound all intermediate depths or gaps; a
return can contract or skip dyadic bands, so the P5 occupancy
consumer cannot be imported unchanged.

The restricted whole-H2 supplier would be sufficient for L528;
its necessity and strict weakening are unproved. The unrestricted
certificate equivalence in
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014]]
is a different statement. Boundary exclusion is equivalent to
all-band joint emptiness, not known equivalent to P5 exclusion or
L528. No keystone classification is justified.

The fixed-window attempt failed at a precise stronger theorem:
actual root-sensitive boundary states realize every finite future.
The scale-dependent repair is outside that obstruction. The direct
two-log attempt then failed at its target height; freezing a target
before each run repairs that local defect. Repeated height charges
at switches are the remaining failure point. This leaves a named
first test rather than a reason to extrapolate a finite success.

For odd multiplier q and additive sign c, the coordinate
`z=(q-2)x+c` gives `2^L z'=q^O z+c E_q` and
`f_d(z)=(q^d z+c2^d)/2^(d+1)`. On the 3x-1 cycle through x=5,
the depth-two anchor z=4 is fixed and its linearizing form vanishes.
Strict growth, descent and nonvanishing fail there. For 5x+1 the
base is five and z lies in the lattice 1 modulo 3; the explicit
base-three family is not transported. These controls test the
actual claims and do not refute a divergence-only conclusion.

Every realized finite history is an ordinary positive integer
history. Density varies that integer; the runwise estimate fixes
one parameter. Neither is a density or compactness substitute for
the one fixed integer required by L528.
