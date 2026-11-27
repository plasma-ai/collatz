---
name: theory/g0_cycles/unit_support/L7864_offset_homogenization
desc: |
  A positive variable-offset loop has strict rational unit descent and an exact common denominator determined by its offset excess.
tags: []
sources: []
id: L7864
statement: |
  Let m>=3 be odd, c in {-1,1}, e_i>=1, and N_i,g_i be positive
  integers satisfying m*N_i+c*g_i=2^e_i*N_(i+1) cyclically, with
  length r and E=sum e_i. Put A_i=sum_(j<i)e_j,
  D=2^E-m^r, C=sum_i m^(r-1-i)*2^A_i and
  B=sum_i m^(r-1-i)*2^A_i*(g_i-1).
  The unique unit-offset rational cycle with this word has
  0<x_i<=N_i, strictly at every phase if some g_i>1, and common
  reduced denominator |D|/gcd(|D|,B).
  If just one g_i=g>1, it is integral exactly when |D| divides g-1.
  For a fixed such chord, insertion of complete periods of an actual
  unit source cycle permits only finitely many integral homogenizations.
status: proved
tier: 0
depends_on: [L7863]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:51Z
---

# theory/g0_cycles/unit_support/L7864_offset_homogenization

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7864_offset_homogenization/_proof|_proof]]: Author proof with exact hypotheses, witnesses and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. This is an intermediate result, not a
cycle-exclusion theorem.



**Dependency roles.** [[theory/g0_cycles/unit_support/L7863_endpoint_contraction/_index|L7863 supplies the ordinary-path-induced raw loop]] used to test the automatic integer and support-preservation inference.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7862_dense_rejected_products/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

The evidence checks explicit witnesses and stated finite domains; the
universal assertions rest on the written proof.

## Roadmap

The stated proposition is proved at author standing. Its role and the
remaining cycle-specific forcing gap are recorded in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation and matching analysis]].
No implication from finite null tests to a universal supplier is asserted.
