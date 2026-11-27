---
name: research/g0_cycles/shared_integer_values/coupled_pencils/carries
desc: >-
  Two exact least closed carries for the (17,27) binary lanes, proved without a reset or mark-separation assumption.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/carries

This is the full author proof of [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]].
The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|source definitions]] fix the same literal forcing throughout.

## The exact least carry for coprime binary lanes

The construction retains persistent states. It requires no lower bound
on the mark gaps and no background reset.

Let n=17, m=27 and let epsilon be the ceiling-balanced 17-word.
In pq consecutive 17-blocks take nonempty binary words U and V of coprime
periods p and q. At within-block phase 1 use f=1+U; at phase 15 use
f=1+V; use f=1 elsewhere. Both distinguished epsilons are two. Thus f is
a stable power-of-two forcing and yields a literal word

    e_i=epsilon_i+log2(f_(i+1))-log2(f_i)

with positive labels in {1,2,3}, the actual minimum-discrepancy root and
literal unit forcing. Primitive U,V give the primitive source as in L2512.

For the carry of 2f, let F_ab be the 17-step floor map with forcing two
at each row, increased to four at phase 1 if a=1 and at phase 15 if b=1.
Every F_ab is monotone and is pointwise at least B=F_00. Direct exact
integer arithmetic gives B's least nonnegative fixed point 116 and the
following promotion table. An unlabelled arrow after the indicated map
is one background B step.

| Starting fixed carry | Available mark or pair | Image and background promotion |
| --- | --- | --- |
| 116 | U | 121 |
| 121 | U | 127 |
| 127 | U | 131 |
| 131 | V | 133 -> 137 |
| 137 | U | 143 |
| 143 | U | 148 |
| 148 | V then U in consecutive blocks | 152 -> 155 |
| 155 | U | 158 -> 161 |

All promoted endpoints are fixed by B. A periodic actual carry is at least
116 at every block boundary: compare repeated traversals with iterations
of B from zero. If it is at least a fixed carry s at every boundary, an
occurrence of the indicated mark or pair promotes it to the next endpoint;
subsequent actual maps, being at least B, cannot drop below that endpoint.
Periodicity then places the whole closed carry above the new endpoint.

Nonempty U and V provide each individual mark. Coprimality provides the
consecutive pair: choose U_r=1 and V_s=1 and solve
j=s mod q, j+1=r mod p. The Chinese remainder theorem supplies this
occurrence in the same pq-block closed word. Hence every closed
nonnegative carry is at least 161 at each block boundary.

The candidate carry inside each 17-block is

    u*=(161,121,91,137,103,155,116,87,131,
        98,148,111,83,125,94,142,107).

It closes at 161. For forcing two its stable remainder is

    b*=(1,1,1,1,1,3,2,1,3,0,2,3,1,1,0,0,1).

The two marked remainders are b*_1=1 and b*_15=0. Adding two at either
or both leaves them below four and changes no carry. Thus u* repeated is
an actual closed stabilizing carry for every U,V. The lower bound above
and the least-odometer property L2518 prove that it is the legal odometer,
not merely some stable representative. In particular

    h_0=f,
    h_1=b* repeated +2U at phase 1 +2V at phase 15.

This is a uniform statement about the same actual source. It does not
replace the carry by one chosen independently at each phase.

`evidence/util/lane_carries.py` replays all 831 background states, the nineteen
persistent 51-block carries, all three single-mark maps, all 432 nonempty
second-lane patterns with periods 1,2,4,5,7,8, and six long/short fixtures.
It checks that each mark has zero carry response at 161.
`evidence/util/uniform_shadows.py` checks the shorter promotion table directly,
including absence of a background fixed point below 116, and four larger
coprime-period pairs (5,7), (7,5), (7,11), (11,13).

The source height also stays in the strict supplier's domain. If x_base
solves M x_base=1 on the 17-block, positivity of M inverse and 1<=f<=2
give y_i=x_i/f_i>=x_base,i/2. Exact computation gives

    min x_base=548440271/5077565 >108,

so every such source has minimum greater than 54. Physical denominator
clearing changes the forcing and does not preserve this unit odometer.

## The next least carry, including the closing mark

Keep any nonempty binary U,V of coprime periods. In particular this
includes U=(0,0,1) and odd second period ell prime to three. The input to the next stabilization is
2h_1=2b_*+4U delta_1+4V delta_15 at each 17-block. Write B_2 for the
unmarked 17-step floor map for input 2b_*.

The least nonnegative fixed carry of B_2 is 235. There is no single
17-periodic boundary carry fixed by all four marked block maps; the
constant-boundary proposal is false. On actual sources the boundaries
instead have the exact two-state form

    u_(2,17j) = 298 + V_(j-1).

Here and below V indices are cyclic modulo ell. To prove leastness,
all closed nonnegative carries first dominate the least background
fixed point, 235. Apply a V-marked block followed by a U-marked
block, then relax by B_2. The successive persistent lower bounds are

    235 -> 251 -> 257 -> 263 -> 268 -> 275 -> 278
        -> 281 -> 284 -> 287 -> 292 -> 295 -> 298.

The first relaxation runs 235,241,244,247,248,251; the other chains
are recorded in `evidence/util/third_state_algebra.py`. Every endpoint is fixed
by B_2. A consecutive V,U pair occurs by CRT for the two coprime
periods, and any additional marks only increase a block map. The
same closed-cycle lower-bound propagation used for u_* therefore
establishes 298 at every boundary. A V-marked block raises the next
lower bound to 299. Direct evaluation at all eight triples
(U_j,V_j,V_(j-1)) gives outgoing carry 298+V_j, closing the proposed
carry and proving it is the least one. This uses arbitrary cyclic
spacing, not an isolated-event approximation.

The third state is exactly

    h_(2,17j+r) = b_(2,r) + U_j d_r + V_j delta_(r,16) + 3 V_(j-1) delta_(r,0),

where

    b_2=(0,2,0,1,0,0,0,1,1,1,3,2,1,2,1,3,0),
    d  =(0,0,1,-1,1,3,0,0,0,0,0,0,0,0,0,0,0).

All mixed Boolean differences vanish in the eight exact block
traces. In particular, the speculative destruction of H by an
interaction term does NOT occur at this state: H remains an exact
common factor. The new information is the different residual
polynomial, not loss of that exact factor.

The proof uses [[theory/g0_cycles/L2518_persistent_literal_carries/_index|L2518]] for least closed carries and [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]] for the literal lane source. The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence]] checks each finite transition explicitly.
