---
name: theory/g0_cycles/L2574_modular_run_contraction
desc: "Full affine congruence transfers every conductor prime power; independent run contraction permits coprime source totals."
tags: []
sources: []
id: L2574
statement: |
  Let m>1 and b be odd integers. For a nonempty binary word z with positive weight, put D_z=2^|z|-m^weight(z), C(empty)=0, C(ze)=m^e*C(z)+e*2^|z|, F_z(x)=(m^weight(z)*x+b*C(z))/2^|z| and q_z=|D_z|/gcd(|D_z|,b*C(z)). If both coefficients of F_w and F_v agree modulo |D_v| in Z[1/2], then q_v divides q_w. For m=3 this hypothesis holds when v is obtained from w by deleting homogeneous one-run powers R with (3/2)^R=1 modulo |D_v| and zero-run powers S with 2^S=1 modulo |D_v|. If w is the original primitive positive source, at least one one is removed, and v is positive with primitive odd period greater than one, the literal target has smaller original primitive odd period. An ordinary source therefore gives an ordinary target under these hypotheses. The grammar includes coprime original count pairs, but no arbitrary-source existence assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2574_modular_run_contraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2574_modular_run_contraction/_proof|_proof]]: Full affine congruence transfers every conductor prime power; independent run contraction permits coprime source totals.

***

**Standing.** Author-recorded, tier 0. No independent verification or promotion is asserted.

The [proof](_proof.md) gives the argument and its exact scope. The
[[research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction|construction and controls]] develop its role in the
[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|whole-target sketch]]. The ordinary-source supplier remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|evidence index]] specifies exact inputs and coverage.
Finite replay supplements the written proof and confers no independent tier.

## Roadmap

The stated theorem has no open clause. Universal ordinary-source descent is
a separate open condition in the linked sketch.
