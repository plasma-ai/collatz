---
name: theory/g0_cycles/L2787_positive_cyclic_convolution_transport
desc: "A positive cyclic prefix convolution preserves the full ordinary conductor when its carries form a literal target word."
tags: []
sources: []
id: L2787
statement: |
  Let w=(e_0,...,e_(K-1)) have positive exponents, total A, and
  D=2^A-3^K>0. Extend S_0=0 by S_(j+1)-S_j=e_j and S_(j+K)=S_j+A.
  Choose rational beta_t>=0, not all zero, with reduced denominators
  coprime to D. Suppose periodic integer carries c_j make sigma(j)=j-c_j
  a permutation modulo K, and integers H_i with H_(i+K)=H_i+A satisfy
  sum_t beta_t*2^S_(j-t)=3^c_j*2^H_(sigma(j)). Suppose f_i=H_(i+1)-H_i>=1.
  For C_w=sum_j 3^(K-1-j)*2^S_j and the analogously normalized C_f,
  2^H_0*C_f=(sum_t beta_t*3^(-t))*C_w modulo D. The reduced denominator
  of the unit-forcing target divides that of the source. An ordinary
  source therefore gives an entire positive odd integer target with
  literal unit-forcing edges. Retaining c, beta, the relative source
  prefixes, r_j=H_(sigma(j))-S_j, and the anchor reconstructs the admitted
  source and its literal fixed point. This is a source-conditioned inverse.
status: proved
tier: 0
lean: Collatz.L2787.claim
depends_on: []
created: 2026-10-27T13:22:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L2787_positive_cyclic_convolution_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_proof|_proof]]: Full-modulus reindexing, literal integer closure, and the decorated inverse.

***

The carry rows and positivity of every target exponent are hypotheses
to be constructed, not consequences of the totals. No coprimality of
K and A, or even-even restriction on their values, is assumed.

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
The declaration named in the `lean:` field, `Collatz.L2787.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.
The [[research/g0_cycles/nonaffine_words/positive_convolution/evidence/_index|exact evidence checks complete forward, inverse, conductor and valuation rows]]
on the retained controls. It does not establish a universal supplier.

## Roadmap

The transport is complete at author standing.
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788 supplies conditional rank descent]],
while [[research/g0_cycles/nonaffine_words/positive_convolution/_index|ordinary source coverage remains open]].
