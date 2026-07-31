---
name: g2_divergence/L568_coset_minimum_reduction/routes/extreme_deep_finite_alphabet/evidence
desc: |
  Two exact stdlib probes: the scoped principal/twin deep census
  with certified factorizations, CRT-compatibility collapse, and
  the two killer orbit walks; and the exhaustive arbitrary-coset
  scan whose recorded verdict is the falsification of the naive
  coset-transport bridge.  main.py pins both recorded verdicts.
tags: []
sources: []
created: 2026-07-31T01:10:00Z
updated: 2026-07-31T01:24:26Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/extreme_deep_finite_alphabet/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/extreme_deep_finite_alphabet/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/extreme_deep_finite_alphabet/evidence/main.py|main.py]]: Entry point: runs the census probe (must PASS) and the
arbitrary-coset probe (must return FALSIFIED_AS_PROBED, the
recorded verdict); exit 0 only if both reproduce their records.

***

`main.py` runs the two probes under `util/` and exits 0 only if each
reproduces its recorded verdict -- the census probe must PASS, and the
arbitrary-coset probe must return FALSIFIED_AS_PROBED, because the
falsification is the recorded result the route's fiber obligation stands
on.  Exact integer arithmetic and the standard library only; no
floating-point value decides any verdict; machine tables land under
`output/`.

- `util/deep_census.py` -- embeds the certified factorizations of the
  deep-regime conductors (products and every p-1 product re-checked
  arithmetically), recomputes local and global orders, exhausts every
  odd integer up to the exact minimal-deep bound (maximum 21,747),
  enforces generalized-CRT compatibility of local logs, and walks the
  complete global orbits (lengths 609,180 and 16,775,556) certifying
  the two exact S-unit killers.
- `util/all_coset_probe.py` -- imports the census module's rung data and
  exhausts the generous coset-transport bridge over every <2>-coset
  among odd units in the minimal-deep interval at the recorded rungs,
  one designated anchor chain allowed; records the (65,41) and
  (149,94) multi-root witnesses.
