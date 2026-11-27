---
name: theory/g2_divergence/pole_excursions/L4610_cycle_inverse_payment_bound/_proof
title: Exact cycle inverse payment has a fixed-budget length bound — argument
desc: Exact argument and scope of L4610.
tags: []
sources: []
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Exact cycle inverse payment has a fixed-budget length bound — argument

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


## Literal inverse cycle payment

At x0=T^q(n), suppose the actual input follows k copies of U and has
the terminal depth-four guard. Write x_k=T^(11k)(x0). Then

    x_k+17=(2187/2048)^k (x0+17).

Choose the local endpoint y_k=9(x_k+1)/16-1, and put
j=floor(7k/2). Its original inverse source is

    m_k=-10+(9/16) 3^(7k-2j) 2^(3j-11k) (x0+17).    (2)

Every division in (2) is actual. The input cylinder and terminal guard
give v2(x0+17)>=11k+4, while 7k-2j>=0. Thus m_k+10 is divisible by
2^(3j), and V^j is its literal forward word. It ends at y_k.
Positivity is checked or assumed explicitly; in the recorded families
0<m_k<n throughout.

The whole original normalized coefficient, including the 36-step
input prefix, is

    C_k=(9/16)P0 3^(7k-2j)/2^(11k-3j)
       =(9/16)P0 2^(-floor(k/2)) * (3/4 if k odd, 1 if k even).

In particular every two input cycles halve this coefficient. The centers are -17 and -10, the clocks are 11k and 3j,
and the ternary and binary guards above are explicit. Since the local relation is a zero-gap pole,

    K_(m_k)(3j)=C_k K_n(q+11k).                       (3)

On the four ordinary fixtures constructed with input B U^r11111 for r=8,16,32,64, all 120 selected input
cuts have full D_x=12; the new endpoints have full D_y<=4 and all
original costs are below 9/10. These are finite passing tests, not a
cofinal supply theorem.

## The fixed-budget bound

This obstruction is independent of input coverage. Any positive
ordinary source following V^j has, for an integer a>=1,

    m=2^(3j)a-10,       y=3^(2j)a-10,
    K_m(3j)=2^(3j)a-9(8/9)^j.

If this is bounded by one fixed B, then

    2^(3j)a<=B+9,
    j<=log_2(B+9)/3,
    y+10<=(B+9)^(log(9)/log(8)).                      (4)

Thus neither the output clocks nor the endpoints can be cofinal under
the fixed source budget. A finite union of expanding negative-integer periodic inverse templates
has the same obstruction by the identical integer-center calculation. A bounded-length ordinary prefix before the
periodic template also leaves a bounded set of possible prefix states
and a bounded local budget, so it does not evade (4).

This does not refute unbounded nonperiodic inverse prefixes or an
actual companion making successive different excursions. That is the
precise replacement needed if cycle payment is used in a supplier.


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
