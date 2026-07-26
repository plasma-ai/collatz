---
name: wall/wallb/d1/L261_cf_ladder/evidence
desc: |
  Machine evidence for L261: the sign law on the full p <= 10
  census, the floor with tightness-iff at 114 minimal witnesses
  (plus the divisor-test hazard exhibits), the chained-certificate
  run and window legs to ~2^200, the quasi-cycle cap and
  anchored-floor replay, the ten CF convergents by integer power
  comparisons, the full per-scale kill table, and the
  sign-asymmetry witnesses 842/13 and 242 -> 233. Exact arithmetic
  everywhere. Quick ~0.4 s, full ~0.6 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:56:00Z
updated: 2026-07-24T11:52:03Z
---

# wall/wallb/d1/L261_cf_ladder/evidence

[[wall/wallb/d1/L261_cf_ladder/_index|..]]

[[wall/wallb/d1/L261_cf_ladder/evidence/main.py|main.py]]: 27 checks, exact
integer/Fraction arithmetic in every verdict path. Quick mode (~0.4 s) cuts the
Z table at L <= 4200 (still covering all four kernel-delivered cells) and
lightens sampling; full mode (default, ~0.6 s) runs the Z table to L = 26000 and
the full sampling fences. Exit 0 = green.

[[wall/wallb/d1/L261_cf_ladder/evidence/verify/_index|verify/]]: Second-route
checks for L261 from the adversarial adjudication: leg A re-runs the filed
evidence in both modes with measured wall times; leg B (original design)
adjudicates the D bit-length display by half-power square compare
(2^1039.5 < D < 2^1040), runs a STRICT factor-2 three-distance test at all five
filed lengths, and widens Theorem B to the full p <= 12 census (1,767
supercritical words; 268 floor witnesses). Exit 0 = confirmed.

***

The harness re-derives every load-bearing numeric of the statement:
the 411-word supercritical census, the 114 floor cases with the
tightness iff checked in both directions, the certified kill cells
(quick mode still exercises the four kernel-delivered cells), the
coarse-rung honesty checks, and the descent witnesses. Two
independent word evaluators guard the orbit primitives.

`verify/` preserves, verbatim and runnable, the adversarial legs of the
wall steward adjudication of this claim (see the claim's standing and the
verify card).
