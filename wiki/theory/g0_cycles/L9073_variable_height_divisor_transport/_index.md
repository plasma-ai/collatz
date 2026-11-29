---
name: theory/g0_cycles/L9073_variable_height_divisor_transport
desc: "Variable-height carries transport the complete cyclic numerator divisor and have an exact converse."
tags: []
sources: []
id: L9073
statement: |
  Let e be a nonempty positive-exponent word, K its length, A its total,
  D=2^A-3^K>0, N its cyclic numerator, G=gcd(N,D), delta=D/G,
  and X_i=N(rotation_i(e))/G. Fix L>=1, q=2^L, cyclic heights
  0<=h_i<=L, and positive target exponents f_i=e_i+h_(i+1)-h_i.
  Writing S_i=sum_(j<i)e_j and r_i=3^(K-1-i)2^S_i, put
  M=sum_i 2^h_i r_i and P=qN-M. Then M=2^h_0 N(f), and
  G|N(f) iff G|M iff G|P. Under this full-divisor condition,
  Y_i=N(rotation_i(f))/G are positive odd integers and
  C_i=qX_i-2^h_i Y_i obey
  2^e_i C_(i+1)=3C_i+delta(q-2^h_i).
  If some h_i<L, then 0<C_i<qX_i at every phase.
  Conversely, a positive closed integer carry with 0<C_0<qX_0,
  exact divisions, decoded heights h(C)=v_2(C) when v_2(C)<L,
  h(C)=L when v_2(C)>L or C=0, forbidden v_2(C)=L,
  and f_i>=1 gives exactly such a positive same-cell target.
  Its full gcd is gcd(N(f),D)=G*gcd(Y_0,delta). Ordinary closure
  is therefore preserved when the complete source has actual delta=1.
status: proved
tier: 0
lean: Collatz.L9073.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L9073_variable_height_divisor_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9073_variable_height_divisor_transport/_proof|_proof]]: Variable-height carries transport the complete cyclic numerator divisor and have an exact converse.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
gives the argument. The declaration named in the `lean:` field,
`Collatz.L9073.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. No independent review
or ordinary-source existence theorem is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|The complete-source carry sketch]]
places this result against the binary and nonbinary ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|The exact evidence account]]
states the input domains, arithmetic, full command, and finite limitations.
The uniform conclusions depend on the displayed mathematical arguments.

## Roadmap

The stated result is complete at author standing.
Ordinary binary and nonbinary selection remain open in the linked sketch.
