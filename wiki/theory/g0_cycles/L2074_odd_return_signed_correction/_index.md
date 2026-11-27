---
name: theory/g0_cycles/L2074_odd_return_signed_correction
desc: "An odd-reversal segment has an exact nonnegative signed-coefficient correction in its smaller ordinary-value return."
tags: []
sources: []
id: L2074
statement: |
  In the normalized coordinates of L2073, let a segment of length n,
  total exponent A and odd reversal parity have affine compositions
  xbar'=mu*xbar+theta_plus and v'=-mu*v+theta_signed,
  where mu=3^n/2^A. Put C_minus=(theta_plus-theta_signed)/2.
  Then C_minus>=0 and is the sum, divided by 2^A, of the unsigned
  word terms having negative signed coefficient. For every such segment,
  Y'=mu*Y+mu*v+v'/B+(B+1)C_minus/B.
  For a closed segment this becomes
  (1-mu)Y=(mu+1/B)v+(B+1)C_minus/B.
  For such a closed segment, if v=r/c, C_minus=R_minus/2^A and its total is a and
  length t, then
  cB(2^a-3^t)Y=(B3^t+2^a)r+(B+1)cR_minus.
status: proved
tier: 0
depends_on: [L2073]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# theory/g0_cycles/L2074_odd_return_signed_correction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2074_odd_return_signed_correction/_proof|_proof]]: Proof of L2074: An odd-reversal segment has an exact nonnegative signed-coefficient correction in its smaller ordinary-value return.

***

The [proof](_proof.md) supplies the stated result.

**Verification.** Author-recorded, tier 0. No independent review or
formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/_index|exact evidence]]
regenerates the named examples and checks the finite consequences;
it does not certify the infinite theorem by enumeration.

## Roadmap

The complete affine identity is proved; the correction's required
unit-conditioned bound or divisibility contradiction is open.
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/failures|The retained minimum witness]]
shows why rational positivity and a different starting phase do not supply it.
