---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/source
desc: "Literal full-prefix source calculation, exact deposit valuations and distinct real and two-adic completions."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/source

Use T(x)=(3x+1)/2 at odd x and x/2 at even x. Keep the entire
prefix1110 followed by

    1^(7+5j+epsilon_j) 0(11010)^(5+j), epsilon_j=popcount(j) mod2.

The variable X is the seed before the prefix. It is not a freely chosen
late bank. Put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7,
    E_j=sum_(i=0..j)epsilon_i,
    f_j=r^E_j q^binom(j,2)(c0 z0^j+c1 z1^j),
    h_j=sum_(i<j)f_i, xi=-(35+c sum_(j>=0)f_j)/27 in Q_2.

The two-adic sum converges since

    v2(f_j)=10 binom(j,2)+38j+E_j,
    v3(f_j)=-8 binom(j,2)-30j-E_j-15.

The apparent denominator5 cancels: the common numerator factor
-51*3^(3j+15)+56*2^(5j+25) is zero modulo5. Thus all deposits lie
in Z[1/3]. Since v2(c)=11, xi lies in Z_2 and is odd. The real series
also converges, but its sum is a different completion and is never
substituted for xi in an arithmetic source evaluation.

## Full literal-word derivation

Write O(x)=(3x+1)/2 and E(x)=x/2. The fixed prefix gives
z_0=(27X+19)/16. The entire five-letter word11010 acts as

    C(x)=(27x+23)/32,
    C^m(x)=(27/32)^m x+(23/5)(1-(27/32)^m).

For d_j=7+5j+epsilon_j and m_j=5+j, let z_j precede the j-th
variable block. With

    tau_j=(27/32)^m_j,
    gamma_j=3^(22+8j+epsilon_j)/2^(33+10j+epsilon_j),
    Gamma_0=1, Gamma_k=product_(j<k)gamma_j,

direct composition of O^d_j, E and C^m_j gives

    z_(j+1)+1=gamma_j(z_j+1)+28/5-(51/10)tau_j,
    [28/5-(51/10)tau_j]/Gamma_(j+1)=r^7 f_j.

Induction therefore gives the complete original-prefix identity

    (z_k+1)/Gamma_k=(27X+35+c h_k)/16.

For an ordinary integer orbit with this entire word, v2(1/Gamma_k)
tends to infinity while z_k+1 is integral. Passing to the two-adic limit
forces X=xi. This implication does not assert such an ordinary source
exists. It is also not a selector of this grammar from arbitrary H1.

The [[theory/g1_tower/L11045_complete_paired_forcing/_index|paired forcing]]
and [[theory/g1_tower/L11049_degree_one_head_faces/_index|head determinant]]
operate on this same source. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|literal-word replay]] independently composes the
displayed blocks to every required finite precision.
