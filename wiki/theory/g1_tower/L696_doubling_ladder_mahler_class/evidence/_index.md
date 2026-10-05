---
name: theory/g1_tower/L696_doubling_ladder_mahler_class/evidence
desc: |
  Two byte-preserved filed drivers for L696: main.py covers the g=1
  spine with sixteen checks; widened.py covers the W_{D,g}, P1 and K
  package with thirteen checks. Exact finite support, not a substitute
  for the quantified proofs.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L696_doubling_ladder_mahler_class/evidence

[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|..]]

[[theory/g1_tower/L696_doubling_ladder_mahler_class/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L696_doubling_ladder_mahler_class/evidence/widened.py|widened.py]]: ...

***

Both deterministic stdlib-only drivers are preserved byte-for-byte from the
filed door lead, including their output-destination interfaces. `main.py`
defaults beside itself; `widened.py` takes an explicit destination in the
acceptance command below. Their internal comments still name the filed
`derivation.md`; after graduation that source is the claim's `_proof.md`.

`main.py` carries sixteen checks: the five-way `g=1` seed collapse at 1536
bits, the exact positional H1 inventory, deficit and DIV* data, the `[4/4]`
remainder and integer-form bookkeeping, and four rebuilt mutations.
`widened.py` carries thirteen checks for the general-gap collapse,
`W_{D,g}` membership, L697's degree-one pair, L698's threshold, the ratio
certificates, and four rebuilt mutations. The finite scopes are written into
their JSON reports.

Run from this claim directory:

```sh
python evidence/main.py evidence/output/report.json
python evidence/widened.py evidence/output/widened_report.json
```
