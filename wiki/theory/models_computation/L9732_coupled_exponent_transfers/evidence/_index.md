---
name: theory/models_computation/L9732_coupled_exponent_transfers/evidence
title: "Exact evidence for coupled exponent transfers"
desc: "Rerunnable integer and rational checks of minimum transfers, source rounding kernels, residue languages, transient returns and native controls."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:54:02Z
---

# Exact evidence for coupled exponent transfers

[[theory/models_computation/L9732_coupled_exponent_transfers/_index|..]]

[[theory/models_computation/L9732_coupled_exponent_transfers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9732_coupled_exponent_transfers/evidence/main.py
```

The same command with `python -O` retains every check. Only the Python
standard library and the repository Checker are used. Expected runtime
is under a few minutes; no large external asset is required.

The driver checks deterministic rational minimum transfers and the
mechanical extremum on all positive compositions through n=7 with E<2n;
the exact eight-vector binary and power-digit tests on three P/Q profiles
and121232; arbitrary-block residue identities on the stated small block
domain; both finite J-state return domains from the linked research
analysis; the rational debt calibration; and signed, coefficient-five,
terminal,1319 and6005 controls. Inputs and expected counts are in main.py.

The infinite statements have the elementary proofs in the parent claim.
These finite checks neither prove their universal quantifiers nor supply
the missing ordinary-source selector. No independent review is asserted.
