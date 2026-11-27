---
name: theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence
desc: Exact source contact, coprimality, continued fractions, positive images and the sign-control root.
created: 2026-10-27T22:10:23Z
updated: 2026-10-27T22:17:51Z
---

# theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence

[[theory/g1_tower/L3312_plateau_normal_degree_gaps/_index|..]]

[[theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence/main.py

The full finite domain is stages s=2,3,4, with (D,N) equal to
(2,6),(5,34),(32,1059). Exact polynomial arithmetic checks degrees,
coprimality and the first nonzero remainder coefficient. An independent
formal Euclidean algorithm checks the convergents and every following
degree within its degree-32 range. The original-bank evaluations and
the complete coefficient price are computed integrally, and the
negative-sign cyclic root Y=4 is retained. Multiplier-five rational
specialization is also checked. Complete coefficient constraint matrices
independently give evaluated ranks 2,1,1,1,2 at cuts 5,6,16,28,29.

The proof establishes the unbounded degree ratios, formal H1 and
whole-word exclusion; these are not extrapolated from the finite
range. The script uses python-flint and the shared Checker, reconstructs
all inputs and has no quick mode. Failures remain active under Python
optimization. Runtime is a few seconds and confers no independent
verification standing.
