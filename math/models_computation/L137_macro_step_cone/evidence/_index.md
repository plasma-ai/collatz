---
name: models_computation/L137_macro_step_cone/evidence
desc: |
  Machine evidence for L137: word-level table validation for both
  systems, the 30-certificate inventory (j%16 pair absent by
  design), Farkas-dual verification with provenance against the
  regenerated cone systems, the two hand-core infeasibility chains
  as explicit dual combinations, and mutation probes. Exact
  Fraction arithmetic, simplex-free; quick ~0.2 s, full ~1 s.
tags: []
sources: []
created: 2026-07-23T18:01:26Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L137_macro_step_cone/evidence

[[models_computation/L137_macro_step_cone/_index|..]]

[[models_computation/L137_macro_step_cone/evidence/main.py|main.py]]: Single
evidence program: nine checks covering both row tables, the certificate
inventory, dual verification with provenance, the two hand cores, and the
mutation probes; exit 0 iff all pass.

[[models_computation/L137_macro_step_cone/evidence/verify/_index|verify/]]:
Verify leg for L137, preserved from the fresh-context adversarial verification
round: the verifier's own MS-Aff encoder and exact simplex/Farkas checker,
committed verbatim, together with its verifying Farkas duals for BOTH j%16 grid
cells — the pair the committed grid decides by theorem. The wrapper regenerates
both 212-row systems from the preserved encoder, diffs the pinned duals' row
labels, re-checks the three dual conditions exactly, and runs corrupted-dual
controls. Exit 0 = green.

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/cone.py` regenerates the
mode tables and cone systems from the tag rules and verifies
Farkas duals in exact Fraction arithmetic.
