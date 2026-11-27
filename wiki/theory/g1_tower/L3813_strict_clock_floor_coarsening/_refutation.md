---
name: theory/g1_tower/L3813_strict_clock_floor_coarsening/_refutation
desc: An actual four-edge floor word refutes uniform extraction of strictly increasing clocks by consecutive grouping.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3813_strict_clock_floor_coarsening/_refutation

***

For any r-edge normalized block with D_i>=1, its composed toll is odd and
prime to three. Its last positive term gives

    C_block>=2^(L-K_last) C_last.

Retaining the floor would require

    (49/1000) L<=K_last-log2 C_last<=K_last.                (18)

Thus swallowing a severe drop into its predecessor generally destroys the
floor; for two edges, K_next<(49/951) K_prev already suffices. There is no
remaining factor two or three to remove from the composed toll.

An actual finite counterexample has four successive one-even-letter
resets, all D=12,K=13,C=1, realized by

    x0=15,029,586,169,307,262,975,
    M=3,669,332,560,866,031,            w0=0.

The grouped tolls at lengths r=1,2,3,4 are

    1, 539633, 286850210017, 152444512217458385.

Only r=1,2 meet C_block^1000<=2^(951*13r). For every r>=3, the lower
bound C_block>=3^(12(r-1)) already exceeds the floor. Strictly increasing
group clocks can therefore use only block lengths 1 then 2, covering at
most three edges. All eight partitions of the four-edge word fail.
The comparison for all r>=3 follows already from 3^7>2^11, so it does not
rely on a rounded value of log2(3).

This refutes a uniform finite transformation on actual floor words. It
does not refute a separately qualified cofinal extraction on a hypothetical
infinite H1 integer, and none is proved here. Discarding edges changes the
history; merging must pay (18).

**Verification scope.** The explicitly given integer and all eight partitions are checked by the portable evidence. No independent tier, infinite H1 counterexample, or failure of qualified cofinal extraction is claimed.
