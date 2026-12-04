---
name: theory/models_computation/L8439_terminal_boundary_excess_budget
desc: "Terminal chart outputs obey a weighted boundary excess budget, yielding an exact finite anchor theorem and a conditional terminal exclusion through maximum 2^8933."
tags: []
sources: []
id: L8439
statement: "Use the native unit chart calculus and P of L8438, with arbitrary nonnegative individual clocks, positive total input and output clocks, and slopes whose prime-to-six content is a positive integer dividing D_X=2^N_X-3^K_X. Let X be a primitive ordinary positive integer source cycle. For each actual row x admitting a chart to 1 or 2, let A_x be its permitted input anchors, B_X the set of those rows, w(t)=v_2(t)+2v_3(t), and d(x)=max_{a in A_x}w(x+a)-min_{a in A_x}w(x+a). Every finite closed chart schedule from X to the terminal cycle satisfies 2K_X-N_X<=sum_{x in B_X}(6+d(x)). No intermediate-row chart coverage or block-length bound is assumed. Every ordinary integer 181439<x<=2^10000 has at most one input anchor for such a terminal chart, even without the restriction that the numerator content divide D_X. Conditional on every positive integer below 2^71 reaching 1, no nonterminal ordinary unit source with whole maximum M<=2^8933 admits such a closed terminal-output schedule. The basin premise is not verified here, and no output supplier or all-scale terminal exclusion is claimed."
status: proved
tier: 0
depends_on: ["L8438"]
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:34:11Z
---

# theory/models_computation/L8439_terminal_boundary_excess_budget

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8439_terminal_boundary_excess_budget/_proof|_proof]]: Terminal chart outputs obey a weighted boundary excess budget, yielding an exact finite anchor theorem and a conditional terminal exclusion through maximum 2^8933.

***

## Roadmap

The [proof](_proof.md) establishes the stated conditional result. No clause
of this claim remains open. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/_index|source-conditioned surgery argument]]
uses it to delimit the remaining cyclic supplier; it does not solve L526.

## Evidence and standing

Author-recorded, tier 0. The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact re-runnable evidence]]
checks the declared finite arithmetic and native witnesses from their exact
inputs. Run its documented command from the repository root. No independent
review or stronger tier is claimed. Any basin-floor premise in the statement
is an explicit hypothesis, not a computation verified by this evidence.
