---
name: theory/g0_cycles/L2012_closed_twisted_loop_surgery
desc: "Closed-loop cuts and paired exchanges have exact full-conductor criteria, with no automatic transport or descent."
tags: []
sources: []
id: L2012
statement: |
  Fix H>=1, B=2^H and a positive odd forcing k. Admissible signed
  half-words have positive exponents and reversal exponents greater
  than H; odd reversal parity and D=2^a-3^t>0 reconstruct a positive
  rational source for 3x+k. Write rho for the positive affine numerator.
  For an ordinary integral source with half-word PJ, where P is a
  nonempty even-reversal twisted return at w and J is a nonempty
  odd-reversal return at the same w, let l_0,l_1 be the oriented
  source values before and after P. Deleting P gives a positive
  ordinary source if and only if D_J>0 and D_J divides l_1-l_0.
  For closed twisted loops A,B at a common w, put X=AB, Y=BA,
  with common length n and total a, d=rho(Y)-rho(X)
  =D_B rho(A)-D_A rho(B), and D_X=2^a-3^n. For any middle V such
  that XVY and YVX are admissible odd-reversal words and D_T>0,
  their twisted maps agree and rho(YVX)-rho(XVY)=-D_XV d.
  Moreover gcd(D_T,D_XV)=gcd(D_X,D_XV). If XVY is ordinary integral,
  then YVX is ordinary integral if and only if
  D_T/gcd(D_T,k(B+1)) divides d D_XV.
  For d nonzero, simultaneous integrality implies
  D_T <= k(B+1) abs(d D_X). None of these criteria supplies the
  required subloops or strict descent in the original rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2012_closed_twisted_loop_surgery

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_proof|_proof]]: Use the common source coordinates to identify the complete denominator change under cuts and coupled exchanges.

***

This result separates a proved algebraic transport test from the still-open
existence of a useful operation on every residual source. It keeps both
coordinates of the same ordinary source and every inverse phase.

A proper cut lowers period when its criterion holds. A same-total exchange
needs an additional comparison of primitive period and maximum. Explicit
controls include both loss of integrality and a successful integral exchange
at nonunit forcing.

**Standing.** Author-recorded, tier 0. No independent review or whole-target
exclusion is asserted.

**How to verify.** Read the [proof](_proof.md), then run the command at
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|the shared evidence entry point]].
The fixed large parameters are checked by exact integer and rational
arithmetic; no enormous source word is expanded.

## Roadmap

The stated result is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming argument]] retains the missing implication
for general forcing-one sources.
