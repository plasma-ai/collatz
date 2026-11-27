---
name: theory/g0_cycles/L2727_quotient_tours_and_s_conductor
desc: "Signed quotient Euler tours preserve full U; an adjacent closed-block swap preserves ordinary S exactly when its explicit commutator is divisible by the half conductor."
tags: []
sources: []
id: L2727
statement: "Let a positive primitive exponent word of even totals (2t,2a), with 3^t<2^a, have integer lifted differences U_i=2^ell_i*x_i-2^r_i*x_{i+t}, where x is its closed rational unit cycle, h_i=sum_{j<t}e_{i+j}-a, ell_i=max(-h_i,0), r_i=max(h_i,0), and alpha_i=e_i+ell_i-ell_{i+1}. Identify (h,U) with (-h,-U), retaining each half-path edge's positive alpha and sign transport. Every directed Euler tour of that same edge multiset rooted at the same quotient vertex lifts from (h_0,U_0) to (-h_0,-U_0), and reconstructs a positive exponent word of totals (2t,2a) with full integer U and the same absolute-half-height multiset; primitivity and a lower bound on its minimum are not asserted. For adjacent closed quotient blocks A,B, let k_X,b_X be their lengths and alpha totals, F_X(S)=(3^k_X*S+N_X)/2^b_X their S maps, D_X=2^b_X-3^k_X, p the preceding alpha total and r the number of following edges. Writing D=2^a-3^t and N_S=D*S_0, swapping A,B changes N_S by 3^r*2^p*C, where C=D_B*N_A-D_A*N_B. If D divides N_S before the swap, it does afterward exactly when D divides C. A swap has C=0 exactly when it reconstructs the identical rooted physical word."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:16:40Z
---

# theory/g0_cycles/L2727_quotient_tours_and_s_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_proof|_proof]]: Proof of signed quotient-tour reconstruction, the S-block commutator identity, and exact conductor-changing examples.

[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence/_index|evidence/]]: Exact quotient lifting, adjacent-block commutator checks and complete conductor-loss input words.

***

The [_proof.md](_proof.md) is an author-recorded algebraic construction
and conductor criterion. It explains why full-U rearrangements alone
cannot be assumed to preserve ordinary S. The condition $D\mid C$ is
exact; it does not prohibit coordinated swaps or arbitrary other
constructions. No ordinary positive unit source is supplied.

[[research/g0_cycles/full_u_weighted_selection/constructions|The construction sketch uses the criterion to retain the missing S equation explicitly]].
[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|L2726 provides a large full-U comparison word]];
only its complete input word is reused in the finite tests, not its
weighted-pair theorem or logarithm premises.

## How to verify

Read the algebraic proof and run, from the repository root,
`uv run --no-sync python -O wiki/theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence/main.py`.
The standard-library driver checks two small complete input words and all
242 adjacent-return swaps of the named large word. It takes under two
minutes and 512 MiB and writes no files. These finite tests corroborate the
general algebra; they do not replace its proof or confer independent standing.

## Roadmap

The stated construction and swap criterion are complete at author standing.
Supplying a nontrivial global transformation with the full ordinary S
conductor, or proving a uniform enlarged cut, remains open.
