---
name: theory/g0_cycles/L231_corner_both_signs_duty/_proof
desc: |
  Proof of L231 (composite C2): at the corner cell any hypothetical
  cycle word with m >= 2 blocks carries both signs -- all-upper
  squeezes every block's odd count to l_b >= q_43 by the
  best-approximation theorem (overflowing the odd budget at m >= 2),
  all-lower contradicts Lambda(q') > 0. Pinned CF facts only.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T20:46:08Z
---

# theory/g0_cycles/L231_corner_both_signs_duty/_proof

***

## Setting

The shortcut map C(n) = n/2 (n even), (3n + 1)/2 (n odd);
delta = log2(3). A hypothetical cycle at the corner cell
(K, A) = (q', p') = (205632218873398596256, 325919355854421968365)
with m >= 2 local minima decomposes into min-to-min blocks b = 1..m;
block b has l_b odd steps and c_b total steps (all positive), with

    Sum_b l_b = K = q',   Sum_b c_b = A = p',

and block form Lambda_b = c_b ln 2 - l_b ln 3, so that
Sum_b Lambda_b = A ln 2 - K ln 3 = Lambda(q'). (The block odd count
l_b is a per-block quantity, distinct from the cycle-level even-step
count L = p' - q' used elsewhere in this cluster.) A block is
*upper* when Lambda_b > 0 (equivalently 2^{c_b} > 3^{l_b}, i.e.
c_b/l_b > delta) and *lower* when Lambda_b < 0; Lambda_b = 0 is
impossible since delta is irrational.

**Pinned CF facts** (the only inputs; certified in `evidence/`):
q_42 = 127940101513462006853, q_43 = q', and
q_44 = 7736332199829210068325 are consecutive continued-fraction
convergent denominators of delta, with

    eps_42 = |q_42 delta - p_42| = 4.78315665e-21
           > 1/(q_42 + q_43)    = 2.99785e-21
           > eps_43 = ceil(q_43 delta) - q_43 delta = 1.28410754e-22,

each comparison a certified enclosure separation, and the standard
consistency window 1/eps_43 = 7.7875e21 in (q_42 + q_43, q_43 + q_44)
verified. Also Lambda(q') = eps_43 ln 2 > 0, certified (the enclosure
[8.900755224e-23, 8.900755225e-23] is strictly positive). No floor,
ceiling, ladder, or width input appears anywhere below.

## Best approximation

For every integer l with 1 <= l < q_43,

    ||l delta|| >= eps_42,

where ||.|| is the distance to the nearest integer. This is the
classical best-approximation property of convergent denominators: if
q_k, q_{k+1} are consecutive convergent denominators of an irrational
delta, every l with 1 <= l < q_{k+1} has ||l delta|| >= ||q_k delta||.
(Standard proof: with p the nearest integer to l delta, write
(l, p) = a (q_k, p_k) + b (q_{k+1}, p_{k+1}) with integers a, b,
the basis being unimodular. a = 0 gives l >= q_{k+1}, excluded;
b = 0 gives |l delta - p| = |a| ||q_k delta||. Otherwise
0 < l < q_{k+1} forces a and b of opposite signs, and
q_k delta - p_k and q_{k+1} delta - p_{k+1} also have opposite
signs, so the two contributions to l delta - p have the same sign
and |l delta - p| >= |a| ||q_k delta||. Either way
||l delta|| >= ||q_k delta||.)
Applied at k = 42: any l with 1 <= l < q_43 has
||l delta|| >= eps_42 > eps_43.

## The theorem

**Claim.** The blocks carry both signs: some block is upper and some
is lower.

*Proof.* Suppose all m blocks are upper: Lambda_b > 0 for every b.
Then each block's form is squeezed by the others' positivity:

    0 < Lambda_b = Lambda(q') - Sum_{b' != b} Lambda_{b'} < Lambda(q'),

so 0 < c_b - l_b delta <= Lambda(q')/ln 2 = eps_43, hence
||l_b delta|| <= eps_43 < eps_42. By best approximation, every
l_b >= q_43. With m >= 2 blocks, Sum_b l_b >= 2 q_43 > q_43 = K,
contradicting Sum_b l_b = K. So not every block is upper.

Not every block is lower either: if all Lambda_b < 0 then
Lambda(q') = Sum_b Lambda_b < 0, contradicting the certified
Lambda(q') > 0. Hence both signs occur. QED

## Standing remarks

The mechanism is generic -- an all-upper exclusion at an arbitrary
cell needs external inputs to pin the cell and its margin -- but this
corner instance is UNCONDITIONAL given the pinned CF facts, because at
the fixed cell (q', p') the margin Lambda(q') is an exactly computed
number: nothing about floors, ceilings, ladders, or width tests enters.
That is also why the corollary sharpens the residue target (the
statement any m = 92 attack must kill) without reducing any count:
all-upper words at the corner were self-contradictory to begin with,
so no otherwise-realizable word is removed -- the duty is a
statement-sharpening. The sign anchor (Delta = 2^A - 3^K > 0 for the
whole cycle) enters only through the block ledger, as the certified
fact Lambda(q') = Sum_b Lambda_b > 0 at the fixed cell, not as an
assumption about the cycle. On the 3n-1 twin the mirrored duty is
realized rather than contradicted -- the twin's sign anchor is
2^A < 3^K and its cycles exist -- so the mechanism consumes the sign
of Delta exactly as the twin duty requires.
