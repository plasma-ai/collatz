---
name: theory/models_computation/L8438_content_cycle_switch_rigidity
desc: "A changed-type closed native chart schedule needs enough distinct slope contents; repeating a small content set cannot evade the quantitative rigidity bound."
tags: []
sources: []
id: L8438
statement: "Let P={1,5,7,10,17,25,37,55,82,41,61,91,136,68,34}. Consider a finite shortcut unit Collatz chart schedule with positive total clocks, returning its chart and both physical rows, using F(x)=-a_o+rho(x+a_i), with a_i,a_o in P, positive rational slopes, full affine native transports, and switches at the same actual pair of positive ordinary integer rows. Suppose all chart boundary rows are at most M and every switch has min(x,z)>=Z, and let C be the number of distinct prime-to-six slope contents. Define lambda(L)=min{|u log 2+v log 3|: (u,v) in Z^2 is nonzero, |u|,|v|<=L}. If the total source and output types differ, then lambda(2C log_2(M+136))<=270C/(Z+1). Every smooth nonidentity switch also satisfies the C=1 local inequality. If all contents are positive integers dividing the positive source determinant D_X=2^N_X-3^K_X, then C<=#{d|D_X:d<=M+136}. Assume every positive integer below 2^71 reaches 1. For a changed-type schedule with every switch row at least 2^71 and M<=2^k for integer k>=71, the certified necessary test requires C>=88527978,40334565,1040328 for k=100,1000,1000000 respectively. A smooth nonidentity switch with both rows at least 2^71 and at most 2^k similarly requires k>=2320141129648463227. Under the same basin hypothesis, every nonterminal unit cycle has K>=65470613321 and N>=103768467014. These are necessary bounds and do not supply any cycle or chart schedule."
status: proved
tier: 0
depends_on: ["L8437"]
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:34:11Z
---

# theory/models_computation/L8438_content_cycle_switch_rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8438_content_cycle_switch_rigidity/_proof|_proof]]: A changed-type closed native chart schedule needs enough distinct slope contents; repeating a small content set cannot evade the quantitative rigidity bound.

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
