---
name: g1_tower/L580_bounded_bank_sunit_exclusion/evidence
desc: |
  Exact-integer verification of L580's finitely-checkable legs: THEOREM
  U and the four-term S-unit identity with a full proper-subsum scan on
  every harvested hop, the bridge identity with the two-odd-terms
  census, the strict valuation ladder, and the exponent-word recovery
  on every window W <= 5, with four mutation controls, over a battery
  including the saturation skeletons to N = 200.
tags: []
sources: []
created: 2026-07-29T17:42:30Z
updated: 2026-07-29T23:41:42Z
---

# g1_tower/L580_bounded_bank_sunit_exclusion/evidence

[[g1_tower/L580_bounded_bank_sunit_exclusion/_index|..]]

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/main.py|main.py]]: The exact-integer checker: THEOREM U, the four-term S-unit form
with the full proper-subsum scan, the bridge identity, census,
ladder, and word recovery, with four mutation controls.

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/results.json|results.json]]: The checker's committed output (zero evidentiary weight; re-run
main.py to verify).

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/_index|verify/]]: The keeper harness of the independent verification wave whose
adversarial pass adjudicated the pre-repair statement
refuted-as-stated -- the promised frozen Evertse-1984 SHA-256 was
absent from the artifact -- while both S-unit reductions,
nondegeneracy, place sets, and exponent-word recovery survived; the
repaired statement on the card consumed those findings.

***

The author checker and the adversarial keeper live side by side:
main.py re-derives every finitely-checkable leg with exact integers,
while verify/ holds the independent harness whose pass adjudicated
the pre-repair statement refuted-as-stated on the missing frozen
Evertse-1984 carrier — findings the repaired card consumed.
