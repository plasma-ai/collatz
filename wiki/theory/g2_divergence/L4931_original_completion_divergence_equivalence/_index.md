---
name: theory/g2_divergence/L4931_original_completion_divergence_equivalence
title: "Original completion is equivalent to positive ternary divergence"
desc: "The finite nonrepeating reciprocal bound identifies bounded source completion with divergence; under divergent input this makes a cofinal relative-carry bound an equivalent divergence instrument."
tags: []
sources: []
id: L4931
statement: |
  For a positive ordinary ternary shortcut trajectory x_s, put
  Y_s=x_s+1 and Q_s=3^(number of odd steps before s)/2^s.
  Then sup_s Y_s/Q_s is finite if and only if x_s tends to infinity,
  equivalently if and only if no trajectory state repeats.
  For a second divergent positive trajectory with coordinate X_t and
  homogeneous gain P_t, retain a positive original affine slope a0 and
  exactly transport it to a=a0 Q_s/P_t. At cofinal input and source
  clocks, with rho=(Y_s-aX_t)/(aX_t), bounded rho above is equivalent
  to divergence of the same original source x_s. The implication from
  nonrepetition uses the finite ordinary-integer reciprocal theorem L6000.
  No cofinal complete-depth condition and no original source supplier is asserted.
status: proved
tier: 0
lean: Collatz.L4931.claim
depends_on: ["L6000"]
created: 2026-10-28T21:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Original completion is equivalent to positive ternary divergence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_proof|_proof]]: The finite nonrepeating reciprocal bound identifies bounded source completion with divergence; under divergent input this makes a cofinal relative-carry bound an equivalent divergence instrument.

***

The [proof](_proof.md) is author-recorded, tier 0. The declaration named in
the `lean:` field, `Collatz.L4931.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its Lean proof uses L6000's reciprocal bound. No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded, tier 0.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

For the imported reciprocal premise, also read L6000's proof and run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py --quick
```

The quick domain checks the proof ingredients through parity length ten and
finite distinct segments from 110 specified starts. The written proof,
not those finite samples, supplies the infinite reciprocal conclusion.

## Roadmap

The equivalence is proved at author standing, using L6000 at its recorded tier. It diagnoses the missing divergence estimate without supplying it or retiring the original-conditioned route.
