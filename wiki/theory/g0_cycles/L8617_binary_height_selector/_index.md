---
name: theory/g0_cycles/L8617_binary_height_selector
desc: "A full-conductor rational paired source defeats every strict binary-height profile but admits an explicit three-height repair."
tags: []
sources: []
id: L8617
statement: |
  For every primitive positive rational 3x+1 cycle whose exponent word
  is cyclically built from R_s=(1^s,2,2), s=0,1,2, and has a nonzero
  label, there exists a cyclic binary height profile H_i in {0,1}
  such that f_i=e_i+H_(i+1)-H_i>=1, the target denominator divides
  the source denominator, and the target's original primitive rank
  (sum(f)-length(f), number of exponents above one), evaluated after
  primitive reduction, is strictly smaller than the source's rank.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8617_binary_height_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8617_binary_height_selector/_refutation|_refutation]]: A full-conductor rational paired source defeats every strict binary-height profile but admits an explicit three-height repair.

[[theory/g0_cycles/L8617_binary_height_selector/evidence/_index|evidence/]]: Exact author checks and complete replay inputs for L8617.

***

**Standing.** Refuted at author standing, tier 0, by the complete
rational source with labels011211. The refutation covers every binary
profile, including profiles whose target might have a shorter primitive
period. It is not a counterexample to ordinary-only selection.

The [refutation](_refutation.md) retains all four admitted profiles and
a native three-height repair. The
[[research/g0_cycles/nonone_returns/signed_profiles|signed-profile consumer]]
explains why an exponent at least three suffices for the paired rank
objective without a negative signed charge.


## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8617_binary_height_selector/evidence/main.py
```

## Roadmap

The refutation and its complete witness replay are retained at author
standing. The
[[research/g0_cycles/nonone_returns/_index|ordinary paired-source selection problem]]
still needs a complete strict return at its full conductor.
