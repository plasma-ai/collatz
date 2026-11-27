---
name: theory/g0_cycles/L10592_closed_source_clock
desc: "A positive dyadic return on the source exponent clock gives every literal target row and an exact full-determinant admission certificate."
id: L10592
statement: |
  Let m>=3 and b be odd integers, Q a positive odd integer, and e a
  positive cyclic exponent word of length K>=1 and sum A. For a positive
  dyadic rational r=2^h z with z a positive odd integer, define
  F_i(r)=(m r+b Q 2^h)/2^e_i. Every positive return r_(i+1)=F_i(r_i),
  r_K=r_0, gives y_i=z_i/Q and v_i=e_i+h_(i+1)-h_i>=1, with
  2^v_i y_(i+1)=m y_i+b, sum v_i=A, primitive period dividing K,
  and reduced conductor dividing Q. Conversely every positive odd
  rational literal target with these anchored counts and conductor
  dividing Q has such a dyadic clock presentation. With
  B=max(0,-min h), N_i=2^B r_i are integers and
  2^e_i N_(i+1)-m N_i=b Q 2^(h_i+B). In particular, for one ordinary
  unit source x with m=3, Q=1 and (Lz)_i=2^e_i z_(i+1)-3z_i, one has
  Lx=1 and the integer vector Z=N-x satisfies LZ=2^(h+B)-1. For any
  fixed h>=0 with min h=0 giving positive v=e+Delta h, let y be the
  rational unit-forcing cycle of v and put Z_i=2^h_i y_i-x_i. Then
  ordinary target admission is equivalent to integer Z, or D dividing
  sum_i 3^(K-1-i)2^s_i(2^h_i-1), where D=2^A-3^K and
  s_i=sum_(j<i)e_j. No nontrivial return, rank descent, bounded root
  window, or source-coverage assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# theory/g0_cycles/L10592_closed_source_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10592_closed_source_clock/_proof|_proof]]: Odd-part decoding, closure, dyadic normalization, and all-prime admission for the source clock.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an exact
closed-return consumer and converse; it does not supply a new return.
The full determinant, including all prime powers, occurs in the admission
condition. Dyadic intermediate clock states do not relax target integrality.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|source-conditioned construction]]
uses actual source values to select roots and compose rational band steps.
[[theory/g0_cycles/L10593_four_phase_closed_return/_index|The retained four-phase witness]]
applies this consumer to cancel 186793 while retaining conductor 13.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/_index|evidence contract]]
states the finite inputs, controls and limitations. Finite replay supplements
the proof without changing its standing.

## Roadmap

The stated conditional construction has no open clause. For L526 the missing
input is an admitted nonrotation return of lower original primitive rank on
one hypothetical positive ordinary unit source.
