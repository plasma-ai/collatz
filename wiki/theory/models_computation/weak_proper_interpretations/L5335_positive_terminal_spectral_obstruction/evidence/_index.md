---
name: theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence
desc: "Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:33:55Z
---

# theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/evidence/main.py` from the
repository root. The default is the complete declared finite check, with
no quick mode, external search, or cached output. Expected runtime is
seconds on a typical workstation. Each failed check remains active under
Python optimization and returns a nonzero exit status.

These calculations test the examples and interfaces identified on the
claim and proof pages. They do not constitute independent review of the
universal conclusion. Inputs are embedded exact integers or rationals,
except for the explicitly described stored matrix assets where present.

## Declared finite coverage

The exact AP example uses F=((2,1),(0,2)), T=((2,3),(0,2)), initial
e_0 and the final coordinate. At length N its value is
2^(N-1)*(N+2*popcount(w)). Levels 8,12,16, moduli 3,9,27 and intervals
[0,1),[1/3,2/3),[1/4,7/8) are counted exactly. The largest normalized
discrepancies multiplied by 2^N are respectively 3/4,13/18,17/24.
These are finite observations, not a proof of the general AP limit.
The checker also verifies the nilpotent carry, invisible Perron carry,
critical-coordinate and even-phase counterexamples in the research note,
and the finite 5x+1 control. SymPy is used only for exact matrix identities.
