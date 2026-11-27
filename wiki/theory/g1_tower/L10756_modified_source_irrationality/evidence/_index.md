---
name: theory/g1_tower/L10756_modified_source_irrationality/evidence
desc: Exact finite checks of the Pascal rank calculation, a singular Padé band and complete original-bank forms.
tags: []
sources: []
created: 2026-10-28T21:33:27Z
updated: 2026-10-28T21:39:34Z
---

# theory/g1_tower/L10756_modified_source_irrationality/evidence

[[theory/g1_tower/L10756_modified_source_irrationality/_index|..]]

[[theory/g1_tower/L10756_modified_source_irrationality/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L10756_modified_source_irrationality/evidence/main.py`
from the repository root. Runtime is normally a few seconds. The driver
uses exact integer and rational arithmetic with python-flint and the
shared Checker; every check remains active under Python -O.

It checks the binary kernel through r=9 and the integer Pascal sums
through r=6, constructs full-prefix band pairs at k=2,3,4, retains
complete coefficient gcds and exact precision, and transports the
construction to both sign and multiplier controls. A separate singular
length-12 polynomial tests the wider degree band. All inputs are generated
from their mathematical definitions; there is no cached success witness.

The all-order rank and cofactor claims rest on the proof. These are
author checks, not independent verification, and they do not supply
the arbitrary-H1 input.
