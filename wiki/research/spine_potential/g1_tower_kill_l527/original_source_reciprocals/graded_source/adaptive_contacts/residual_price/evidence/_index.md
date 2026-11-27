---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence
desc: "Portable exact checks of complete residual images, mixed jet constraints, root carries, norm-jump certificates, orbit division and fraction-free frames."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:27:58Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/main.py
```

The repository environment and python-flint are the only dependencies.
Integer and exact rational arithmetic are used throughout. Full replay
normally takes under two minutes and also works under `python -O`.
Every failed obligation gives nonzero exit. There is no reduced quick
mode, network input, cached success dependency or private path.

`assets/inputs.json` holds literal source starts, multipliers, degree caps,
cut orders, exact carried polynomials, a norm-jump upper witness and the
finite invariants asserted by the mathematical pages. These were obtained
by exact contact-kernel elimination; the replay independently reconstructs
the kernels and invariants from the inputs instead of trusting recorded
success. Required outputs are regenerated in memory, not read from logs.

The six groups check: complete residual images and actual-value quotients;
all mixed binary conditions and odd-cleared carry lifts; a complete-image
norm lower bound with an upper witness; actual-root division on the entire
finite root kernel; every fraction-free pivot and its full capped-image
comparison; and the explicit nonprefix, first-jet and finite pd repairs.
The lower bound uses exact Gram--Schmidt on a checked unimodular basis,
not a numerical estimate or an assertion about LLL output quality.

L12229, L12230, L12232 and L12233 have general author proofs, with these
finite controls as tests. L12231 uses the exact complete-image certificate.
No check proves a cofinal H1 norm bound, an exact value for the rank-drop
minimum, or a lower bound on minimum coefficient-lift height. No independent
or formal tier is acquired by this replay.
