---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/cofactor_height
desc: The corrected three-logarithm comparison excludes only small reduced cofactors and leaves an oscillatory checkpoint regime.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/cofactor_height

***

## A conditional small-height exclusion

For the bridge 2^A*m'=3^B*m+c, all numbers m,m',c are positive
and m,m' are odd. Write g0=gcd(m,m'),
H=max(ln(max(m/g0,m'/g0)),0.16) and V=max(A,B,3).
The logarithms in this section are natural logarithms.
The nonzero form is

```text
Lambda = A*ln(2)-B*ln(3)+ln(m'/m)
       = ln(1+c/(3^B*m)) > 0.                         (1)
```

The published Corollary 2.3 of
[[../library/matveev_2000_linear_forms/_index|Matveev's linear-form theorem]]
is the external premise here. Use the degree-one form with numbers
2,3,m'/m, coefficient bound V, and heights ln(2),ln(3),H.
Its real three-log constant is at most 2^38; ln(2)ln(3)<1.
The following deliberately weaker bound suffices:

```text
ln(Lambda) > -2^38*H*(1+ln(V)).                        (2)
```

If m'=m, omit the zero third logarithm and use the two-log
constant at most 2^32. Since 2^32<2^38*0.16, (2) still follows.
No multiplicative independence of the three numbers is asserted.
The nonvanishing needed by the theorem follows from c>0 in (1).

For a gap of q odd and p even letters beginning with an even,
its carry satisfies c<3^q*2^p. To see this, track c/3^q.
An odd leaves this quotient unchanged. At the next even, with
j=q+p previous letters, the quotient increases by
2^j/3^q=(2/3)^q*2^p<=2^p, while the upper bound doubles.
The strict bound starts at the first even.

Using Lambda<c/(3^B*m), B=D+q and (2), every such bridge obeys

```text
2^38*H*(1+ln(V))
 > B*ln(3)+ln(m)-ln(c)
 > D*ln(3)-p*ln(2)+ln(m).                             (3)
```

For pairs with g=o(D), the checkpoint relation gives V=O(D),
and p<=g=o(D). Therefore (3) excludes H=o(D/log D).
It does not exclude reduced cofactor heights proportional to D,
large gaps, or a one-sided small cofactor with a large companion.

This overlaps the
[[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|retained three-log checkpoint interface]].
It is not a new whole-H1 supplier. The rational number m'/m
has height ln(max(m/g0,m'/g0)), not a product of two cofactor
logarithms. Cancelling a large common factor is unavailable for
the coprime c=1 ramp.

## Binary saturation is insufficient

An inequality A>=log_2(m)+O(1) permits m to be exponential in A.
It does not give H=o(D/log D). It does not even force a unique
representative of the binary pin unless the permitted ordinary
interval has width below 2^(A+1); an unspecified multiplicative
constant can permit several representatives.

Thus the proposed implication from binary saturation to the
contradiction (3) is unproved. A stronger occupied-height input is
needed. The exact pin and derivative tests are in
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/checkpoint_pins|the cofactor transport analysis]].

## The depth/clock partition has an oscillatory remainder

A positional word can have tending pd depths while the ratios
D/c along its pd anchors have liminf zero and positive limsup.
[[theory/g1_tower/L3922_oscillatory_positional_h1/_index|L3922]]
constructs one with runs of length j+3, except at powers-of-two
indices where the depth is max(j+3,floor(c_j/10)).
Its spike anchors and their following small anchors are both pd
eventually. Their depth/clock ratios tend respectively to 1/10
and zero. The homogeneous multiplier also tends to infinity.

This counterword refutes the purely positional partition into
uniformly macroscopic depths and D=o(c) at every pd anchor.
No ordinary positive integer realization is asserted. To discard
the oscillatory regime for actual H1 sources needs an arithmetic
input not supplied by this word or by the elementary mass bound.

## The uniformly macroscopic case is already excluded conditionally

Suppose successive selected pd anchors obey D_i>=epsilon*c_i
eventually, epsilon>0, and let e_i=c_i+D_i be their exits.
Since c_(i+1)>=e_i, one has
e_(i+1)>=(1+epsilon)*e_i. Fix an initial selected anchor and
let F_j sum the selected full depths after it.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]]
gives F_j>(2/5)(e_j-e_0), while disjointness gives
F_(j-k)<=e_(j-k)-e_0. Hence the last k depths sum to at least

```text
((2/5)-(1+epsilon)^(-k))*e_j+O(1).
```

Choose one fixed k for which this coefficient exceeds
p0=(log_2(3)-1)/log_2(3)<3/8<2/5.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
bounds the same fixed-k sum by (p0+o(1))*e_j, a contradiction.
These are the stated author-standing premises, including the
published input consumed by L1452.

Consequently liminf D_i/c_i=0 follows under those premises.
This is also a consequence of the cofinal short windows in L3598.
It does not imply D_i=o(c_i) at every selected anchor.
Neither this conditional deduction nor (3) closes the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|pointwise source-admission gap]].

The signed cycles lie outside the tending-depth hypothesis, and
the positive coefficient 5-3log_2(3) used in the elementary mass
argument becomes negative at multiplier five. No control cycle
or seed-seven zero is removed by a logarithmic comparison.
