---
name: theory/g1_tower/L697_degree_one_mahler_pinch/evidence
desc: |
  Deterministic exact-integer support for L697: the order-5
  degree-one pair, exact denominator-degree ledger, ratio 2 and the
  certificate 2^10>3^5, plus a rebuilt wrong-coefficient mutation.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L697_degree_one_mahler_pinch/evidence

[[theory/g1_tower/L697_degree_one_mahler_pinch/_index|..]]

[[theory/g1_tower/L697_degree_one_mahler_pinch/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic and stdlib-only, takes an optional report
destination (default `output/report.json` beside itself), and exits nonzero
when any registered check fails.  It checks the exact coefficient support for
`1<=g<=8`, the denominator ledger for `1<=n<=10`, the exact ratio and power
certificate, and a rebuilt mutation whose named failing predicate is the
order-5 cancellation.  These finite checks support but do not replace the
quantified proof.

Run from this claim directory:

```sh
python evidence/main.py evidence/output/report.json
```
