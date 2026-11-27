---
name: theory/g0_cycles/L11655_corank_one_admission_image
desc: "At corank one, the full local prefix image is exactly the target-admission hyperplane."
tags: []
sources: []
id: L11655
statement: |
  Let w be a positive exponent word of length K and total A, with D=2^A-3^K>0. Suppose p^s exactly divides D and p^s divides C(w). Set M_(j,t)=2^S_(j-t) modulo p^s using extended prefixes, and v=(3^(K-1),...,1). If M modulo p has rank K-1, then im(M modulo p^s)=ker(v modulo p^s). In the L11650 target label construction, image membership is therefore exactly p^s|C(f); it is independent of the label permutation at this corank-one prime.
status: proved
tier: 0
depends_on: [L11650]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11655_corank_one_admission_image

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11655_corank_one_admission_image/_proof|_proof]]: Exact argument and scope of L11655.

***

**Statement.** Let w be a positive exponent word of length K and total A, with D=2^A-3^K>0. Suppose p^s exactly divides D and p^s divides C(w). Set M_(j,t)=2^S_(j-t) modulo p^s using extended prefixes, and v=(3^(K-1),...,1). If M modulo p has rank K-1, then im(M modulo p^s)=ker(v modulo p^s). In the L11650 target label construction, image membership is therefore exactly p^s|C(f); it is independent of the label permutation at this corank-one prime.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11655_corank_one_admission_image/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

The proof uses the [[theory/g0_cycles/L11650_carry_lap_image_criterion/_index|target label and prefix-image construction]].

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
