---
name: theory/g0_cycles/unit_support/L7867_accepted_loop_descent
desc: |
  Accepted gcd loops have an exact even-defect integrality test; a proper simple unit-3 loop would give nontrivial descent.
tags: []
sources: []
id: L7867
statement: |
  Let m>=3 be odd and c in {-1,1}. Let positive odd integers N_i
  form a cyclic raw loop m*N_i+c*g_i=2^e_i*N_(i+1), where e_i>=1,
  g_i=gcd(N_i,N_(i+1)), and some g_i>1. Normalize its exponent word
  to the unique positive rational unit cycle x_i. For each proper edge s,
  let e_s,g_s be its exponent and gcd, and let r_s,B_s be the length
  and exponent sum of the following run of g=1 edges. Then normalization
  is integral exactly when the unique positive solution t_s of
  2^(e_s+B_s)*t_s-m^(r_(s-1)+1)*t_(s-1)=c*(g_s-1)
  consists of even integers. In that case the target Y_s of every proper
  edge satisfies Y_s>2^(B_s+1). If m=3,c=1 and the raw loop has at least
  two distinct vertices and no repeated vertex, its normalized cycle is
  nonconstant. If integral, it is a nontrivial unit cycle of strictly
  smaller maximum; no support condition on the descendant is required.
status: proved
tier: 0
depends_on: [L7864]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:45:39Z
---

# theory/g0_cycles/unit_support/L7867_accepted_loop_descent

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_proof|_proof]]: Author proof with exact hypotheses, controls and limits.

[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/_index|evidence/]]: Exact signed-product, cyclic-arc, accepted-loop, prime-signature and rank-two evidence on declared finite domains.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed. This intermediate proposition does
not establish the cycle-specific supplier needed for cycle exclusion.

**Dependency role.**
[[theory/g0_cycles/unit_support/L7864_offset_homogenization/_index|L7864]]
supplies positive strict rational normalization and its denominator.
The proof repeats the composition identity and adds the accepted-gcd
nontriviality and compressed-defect tests.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7867_accepted_loop_descent/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

The computation checks explicit witnesses and declared finite domains.
Universal assertions rest on the written argument.

## Roadmap

The stated proposition is proved at author standing. Its role, the
controls and the remaining forcing gap are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|the signature-budget and accepted-loop analysis]].
