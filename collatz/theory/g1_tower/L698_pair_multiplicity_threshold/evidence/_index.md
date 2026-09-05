---
name: theory/g1_tower/L698_pair_multiplicity_threshold/evidence
desc: |
  Exact-integer support for L698: the threshold table k=1..64,
  single-run and doubled-run deficit witnesses, and a rebuilt
  multiplicity mutation naming the failed sub-criticality predicate.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L698_pair_multiplicity_threshold/evidence

[[theory/g1_tower/L698_pair_multiplicity_threshold/_index|..]]

[[theory/g1_tower/L698_pair_multiplicity_threshold/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic and stdlib-only, takes an optional report
destination (default `output/report.json` beside itself), and exits nonzero
when a registered finite check fails. It checks `1<=k<=64`, exact
first-anchor deficits on `D in {1,2,3}`, `g in {1,2,3,5}` and
`4<=m<=12`, rebuilding the exact affine carry `C_t` rather than relabelling
the carry-free proxy, and one rebuilt mutation. The finite grid supports but
does not prove the asymptotic statement.

Run from this claim directory:

```sh
python evidence/main.py evidence/output/report.json
```
