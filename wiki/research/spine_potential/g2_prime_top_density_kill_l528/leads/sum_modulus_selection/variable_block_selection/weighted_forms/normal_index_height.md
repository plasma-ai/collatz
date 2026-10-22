---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/normal_index_height
title: A saturated normal-index plane can exceed the forcing budget
desc: |
  One retained binary prefix has a degree-256 order plane whose exact
  saturated integer area prevents any independent pair from meeting
  the full two-row forcing height at that index. Selected unbounded
  levels and actual-realizer restrictions remain open.
tags: []
sources: []
created: 2026-10-20T22:16:24Z
updated: 2026-10-20T22:16:24Z
---

# A saturated normal-index plane can exceed the forcing budget

**Standing.** Author-recorded exact finite obstruction by Plasma AI.
The following test refutes an all-source, all-normal-index height bound
for the two-row construction in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|weighted-selection
sketch]]. It does not refute the selection statement at unbounded levels
or its restriction to actual positive integer realizers.

## The full coefficient plane and its integral saturation

At an index `s`, let `V_s` be the rational space of pairs `(P,Q)`
with both degrees at most `s` and `QF-P=O(X^(2s))`. Suppose two
such rows have determinant `c X^(2s)`, `c!=0`, and their matrix
of degree-`s` coefficients is nonsingular. They form a basis of
the whole order module over `Q[X]`: Cramer's rule has denominator
`c X^(2s)`, and each numerator vanishes through degree `2s-1`.
The nonsingular leading coefficient matrix then shows that a
combination of degree at most `s` has constant multipliers.
Thus these rows span exactly `V_s`, which has dimension two.
This also certifies a nonzero shifted Hankel determinant at `s`:
a vector in its kernel would give a nonzero order pair with both
degrees strictly below `s`, contrary to the leading coefficient matrix.

List all coefficients of `(P,Q)`, padding each polynomial through
degree `s`. Let `U,V` be the resulting integer vectors, with `U`
primitive. Choose an integer covector `a` with `a.U=1`, by Bezout,
and put

```text
g=gcd_i(V_i-(a.V)U_i),
W=(V-(a.V)U)/g.                                      (1)
```

Then `a.W=0` and `W` is primitive. If a rational combination
`alpha U+beta W` is integral, pairing with `a` shows `alpha`
is an integer. The primitivity of `W` then makes `beta` an
integer. Consequently `U,W` are an actual basis of the saturated
lattice `V_s intersect Z^(2s+2)`. Replacing `a.V` by its residue
modulo `g` only changes `W` by an integer multiple of `U`.
No integral basis is inferred from modular rank.

The positive integer

```text
D=(U.U)(W.W)-(U.W)^2                                 (2)
```

is the square of this lattice's area in its real coefficient
plane. Any independent integral rows in the plane have area at
least `sqrt(D)`, since their coefficient determinant relative to
`U,W` is a nonzero integer. If both have coefficient norm sum
at most `H`, their area is at most `H^2`. Necessarily `D<=H^4`.

## The retained exact obstruction

The literal 511-bit prefix in
[normal_plane_obstruction.json](evidence/assets/normal_plane_obstruction.json)
defines the coefficients through degree 511. At `s=256` it has
`S_s=143`. Exact polynomial row reduction gives two primitive
integer rows of degree 256 and order 512 with a nonzero monomial
determinant and nonsingular leading coefficient matrix. Their
norm sums have bit lengths 4549 and 4571. Formula (1) removes
an index of bit length 4337; the resulting square area has bit
length 9558. The exact integers, not just these sizes, are retained
in the asset and rederived by the evidence driver.

More decisively, exact integer comparison gives

```text
D * 729^(4s) > 2^[4(18s+S_s)],     s=256.             (3)
```

Therefore no two independent integral rows in this plane can
both have norm sum at most

```text
H_s=2^(18s+S_s)/729^s.                               (4)
```

This already exceeds the finite height allowed by the two-row
integer-forcing comparison after the fixed seed factor is paid.
It also excludes the more conservative proposed bound `2^(8s)`.
The failure survives every change of integer basis in this plane;
discarding common content or saturating it cannot fix this index.
The exact area argument is used only after constructing and
proving the integral saturation.

Every continuation of this prefix preserves the obstruction at
`s=256`. A literal positive finite cylinder representative exists
and is checked at all 1533 individual depths. It is not asserted
to continue as an infinite positive integer orbit. Appending an
interlaced event tail gives the finite-prefix class of
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|L776]],
so aperiodicity, mean depth two and the finite collision-excess
placement alone cannot make an all-index height assertion true.
This is not a counterexample on an asserted original-SM jump.

## Post-mortem and the remaining route

Primitive rational elimination can have substantially unnecessary
height: the saturation index here is large. Even the full integral
saturation, however, fails the available two-row height budget at
this index. An all-index estimate for the normal plane is therefore
the wrong universal target. A fixed finite witness does not rule
out unbounded favorable indices, and supplies no obstruction to
a theorem using the actual infinite-realizer hypotheses.

The larger degree-`2r`, order-`3r+1` kernel of
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777]]
has at least `r+1` rational dimensions and retains its proved
short-vector bound. The next selection attempt should use that
degree freedom and control an escaping integral combination,
or prove that actual realizers have unbounded favorable indices.
The missing implication is still that short order vectors cannot
all remain in the seed-evaluation hyperplane at every sufficiently
large level. A determinant of this small slice does not settle it.
