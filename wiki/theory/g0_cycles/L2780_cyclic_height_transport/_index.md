---
name: theory/g0_cycles/L2780_cyclic_height_transport
desc: "Exact full-conductor transport by cyclic prefix heights, including a decorated inverse."
tags: []
sources: []
id: L2780
statement: |
  Let m>=3 and d be odd integers, and let w=(e_i) be a nonempty positive
  exponent word with counts (K,A), D=2^A-m^K, c_w=sum_j m^(K-1-j)2^S_j,
  and S_j=sum_(i<j)e_i. Suppose D divides d*c_w. For any cyclic integer
  profile h normalized by min h=0 with e'_i=e_i+h_(i+1)-h_i>=1, the word
  w' has the same counts and satisfies 2^h_0*c_w'=sum_j m^(K-1-j)2^(S_j+h_j).
  Its entire fixed-point orbit is a literal integer orbit with forcing d
  exactly when this sum vanishes modulo |D|/gcd(|D|,d). Its sign is that
  of d/D. Keeping h and the anchor gives an exact inverse word operation.
  Every word of the same counts is reached with max h<=A-K. For a
  nontrivial positive ordinary source, any such integer output is nontrivial.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2780_cyclic_height_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2780_cyclic_height_transport/_proof|_proof]]: Prefix telescoping, full-conductor cancellation, and the exact scope of height transport.

***

The statement supplies an exact admissibility test, not a decreasing output.
The source-dependent selection problem is the open link in the
[[research/g0_cycles/nonaffine_words/_index|non-affine descent sketch]].

**Standing.** Author-recorded proof, tier 0; no independent review or Lean
warrant. Read [_proof.md](_proof.md). The shared
[[research/g0_cycles/nonaffine_words/evidence/_index|exact evidence]] checks
the retained height profiles, literal edges, inverses and primitive ranks.

## Roadmap

The stated transport theorem is complete at author standing. Existence of a
rank-decreasing output for every least ordinary source remains open.
