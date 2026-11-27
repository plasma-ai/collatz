---
name: theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_proof
title: "Proof of adjacent-swap block exclusion"
desc: "An exact commutator leaves a normalized intercept gap smaller than the common denominator."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of adjacent-swap block exclusion

***

For a word W with m letters, put T=sum t_i and B=T+8m. Its composite
map is (P*u+N_W)/Q, where P=3^T, Q=2^B and N_W is a positive integer.
Starting with P=Q=1 and N=0, chronological composition appends a letter t
by the exact updates

    N <- 3^t N + 2^(t+5) Q,
    P <- 3^t P,
    Q <- 2^(t+8) Q,

using the old Q in the first update. The swapped word has the same P,Q.
If P>=Q, both maps strictly increase every positive input, so no positive
cycle exists even without an integrality hypothesis. It remains to treat
P<Q.

Write the unequal adjacent letters as a<b, whichever order they have in W.
Let B_pre be the sum of t+8 before the pair and T_suf the sum of t after
the pair. In the two-letter composite, the difference of the intercept
numerators is

    3^b 2^(a+5) - 3^a 2^(b+5)
      = 2^(a+5) 3^a (3^(b-a)-2^(b-a));

the other two terms cancel. The preceding block multiplies this difference
by 2^B_pre, and the following block multiplies it by 3^T_suf. Therefore

    |N_W-N_W'|
      = 2^(a+5+B_pre) 3^(a+T_suf) (3^(b-a)-2^(b-a)).

The final factor is positive and coprime to six. For the family consisting
of these two block maps, the normalized range C of L10103 is exactly
3^(b-a)-2^(b-a). Since a>=11 and T>=a+b,

    C < 3^(b-a) < 3^T = P < Q.

L10103 forces any ordinary integer cyclic sequence at the block boundaries
to use only one intercept. The displayed difference is nonzero, so the two
block maps have distinct intercepts. A cyclic concatenation using both is
impossible. No bound on block size, period, or ordinary height was used.

The small block pair (13,14),(14,13) also has the separate low-center
exclusion of L2779. Here the lattice argument applies without any absolute
upper bound on the centers. Its scope remains a prescribed pair of block
types: a method for covering all return words by such pairs is not supplied.
