---
name: theory/g1_tower/L3895_exact_prefix_quadratic_content/evidence
desc: "Exact local-content checks, complete orbit-prefix controls and finite witnesses for the all-carry quadratic theorem."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3895_exact_prefix_quadratic_content/evidence

[[theory/g1_tower/L3895_exact_prefix_quadratic_content/_index|..]]

[[theory/g1_tower/L3895_exact_prefix_quadratic_content/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/theory/g1_tower/L3895_exact_prefix_quadratic_content/evidence/main.py

The same command with `python -O` runs every obligation. Runtime is a few
seconds or less. The only dependencies are Python integer and rational
arithmetic and the shared `tools.Checker` and `evidence_parser`. Exact
inputs are explicit in `util/content.py`; no scratch file or cached
success output is an input. Every failed obligation gives a nonzero exit.

The default checks 9720 determinant-two local-content cases, 42 adaptive
determinants and six sigma-zero cases with ternary-nonunit b. Complete
100-letter ordinary orbits from seeds 54,34,14 in positive three,
negative-offset three and positive five supply 224,136,208 quadratic
checks respectively. These retain the complete starting chart and the
depth at every start of an odd run. The code also checks the retained
large-prefix candidate, the complete carry-five source of the proof,
and the cycle identities at sigma=2,10,64.

The checks test the all-prime content against the gcd of all three
expanded coefficients, exact source identities, binary primitive
precision and full coefficient norm, including the sign in its endpoint
formula and the explicit coefficients (51,-30,27). The all-order proofs and the exact
all-carry optimizer identity are in `_proof.md`; no finite scan is offered
as their proof or as a cofinal H1 estimate. This is author evidence,
not independent verification.
