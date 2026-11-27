---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/util
title: "Exact carry and preparation helpers"
desc: "Integer transducer, complete ordinary futures, residue-cylinder reversal, and executable checks."
tags: []
sources: []
created: 2026-10-28T05:50:00Z
updated: 2026-10-28T05:50:00Z
---

# Exact carry and preparation helpers

***

`carry.py` implements the local recurrence, affine numerator, ordinary
source residue, actual shortcut map and complete depth envelopes.
`preparation.py` reverses exact dyadic cylinders with rational carry
thresholds and intersects them with forward states. `checks.py`
replays the retained certificate and sources, regenerates finite
constructions and reruns both preparation exclusions.
