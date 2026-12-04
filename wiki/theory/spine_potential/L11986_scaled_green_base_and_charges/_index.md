---
name: theory/spine_potential/L11986_scaled_green_base_and_charges
desc: "The continuum of small shifted intervals and the exact uniform source charges have finite Green budgets."
tags: []
sources: []
id: L11986
statement: |
  For 1<=x<=1024 the full positive Green value g(x)<256.
  For every real 1<=N<=512, each class has F_X(N)<70.
  For N>=512 the charges in L11979 satisfy
   e_i<=1/4+1/512, dC<3/5, cR<11/10.
  With r<841/2000, beta=(70,95,95,129) is a strict supersolution of
  the four class inequalities when their coarsening factor is at most 27/20.
status: proved
tier: 0
depends_on: ["L11974"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11986_scaled_green_base_and_charges

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11986_scaled_green_base_and_charges/_proof|_proof]]: Author argument for L11986 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11986_scaled_green_base_and_charges/_proof|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11974_binary_source_green_reduction/_index|L11974]] supplies the guarded C deletion identity and its exact source masks.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
