---
name: theory/g2_divergence/pole_excursions/L4636_paid_cleared_residual_return/_proof
title: "A guarded paid return clears the exponent with residual minus seven: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# A guarded paid return clears the exponent with residual minus seven: proof

***

All words, clocks, full-depth conventions and original acquisition are defined in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/notation|the exact notation]].

At the expanding return of L4619's terminal state, J=22 and c=-10,

    y+1=(3^22/206)(x+10),     C=206y-3^22(x+1)=9*3^22-206.

Choose an output-zero continuation. While J>=0 its input bit is forced
by e=1-(C mod2), and

    J'=J-e,     C'=(C-(1-e)*3^J)/2.

The word is forced by the exact zero-output recurrence. Its first 47 input bits are

    Wz = 00100111000100101110000000011010101110111100011.

They have 22 ones. At lengths 45,46,47 the states are respectively

    (J,C)=(2,-28),(1,-14),(0,-7).

The first has C=2^h u with h=J=2 and u=-7; the final two mixed steps
clear the exponent with nonzero odd residual -7. The whole-word identity is

    C(Wz)=10*3^22-206+6*2^47,
    T_Wz(x)=206*(y/2^47)+6.

The terminal pole is -200, and its zero root is 6. The input multiplier
is 3^22/2^47, less than 1/4000.

The exact actual guard is v2(y)>=47 at the initial (22,-10) state.
It supplies all 47 literal divisions of the same ordinary output.
The residual recurrence then forces every input bit, with nonnegative J
throughout. Positivity follows from the actual positive original pair;
the endpoint formula is also positive. Conversely the complete input
word with its terminal even input guard and the original 103 condition
realizes the output-zero word, as the ordinary replay verifies.

From the terminal pole -200, thirteen output ones give the literal input

    V = 0001110111000,

and reach c=-17, J=7. Indeed the integer pole takes its ordinary negative
trajectory -200,-100,-50,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34,-17.
There are six input ones and seven even inputs. Subsequent paired
U/1^11 blocks keep c=-17 and increase J by four. This is a guarded
return to another recurrent pole state; its occurrence is not supplied.

The original L4619 fixture, selected from the input cylinder
B U^65 E_i U^12 I W19 0111 by the source rule below, has
v2(y)=0 and d(y)=2 at its (22,-10) cut. The zero bridge does not continue
that fixture. The two ordinary examples below are distinct
sources, each fixed for its whole checked history.

## Whole original payment

Insert p additional common U blocks immediately after B, retaining

    n=6 mod103,     m=A(T^36(n)),
    A(x)=-17+9(x+17)/206,     gamma=(9/206)*3^23/2^36.

The complete input through the expanding return and zero bridge is

    B U^(65+p) E_i U^12 I W19 Wz.

The paired output is

    U^(65+p) E_o U^12 ZI Z19 0^47.

U has length 11 and seven ones on both sides. Its multiplier is
mu=2187/2048>1, so it preserves the original affine states while paying
the later contraction. Exact prefix comparisons give the least additional
padding p=72 for Wz, and p=96 if V/1^13 is also appended. The respective
minimum displayed original input multipliers are both exactly one.
One less U block fails in each case. The prefix with p=0 does not pay these whole excursions.

For each fixture let b be the parity-cylinder residue of the complete input
word plus one terminal bit (0 at c=-200, 1 at c=-17), and let Lg be that
guarded length. Choose n=b+k*2^Lg, where k is the least positive representative
of (6-b)*2^(-Lg) modulo103. Its n and
m=A(T^36(n)) are then unchanged. Every input and output bit is replayed.
At the reset entrance t, with x_t=T^t(n), input weight O and carry Cw,
put Q=Cw+10*2^t. The checker retains the exact original equality

    3^O*n+Q=2^t*(x_t+10),
    206*2^t*(y_(t-36)+1)=3^22*(3^O*n+Q).

Thus this is not a replacement of the inherited ternary unit by a free
unit. The actual source and both sides of the complete equality are kept.

| continuation | extra U | entrance t/s | terminal t/s | terminal J,c | full input D at G | full output D at terminal |
|---|---:|---|---|---|---:|---:|
| Wz/0^47 | 72 | 1860/1824 | 1907/1871 | 0,-200 | 3 | 0 |
| Wz V / 0^47 1^13 | 96 | 2124/2088 | 2184/2148 | 7,-17 | 3 | 12 |

The first pair has 1915-bit n and reaches one at input/output steps
10483/11005. The second has 2190-bit n and reaches one at steps
12467/12948. Complete envelopes are computed backwards from their known
1,2 cycles. Both have 0<m<n and terminal K_m/K_n(G)<1/10. The first
output already has full D=0 at the beginning of its 52-zero head; the
second has exactly 47 zeros and also full D=0 at that beginning.

These are two complete convergent examples, not divergent suppliers.
Their displayed prefix payment is not an all-time multiplier assertion.
They show that the return and its original payment are feasible. The
actual-source guard and a useful complete-depth endpoint remain separate.

For the unchanged Wz identity, 3x-1 has nonzero constant residual 2*C(Wz)/2^47, while 5x+1 has nonzero linear residual (3^22-5^22)/2^47. The retained finite witnesses are convergent and do not assert recurrence on a prescribed divergent source.
