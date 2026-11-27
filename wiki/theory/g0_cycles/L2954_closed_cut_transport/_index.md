---
name: theory/g0_cycles/L2954_closed_cut_transport
desc: "Exact scalar and joint cut recurrences retain full contents and the additive closing defect."
tags: []
sources: []
id: L2954
statement: >-
  For a rational odd cycle mu*x_i+c=2^e_i*x_(i+1), with odd mu>=3, nonzero odd c and e_i>=1, set A=sum e_i and D=2^A-mu^K. A fixed integer linear form L has canonical cut polynomial alpha_k X+beta_k and actual value ell. Its cut transition is alpha_(k+1)*mu/2^e_k=alpha_k-lambda_k*D/2^A and alpha_(k+1)*c/2^e_k+beta_(k+1)=beta_k+lambda_k*D*x_k/2^A. On an ordinary cycle, for every prime p not dividing 2*mu, its coefficient-content valuation is min(v_p(ell),v_p(alpha_k)), and only its truncation at v_p(D) is necessarily cut invariant. For mu=3 and ell nonzero, the lcm Gamma of the full prime-to-six cut contents divides core_6(q*ell), and N(ell/Gamma)>=1/q, where q is the common reduced label denominator. For two fixed forms, their coefficient determinant delta satisfies (mu/2^e_k)*delta_(k+1)=delta_k+(D/2^A)*(lambda_b,k*ell_a-lambda_a,k*ell_b). Full untruncated content invariance is false even on the ordinary 3x+5 cycle (19,31,49).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:35:26Z
---

# theory/g0_cycles/L2954_closed_cut_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2954_closed_cut_transport/_proof|_proof]]: Exact scalar and joint cut recurrences retain full contents and the additive closing defect.

***

**Standing.** Author-recorded, tier 0. No independent verification or
formalization is claimed. The statement has the hypotheses and scope in
[the proof](_proof.md); it does not prove or refute L526.

The cut identities keep the source and all coefficient contents in view. They correct the stronger content-invariance inference without claiming that all selected-minor methods fail.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py
```

The evidence reconstructs the finite witnesses and indices; the general
identities use the written argument. No cached output is a premise.

## Roadmap

The stated scoped result is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|closed-source context and height cover]] remains open.
