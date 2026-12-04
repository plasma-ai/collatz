---
name: theory/g0_cycles/L2845_half_numerator_conductor_filling
desc: "Even a midpoint in the same exact conductor residue class need not be a legal half-word numerator."
tags: []
sources: []
id: L2845
statement: |
  Let e,f be positive t-letter words of total a with
  3^t<2^a<4^t. Put M=2^a+3^t. If rho(e) and rho(f) are
  congruent modulo 4M, then their midpoint is rho(v) for some
  positive t-letter word v of total a.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T17:56:04Z
---

# theory/g0_cycles/L2845_half_numerator_conductor_filling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2845_half_numerator_conductor_filling/_refutation|_refutation]]: Even a midpoint in the same exact conductor residue class need not be a legal half-word numerator.

***

This rejects arithmetic-progression interval filling as a source-free repair of the half-word count. The full ordinary unit implication remains open.

**Standing.** Complete author-recorded refutation, tier 0.
The [argument](_refutation.md) gives its exact scope. No independent review or
formal verification is claimed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-residue sketch]] identifies its role and the remaining
ordinary-source gap; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/_index|exact evidence]] checks the
witnesses and declared finite domains, not that open implication.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py
```

## Roadmap

No mathematical obligation remains for the stated midpoint refutation.
The linked canonical-residue sketch still needs a source-dependent reason
that a legal periodic half word has numerator divisible by D. This
equal-total midpoint test neither supplies that word nor treats a cut
with nonzero half height.
