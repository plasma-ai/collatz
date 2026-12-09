---
name: theory/g0_cycles/L2057_constant_height_digital_clock
desc: "Exact digital clocks and affine blocks for a positive constant-height ordinary source."
tags: []
sources: []
id: L2057
statement: |
  Use L2051's source of a positive word of length 2t and total 2a,
  with constant nonzero half-discrepancy magnitude H>=1 and odd reversal count k.
  Write B=2^H, c=B-1, U=X-BY, S=X+BY, W=c-U; X,Y are its oriented
  antipodal ordinary values. A block consists of n-1 positive normal letters
  and one reversal rho>=H+1; put A=sum letters and R=rho(word), with rho
  the affine word numerator. Then U_next=(cR-3^n U)/2^A and
  S_next=(3^n S+(B+1)R)/2^A, with 0<R<2^(A-H-n)3^n.
  If m normal ones precede the next normal letter >=2 or reversal, v2(W)=m+1.
  An integral ordinary source therefore has |W|>=2^(m+1) and t+kH<=a<2t.
  For one anchor per block, W_next=mu+lambda W with lambda<0;
  an odd cyclic list of nonzero anchor values has an equal-sign edge,
  whose endpoint has the sign of mu and magnitude less than |mu|.
  If every mu>0, such an edge is positive to positive.
status: proved
tier: 0
lean: Collatz.L2057.claim
depends_on: [L2051]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2057_constant_height_digital_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2057_constant_height_digital_clock/_proof|_proof]]: Proof of L2057: Exact digital clocks and affine blocks for a positive constant-height ordinary source.

***

The [proof](_proof.md) establishes precisely the statement in the card.

**Dependency roles.** [[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|L2051 supplies the normalized antipodal reconstruction]].
The Lean proof uses L2051's block equations and its Lean modules.



**Verification.** Author-recorded, tier 0. Neither the complete argument nor
its statement has independent adversarial verification. The declaration named
in the `lean:` field, `Collatz.L2057.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. The shared
[[research/g0_cycles/global_large_reversal_returns/evidence/_index|exact evidence page]] identifies the finite
checks, arithmetic model and replay command. Those checks corroborate the
displayed proof; they are not an exhaustive proof of its unbounded scope.

## Roadmap

There is no open obligation within the stated hypotheses. The
[[research/g0_cycles/global_large_reversal_returns/_index|full constant-height ordinary-source exclusion]] remains
open beyond the families and conditional criteria proved here. No
whole-pillar or independently confirmed keystone conclusion is asserted.
