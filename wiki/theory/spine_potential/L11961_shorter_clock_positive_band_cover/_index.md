---
name: theory/spine_potential/L11961_shorter_clock_positive_band_cover
desc: "The moving all-odd source forbids a contracting positive cover by fresh bands at strictly shorter clocks."
tags: []
sources: []
id: L11961
statement: |
  Let q>0, beta_K=2^(-K)1_(B_K), and
  (P_q eta)(y)=sum_(T(x)=y)c(x)^q eta(x), where c is 1/2 on even
  positive x and 3/2 on odd positive x. For every K>=1 there exist
  nonnegative c_(J,ell), J>=0 and 0<=ell<K, of total less than one,
  such that P_q^K beta_K<=sum_(J,ell<K)c_(J,ell)P_q^ell beta_J
  pointwise. Countable mixtures, if used, have the stated finite total.
status: refuted
tier: 0
depends_on: ["L11959"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11961_shorter_clock_positive_band_cover

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11961_shorter_clock_positive_band_cover/_refutation|_refutation]]: Complete author argument for L11961 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11961_shorter_clock_positive_band_cover/_refutation|the author refutation]].

**Dependencies.**

- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
