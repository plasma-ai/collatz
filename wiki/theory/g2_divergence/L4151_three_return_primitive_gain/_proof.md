---
name: theory/g2_divergence/L4151_three_return_primitive_gain/_proof
title: "Proof of primitive gain for three consecutive return types"
desc: "Three signed constant-letter windows have a large explicit odd divisor, so a negative raw three-window rate is not a primitive obstruction."
tags: []
sources: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:04:33Z
---

# Proof of primitive gain for three consecutive return types

***

Use the conventions of [[theory/g2_divergence/L4151_three_return_primitive_gain/_index|the exact statement]].

Write the m-fold deposits of a and b as R e_a and R e_b.
The first three starts have local prefix triples
`(1,1,0)`, `(U,V,R e_a)`, and
`(U^2,V^2,R(Ue_a+Ve_b))`.
Applying [[theory/g2_divergence/L4150_signed_return_certificates/_index|L4150's zero-column pullback]]
at the latest start gives the stated A,B and precision 3mL.

Since `A=(U-V)(8U-9V)` and U-V=R(P-Q), R divides A.
The displayed expression already shows R divides B. The sum
`R=sum_(r<m)P^(m-1-r)Q^r` is positive and odd.
Moreover U/V>17/8, so A'>0 and
`B'>e_a(8U-17V)>0`. Every positive-seed evaluation is nonzero.
As V<=U, the divided height is at most C U.

If a further common divisor is g=2^v h with h odd, its removal
changes the untruncated surplus by log_2 h:

```text
(3mL-v)-log_2((A'+B')/g)
  =3mL-log_2(A'+B')+log_2 h.
```

Replacing negative certified precision by zero only improves this
lower bound. Thus complete content never weakens the asserted rate.
Since O<=L and log_2 3<2, its coefficient 3L-log_2 P is positive.
A fixed additional prefix incurs the full pullback of L4150 and
only a constant additional loss; a growing prefix needs its own bound.

For the depth words 22D,2D2,D22, the swap identity gives weights
(9,-17,8), O=D+4 and L=D+7. At D=3,
`P/Q=2187/1024>17/8`, and this ratio increases with D.
At D=60, O=64 and L=67; `3^128>2^201` gives the negative raw
rate, while `3^64<2^201` gives a positive divided rate.
No claim that all signed placements have this factor R is made.

## Shallow anchors with deep interiors

Prepend the same depth word
`u=(2,4,7,12,21,36,60,101)` to each of 22D,2D2,D22 and take
D=169. The sum-zero weights preserve the deposit relation, and
the common parameters become O=416,L=427. At every block start
inside any of these letters, `3d-2s<=6`, where s is its offset.
This follows by direct substitution; the depths of u were chosen
successively as floor((2s+6)/3). During an odd run the expression
decreases, and at an even position the depth is zero.

Each letter begins at depth two, so arbitrary infinite formal
concatenations have these macro boundaries as shallow pd anchors.
The same construction with a longer initial staircase allows larger
interior depths. The retained finite positive realizers verify the
complete algebra and content. They do not prove global pd labels
for their unspecified actual futures or a common infinite integer seed.

## Controls and scope

Positive deposits and P/Q>17/8 are used in the nonvanishing proof.
Negative deposits on 3x-1 need a separate test. On 5x+1 the same
factorization applies with its own signed deposit relation and
parameters; a favorable raw base-three estimate is not transported.
This result refutes only the inference from a negative raw rate to
failure of primitive cancellation. It does not supply occurrences.
