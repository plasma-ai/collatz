---
name: research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence
desc: |
  Exact stdlib-only evidence for the S-unit alignment bridge: the
  53-word run-compression battery and deletion mutation; exhaustive
  four-block counts and controls; the w* block-5 modular MITM,
  block-6 window, and explicit global trim; four w** blocks; the affine
  cluster ledger; the pre-registered 4.9-billion-pair search reduced
  without sampling to one maximum-attaining residue per time; and the
  nondegeneracy leg machine-checking THEOREM ND, CLASSIFICATION C, and
  FACT PI.
tags: []
sources: []
created: 2026-07-31T23:46:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/nondegeneracy.py|nondegeneracy.py]]: ...

***

From the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/main.py
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/evidence/nondegeneracy.py
```

All verdict arithmetic is exact integer arithmetic.  The block-5 zero-subsum
exclusion is exact: equality of integer subset sums would force equality modulo
both registered moduli, while the two exhaustively enumerated residue-pair sets
are disjoint.  The block-6 global form's exhaustive sign split is not executed;
THEOREM ND settles that form by proof (the `nondegeneracy.py` leg checks the
theorem's hypothesis and classification), and its localized window is executed.
Global forms use fixed coefficient \(m=1\); localized window forms use local
coefficient \(X=1\).
