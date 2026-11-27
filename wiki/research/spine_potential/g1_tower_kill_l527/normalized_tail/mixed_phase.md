---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/mixed_phase
desc: |
  The all-phase cofactor kernel, its exact primitive precision, and its remaining quadratic odd-content threshold.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T08:39:05Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/mixed_phase

***

Use the reset coordinates of L3162 for d_j=1+ceil(j/3), g_j=1.
Put q=3/2, r=q^(-3), z=8/9, x=z^3, c=1/3. The
[[theory/g1_tower/L3163_three_phase_cofactor_content/_index|sampled cofactor norm]]
leaves a cubic primitive-content threshold. Retaining individual phase rows
gives the following tested repair, with its own unresolved odd content.
It is an author-recorded calculation, not an all-H1 supplier.

### Tested repair: keep every phase in the rows

The cubic residual in (21) suggests retaining the intermediate resets
instead of first adding them into delta_l. This repair was executed.
Here revert to the original unsampled u_j=E_j/3^S_j and use

    H^mix_(m+1)(M)=det(M+u_(i+3j))_(0<=i,j<=m).

Adjacent row subtraction leaves the INDIVIDUAL increments
u_(i+3j+1)-u_(i+3j), for i=0,...,m-1. If i=3v+s, 0<=s<3,
these entries factor as

    [c z^s q^(-sv) x^v r^(v(v-1)/2)]
       [x^j r^(j(j-1)/2)] (q^(-i))^j.

The cofactor kernel is therefore explicit. Define integer coefficients

    K_m(X)=product_(i=0..m-1)(3^i X-2^i)=sum_(j=0..m)k_j X^j,

and the same-original-bank form

    A_m=sum_j k_j 2^(T_(3m)-T_(3j)) 3^(S_(3j)+j),
    B_m=sum_j k_j 2^(T_(3m)-T_(3j)) 3^j E_(3j),
    L_m(M)=A_m M+B_m.                                    (22)

It is proportional to the mixed-grid determinant, not a form in a
restarted bank. Both coefficients are odd, A_m is a 3-adic unit, and
B_m is divisible by 3. Its complete content g_m is coprime to 6.

For the dyadic valuation, normalize K_m to the monic product with
roots q^(-i), divide its jth coefficient by x^j r^binom(j,2),
and apply it to f_(3j)(rho). Summing the tails first cancels all
increment levels i<m. At each i>=m the kernel has valuation
binom(m,2), and the individual increment has valuation T_i.
The least surviving level is unique. After the clearing factor in
(22), and after the odd content is removed, the exact valuation is

    V^mix_m=T_(3m)+T_m+binom(m,2)
            =(13/6)m^2+(19/2)m+s(3-s)/6, s=m mod 3.        (23)

For ordinary size the j=m term of A_m equals 3^(2m^2+4m).
The coefficient ratio to j=m-k is bounded by the kth elementary
symmetric sum in 1,q^(-1),...,q^(-(m-1)), times the column-factor
ratio. The elementary-symmetric subset bound in L3163 bounds their total,
for m>=5, by

    e'_m=16 Y_m/(1-Y_m)<1,
    Y_m=x q^(-2(m-1)).

Using 0<=u_(3j)<=3 also bounds B_m, giving

    1-e'_m <= (|A_m|+|B_m|)/3^(2m^2+4m) <= 4(1+e'_m).

Consequently the fully primitive form satisfies

    log2||L_m/g_m||_1=(2m^2+4m)log2(3)-log2 g_m+O(1),
    V^mix_m-log2||L_m/g_m||_1
      =log2 g_m-(2log2(3)-13/6)m^2
         +(19/2-4log2(3))m+O(1).                          (24)

This changes the cubic height cost to a quadratic cost, but does not
pay it: the required leading odd-content rate is now
2log2(3)-13/6, approximately 1.003258.... The kernel is the all-phase
version of the direct signed-kernel comparison already recorded in
the three-phase Hankel research argument; its negative raw comparison is
not new evidence against all primitive repairs. The contribution here
is the explicit same-bank cofactor representation, exact content
accounting, and the executed full-gcd first test.

| m | V^mix_m | primitive height bits | odd-content bits |
| --- | --- | --- | --- |
| 1 | 12 | 3 | 8 |
| 10 | 312 | 375 | 8 |
| 20 | 1057 | 1376 | 21 |
| 40 | 3847 | 5265 | 63 |
| 80 | 14627 | 20673 | 124 |

The m=1 primitive form is M+3; its finite lower bound is just a
prefix consequence. No unbounded-margin statement follows from it.
The negative larger finite margins do not prove a bound on g_m.
An all-order upper or lower arithmetic-content estimate remains the
deciding input for this repair too.
