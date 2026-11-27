---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/profile_extensions
title: "Profile extensions and their exact limits"
desc: "Adjacent depths, finite future memory and the original-source clock in affine orbit recoding."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# Profile extensions and their exact limits

For a source already in the coordinate x=36v-5, the simpler maps
32v-5,26v-5 and 17v-5 have exact seven-step/five-odd output pairs

    32v-5: 1101110 / 1101101;
    26v-5: 1011110 / 1101011;
    17v-5: 0111110 / 1100111,

for input32/23 respectively. The last pair is also obtained by composing
the block dictionary above. This profile change succeeds where a second
binary paired filter on the first-image language was impossible.

The complete profile-changing map covers every infinite P5 tape, unlike
the special polynomial filter's domain. Its output may have a depth-five
run and two consecutive even steps. No closure back into P5 is asserted.
A least positive H2 counterexample therefore cannot START with an infinite
P5 future; extending this statement to arbitrary H2 is the open supplier.
An arbitrary late P5 entry at time h still pays the extra original clock
3^O_h/2^h. The displayed ratios pay one P5 block, not an unbounded entrance.

## Profile extension tests and controls

The simple adjacent-profile extension is classified algebraically. A word
with d odd steps and one even step, placed after k odd steps, has deposit

    C_(d,k)=3^d+2^k 3^(d-k)-2^(d+1),       0<=k<=d.

For input depths d,d+1 and a constant map y=alpha*x+beta, put t=2/3.
If the chosen output even positions are k and ell, direct solution gives

    alpha=t^k(3t^(-d)-4)-t^ell(3t^(-d)-6).

For d>=3, k>ell makes alpha negative, since its largest possible bracket
is 5-(3/2)t^(-d)<0. If k=ell then alpha=2t^k>=2t^d; if k<ell then
alpha>=t^(k-d)>=1. The least positive slope is therefore2(2/3)^d,
the common-ancestor map with k=ell=d. Its worst first-block completion
cost is exactly3/2, so it does not pay the original prefix. For depths1,2,
the slope is (u+v)/6 with u in {1,2}, v in {5,7,10}, hence at least one.
For depths2,3 the least positive slope is the successful17/36 above.

These are obstructions to constant, per-block, clock-preserving affine
recoding, not to variable clocks or an operation on one integer. At a least
positive H2 counterexample, an INITIAL depth-one block is already excluded
by T^2(x)=(3x+1)/4<x for x>1; later depth-one blocks are not excluded by
that elementary argument and still obstruct a uniform transducer.

The finite-state repair was tested exactly with zero, one, two and three
future depths as the state. A common slope a and arbitrary state potentials
b_s must obey

    q_d b_next-p_d b_s+e_d a=C_output,
    (p_2,q_2,e_2)=(9,8,0), (p_3,q_3,e_3)=(27,16,-1).

The allowed deposits are{5,7,10} and{19,23,29,38}. Exact rational
enumeration of independent edge values gives respectively12,18,20,20
maps, all dyadic, and least positive slope 17 in every tested class.
profile_state_search.py reconstructs the systems and exhausts their
independent assignments. This finite result excludes no larger state space
or orbit-selected rule; no all-state rigidity theorem is asserted.

profile_descent.py replays 260 positive finite histories: all 256 depth words
of length8 and four longer words of length64, including both periodic
controls and an aperiodic selector. It checks the input parity word, all
36-congruences, literal output blocks, original-source formula, strict
positive descent, the depth-five bound, and all 48 optimality controls.
The finite source varies with the history; this supplies no infinite
integer P5 realizer.

A depth-four input block has transformed deposit160, outside the actual
length-five/four-odd deposit set{65,73,85,103,130}. Thus the same operation
does not extend unchanged even to depth four. Its coefficients and both
word dictionaries use the ternary map explicitly. The negative signed
cycles are used as exact algebraic controls in the batching obstruction,
not passed through a divergent-orbit consumer.

profile_transfer_controls.py checks the adjacent-depth classification for
d=1,...,12 and the literal cousin controls. The quinary parity prefix at
source 2569 reaches first anchor 8029; the same proposed formula gives
22733/6, not an integer. On the positive signed 5-cycle it gives-5/18.
The ternary source congruences are therefore doing explicit work.
