---
name: theory/spine_potential/L11989_finite_coarsening_certificates
desc: "Three exact all-horizon coarsening instances and two finite signed-support packets are certified."
tags: []
sources: []
id: L11989
statement: |
  For N in {615,1229/2,1024}, S_m(N)<27/20 for every integer m>=1.
  At N=615,h=112 the RC support inequalities hold with eta_M for M=1,...,8
   equal to (626,288,176,96,69,60,20,6)/1000, total 1341/1000.
  At N=1024,h=104 they hold with
   (567,332,163,113,71,25,8,7)/1000, total 643/500.
  All their preceding windows are paid. In these two packets every positive
  signed terminal coefficient lies at an integer at most 1024.
status: proved
tier: 0
depends_on: ["L11979", "L11985", "L11986"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11989_finite_coarsening_certificates

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11989_finite_coarsening_certificates/_proof|_proof]]: Author argument for L11989 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11989_finite_coarsening_certificates/_proof|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.
- [[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_index|L11985]] supplies the common-terminal identity and exact signed support rule.
- [[theory/spine_potential/L11986_scaled_green_base_and_charges/_index|L11986]] pays the continuum finite base and uniform source charges.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
