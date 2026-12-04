---
name: theory/g0_cycles/L8566_logarithmic_survival_loss/_refutation
desc: "Actual canonical pairs refute a uniform four-log-period optimal deletion-loss bound."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:19:45Z
---

# theory/g0_cycles/L8566_logarithmic_survival_loss/_refutation

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proposed finite test bound ell<=4 log2 K for every canonical pair is
**false**, even with a common highest label and equal actual branches. On
K=15601, input 1, take the matching height patterns (17,25,17+w), with
w=31,61,127,251. The two low labels are 2 and 5; the middle labels are 62
and 77 for the first three, and 62 and 83 for the fourth. The common highest
labels are respectively 331,693,1466,2922. Up to overall sign each form has
coefficients

    (2^(w-8)-1, -(2^w-1), 2^w-2^(w-8)),       g=1.

Both actual branches are (2,1). Exhaustive enumeration of all 4096 subsets
of each twelve-term expansion gives exactly one zero-subsum-free residual
with the original total. Thus the recorded loss is optimal, not an artifact
of greedy deletion. The losses are approximately

    22.5805, 52.3369, 118.5129, 242.7085 bits.

The last two violate 4 log2(15601). These pairs are not close: their gap
logarithms are about 51.95,81.95,147.95,270.25. RB supplies respectively
16,27,50,93 usable coins. The examples refute the stated uniform loss bound;
they do not refute SA or assert an asymptotic family at other periods.

In particular, they do not refute a logarithmic loss bound restricted to
actual close gaps. That narrower input is unproved here; the retained close
examples do not settle its high-width regime.

The matched-height and equal-unit subclass has the elementary repair in [[theory/g0_cycles/L8564_matched_top_gap_decay/_index|L8564]].

## Verification and limits

This is an author-recorded exact counterexample. It uses L2324's algebraic expansion with actual primitive divisors, not its external S-unit inequality. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] enumerate every residual subset of the stated finite inputs. They imply no probability limit, close-only loss bound, or L526 conclusion.
