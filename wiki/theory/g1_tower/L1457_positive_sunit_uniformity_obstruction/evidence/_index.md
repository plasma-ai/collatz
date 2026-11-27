---
name: theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence
desc: |
  Exact greedy smooth sums through exponent 4096, endpoint-counterword
  parameters, and the actual (9,3,4) nonunit-relation control.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence

[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|..]]

[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence/main.py
```

The greedy algorithm uses exact integer comparisons to choose its largest
available `2^a 3^b`. The input exponents are
`N=64,128,256,512,1024,2048,4096`; the expected numbers of greedy summands
before adjoining 1 are `11,22,36,57,103,198,370`. It reconstructs every
summand and checks positivity, the exact sum, smooth factorization, the
height and valuation properties, and repeated valuations that prevent these
fixtures from being the simple strict reset ladder. No asymptotic conclusion
is inferred from the finite counts.

The same entry point checks four exact parameter stages of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's all-times density
counterword]], including the gap decomposition, clearance, pd-anchor score
drop, dominance over shallow anchors and its first two exact proportions.
Finally it enumerates all signed unit-coefficient relations on `(9,3,4)`
and retains the actual relation with coefficient 3. All tests use the common
harness and run unchanged under `-O`.

These are author checks. The density and little-o conclusions are supplied
by the respective written proofs, not by finite computation.
