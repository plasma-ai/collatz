---
name: theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_proof
desc: "Adjacent reverse contacts supply independent original-bank outputs with exact dyadic determinant and paid odd lifts. Proof and scope."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_proof

***

All statements have author standing, tier 0. The target remains the one tape
$d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. All other words and the full
L527 obligation remain open.

Use the definitions, clock functions, and (P3)–(P7) of [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]].
The congruence lattice below consists of coefficient pairs (u,v) for ux-v.
The target hypothesis always uses one and the same positive integer M=rho.

## Adjacent contact identity and paid output pair

Keep (P3). Let (A,B) have degrees (q,p), and (A',B') degrees (q,p+1), both
with constant-one denominator. The normality and value arguments in L3688 apply
to both: those arguments require contact coefficients only through index
p+q for the first pair and p+q+1 for the second, both <=m. The polynomial

    A B'-A' B = kappa Z^(p+q+1)                                (P13)

has the indicated form because its degree is at most p+q+1 and the contact
identities give that order at zero. Kappa is the first coefficient of
A Phi-B. In its convolution the unique least term is A_q*Phi_(p+1), since
the remaining slopes of nu_s are strictly greater than delta. Hence

    v2(kappa)=nu_s(p)+(q+1)delta < infinity.                    (P14)

This proves the cofactor identity is NONZERO before any numerical bank
evaluation. At the actual nonzero Z, the rational output determinant is
plus or minus gamma_m*kappa*Z^(p+q+1), so its two rows are independent.
After full primitive scaling of the two affine outputs Q,Q', (P6)--(P7)
and (P14) give

    v2(det(Q,Q')) = K,
    K = alpha(w-1)+qD(w-1) = v2(Q'(rho)),
    v2(Q(rho)) = alpha(w)+qD(w) > K.                            (P15)

Both leading coefficients are odd. This exact determinant closes the
projected independence question for this adjacent family; it does not rely
on a neighbor-input dimension inference.

Let Lambda=ZQ+ZQ' as coefficient vectors, and write |det Lambda|=2^K O
with O odd. Both rows belong to the SAME original-bank congruence lattice

    L_K(rho)={(u,v) in Z^2 : u*rho-v=0 mod 2^K}.

Their odd saturation has index exactly 2^K and hence is exactly L_K(rho).
Moreover O times EVERY element of L_K(rho) lies in Lambda: the adjugate
formula has determinant denominator 2^K O, and the common congruence and an
odd leading coefficient supply the divisibility by 2^K. This is an explicit
integral lift. Multiplication by the odd O, followed by full primitive
reduction, preserves the primitive polynomial and its valuation. No source
representative height is silently asserted.

Thus one may compute a reduced independent pair in L_K(rho) from the two
finite Padé outputs, pay the odd lift, and use common lower value K. Its
two affine polynomials cannot both vanish at any same integer M. This is
[[theory/g1_tower/L3681_proportional_gap_odd_saturation/_index|the odd-saturated pair criterion]] with EXACT dyadic index, not a proof of its
cofinal ordinary-size premise.

`reverse_exact_pair.py` checks (P4), (P5), (P7), (P13), (P14), and (P15)
on 73 additional choices covering all ten phases, unequal p,q, both eta
signs, a=3,5, and 24 cases at the boundary m=p+q+2. It also replays the integer odd lift of each reduced row
in five selected pairs.

The reduced rows can have common two-content. The checker removes the FULL
row gcd 2^e, lowers that row's certified value from K to K-e, and lowers
its logarithmic height by the same e. The displayed minimum margin is unchanged.
The table uses the convenient common K and maximum height before this last
two-content division. In its first three rows the pair contents are (1,2),
(4,1), and (1,4); no two-power is counted as a free gain.

| (a,eta,m,p,q) | common K | maximum pair height bits | paid pair margin |
|---|---:|---:|---:|
| (3,1,20,4,4) | 490 | 246 | 244 |
| (3,1,40,8,8) | 1494 | 748 | 746 |
| (3,1,80,16,16) | 4988 | 2495 | 2493 |
| (3,-1,20,4,4) | 490 | 246 | 244 |
| (5,1,20,4,4) | 490 | 246 | 244 |

These are finite exclusions only. In particular the equal positive control
margins do not supply a selective cofinal estimate for a=3. The multiplier-five
chart still requires 2^d M=eta modulo three. The constant-depth 3x-1 and 5x+1
cycles (a,eta,d,g,M)=(3,-1,2,1,1),(5,1,2,3,1) have geometric rather than strictly convex valuation
clocks; their higher contact determinants can vanish. They are outside (P1)--(P3).

The tempting inference “exact dyadic index plus an independent pair forces
both ordinary minima to be small” is false. For any fixed integer M, the
actual lattice L_K(M) contains (1,M). Every independent vector (u,v) has
|v-Mu|>=2^K, and therefore max(1,|M|)(|u|+|v|)>=2^K. Its second-minimum
margin is bounded although the index is EXACTLY 2^K. The adjacent identity
establishes normality, nonvanishing, and the paid-pair interface; it does not repair
ordinary shape by a dimension or determinant argument.

The precise open input is $K-\log_2\lambda_2(L_K(\rho))\to+\infty$
on the selected precisions. [[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|The second-minimum criterion is equivalent to irrationality]]; exact local index does not make it a weaker keystone.
