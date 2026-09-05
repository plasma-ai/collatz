---
name: theory/g1_tower/L596_coset_minimum_duality_lemma/evidence
desc: |
  Exact-integer verification of the duality lemma: both
  shared-realizer identities asserted whole, M_6(4) and M_16(9)
  recomputed from L561(e)'s definition (the proper-segment and
  stated-segment minima by direct enumeration), R2(6,1,12) recomputed
  from the windowed least-representative definition, the hop
  (6, 663, 1, 12, 59) replayed on the actual orbit, and the two-sign
  check (both next-modulus exclusions) with the exact floor form's
  genuine iff on a small anchor stream.
tags: []
sources: []
created: 2026-07-30T02:32:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L596_coset_minimum_duality_lemma/evidence

[[theory/g1_tower/L596_coset_minimum_duality_lemma/_index|..]]

[[theory/g1_tower/L596_coset_minimum_duality_lemma/evidence/main.py|main.py]]: ...

***

`main.py` re-proves no cited row: it computes each side of the duality
from its own definition — the kernel-side representatives from L561(e)'s
formula, the G1-side representative from the least-representative
definition, and the orbit data by walking the actual shortcut-T orbit —
and checks that they meet in the same integers, exactly as the statement
asserts. The minus-side congruence is checked at every `g = 1` hop with
exactness at `2^{d'+2}` (exactly the statement's `g ≡ 1` depth demand),
the plus-side congruence at every hop with exactness at `2^{g+1}`, and
the exact floor form `m' = r + q·3^d` with its genuine iff
`m' = r ⟺ m' < 3^d` at every `g = 1` hop. Standard library/_index.md only, integers
only, deterministic, under a second.
