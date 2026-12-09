---
name: theory/models_computation/L9559_cofinal_escape_fast_consumer
desc: "Logarithmic first-exit bounds at unbounded cutoffs force infinitely often exponential growth on every divergent orbit, with a matched conditional FAST consumer."
tags: []
sources: []
id: L9559
statement: |
  Let H(Y) be the largest first exit time from positive integers below Y,
  or zero if no such integer ever reaches Y. If C>0 and H(Y)<=C log2(Y)
  for unbounded integer cutoffs Y, then every divergent positive integer
  3x+1 shortcut orbit has x_n>=2^(n/C) infinitely often. Consequently,
  this cofinal exit hypothesis together with the source-floor hypothesis
  of L9551 at some beta>0 and 0<=p<1 satisfying p<(1+1/C)/log2(3)
  implies boundedness of every positive integer shortcut Collatz orbit.
  Both hypotheses remain unproved.
status: proved
tier: 0
depends_on: ["L9551"]
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9559_cofinal_escape_fast_consumer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9559_cofinal_escape_fast_consumer/_proof|_proof]]: Logarithmic first-exit bounds at unbounded cutoffs force infinitely often exponential growth on every divergent orbit, with a matched conditional FAST consumer.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9559_cofinal_escape_fast_consumer/_proof|proof]] gives the argument.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

**Dependency role.** [[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]] excludes the infinitely often exponential rate under the matched distinct-source floor.

## Roadmap

The stated conditional exponential-growth implication and matched FAST consumer are closed at author standing (tier 0; no independent review or Lean formalization). Proving the open cofinal logarithmic first-exit bound [[theory/models_computation/L9562_cofinal_logarithmic_escape/_index|L9562]] in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]] remains open.
