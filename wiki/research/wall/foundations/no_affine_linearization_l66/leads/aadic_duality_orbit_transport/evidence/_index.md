---
name: research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence
desc: |
  Exact finite controls for the repaired component-defect and run
  statements: the symbolic collision family at increasing depths, the
  three positive 3n−1 component run counts through 10^3/10^4/10^5,
  the one-run T_{+1} boundary, and explicit failing mutations.
tags: []
sources: []
created: 2026-07-30T05:24:07Z
updated: 2026-12-09T06:58:27Z
---

# research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence

[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/_index|..]]

[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence/collision_components.py|collision_components.py]]: ...

[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence/common.py|common.py]]: ...

***

`collision_components.py` is the verifier-authored, standard-library-only
finite leg added with the repair; `common.py` is its local support module.
It checks the symbolic collision family at increasing depths, computes the
three positive \(3n-1\) component run counts through \(10^3,10^4,10^5\),
checks the one-run \(T_{+1}\) boundary through \(10^5\), and carries explicit
failing mutations.

Rerun from the repository root:

```sh
python3 \
  wiki/research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence/collision_components.py \
  --collision-max-k 60 --run-max 100000 --step-cap 20000
```

Expected final sentinel:

```text
COLLISION_COMPONENTS_PASS collisions=242 run_max=100000
```

This is finite corroboration only.  The same-ray run lemma and the
empty-or-infinite complement dichotomy are proved symbolically on the lead
page.

File names. `collision_components.py` is the verifier's leg filed under the name
of what it checks; its docstring and printed sentinels name the subject rather
than the batch label it was frozen with, and no check was edited.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
