---
name: theory/g2_divergence/L9438_past_block_valuation_identity/_proof
title: "Proof: Exact odd-prime valuation of past block collisions"
desc: "For the 10/110 block class, an original endpoint difference has exactly one plus the common suffix odd depth as its odd-prime valuation."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Proof: Exact odd-prime valuation of past block collisions

***

## Exact block-suffix valuation

If f future letters and a common past suffix containing k odd steps
agree, then 2^f 3^k divides the original endpoint difference. The
following identity determines odd-prime gain in a specific block class.

For blocks 1^d0, d in {1,2}, there is an exact answer. In z=(q-2)x+s,
s=+/-1, the block map is

    G_d(z)=q^d z/2^(d+1)+s/2.

After one block z=s/2 mod q. For predecessors in that class,

    G_1(z)=s/2+q s/8 mod q^2,
    G_2(z)=s/2 mod q^2.

Different last depths differ at exactly q-adic valuation one. Equal last blocks
multiply differences by q^d/2^(d+1). Thus if two endpoints' longest common
suffix has depths d1,...,dk, and the first differing blocks have predecessors
after the first block of the history,

    v_q(zj-zi)=1+d1+...+dk.

Suffixes reaching the initial boundary are outside this equality and keep the
initial-source price. This uses the original integer difference, not refreshed
residues. The finite evidence reconstructs a positive original for each signed or changed-multiplier case and checks every admissible endpoint pair. The quinary conductor z=1 mod 3 is paid.

**Standing:** automatic hidden-prime gain is false on this class. General H2
need not belong to it, and source-specific coincidences outside it remain open.
