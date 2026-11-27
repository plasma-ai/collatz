---
name: theory/g2_divergence/L4890_coupled_quiet_burst_blocks/extension
title: "A length-thirty block and its original-source payment"
desc: "Exact extension, positive nested lift and a separate complete ordinary control."
tags: []
sources: []
created: 2026-10-28T11:40:00Z
updated: 2026-10-28T11:40:00Z
---

# A length-thirty block and its original-source payment

***

Use the [accepted-block criterion](_proof.md). From

    (a,c)=(-3,-174948044272841630586558940542),

the following preparation of length37 and burst of30 companion ones
produce the indicated forced input:

    e=0000000000001000001010111111111011010111111111111111111111111111111
    f=0001110011010000010101111111011011101111110111101011111111111011011

The final state is

    (a,c)=(-2,-3502320166340996584894897234545).

Exact integer replay verifies entry lag3 before the burst, |a|<=3 and
negative carry throughout, leading input zero, local input score3<=12,
carry gain greater than8, and availability of the next leading input zero.
The minimum carry magnitude is 20271479968214281193034103. This gives
25 consecutive accepted blocks, ell=6,...,30, totaling945 letters.

The literal word is the certificate. One efficient way to find such words
uses V=27c/q, which is an integer of the same parity as c. For a remaining
horizon L, its residue modulo2^(L+1) suffices to propagate

    2V'=3^f V+27(1-f)-3^(3+a')(1-e),

reducing the modulus by two after each step. Full integers must still check
the sign, height and growth conditions; a low-bit search does not certify
them. The [evidence](evidence/_index.md) replays the retained word directly,
without depending on its discovery search.

## The original-source cost

Let h_old and h_new be the least nonnegative half-source representatives
of the bare878-letter and945-letter words. Reconstructing their binary
residues gives exactly

    h_new-h_old=88297290704602613173*2^878>0.

Their bit lengths are877 and945. This is a positive lift of the original,
not stabilization. The actual continuation of h_old, and that of the
separate895-bit ordinary control, each disagree with the new word at its
first letter. Neither has an accepted ell30 continuation with any
preparation length0..37. Their actual lags first leave [-3,3] at offsets21
and7 respectively. These are exhaustive finite checks for those two
fixed sources only. They exclude no other completion of the cylinder.

Keep14 common odd padding letters and take the least half-source residue
of the959-letter word. Its lift4 modulo2^959 gives n=2h+1 congruent to1
modulo3 and an even X endpoint. The literal963-bit n and h are retained
in evidence/assets/extension_30.json. Fixing that original first, exact
replay verifies all959 pair steps and the original floor X>=n through
the endpoint. The complete n and h histories first reach1 at clocks5898
and5897. Backward propagation from their terminal1,2 cycle gives complete
D_X<=12 at all25 block starts. At the final cut, pair clock892, D_X=3
and D_Y=19. This source is distinct from the895-bit guard-absence control;
no guard-absence claim is transferred to it.

## Remaining gap and standing

This is author-recorded finite evidence. Both ordinary controls converge,
so neither realizes an infinite H1 companion. The conditional infinite
block theorem, including its negative nonzero completion defect, is
unchanged. Infinite extension and ordinary stabilization are separate
open obligations. The explicit next instance starts at the terminal state
above and asks for ell31 with preparation length at most38; no assertion
of its existence is made here. A restricted invariant family is still
needed beyond any finite chain of accepted words.
