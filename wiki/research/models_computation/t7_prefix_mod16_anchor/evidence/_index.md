---
name: research/models_computation/t7_prefix_mod16_anchor/evidence
desc: Exact bounded input, threshold encoder, matrix calibrations and control cycles.
tags: []
sources: []
created: 2026-10-24T10:26:39Z
updated: 2026-10-24T10:26:39Z
---

# research/models_computation/t7_prefix_mod16_anchor/evidence

[[research/models_computation/t7_prefix_mod16_anchor/_index|..]]

[[research/models_computation/t7_prefix_mod16_anchor/evidence/main.py|main.py]]: ...

***

The exact CNF and its rule/variable map are retained in `assets/`.
The helpers in `util/` implement the threshold encoding, exact matrix checks,
calibration replay and the two known control cycles. The supplied encoder's
TRUE variable has an explicit unit clause. Mathematical inputs are retained;
logs and regenerated products belong in `output/`.

The default `main.py` checks construction, calibration and controls only;
there is no retained SAT/UNSAT certificate. It regenerates the exact input
and compares the bytes, then executes the arithmetic and matrix checks.
No cached success summary is an input to those checks. There is no quick
mode, and successful replay does not turn the bounded UNKNOWN result into
a decision. The original supplied scripts use assertions with an optimized
Python refusal; the portable helpers make every obligation an explicit
exception instead and are exercised under optimized Python as well.
