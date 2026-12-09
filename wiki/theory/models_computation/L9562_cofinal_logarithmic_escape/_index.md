---
name: theory/models_computation/L9562_cofinal_logarithmic_escape
desc: "Open cofinal logarithmic first-exit bound for the positive shortcut Collatz map."
tags: []
sources: []
id: L9562
statement: |
  There is C>0 such that for unbounded integer cutoffs Y the maximum
  first exit time H(Y) from positive integers below Y satisfies
  H(Y)<=C log2(Y), with nonescaping starts excluded and H=0 when empty.
status: open
depends_on: []
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9562_cofinal_logarithmic_escape

[[theory/models_computation/_index|..]]

***

Open claim. No proof or refutation is supplied.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

## Roadmap

- [ ] Prove the cofinal logarithmic first-exit bound for the positive shortcut Collatz map (e.g., via the sufficient cofinal mass bound of [[theory/models_computation/L9560_maximum_class_cutoff_union/_index|L9560]]), or exhibit a counterexample.
- [ ] Combine a proof with [[theory/models_computation/L9559_cofinal_escape_fast_consumer/_index|the L9559 FAST consumer]] in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]].
