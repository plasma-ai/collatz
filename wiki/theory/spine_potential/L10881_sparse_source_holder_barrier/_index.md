---
name: theory/spine_potential/L10881_sparse_source_holder_barrier
desc: "The size-only binomial Holder optimization exactly matches the survival likelihood exponent and leaves no strict continuation gain."
tags: []
sources: []
id: L10881
statement: |
  Put alpha=log_2 3, p=1/alpha, h(p)=-p log_2 p-(1-p)log_2(1-p),
  I=1-h(p), t=3/2, h0=5/4, and
  a(r)=log_2((1+t^r)/2)/r-log_2(h0), r>1.
  Then inf_(r>1)[I/r+a(r)]=p log_2(t)-log_2(h0),
  attained at r=log(1/(alpha-1))/log(t)>1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10881_sparse_source_holder_barrier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10881_sparse_source_holder_barrier/_proof|_proof]]: Author argument for L10881 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
