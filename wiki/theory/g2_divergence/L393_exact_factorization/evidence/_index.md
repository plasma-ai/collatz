---
name: theory/g2_divergence/L393_exact_factorization/evidence
desc: |
  Machine evidence for L393: the clause-(a) cell logic (16-mask
  factorization computed from definitions, the (1,0,0,0) clause-(b)
  independence witness), the ledger transfer and tame-value bound
  behind the fake-DIV emptiness, the dip-cost chain P_p >=
  2^{d-W}/x_0 at every scanned tame index, and the Terras-lifting
  fence realizing the all-odd never-tame word by genuine integer
  orbits to 2-adic depth 200. verify/ holds the adopted independent
  verification harness. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/L393_exact_factorization/evidence

[[theory/g2_divergence/L393_exact_factorization/_index|..]]

[[theory/g2_divergence/L393_exact_factorization/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L393_exact_factorization/evidence/verify/_index|verify/]]: Independent verify lane for L393: the adopted independent harness verify_l393_ab.py, structurally disjoint from evidence/main.py -- exhaustive Boolean cell-model enumeration over all 16 occupancy masks, raw one-step-T orbit prefixes from its own seed stream, Fraction-only atanh log enclosures with a proved tail bound, and a prose-bytes leg reading the claim card and proof page from the tree; assets/ holds the readable copies of the two (a)+(b) reports of record.

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/L393_exact_factorization/evidence/main.py` (or `--quick`); both
modes cover every check (~1 s). The adopted harness runs from the
repository root with the complete self-contained invocation recorded
on the verify page (48 seeds, odd-cap 96, w-max 12, dip constant 3,
plus the remaining bound parameters the harness requires); exit 0 =
green.
