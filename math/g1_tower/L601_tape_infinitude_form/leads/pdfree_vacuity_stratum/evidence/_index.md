---
name: g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence
desc: |
  Exact-integer finite checks for the pd-free family: separation at
  every enumerated block/code pair, zero-spacing and density bounds,
  the 3^16 > 2^17 growth certificate, injective run-length decoding,
  six family-(11) endpoint contractions, and a growth-base mutation
  that must fail.
tags: []
sources: []
status: complete
created: 2026-08-01T00:00:00Z
updated: 2026-08-01T02:39:40Z
---

# g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence

[[g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/_index|..]]

[[g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence/main.out|main.out]]: ...

[[g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
python math/g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence/main.py /tmp/pdfree.out
python math/g1_tower/L601_tape_infinitude_form/leads/pdfree_vacuity_stratum/evidence/main.py /tmp/pdfree-mut.out --growth-base 1
```

The first command exits 0 with `RESULT=PASS`; the mutation exits nonzero with
`RESULT=FAIL`. The driver uses only Python's standard library and exact integer
arithmetic. It is finite computational evidence, not a proof of an infinite
claim.

Mutation coverage is honest but narrow: the single shipped mutation
(`--growth-base 1`) is exit-determining for the local-separation family
only — under it the zero-spacing, injection, family-(11) and
prefix-density rows all still pass. Read those four as cross-checks, not
mutation-controlled gates. The family-(11) separator rows re-verify the
`18·6^m > 17·6^m` certificate by direct integer comparison; that
inequality is arithmetically immediate (`18 > 17` against a positive
factor), so those rows are sanity assertions, not discriminating
controls. The quantified statements themselves are carried by the lead's
displayed proofs and the Lean pins, never by this window.
