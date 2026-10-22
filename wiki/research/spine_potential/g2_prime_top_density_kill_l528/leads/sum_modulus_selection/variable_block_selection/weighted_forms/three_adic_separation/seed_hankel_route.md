---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/seed_hankel_route
title: Fixed-anchor Hankel forms and the remaining primitive height
desc: |
  Primitive seed-Hankel determinants supply unbounded nonvanishing and
  an exact scalar valuation. A real rank-one decomposition cannot force
  their vanishing by the proposed triangle bound, and a retained index
  defeats the all-index primitive norm estimate after all scalar content
  is removed. Eventual favorable-height alignment remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Fixed-anchor Hankel forms and the remaining primitive height

***

The target is exclusion of every literal positive 222/322 realization,
with its actual depths and one even shortcut step after each depth.
This is a fixed-anchor alternative to the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|bounded-span
separation route]]. It tries to exploit the realizer before selecting
a polynomial pair. No event-schedule restriction is made.

**Standing.** Author-recorded investigation by Plasma AI.
[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|L780 proves
the primitive integral forms, their valuation, and unbounded
nonvanishing]], at tier 0, using
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777's
literal seed and Hankel defect argument]]. The height needed to compose
these facts is not proved.

## A fixed-anchor proof route

Set `b_j=(2/3)^S_j`, x=512/729, and

```text
G(X)=[217F(X)-(217-128Z_0)]/(1-X/x),
g_j=[X^j]G=128b_j Z_j,
g_j=x^(-1)g_(j-1)+217b_j              (j>=1).        (1)
```

An actual positive source is aperiodic, so G is nonrational. Its
leading Hankel determinants H_s=det(g_(i+j)) are nonzero at unbounded
s, by L777. This is a held nonvanishing link, with the initial
anchor fixed throughout.

One possible proof would show that integer forcing instead makes H_s
zero at every sufficiently large s. Another would turn H_s into a
short primitive linear form in Z_0 and force those forms to vanish
at the unbounded nonzero indices. Both routes require an actual height
estimate. The following attempts locate their failure points.

## Real rank-one cancellation does not pay for the denominators

Purely in the real absolute value, put

```text
C=128Z_0+217 sum_(l>=1)x^l b_l,
h_j=217 sum_(l>=1)x^l b_(j+l).
```

Equation (1) gives `g_j=Cx^(-j)-h_j`, with
`0<h_j<=512b_(j+1)<=512`. Thus the Hankel matrix of g is
a rank-one matrix minus the Hankel matrix of h. Its determinant
expansion uses at most one column from the rank-one part.

Write `mu_s=min_pi sum_i S_(i+pi(i)+1)` and
`D=3^S_(2s-1)`. The latter is an intentionally common clearing
factor for this estimate. Expansion by permutations gives

```text
|det(h_(i+j))| <= s!512^s (2/3)^mu_s.
```

Bounding the cofactors of the rank-one correction in the same way,
or more loosely by b_j<=1, yields

```text
|H_s| <= s!512^s(2/3)^mu_s
       +C(s-1)!512^(s-1)(sum_(i=0..s-1)x^(-i))^2.   (2)
```

The literal first depths in (1) give
`v_2(g_j)=9+S_(j+1)`. Hence a nonzero integer D^s H_s has
absolute value at least `2^(9s+mu_s)`. The hoped-for comparison
would place D^s times the right side of (2) below this threshold.
It cannot do so: the first summand alone, after normalization, is

```text
D^s s!512^s(2/3)^mu_s /2^(9s+mu_s)
       =s!3^[s S_(2s-1)-mu_s] >=1.                  (3)
```

The exponent is nonnegative because each counted index is at most
2s-1. This is a mathematical failure test for the displayed estimate
at every s, not a failed finite search. The same powers of two that
actual realization supplies already occur in the real tail bound;
clearing the three-denominators leaves the deficit.

This defeats the triangle-bound route (2), not an exact cancellation
argument about H_s. Reopening requires a saving in the tail determinant
below its termwise bound, an additional arithmetic-content theorem, or
a different construction. Improving only the rank-one cofactor bound
does not repair (3).

## Primitive scalar forms retain all content losses

L780 replaces that real upper bound with an exact computation. Two
determinant-preserving difference operations leave only the upper-left
entry dependent on Z_0. Clearing the other entries gives an integer
matrix M_s(z) with

```text
det M_s(z)=alpha_s z+beta_s,
det M_s(Z_0)=512^(s-1)3^[s S_(2s-2)] H_s.            (4)
```

The complete entry formula is on the claim. Divide both integer
coefficients by `c_s=gcd(alpha_s,beta_s)>0`, whenever the determinant
is not identically zero. With

```text
L_s(z)=a_s z+b_s',        gcd(a_s,b_s')=1,
h_s=|a_s|+|b_s'|,
nu_s=18s-9+mu_s-v_2(c_s),                            (5)
```

L780 gives `v_2(L_s(Z_0))>=nu_s` when the value is nonzero.
The loss v_2(c_s) is essential. At unbounded s this value is nonzero
by (1) and L777, not by a determinant heuristic. In addition,
`|a_s|>1` or `a_s=0` rules out an integer zero immediately from
primitivity.

The proposed source-only sufficient estimate is
`nu_s-log_2(h_s)->infinity` through all nonzero coefficient pairs.
It would contradict `2^nu_s<=|L_s(Z_0)|<=max(1,Z_0)h_s` at the
unbounded nonzero indices. A favorable subsequence suffices only when
nonvanishing is proved on that same subsequence. This is a concrete
scalar height problem, not a consequence of primitivity.

## A failure after complete scalar content removal

Use the 511-bit source retained at
`../evidence/assets/normal_plane_obstruction.json`. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence/_index|exact
evidence]] constructs (4), computes c_s, and certifies mu_s by an
integer assignment with matching dual potentials. The selected values are

| s | mu_s | v_2(c_s) | nu_s | bit length of h_s |
| --- | --- | --- | --- | --- |
| 32 | 530 | 507 | 590 | 402 |
| 128 | 8912 | 8778 | 2429 | 2359 |
| 256 | 34444 | 34191 | 4852 | 6977 |

At all three indices |a_s|>1, so the forms are nonzero at every
integer anchor. The last row defeats the proposed all-index inequality
`h_s<2^nu_s` even after the full scalar gcd is removed. It does
not refute an unspecified eventual bound, a favorable subsequence,
or a restriction arising from an infinite positive realization.

For comparison, the s=32 row excludes anchors 1<=Z_0<=2^188 for
that one prescribed prefix of 63 macros: h_s<2^402, nonvanishing
holds, and `Z_0 h_s<2^590`. This is only a finite prescribed-prefix
certificate. The exact shortcut cylinder can also exclude small
anchors directly; no new global Collatz verification range follows.

There is no further universal odd scalar content to remove from this
primitive form using only that finite cylinder. Its positive anchors
run through `rho+2^E k` for all sufficiently large integers k. If an
integer D divides `a_s z+b_s'` for every such anchor, then D divides
both `a_s 2^E` and `a_s rho+b_s'`. An odd prime dividing D
would therefore divide both primitive coefficients, a contradiction.
Thus D is a power of two. Dividing by it lowers the valuation and
the logarithmic real height by exactly the same amount, so it cannot
improve the forcing margin. Extra information about an infinite
realizer could change the divisor premise; the finite cylinder alone
does not supply it.

The scalar-normalization attempt therefore stops at the actual
primitive height, with an explicit bad index and no unused common
factor. It is not repaired by another scalar normalization. A new
attempt needs relations between different indices, polynomial rather
than scalar combinations, or a proof that actual realizers force
favorable height at the nonzero indices. None is asserted here.

## Relation to the other candidate proof

The centered method proves height and leaves arithmetic separation in
a bounded span open. The seed-Hankel method proves unbounded arithmetic
nonvanishing and leaves primitive scalar height open. The facts do not
compose merely because they concern the same source. One must construct
an integral relation placing these forms inside a paid-for bounded span,
with every content and valuation loss, or prove the scalar estimate
directly.

The moving-tail consumer L779 offers an additional range of windows
and higher preceding-source precision. Its selection is still open,
and exact adjacent-tail transport only carries the same functional.
No candidate route here closes the uniform local exclusion. Their
distinct failed steps identify what a replacement construction must add.
