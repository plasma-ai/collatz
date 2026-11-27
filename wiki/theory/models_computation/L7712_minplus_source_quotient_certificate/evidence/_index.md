---
name: theory/models_computation/L7712_minplus_source_quotient_certificate/evidence
desc: "A complete exact halving certificate and whole-cone checks for the finite-union example."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7712_minplus_source_quotient_certificate/evidence

[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|..]]

[[theory/models_computation/L7712_minplus_source_quotient_certificate/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L7712_minplus_source_quotient_certificate/evidence/main.py`.
The program uses exact integers and genuine infinity, writes nothing and
normally takes seconds. Both modes check the entire finite halving
certificate, its 97 inequalities, direct halving descent through 10000,
and both whole-cone swap identities. No optimization runs in the replay.

The retained certificate was obtained by finite synthesis. Its obligations
are recomputed from its seeds, matrices and bounds. The
[conditional proof](../_proof.md), rather than the halving experiment,
justifies the general implication. There is no paying Collatz certificate
among these inputs and no independent examination.
