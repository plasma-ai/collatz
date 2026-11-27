---
name: theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction
desc: "A finite contracting difference component gives a finite ordinary-source lattice problem, including both signs of reversal output."
tags: []
sources: []
id: L2063
statement: |
  Fix an integer H>=1 and positive odd integer forcing d, and put
  B=2^H, c=B-1, h=B+1.
  Let G be a finite directed graph of odd integer vertices u. A normal edge
  u->v has 2^e v=3u-dc and e=v2(3u-dc)>=1; a reversal edge has
  2^e v=dc-3u and e=v2(3u-dc)>H. Suppose positive rational w(u) and
  rational 0<b<1 satisfy (3/2^e)w(u)/w(v)<=b on every edge. Set
  A=max({0} union {2v/w(v): u->v is a reversal edge}).
  Every cyclic positive odd integer pair source over G with X=BY+u,
  Y<X<B^2Y, and the literal normal or reversal transitions of 3x+d,
  satisfies 0<F=2B(X-Y)/h<=w(u)A/(1-b).
  Consequently all such sources lie in the finite graph obtained by intersecting
  this bound with F=(2B/h)(cY+u), Y positive odd, the cone Y<X<B^2Y,
  and the exact literal transitions. Its odd-reversal cycles contain every
  constant-height source of odd reversal parity over G, for all periods.
  Such rational w,b exist exactly when every directed cycle of G has
  the product of its edge gains 3/2^e strictly below one.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_proof|_proof]]: Proof of L2063: A finite contracting difference component gives a finite ordinary-source lattice problem, including both signs of reversal output.

***

The [proof](_proof.md)
establishes the stated conclusion.


The source construction in
[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|L2051 supplies the positive cone for the intended forcing-one sources]].
Here the cone is an explicit hypothesis, and the proof re-derives its
affine formulas for $3x+d$. The result therefore also applies to the
forcing-59 control without excluding that control's integer cycle.


**Verification.** Author-recorded, tier 0. No independent adversarial review
or formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|shared exact evidence]] states the finite checks,
their inputs and limitations. It does not certify an arbitrary-height exclusion.

## Roadmap

The statement is proved under its stated hypotheses.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum research sketch]] states the missing global
inputs for constant-height ordinary-source exclusion. Neither that supplier
nor a whole cycle pillar is proved here.
