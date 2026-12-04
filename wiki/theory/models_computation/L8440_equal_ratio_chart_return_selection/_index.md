---
name: theory/models_computation/L8440_equal_ratio_chart_return_selection
desc: "For equal-ratio cycles, one permitted periodic boundary seed supplies the entire affine attachment; the unresolved input is periodic seed selection."
tags: []
sources: []
id: L8440
statement: "Let X be an ordinary positive integer shortcut cycle of odd offset q>0 and type (N_X,K_X), with maximum M, and fix the finite native negative-phase chart palette P. Use charts F(x)=-a_o*q+rho*(x+a_i*q), with a_i,a_o in P. Permit positive rational smooth slopes, or prime-to-six integer numerator contents dividing D_X=2^N_X-3^K_X, with equal or separate input/output anchors. A closed chart schedule from X whose positive total source and output types agree and whose positive output rows are all below M exists if and only if a permitted chart seed from an actual source phase is itself periodic, with a native cycle Y below M satisfying N_Y/K_Y=N_X/K_X. Given that seed, positive windings r,s with r(N_X,K_X)=s(N_Y,K_Y) give the full affine identity T_Y^s F=F T_X^r, hence a one-block certificate without switches. A merely transient seed entering Y does not suffice unless a boundary chart on Y is separately supplied. This equivalence does not assert existence of a smaller periodic seed."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:34:11Z
---

# theory/models_computation/L8440_equal_ratio_chart_return_selection

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8440_equal_ratio_chart_return_selection/_proof|_proof]]: For equal-ratio cycles, one permitted periodic boundary seed supplies the entire affine attachment; the unresolved input is periodic seed selection.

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
