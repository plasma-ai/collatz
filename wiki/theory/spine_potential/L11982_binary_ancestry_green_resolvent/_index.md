---
name: theory/spine_potential/L11982_binary_ancestry_green_resolvent
desc: "Guarded binary ancestry has a linear branching resolvent and leaves the residual Green input unpaid."
tags: []
sources: []
id: L11982
statement: |
  Repeatedly delete floor(x/2) while x is outside R, stopping at pi(x) in R
  at depth d(x). For c(x)=1 on even sources and D_M on C, put
  Q(x)=sum_(j<d(x))a^j c(floor(x/2^j)). Then
   g(x)=Q(x)+a^d(x) g(pi(x))
  in extended nonnegative reals, with the finite-clock upper analogue.
  Every residual root has d+1 allowed depth-d descendants, one odd, and
  G(K)=Qbar(K)+sum_(d=0..K)(d+1)r^d F_R(K-d), Qbar(K)<5,
  where F_R(J)=2^-J sum_(B_J intersect R)g. This does not bound F_R.
status: proved
tier: 0
depends_on: ["L11974"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11982_binary_ancestry_green_resolvent

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11982_binary_ancestry_green_resolvent/_proof|_proof]]: Author argument for L11982 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11982_binary_ancestry_green_resolvent/_proof|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11974_binary_source_green_reduction/_index|L11974]] supplies the guarded C deletion identity and its exact source masks.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
