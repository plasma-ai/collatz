---
name: theory/models_computation/moving_height_blocks/L9772_residual_credit_cover/_proof
desc: |
  An all-height three-edge credit cover reduces a sufficient convergence selector to explicit residue classes.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9772_residual_credit_cover/_proof

***

## Credit-one classification

By L9771 it suffices to consider E={x:x=5 modulo 12}. First
suppose r(x)=1. Its first valuation a is at least 2. If a>=3 is
odd, the endpoint has r>=1 and its Phi ratio is at most
(3x+1)^2/(4^a x^2)<1. If a>=4 is even, its ratio is
3(3x+1)^2/(4^a x^2)<1 for x>=5.

It remains to take a=2. After that edge the credit is zero. If the
second valuation b>=2, the second point z is at most (9x+7)/16,
and Phi(z)<=z^2. For x>=41,

\[
256x^2-3(9x+7)^2=13x^2-378x-147>0.
\]

The polynomial is positive at 41 and increasing thereafter. The only
r=1 members of E below 41 are 5 and 29; their first valuations
are 4 and 3, already handled.

If b=1 and the third valuation is 1, the third point is
(27x+29)/16 with credit two. Its payment follows for x>=41 from

\[
768x^2-(27x+29)^2=39x^2-1566x-841>0.
\]

The right side is 512 at 41 and increases thereafter. If the third
valuation c>=3 is odd, its credit is at least one and the Phi ratio
is at most (27x+29)^2/(4096x^2)<1. For even c>=4 the ratio is
at most 3(27x+29)^2/(16384x^2)<1. These last inequalities hold
already for x>=1.

The remaining word (2,1,2) does not pay at any of its three points:
the ratios exceed 27/16, 81/64 and 2187/1024, respectively.
The exact native word is equivalent to x=57 modulo 64. Intersecting
with r(x)=1, or x=2 or 5 modulo 9, gives precisely 185 and 569
modulo 576. This proves the stated exact classification.

For every paying case with a=2, x>=41 has height at least 5.
Before a required third edge the valuation sum is only 3. A paying
second or third edge can itself cross the height, but no earlier
boundary has intervened. A paying first edge is also within the
first block; absorption at 1 pays immediately.

Finally, E with r(x)>=2 is exactly x=17 modulo 36. Together
with the easy regions this proves the all-height cover outside F.
Some sources in F also pay locally; no converse for the whole F is
claimed. It comprises 18 of the 288 odd residue classes modulo 576,
but that count has no role in the universal implication.

## Conditional completion

Suppose the stated residual selector holds and a nonconvergent
positive integer exists. Removing its factors of two gives an odd
nonconvergent integer. Properness of Phi gives a least-Phi such x.
For x outside F the local cover and transport supply an incoming
source p of smaller Phi at its first actual boundary. For x in F
the selector supplies one at a boundary through 32. That boundary
is nonconvergent, so p cannot converge. Either case contradicts
minimality. This proves the conditional implication.

The selector remains open, as do the versions through 16 and the
endpoint-only sufficient versions. The reserve q is declared once at
the original x. This is a separate induction from the ordinary-price
condition p<x: a smaller Phi price may have p>x. Size-price cuts
cannot be imported without proof. No necessity for convergence, D16
consequence or strictly weaker keystone status is asserted.
