---
name: theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence
desc: "Exact source rows, saturated images, rational duals, a complete conductor cut and integral repair witnesses."
tags: []
sources: []
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:04:41Z
---

# theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence

[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/_index|..]]

[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence/main.py`
from the repository root. Full and quick modes coincide. Expected runtime
is under one minute with less than 1 GiB; dependencies are the repository
Python tools and SymPy. All decisions use integers or exact rationals.

The retained input `assets/certificates.json` contains mathematical
witnesses from saturated-kernel construction, rational linear-program
basis selection and integer-fiber rounding. Discovery solver statuses
and logs are excluded. The entry point independently reconstructs the
source-27 coefficients and checks both inclusions of the integer images,
kernel saturation, rational primal-dual pairs, full numerical contents,
the larger-scale repairs and the stated primitive quality endpoints.

The negative result is established by recomputing the full-conductor
residue sublevel set and checking every affordable outgoing edge.
Its target is absent. The finite search cap is an explicit failure
condition, never a successful or partial result. A cached success
summary is not read. Controls check the loss of image rank on the
minus-three and plus-five cycles, the primitive-norm counterexample,
and the finite nested-carry delay examples.

The general transport and rounding lemmas have the mathematical proofs
in [the supporting page](../transport.md); finite runs illustrate their
conditions and check the displayed constants. They do not prove the
growing-width source-height implication or an all-start JOIN supplier.
No independent verification tier is claimed.
