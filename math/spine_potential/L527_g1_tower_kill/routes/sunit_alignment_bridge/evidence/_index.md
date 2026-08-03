---
name: spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence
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
updated: 2026-08-01T01:30:00Z
---

# spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence

[[spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence/main.py|main.py]]:
Rebuilds the tower words and signed forms from definitions, executes every
finite check and mutation control, writes a deterministic JSON report, and
exits nonzero on any failed expected clause.  The output destination is
configurable with `--output`; its default is `output/report.json` beside the
driver.  Expected runtime on the authoring machine is about three seconds
(allow fifteen seconds on a slower verifier); the block-5 residue set is the
peak-memory step.

`output/report.json`: convenience snapshot of one run; zero evidentiary weight.

[[spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence/nondegeneracy.py|nondegeneracy.py]]:
Checks THEOREM ND's gap hypothesis at every recorded block of both words, runs
CLASSIFICATION C to exhaustion over all coefficients at once on the blocks
where that is finite, cross-validates the classification against direct
enumeration on every word of length at most 11 ending in a one for every
coefficient below 200, verifies the lifting-the-exponent step, exhibits the
projective collapse inside a one-run with its 217-time instance, and fires two
positive controls.  `--output` is configurable; the default is
`output/nondegeneracy.json`.  Expected runtime about seventeen seconds.

`output/nondegeneracy.json`: convenience snapshot of one run; zero evidentiary
weight.

***

From the repository root:

```sh
python3 math/spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence/main.py
python3 math/spine_potential/L527_g1_tower_kill/routes/sunit_alignment_bridge/evidence/nondegeneracy.py
```

All verdict arithmetic is exact integer arithmetic.  The block-5 zero-subsum
exclusion is exact: equality of integer subset sums would force equality modulo
both registered moduli, while the two exhaustively enumerated residue-pair sets
are disjoint.  The block-6 global form's exhaustive sign split is not executed;
THEOREM ND settles that form by proof (the `nondegeneracy.py` leg checks the
theorem's hypothesis and classification), and its localized window is executed.
Global forms use fixed coefficient \(m=1\); localized window forms use local
coefficient \(X=1\).
