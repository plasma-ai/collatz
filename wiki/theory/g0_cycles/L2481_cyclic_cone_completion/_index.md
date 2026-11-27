---
name: theory/g0_cycles/L2481_cyclic_cone_completion
desc: >-
  L2481: cyclic localization supplies a positive slope for every positive
  signed comparison, and sufficiently many actual full-lap delays put
  that supplied comparison in the affine cone.
tags: []
sources: []
id: L2481
statement: >-
  Let positive rational values y_i, indexed cyclically modulo K, satisfy
  3y_i+1=2^e_i*y_(i+1), integer e_i>=1, and put rho=3^K/2^(sum e_i)<1.
  For integers c_i and x=sum_i c_i*y_i>0, let A_i,B_i be the affine
  coefficients of that same combination unfolded through one actual
  lap beginning at i, so x=A_i*y_i+B_i. Then
  A_i=(3/2^e_i)*A_(i+1)+(1-rho)*c_i and some A_i>0.
  If all A_i>0, or if x>=(1-rho)*max_(c_i>0)(c_i*y_i), some
  rotation has A_i>0,B_i>=0. Without either extra hypothesis,
  some phase i and integer t>=0 satisfy rho^t*A_i>0 and
  x-rho^t*A_i*y_i>=0; these are the affine coefficients of the
  identical comparison delayed t actual full laps. A ternary vector
  remains a signed subset comparison on the delayed lap. This operation
  preserves x and cannot turn an exact zero into a strict cone comparison.
status: proved
tier: 0
depends_on: [L2480]
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2481_cyclic_cone_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2481_cyclic_cone_completion/_proof|_proof]]: A closed weighted slope identity proves localization and eventual affine-cone completion without producing a new comparison value.

***

The [proof](_proof.md) uses closed slope transport and a positive weighted
identity for the same shared values. It does not assume nonintegrality or
use a Bezout representation.

**Dependency role.** [[theory/g0_cycles/L2480_selective_lap_cone/_index|L2480]]
supplies the prefix coordinates and full-lap operator used in the delay.

**Standing.** Complete author-recorded proof, tier 0. The
[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|exact evidence]]
checks the recurrence and both sufficient criteria on all positive ternary
comparisons of four specified words. Run its main.py as documented there;
these checks confer no independent review or formalization.

## Roadmap

The conditional completion is proved. It preserves the supplied numerical
value and provides no nonzero comparison in the exact-zero branch. The
[[research/g0_cycles/shared_integer_values/cyclic_transport/_index|research
sketch]] still needs a uniform supplier with controlled laps.
