---
name: theory/g1_tower/L3365_ordered_gap_metrics/_proof
desc: "Exact ordered-gap metric family and simultaneous source updates; actual gap selection need not minimize root or transverse cost."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:11:24Z
---

# theory/g1_tower/L3365_ordered_gap_metrics/_proof

***

## Full-source conventions

Use shortcut maps x->(a*x+eta)/2 on odd letters and x->x/2 on
even letters, with chart R=(a-2)x+eta. The chart maps are aR/2
and (R+eta)/2. Let e_0 be the initial even gap and e_m the even
gap after the mth odd letter. Write J_m=sum_(i<=m)e_i, J_-1=0,

    f_m=eta*2^J_(m-1)*(2^e_m-1),
    S_m=sum_(i<=m) f_i*(2/a)^i,
    W_m=(a/2)^m*(Y+S_m).

Then W_0=Y+f_0, W_m=(a/2)W_(m-1)+f_m and
1+eta*sum_(i<=m)f_i=2^J_m. For an actual word,
W_m=2^J_m R_(m+J_m). No initial coefficient is removed.

At degree n, C=[Pf]_(<=n), image w=a^n(P(2/a),C(2/a)), and
D(P)=sum_l |P_l|2^l a^(n-l). Contact N means [Pf]_k=0 for n<k<N.
The squared coefficient norm uses the squares of these same weights.

## An exact family with one complete lattice

The indicated prefix has (f_0,f_1,f_2,f_3)=(0,eta,0,eta*t).
Its one contact equation is eta*(t P_0+P_2)=0. In coordinates
(P_0,P_1), direct evaluation and the squared coefficient cost give

    I=((a^2-4t,2a eta),(2a,4 eta)),
    E=diag(a^4+16t^2,4a^2), detI=-16 eta t.

Since v2(t)=1, the complete odd saturation has index 32. The first
image coordinate a^2-4t is odd. Both rows satisfy v=b*u modulo 32
for b=2a*eta*(a^2-8)^(-1) modulo 32: substitution gives multiples
of 32, using t=2(2^h-1). The saturated image is therefore exactly
<(1,b),(0,32)>. Its independent source precision is M=4+J_1=5.
This removes every odd index factor, not only a chosen divisor.

For a=3,eta=1 the lattice is Gamma_5 with rho_5=26, independent
of h. The source extrema through n=2 are 0 and 2/3, also independent
of h. Solving the full image equations for the bank root (1,-Y) gives

    P_0=-B/(8t), P_1=-eta*Y/4+a*B/(16t), P_2=B/8,
    B=2+a*eta*Y.

Substitution in the weighted squared norm proves the formula for
alpha. Taking detE/(detI)^2 proves the determinant formula. The
determinant of the basis ((1,-Y),(0,1)) is one, so the squared
least norm transverse to the root with bank value one is detQ/alpha.
A value-2^e coset has transverse squared norm 2^(2e)*gamma^2;
its integer rounding along the root is an additional cost.

At a=3,eta=1,Y=26 the root squared norms for h=1,2,3 are
3661, 2401, 132409/49. The corresponding metric determinants are
1305/256, 657/256, 28953/12544. The real terminal chart states
are 23,12,13/2, all at least four, and the complete prefixes obey
the depth envelope. Hence
[[theory/g1_tower/L3362_formal_word_continuations/_index|L3362's full-envelope continuation]]
supplies tending-H1 formal words at that fixed bank for these three
values of h. No assertion of this envelope at arbitrary h is made.
Only h=2 is the actual next gap at seed 25.

## The bank-58 nonselection witness

For seed 57, Y=58, the first four parity letters are 1011 and the
next seed is (27Y+2)/16=98. Its exact even gap is h=1. The family
gives

    h=1: alpha=17689, detQ=1305/256,
    h=2: alpha=11749, detQ=657/256.

Direct cross-multiplication gives both alpha_2<alpha_1 and
alpha_2^2/detQ_2<alpha_1^2/detQ_1. Thus actual valuation selection
minimizes neither the root cost nor the root/transverse ratio,
even with Gamma_5, the full source endpoints and the bank fixed.
The cheaper alternative does not remain an actual word at this bank.

## Simultaneous gap identity

Retain e'_0=e_0 and change any later gaps to nonnegative integers.
Both sequences have infinitely many odd ordinals. Define

    z_j=2^(J'_j-J_j), z_0=1,
    G_j=(a/2)W_(j-1)-eta*2^J_(j-1).

The new source and current satisfy, for every j>=1,

    f'_j=z_j f_j+(z_j-z_(j-1))*eta*2^J_(j-1),
    W'_j=z_j W_j
          -sum_(m=1..j)(z_m-z_(m-1))*(a/2)^(j-m)*G_m.       (1)

The first identity follows by subtracting the two consecutive powers
of two defining f'_j. For the second set D_j=z_jW_j-W'_j. The
current recurrences give D_0=0 and

    D_j=(a/2)D_(j-1)+(z_j-z_(j-1))G_j,

which telescopes to (1). Negative gap changes cause no difficulty:
the z_j are positive rationals, with their denominators retained.

Increasing just gap m by delta gives z=2^delta and the specialization
W'_j=zW_j+(1-z)(a/2)^(j-m)G_m for j>=m. This is a change of the
full original source at a fixed bank, not a free change of reset.

## Exact propagation of the first wrong gap

For an actual word, the seed at the start of odd ordinal m is odd.
Writing its chart as V, the expression (a/2)V-eta equals
(a-2)*(a*x+eta)/2. Thus v2(G_m)=J_m: the valuation counts exactly
the actual even gap, including the preceding J_(m-1) powers.

If m is the first changed gap, earlier currents coincide and

    W'_m=G_m+eta*2^J'_m.

The summands have different valuations. With p=min(J_m,J'_m),
v2(W'_m)=p. For every j>m the propagated current term in its
recurrence has valuation p-(j-m), whereas f'_j has valuation at
least J'_(j-1)>=J'_m>=p or is zero. Induction proves

    v2(W'_j)=p-(j-m), v2(Y+S'_j)=m+p.

Every still later source term has strictly larger valuation, since
its odd ordinal tends to infinity and J' is nondecreasing. The
source converges dyadically and beta'=-sum f'_i(2/a)^i satisfies
v2(beta'-Y)=m+p. No later gap choice repairs that first difference.
This rules out choosing cheaper other gaps and repairing their bank;
it does not limit direction selection on the unchanged actual word.

## Controls, standing and limits

These algebraic identities retain eta=-1 and a=5. Their use of a
positive actual integer is exactly the gap valuation argument. In
the five chart an admissible bank also obeys Y=1 modulo three.
The positive-three continuation paragraph uses L3362 only in its
stated a=3,eta=1 specialization. Finite checks include 36 metric
rows across the three prescribed controls, 60 single-gap changes,
and 49 simultaneous changes; all use exact rationals and integers.
The result is author-recorded; no all-order H1 size bound follows.
