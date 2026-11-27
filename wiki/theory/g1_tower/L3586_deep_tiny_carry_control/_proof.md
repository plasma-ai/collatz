---
name: theory/g1_tower/L3586_deep_tiny_carry_control/_proof
desc: A two-sided CRT construction, exact terminating-tail pd certificate, and elementary high-price tail bound.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# theory/g1_tower/L3586_deep_tiny_carry_control/_proof

***

Let T(x)=(3x+1)/2 for odd x and x/2 for even x. A time t is
present-dominated (pd) if 3v2(T^t(n)+1)-2t is at least every future
score. The definitions E_w,f_k,H_k,R_k are those on the claim card.
Their low-price finiteness is supplied by
[[theory/g1_tower/L3600_vanishing_rank_energy/_index|L3600]]; the witness's
high-price maximum is certified elementarily below. The
[[theory/g1_tower/L3586_deep_tiny_carry_control/evidence/_index|retained program]] constructs the exact source
from these formulas, checks every prescribed parity and future score,
and evaluates the stated rational energies. No precomputed success file
is used.

For a fixed source define y_t=T^t(n)+1,
P_t=3^(number of odd inputs before t)/2^t and Q_t=y_t/P_t.
This definition determines the ratio used below.

## Construction and exact certificates


Use geometric weights w_r=2^(1-r), s=8 and kappa=1/100. Set

    h=256, L=1024, d=128, d0=32, G=160, k=288,
    D=128, g=1, q3=3^32, q2=2^130.

Take the unique residue r modulo q2*q3 satisfying

    r = (2^160-1)*2^(-288)                 modulo 3^32,
    r = (2^129-1)*3^(-128)                modulo 2^130.

Let m be the largest positive integer congruent to r modulo q2*q3
with m<=floor(2^1024/3^256). Both moduli and the chosen residue are
explicit; the inverses exist. Set

    A=2^160-1,
    B0=2^288*m-A,
    n=2^32*(B0/3^32)-1,
    B1=3^128*m.

The first congruence makes B0/3^32 a positive odd integer. The actual
orbit of n has the literal prefix

    1^32 0^160 1^128 0 1^128.

The second congruence makes the third anchor have depth exactly 128,
including oddness of its bank. At that third anchor the exact forward
orbit reaches 1 in 4572 steps; every intermediate future score is below
the initial score 384. Thus that anchor is globally pd. Its 1,2 tail
certifies the rest of the future, rather than truncating a pd test.

The three anchor times are 0,192,321, and their global scores
3d-2t are 96,0,-258. Within an odd run the score falls by five per step.
The last pd depth of the first run is 32-floor(96/5)=13. In the middle
run it is 128-floor(258/5)=77. The even gaps have depth zero and are
beaten by the next anchor. Therefore every pd time from n through the
middle exit at time 320 has depth at least 13, exceeding s=8.

The normalized-carry increase over the interval from its first exit to
its middle exit is exactly

    Q_next/Q_previous = 2^288*m/B0 = 1+A/B0,
    0 < A/B0 < 2^-746.                                (3)

Nevertheless the exact high insertion resource is

    H_288(m)=0.

This is a finite, certified maximum. For a>=0,
f_288(3^a m)<=log2 m+alpha*a. The integer certificate
3^200<2^317 proves alpha<317/200; m has bit length 619. The high score
is therefore at most 619-85a/200, negative for a>=1457. Exact rational
evaluation for 0<=a<1457 gives maximum zero, attained at a=0.

At the explicit low candidate b=256,

    E_w(3^256*m-1)=432,
    R_288(m,128) >= 432-256/100 = 10736/25.            (4)

This does not identify the low maximum. Its rigorous lower bound is
enough to refute, for example, the local proposal
R_k<=(s+2)+2^700*(Q_next/Q_previous-1), even on a fully deep actual
pd interval. The right side is below 10+2^-46, whereas (4) exceeds 429.
No theorem about every possible constant C_s is inferred from this
one witness. An eventual estimate on a single H1 orbit, allowing a
fixed initial-source charge, remains unrefuted and open.

The future-depth congruence is part of the witness and cannot be
discarded. This terminating integer is not an H1 counterexample.


The exact high-price calculation, all orbit checks, and the full CRT input
are retained with this claim. The lower bound on R uses only phase 256;
no finite scan is identified with the infinite low-price maximum.
The claim is a finite positive existence result, not an exclusion of
control cycles or of an infinite orbit.
