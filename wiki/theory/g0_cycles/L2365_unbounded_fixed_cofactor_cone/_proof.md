---
name: theory/g0_cycles/L2365_unbounded_fixed_cofactor_cone/_proof
desc: "Two exact bases and strict induction ratios preserve an unbounded scalar cone."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2365_unbounded_fixed_cofactor_cone/_proof

***

**Verification record.** Author-recorded complete arithmetic proof.

At J=256, H=512, m=896, the exact integer comparisons are

    2^897*255 < 2^512*3^256,
    3^896 > 2^1410*255.

Under J->J+2, H->H+4, m->m+7, the right-to-left margin in the
first comparison grows by 144/128>1. The left-to-right margin in the
second grows by 2187/2048>1. Thus both hold for every even J>=256.
Replacing 3^J by the larger p=3^J+2^J gives both claimed inequalities;
decreasing g from255 preserves them. Also 7J/2>=J+1.

The exact bases are replayed in `first_tests.py`; its 2048 reference
checks are finite controls, while the induction proves the unbounded
claim. The scalar ray asserts no actual seed, admissible denominator,
word numerator or ordinary source. It therefore refutes only the stated
fixed-cofactor size repair, not a source-conditioned arithmetic estimate.
