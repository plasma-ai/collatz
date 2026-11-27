---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/shadows
title: Guarded real shadows reconstruct integer F orbits
desc: Scale-64 windows give an exact positive-source dictionary; the broader rounding rule fails and window escape remains open.
tags: []
sources: []
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T07:20:21Z
---

# Guarded real shadows reconstruct integer F orbits

***

For the shortcut map, F denotes concatenations of blocks 2=110 and
3=1110. A positive integer F-infinite orbit diverges and has infinitely
many block-3 starts, each pd of depth three. An all-2 tail would require
8^j to divide one fixed positive x+5 for every j. No reduction from
general H2 to F is assumed. H2 has the meaning in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|target sketch]]. All complete arguments here are
author-recorded; open implications and finite tests have their stated scope. The [[theory/g2_divergence/L4722_guarded_shadow_dictionary/_index|guarded-shadow equivalence]] records its precise claim scope.

Put Y=x+5 and M_K the product of the F block multipliers. For a positive
F-infinite source,

    Y_K=M_K L+theta_K,
    theta_K=(9/4) sum_(j>=K, d_j=3) M_K/M_(j+1),
    L=Y_0-theta_0>0.

The backward recurrences are

    theta_K=(8/9)theta_(K+1)                         (block 2),
    theta_K=(16/27)theta_(K+1)+4/3                  (block 3).

Consequently 0<theta_K<=36/11, with

    block 2: 0<theta_K<=32/11,
    block 3: 4/3<theta_K<=36/11.

These bounds prove the original necessary windows at scale 16. But those
windows do not reconstruct each integer step. For example,

    eta=151/396,  eta'=(9/8)eta=151/352

are both in [7/22,1/2). The broad rule reconstructs Y=Y'=8, whereas the
affine block sends 8 to 9. This is a finite one-step failure; the
infinite broad-window converse remains unproved rather than refuted by it.
The exact interval test finds errors -3 through 3: 336 of 408 transition
pieces across integer parts 0 through 127 have nonzero error.

### Retain the next block's integrality

Every F start has Y in 4Z. If its successor is also an F start, the current
block must carry it into 4Z. Therefore

    block 2: Y=0 or 32 mod 64,
    block 3: Y=44 mod 64.

Use eta=M_K L/64. The guarded windows are

    V2=[5/11,1/2) union [21/22,1),
    V3=[7/11,2/3).

They have total length 4/33. Every positive F-infinite source supplies a
positive eta_0 whose orbit multiplies by 9/8 in V2 and by 27/16 in V3
and stays in these windows forever.

Conversely suppose such a positive real orbit exists. Write eta=q+f.
Reconstruct Y from the window containing f:

    [5/11,1/2):   Y=64q+32,
    [7/11,2/3):   Y=64q+44,
    [21/22,1):    Y=64(q+1).

Set theta=Y-64eta. These are exactly the displayed theta ranges. Both
Y and its reconstructed successor Y' belong to 4Z; the guarded residue
also makes f_d(Y) belong to 4Z. Moreover

    f_d(Y)-Y' = p_d*theta-c_d-theta',

where (p_2,c_2)=(9/8,0) and (p_3,c_3)=(27/16,9/4).
For each allowed branch, p_d*theta-c_d lies in (0,36/11]. Hence the
integer multiple of four on the left has absolute value less than
36/11<4. It is zero.

Thus x=Y-5 is an actual integer F orbit. Positivity of eta makes the
smallest reconstructed Y equal to 32, so x>0. An eventual all-2 tail
would imply 8^j | Y_K for every j, forcing Y_K=0, which is impossible.
Visits to V3 are therefore automatically infinite. This proves an exact
equivalence, with L=64eta_0 recovered by boundedness of theta and
M_K tending to infinity.

This is stronger than the broad necessary window statement, but it is an
arithmetic dictionary, not an exclusion. Its value is a zero-error
decoupling between the real shadow and the integer block map. A proof of
window escape still has to be supplied. A fixed-ratio interval theorem is not applied to this branch-dependent map. No external theorem is a premise.

### Exact first tests and controls

The guarded interval test has 72 nonempty transition pieces for integer
parts 0 through 127 and zero reconstruction error in every piece. On all
23 retained positive F-prefix rows (21 distinct sources) it checks 255 positions with a
following F block. It uses an exact all-3 formal tail to supply bounded
shadow values, without claiming that tail has an ordinary positive
realizer. The last finite block is not silently required to have an F
successor.

For the signed 3x-1 control use Z=x-5. The all-2 cycle has Z=0 and L=0,
so the positive-shadow hypothesis does not apply. Equivalently, sign
reversal reflects the guarded windows; it does not delete the cycle.

For 5x+1 take the integral coordinate Z=17x+7. Its exact blocks are

    Z'=25Z/8,
    Z'=125Z/16-25/4.

Here the maximum shadow is 100/109<1; the block-2 range is
(0,32/109] and the block-3 range is (4/5,100/109]. Already at scale 16
the windows

    V2-five=[105/218,1/2) union [107/109,1),
    V3-five=[21/109,1/5)

have zero reconstruction error: it is an integer of absolute value
less than 100/109. To recover an ordinary x one must also keep
Z_0=7 mod 17 and Z_0>7; that congruence is preserved by both blocks.
The quinary checker verifies 18 exact transition pieces and 510 positive
finite block words, with 3586 block positions. It asserts no infinite
quinary survivor or divergent quinary orbit.

**Post-mortem.** The broad windows dropped enough binary arithmetic to allow
rounding errors. Keeping the next start's lattice repairs that specific
loss. The quinary calculation shows that small shadow widths and exact
quantization alone are not a ternary divergence separator.
