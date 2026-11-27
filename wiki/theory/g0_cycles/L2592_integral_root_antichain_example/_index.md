---
name: theory/g0_cycles/L2592_integral_root_antichain_example
desc: 'L2592: a primitive coprime 63-state rational unit cycle above five contains a 3242308-point short residue class with one positive integral affine root.'
tags: []
sources: []
id: L2592
statement: >-
  Take the 37-row ordinary odd 3x+1 prefix from 31 to 53 and
  append 25 exponents 1 and one exponent 17. The resulting word
  has K=63, E=100, gcd(K,E)=1 and a primitive positive rational
  unit cycle with all vertices greater than five. Among the
  18-element subsets T of its phases 1,...,36, exactly 3242308
  have ordinary-prefix value sum 10014 at anchor 31. Their
  distinct affine points (A_T,B_T), anchored at phase zero,
  satisfy B_T=10014-31*A_T and form an antichain. On the actual
  rational cycle their values have one residue modulo 12 and
  occupy an interval of length less than 3. Every difference between
  two distinct points is nonzero there but has the same positive integral
  zero root 31. That root follows the prescribed first 37 rows,
  then fails the proposed exponent 1 at the value 53.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T15:08:19Z
---

# theory/g0_cycles/L2592_integral_root_antichain_example

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2592_integral_root_antichain_example/_proof|_proof]]: Exact subset-sum dynamic programming and rational closure give a dense common-integer-root class, rejected only by information outside that class.

***

The [proof and exact finite certificate](_proof.md) refute the claim
that a large short residue class must contain incompatible roots or a
positive affine difference in its chosen affine coordinates. It concerns
this class, not every class on the source. Literal continuation and a cross-boundary pair
both reject this word.

**Verification record.** Author-recorded proof with finite exact evidence,
tier 0; no independent review or formalization. From the repository
root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
It reconstructs all shared values, counts the entire specified subset
fibre by integer dynamic programming, computes its extremal slopes,
and checks the displayed cut, its clearing, and both repairs. Required
inputs are retained in the owner's `evidence/assets/affine_words.json`.

## Roadmap

The finite example and its repairs are established. A universal way to
leave compatible local classes remains open in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root
continuation sketch]].
