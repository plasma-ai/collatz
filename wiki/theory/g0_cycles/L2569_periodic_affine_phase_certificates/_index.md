---
name: theory/g0_cycles/L2569_periodic_affine_phase_certificates
desc: "Phase-dependent dyadic maps certify every same-count conductor-divisor target, but do not select one."
tags: []
sources: []
id: L2569
statement: |
  Let source and target be literal mx+b rational cycles with positive exponent words of the same full counts K,A, where m>=3 and b are odd and b is nonzero. A periodic nonconstant affine family H_i(x)=c_i x+d_i satisfying H_(i+1) F_(a_i)=F_(e_i) H_i, with F_a(x)=(m x+b)/2^a, obeys c_(i+1)=2^(a_i-e_i)c_i and d_(i+1)=(m d_i+b(1-c_i))/2^e_i. Such a family with dyadic coefficients exists iff the target conductor divides the source conductor. Coefficients in Z[1/(2m)] imply the same containment. For unit forcing each phase evaluation has a four-consecutive-source-phase expression. The retained source (1^12,2,3,7) has the explicit closed four-phase certificates in the proof to a primitive fifteen-cycle and to (1,2,1,2,2), both of conductor 13. These statements concern certification after target selection, not uniform target existence.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2569_periodic_affine_phase_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_proof|_proof]]: Phase-dependent dyadic maps certify every same-count conductor-divisor target, but do not select one.

***

**Standing.** Author-recorded, tier 0.  No independent verification or promotion is asserted.



The [proof](_proof.md) gives the hypotheses, derivation and limits. The
[[research/g0_cycles/higher_support_literal_descent/source_surgery/_index|source-surgery sketch]] uses this result at its stated scope;
ordinary-source nonemptiness remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/_index|evidence index]] specifies exact inputs and finite coverage.
The executable checks supplement the written argument; they do not certify the universal supplier.

## Roadmap

The stated result has no open mathematical clause. Extending it to a uniform
ordinary-source descent requires the separate supplier in the linked sketch.
