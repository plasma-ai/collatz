---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/discrepancy_content/defect_position
title: A fully qualifying defect-position test of surplus selection
desc: |
  Moving one defect through a retained sign prefix preserves an actual
  low-score jump and forces complexity surplus. The remaining integer
  quotient has dimension h+2; its height is the proposed deciding test.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A fully qualifying defect-position test of surplus selection

***

This is an author proof sketch by Plasma AI for the next integral
height link. It consumes the literal prefix, exact ranks and complete
signed-run certificate of
[[theory/g2_divergence/L803_actual_jump_height_separation/_index|L803]]
at author tier0. It does not change that claim or its evidence. The
height assertion below is OPEN; the qualification reduction is explicit.

## A sufficient height assertion with a source-level consumer

A stronger sufficient input than the universal residual needs is:

```text
For every actual eligible low-score r>=64 over p in{5,23}
with L_p(3r-1)>=6r/5-1, there is Q in ker_Z M_r with
H(Q)<=2^((9/2)r) and Q(1) nonzero modulo p.            (H)
```

L811 supplies unbounded such levels for each fixed aperiodic residual
source. Thus(H), if proved, would give the original-sign SM(a) input.
It is a proposed height assertion, not an inference from complexity.
An exact counterexample to(H) would reject this all-surplus-level
version while leaving a different fixed c<5 or an unbounded subset open.

## A whole qualifying family, without a collision census

Let a^0 be L803's literal prefix through3r, r=8191. Its actual
F_23 jump has N1=16380 and post-jump complexity8191. Its complete
signed-run certificate gives longest agreement47 and rational upper
score14630. Its integral G has constant1, degree r+1, G(1)=0,
height1 and [GF^0]_j=0 for r+2<=j<=3r.

For ANY integer0<=h<=floor(4r/5)=6552, put

```text
N=3r-h,
a^h_N=-a^0_N, a^h_j=a^0_j for j!=N,
delta=-2a^0_N in{-2,2}, F^h=F^0+delta X^N.            (1)
```

The original jump and its associated level r are unchanged because
N>=18021>16382. Hence the same M_r is full and untrapped over23
by the jump argument. The exact integer recurrence persists before N,
and its first failure is delta. Since N>=2r+2, the cross-polynomial
bound gives

```text
L_23(3r-1)>=N-1-r=2r-h-1>=6r/5-1.                  (2)
```

This also makes the whole sum-zero space nonprincipal by L811 once
the low score is established.

A signed comparison run changes at at most TWO of its positions:
the ones where either compared coordinate equals N. A new agreeing
run therefore splits, at those positions, into at most three old
agreeing runs, each of length at most47. Its length is at most143.
If it contains a changed position, its later start j=i+k satisfies
j>=N-142. Consequently its rational upper score is at most

```text
1750*143-231*(N-142)
 <=1750*143-231*(18021-142)<0.                       (3)
```

Every unchanged comparison retains its old score at most14630.
The old attainer(i,k,t,sigma)=(8,12,11,-1) is untouched. Thus the
COMPLETE rational upper score is exactly14630 for every h in the
stated family. In particular E_r<14630/250<r/10. This bounds
both signs, overlaps and the full boundary without assuming that a
local modification preserves a previous score.

## The exact integer interface to test

For Q=sum_(j=0)^(2r) q_j X^j, the literal matrix difference is

```text
M_r^h Q=M_r^0 Q+delta(0,...,0,q_0,...,q_h),           (4)
```

where the last h+1 rows carry q_0,...,q_h. This follows directly
from2r+1+i-k=N if and only if k=i-(r-h-1). Thus integrality
and the sum character must be retained in the full solution of(4).

The height-one family

```text
X^(h+1)G,...,X^(r-1)G
```

lies in ker_Z M_r^h, has r-h-1 independent members, and evaluates
to zero. The remaining rational quotient has EXACT dimension h+2,
because the whole kernel has dimension r+1. This is a quotient
dimension, not a statement that the displayed sublattice is saturated
or that its other integral classes have small lifts.

At h=0 this is the complete two-parameter quotient of L808. It
has a paid integral basis below2^(3r), although its entire short
sum-zero image fails. The first new cases h=1 and h=2 have three
and four quotient parameters. They test whether additional parameters
allow a paid escaping class or hide a large minimum. The precise
obligation is to control the FULL integer parameter lattice, its
same-prime sum character and reconstruction height. A poor chosen
basis, its determinant, or the failure of a sum-zero family does not
provide an all-witness lower bound.

This finite family is an exact test for(H), not a proof of(H) or of
unbounded height control. Each prefix can be extended separately by
the held bounded-score extension; those separate extensions cannot be
combined into a claim about unbounded levels of one fixed source.
