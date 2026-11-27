---
name: theory/g2_divergence/L4327_formal_no_h2_zero_liminf/_proof
title: Formal pd depths can escape with zero lower one-frequency — proof
desc: |
  Formal pd depths can escape with zero lower one-frequency.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Formal pd depths can escape with zero lower one-frequency — proof

***

A no-H2 formal tape can be constructed explicitly with all pd depths
tending to infinity but limiting multiplier-branch frequency 2/5.
For j>=1 concatenate

    1^(j^2) 0^(floor(3(j+1)^2/2)-j).

Let t_j start the j-th run, k_j=j^2 and H_j=3k_j-2t_j. With
eta_j=(j+1)^2 mod 2,

    H_(j+1)-H_j=-5j^2+2j+eta_j<0.

Inside a one-run its score decreases by five per step. Every zero in
the following gap has score below H_(j+1). Since all later run-start
scores decrease, the exact full-future pd classification in block j is

    d >= ceil((2j+eta_j)/5).

This lower bound tends to infinity, so there is no bounded-depth pd
subsequence. The multiplier count through J blocks is J^3/3+O(J^2),
and the elapsed time is 5J^3/6+O(J^2). Each next block has length
O(J^2), which is negligible compared with this elapsed time. The frequency
at arbitrary times, not only at block endpoints, therefore tends to 2/5.
No strengthening above 2/5 follows from the cover alone.

Without assuming the frequency exists, even that liminf bound fails.
Take k_j=2^(2^j) and gaps g_j=3k_(j+1)/2-k_j. Again all future
run-start maxima strictly decrease, now with

    H_(j+1)-H_j=-3k_j,
    minimum pd depth in block j=ceil(2k_j/5).

At the end of the gap before the next huge run, the frequency tends to
zero; at the ends of the huge one-runs it tends to 2/5. The full-pd
depths still tend to infinity. Thus liminf=0 and limsup=2/5.

These are formal no-H2 tapes, not DIV* or positive integer controls.
They intentionally do not satisfy the divergent ternary ballot bound.
They refute a pure shadow-cover bridge, not a statement that
also uses the positive-source growth inequality. To use that additional
inequality one would need a new composition, not the advertised 2/5
argument.

The exact formulas and full-future competitor comparison are checked in
the shared evidence `util/formal_controls.py`. The regular family is checked through
100 blocks; the rapidly growing family through seven blocks. The proofs
above cover the infinite tails without truncating pd.
