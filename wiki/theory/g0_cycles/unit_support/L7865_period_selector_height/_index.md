---
name: theory/g0_cycles/unit_support/L7865_period_selector_height
desc: |
  Mixed-position period twists have an exact multiplier and an exponential lower bound on accepted integer parameters.
tags: []
sources: []
id: L7865
statement: |
  Let 3*n_i+1=2^a_i*n_(i+1) be a primitive positive odd unit cycle
  of length k>=2 and A=sum a_i. Put rho_i=(3*n_i+1)/(3*n_i).
  For h0 in Z^k of weight one, write R_h0=P0/Q0 in lowest terms.
  For w_j=1-k*e_j and q in Z, R_(h0+q*w_j)=R_h0*tau_j^q,
  where tau_j=2^(A-k*a_j)*(n_j/n_(j+1))^k is not 1.
  If q is nonzero and the product is an accepted integer neighbor
  ratio 1+1/T, then
  T>=min(n_j,n_(j+1))^(abs(q)*k)/max(P0,Q0).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:51Z
---

# theory/g0_cycles/unit_support/L7865_period_selector_height

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7865_period_selector_height/_proof|_proof]]: Author proof with exact hypotheses, witnesses and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. This is an intermediate result, not a
cycle-exclusion theorem.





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
