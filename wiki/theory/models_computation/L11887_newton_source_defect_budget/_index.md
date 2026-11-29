---
name: theory/models_computation/L11887_newton_source_defect_budget
desc: "An exact alternating-coefficient identity prices negative Newton differences at the unchanged native source."
tags: []
sources: []
id: L11887
statement: |
  A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
  For an integer k>=0 and a positive integer binary native window of at
  least k+1 digits, put
  f_j=g_(j+1)-g_j, W_k(x)=sum_(j=0)^k[8(x-1)]^j,
  L_k=[16^(k+1)+(-1)^k-17]/34, and let D_k(e) be the sum of
  absolute coefficients of W_k at positions where the digit disagrees
  with its negative-coefficient indicator. Then
  8^(k+1) Delta^k f_0=g_0-L_k+D_k(e).
  In particular Delta^k f_0<0 implies g_0+D_k(e)<=L_k-8^(k+1),
  and Delta^k f_0>=-floor(2^k/17). All available differences through
  order four are nonnegative; fifth-order nonnegativity is false.
status: proved
tier: 0
lean: Collatz.L11887.claim
depends_on: []
created: 2026-10-29T22:46:01Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L11887_newton_source_defect_budget

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11887_newton_source_defect_budget/_proof|_proof]]: An exact alternating-coefficient identity prices negative Newton differences at the unchanged native source.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L11887.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. No independent review, E9 exclusion or Collatz
boundedness proof is claimed.

The complete argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|The research owner gives the source qualifications, complete conditional consumer and remaining gap]].

## How to verify

Read the complete argument and run, from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence/main.py
```

The evidence page states the exact finite domain and full-versus-quick scope.

## Roadmap

The stated result is complete at author standing. The universal source-certificate supplier remains open.
