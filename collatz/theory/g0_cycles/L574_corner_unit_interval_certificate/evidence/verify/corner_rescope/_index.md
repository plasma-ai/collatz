---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope
desc: Independent harness preserved for L574 -- verify.py re-derives the repaired displayed-rational floor, the 2,015,538-word inventory, all 2,014,585 positive-Delta words, the exact 139 threshold and the staircases, the depth-two partition, and the off-integer bases in exact Fraction arithmetic with verdict-flipping controls; dependency_attack.py, staircase_attack.py, and surface_attack.py probe the claim's dependency, staircase, and proof surfaces.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/_index|..]]

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the batch subject-3 harness preserved for L574.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/common.py|common.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/dependency_attack.py|dependency_attack.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/staircase_attack.py|staircase_attack.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/surface_attack.py|surface_attack.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/verify.py|verify.py]]: ...

***

The independent harness preserved for L574's corner re-verification.
verify.py runs the mathematical battery in exact Fraction arithmetic —
independent routes for the displayed-rational floor, the full word
inventory, the exact thresholds and staircases, and the depth-two
census — importing no author code, each leg with a verdict-flipping
planted control; dependency_attack.py, staircase_attack.py, and
surface_attack.py probe the dependency, staircase, and proof surfaces;
README carries the rerun contract.

Every program here reproduces the claim as it stood on 2026-07-30:
`verify.py` compares the regenerated depth-two table with the outputs
recorded at that date, `dependency_attack.py` replays the verdict-time
ledger, `staircase_attack.py` and `surface_attack.py` exhibit sentences
since repaired (the corollary now carries its J = 91 fence; the util note is
gone), and `common.py` is their archive helper. All five are declared
historical and are not rerun.
