---
name: theory/g1_tower/L12064_complete_prefix_moving_deficit/_proof
desc: "Author proof: The specified complete-prefix moving point stays below the three-height proximity threshold even when its future clocks are small."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12064_complete_prefix_moving_deficit/_proof

***

All logarithms are base two. Start with a fixed positive odd M and
2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1, where r_j>=1 tend to infinity.
For a future block 2^k m'=3^d m_i+R put v=min(d,v3(R)) and
f=(3^(d-v),3^(d-v),R/3^v). This is its primitive coefficient vector.
For the one- and two-step blocks, d,k,R are respectively
(r_i,r_(i+1)+1,1) and
(r_i+r_(i+1),r_(i+1)+r_(i+2)+2,3^r_(i+1)+2^(r_(i+1)+1)).
Let H(f) be the maximum absolute coefficient. The operation out removes
all powers of 2 and 3 from a positive integer.

On one tending-run positive integer history put

    S_i=sigma_(i-1), N_i=sigma_i-r_0+i,
    T_i=3^S_i 2^(-r_0)sum_(l<i)c_l,
    X_i=[3^S_i M:T_i:2^N_i], h_i=log2 H(X_i).

For i>=1, T_i is odd: its first carry is odd, all later ones even.
It is prime to three: its last carry is prime to three and all previous
ones divisible by three. The positive real series is bounded above
and has a fixed positive first term. Therefore

    out(T_i)=T_i, log2 T_i=aS_i+O(1).                      (7)

Suppose the selected one-/two-step future blocks have total local clocks
o(N_i), the retained sufficient small-height hypothesis. In particular
r_i=o(N_i). Tending runs imply i=o(N_i), so S_i=N_i+o(N_i).
The retained exact point and form formulas now give

    h_i=aN_i+o(N_i),
    log2 m_(i+h)=(a-1)N_i+o(N_i), h=1,2,
    h(f_1)+h(f_2)=o(N_i).

These future banks are prime to six. Each primitive form contributes
h_i+h(f)-log2 out(f(X)); the coordinate hyperplanes contribute
3h_i-log2 out(MT_i). Hence the two general-position families have

    Phi_1=4h_i+h(f_1)-log2 out(MT_i m_(i+1)),
    Phi_2=4h_i+h(f_1)+h(f_2)-log2 out(MT_i m_(i+1)m_(i+2)),

and consequently

    Phi_1=(2a+1)N_i+o(N_i)=(2+1/a)h_i+o(h_i),
    Phi_2=(a+2)N_i+o(N_i)=(1+2/a)h_i+o(h_i).              (8)

Both coefficients are strictly below 3. Their deficits from 3h_i are
(a-1)N_i and 2(a-1)N_i. Ru--Vojta's upper bound (3+epsilon)h_i
cannot contradict these quantities. Thus an upper-price saving adequate
for that contradiction is not merely missing from the current calculation:
the same explicitly charged representation goes the opposite way.

A finite exact price displays the source constant. The first toll gives
T_i>=3^(S_i-r_0). Whenever 2^N_i<=3^S_i,

    H(X_i)<=3^r_0 M T_i,
    2^(Phi_1-3h_i)
      <=3^r_0 M H(f_1)/(out(M)m_(i+1)).                   (9)

The right side tends to zero in the small-clock regime.
