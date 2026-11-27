---
name: theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence
desc: "Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:33:55Z
---

# theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence

[[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/evidence/main.py` from the
repository root. The default is the complete declared finite check, with
no quick mode, external search, or cached output. Expected runtime is
seconds on a typical workstation. Each failed check remains active under
Python optimization and returns a nonzero exit status.

These calculations test the examples and interfaces identified on the
claim and proof pages. They do not constitute independent review of the
universal conclusion. Inputs are embedded exact integers or rationals,
except for the explicitly described stored matrix assets where present.

## Declared finite coverage

The checker represents a+b*sqrt(2) as the exact integer pair (a,b)
and decides signs by integer squares, without floating point arithmetic.
It follows 500 feedback transitions, checks 501 distinct normalized
differences in the unclipped interval, and evaluates the failure at 3->5.
The symbolic irrationality argument proves infinitude; the finite count
alone does not.
