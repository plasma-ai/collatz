---
name: wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/evidence
desc: |
  Exact finite controls for the repaired component-defect and run
  statements: the symbolic collision family at increasing depths, the
  three positive 3n−1 component run counts through 10^3/10^4/10^5,
  the one-run T_{+1} boundary, and explicit failing mutations.
tags: []
sources: []
created: 2026-07-30T05:24:07Z
updated: 2026-07-30T05:32:11Z
---

# wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/evidence

[[wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/_index|..]]

[[wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/evidence/common.py|common.py]]: Local support module for the finite leg (orbit iteration, component
resolution, run counting; standard library only).

[[wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/evidence/lot_a_components.py|lot_a_components.py]]: The verifier-authored finite leg: symbolic collision family,
three positive 3n−1 component run counts, the one-run T_{+1}
boundary, and explicit failing mutations.

***

`lot_a_components.py` is the verifier-authored, standard-library-only
finite leg adopted with the repair; `common.py` is its local support module.
It checks the symbolic collision family at increasing depths, computes the
three positive \(3n-1\) component run counts through \(10^3,10^4,10^5\),
checks the one-run \(T_{+1}\) boundary through \(10^5\), and carries explicit
failing mutations.

Rerun from the repository root:

```sh
python3 \
  math/wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/evidence/lot_a_components.py \
  --collision-max-k 60 --run-max 100000 --step-cap 20000
```

Expected final sentinel:

```text
LOT_A_COMPONENTS_PASS collisions=242 run_max=100000
```

This is finite corroboration only.  The same-ray run lemma and the
empty-or-infinite complement dichotomy are proved symbolically on the lead
page.
