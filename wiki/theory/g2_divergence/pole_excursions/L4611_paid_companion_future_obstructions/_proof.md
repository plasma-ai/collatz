---
name: theory/g2_divergence/pole_excursions/L4611_paid_companion_future_obstructions/_proof
title: Paid fixed companions can fail every specified shallow cut — argument
desc: Exact argument and scope of L4611.
tags: []
sources: []
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Paid fixed companions can fail every specified shallow cut — argument

***

Fix the ordinary ternary shortcut map. Let
$P_n(t)=3^{O_n(t)}/2^t$, $K_n(t)=(T^t(n)+1)/P_n(t)$ and
$D_n(t)=\max_{s\ge0}(3v_2(T^{t+s}(n)+1)-2s)$.
Use the exact words
`U=11110111000`, `V=011`, `Z=11101110001`. They satisfy

$$
T_U(x)+17=\frac{2187}{2048}(x+17),\qquad
T_V(x)+10=\frac98(x+10),\qquad
T_Z(x)+25=\frac{2187}{2048}(x+25).
$$

Set $\mu=2187/2048$. The literal negative itinerary from $-225$ to $-17$
has 29 steps. Prefix it by seven ones to obtain

`B=111111111111010010101001001110111000`.

Its length is $q=36$, its weight is 23, and $P_0=3^{23}/2^{36}$.
Direct composition gives

$$
T_B(n)+17=P_0(n+30859/2187).
$$

For an actual positive input with prefix $B$, put $x_0=T^q(n)$.
Negative integers or rationals below specify finite parity cylinders;
the original sources in every ordinary conclusion are positive integers.


## Ordinary completion

For an all-parameter ordinary construction, the following terminal
completion is sufficient. A finite input word W of length L, weight O
and carry C ending in one has 3 not dividing C. Choose arbitrarily large
J with 2^(L+J)=C mod 3^O, and put n=(2^(L+J)-C)/3^O. Indeed v3(4^(3^s)-1)=s+1 follows by induction under cubing,
so two has order 2*3^(O-1) modulo 3^O and generates its unit group. This realizes W literally, ends at 2^J, and
then has only zeros until the 1,2 cycle. Thus the complete input future
is specified. The much smaller binary lifts used in the finite evidence have
their entire relevant futures checked separately.


## Two original poles fail at the same shallow cut

Let

    U = 11110111000,       T_U(x)=(2187x+2363)/2048,
    V = 011,               T_V(y)=(9y+10)/8,
    Z = 11101110001,       T_Z(y)=(2187y+3475)/2048.

Their negative fixed points are respectively -17,-10,-25. U and Z
are two phases of the same eleven-step negative cycle; V is the
three-step negative cycle. All three identities are exact affine word
identities. Their literal inverse guards still have to be supplied.

Let w be the 29-letter actual negative itinerary from -225 to -17,
and let B=1^7 w. Then |B|=36, its weight is 23, and

    P0=3^23/2^36.

The minimum multiplier on w and one following negative cycle is
3^16/2^29. The initial seven ones therefore pay every input prefix of
B U^r 11111, for every r>=1. At q=36 the full input future of a terminal
completion satisfies d_x(q)=4 and D_x(q)=12. The later five-one terminal
guard is at distance 11r and costs at most 15-22r.

Keep the original sources

    m9=9(n+1)/32-1,       m17=17(n+1)/32-1.

The initial input depth is twelve, so the original divisions and the
seven common odd steps are literal. After those steps the input has
negative shadow -225, and the two output shadows are -64 and -120.
They reach -1 in respectively six and ten steps.

The input word agrees with the negative -225 itinerary for exactly
33+11r bits after the seven-one ramp. Its subsequent bit differs.
Each output agrees with its negative shadow for 28+11r bits. Therefore
at the same original clock q,

    d_(m9)(q)=d_(m17)(q)=11r-1,
    D_(m9)(q), D_(m17)(q) >= 33r-3.                 (1)

This is an all-r ordinary finite family with complete input pd status.
It refutes a universal bounded-depth assertion at that cut for the
fixed 9/32 choice as well as for 17/32.

The completion budget is still paid. If sigma_p is the finite
sum of inverse multipliers at the even steps of the negative output's
preperiod to -1, then throughout the subsequent long odd run

    K_(m_p)=p(n+1)/32+(2/3)^7 sigma_p.

Taking the terminal completion sufficiently large makes this at most
(9/10)K_n(q), for p=9,17. One original n,m pair is kept throughout
each history; n varies between members of the family.

The shared `cycle_payment` evidence checks smaller convergent ordinary lifts
with r=8,16,32,64. Their complete original input/output envelopes at
the first selected cut are respectively

    D_x=12;     D_m9=D_m17=261,525,1053,2109.

It also checks all r selected cycle cuts on each one original input.


## Inverse source payment does not bound future depth

Fix k>=0 and h>=1. At the selected terminal input cut of L4610, give the input the
future word

    1111 V^h 11111.

Its initial negative rational shadow is -25/9, followed by -11/3,-5,
-7,-10 and the negative V cycle. At this cut the full input envelope
of a terminal completion is still exactly 12: the only longer crossing
run is seven ones at distance 2+3h and costs 17-6h<=11.

The zero-gap local endpoint y=9(x+1)/16-1 has negative shadow -2.
It has one even step, then exactly 3h-1 odd steps before the first
changed bit. Hence

    D_y >= 9h-5,          D_x=12.                    (5)

The source m_k, its literal inverse word V^j and the exact shrinking
cost C_k of L4610 remain unchanged. The preceding U^k and the negative-cycle
tail have paid input prefix multipliers. Therefore (5) is a joint
depth/cost counterexample to the claim that the cheap cycle inverse
alone supplies a bounded future envelope.

The shared `future_guard` evidence checks (k,h)=(2,16),(4,32),(8,64),
(16,128), with full output envelopes 139,283,571,1147 and full input
envelope 12. The displayed C_k values are exact rationals in the data.


## A phase-changing fixed companion

A different phase gives an exact repair of the four future-guard tests:

    F(x)=(9x-247)/16=-25+(9/16)(x+17).

It intertwines U with Z, with the same length and count. For one fixed
original m=F(x0),

    T^(11k)(m)=F(x_k),
    K_m(11k)=(9/16)P0 K_n(q+11k)-15/(2187/2048)^k.    (6)

The normalized coefficient (9/16)P0 is exactly
847288609443/1099511627776, below 9/10. F sends the bad input shadow
-25/9 to -17, so full output D becomes twelve in all four tests.

## The phase-changing companion has a paid bad future

Do not promote that finite success to transfer. F(-1801/9)=-128.
The negative input -1801/9 reaches -25 after 22 steps and then follows
Z. Its maximum odd-run depth is eight, and its minimum multiplier
through the preperiod and one cycle is 3^18/2^32.

For any r>=1, take the original input word

    B U^40 (the 22-step -1801/9 preperiod) Z^r 11111.

The forty U blocks pay that fixed preperiod: P0*(2187/2048)^40 times
3^18/2^32 exceeds one. At all forty cuts q+11k, 0<=k<40, the complete
input envelope is twelve. Every later depth-eight run is at least
eleven steps from the last such cut, and the terminal crossing depth
is at most six.

The original F output follows Z during those forty blocks. At the
subsequent negative shadow -128 it takes seven even steps and then
has an odd burst of length 14+11r. Thus at its original paired cuts,

    D_m(11k)>=33r-852+22k.                            (7)

The source cap in (6) still holds at every one of them. This is an
all-r ordinary finite family after terminal completion. The smaller
binary lifts r=32,64,128 have minimum full output envelopes
204,1260,3372 across the forty cuts. The shared `phase_change` evidence
retains both the earlier repair and this counterfamily.


## Controls

For the unchanged words, the residuals of the identities
T_U(x)+17=P_U(x+17), T_V(y)+10=P_V(y+10), and
T_Z(y)+25=P_Z(y+25) are respectively

* ternary +1: 0,0,0;
* ternary -1: -2363/1024, -5/2, -3475/1024;
* quinary +1: -633343/1024, -39/2, -936703/1024.

These are exact, checked residuals. Equal-count time compression alone
also exists for cousins; it is not the separating premise. The fixed
negative centers, literal positive-integer guards, complete future
depth bounds, and source budget are the premises used here. In the
signed map the corresponding negative cycles become positive cycles,
so transporting the centered identities would not exclude them. The
ordinary ternary cutoff also uses 27<32.
