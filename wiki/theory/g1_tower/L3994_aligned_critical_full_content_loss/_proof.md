---
name: theory/g1_tower/L3994_aligned_critical_full_content_loss/_proof
desc: "Paid two-mode binary replacement and a full-content exclusion from the surviving leading three-power."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# theory/g1_tower/L3994_aligned_critical_full_content_loss/_proof

***

Use the exact source and critical pencil of
[[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981]]. In particular

    r=2/3, q=2^10/3^8, C=16r^7,
    c0=-51/5, c1=(56/5)(32/27)^5,
    z0=2^38/3^27, z1=(32/27)z0,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    xi=-(35+C sum_(n>=0) f_n)/27,
    alpha_k=35+C sum_(n<2k) f_n,
    D_(N,a)(X)=det(q^(-4binom(a+i+j,2))(27X+alpha_(a+i+j))).

Here E_n=sum_(j<=n)epsilon_j and epsilon_j=popcount(j) modulo two.
All source sums below converge two-adically. Write
P=2^(-k2)3^(-k3)D/C6, with the gcd of every original coefficient
removed and C6 coprime to six. The original prefix remains 1110.
The inverse polynomials Q_B, their reciprocity and the cofinal even
selection are supplied by [[theory/g1_tower/L3993_cofinal_negacyclic_replacement/_index|L3993]].

The leading binary matrix W_(a,N) is singular at a=2B+1,N=2B:
its signed part has rank B and its constant part has rank one.
Thus rank information cannot replace the inverse calculation below.



Use the source constants of L3981 and put

    U=2^10/3^6, V=2^20/3^16, eta=c1/c0=-7*2^28/(17*3^16),
    delta=r z0=2^39/3^28, theta=eta*(32/27),
    rho=r q z0^2=2^87/3^63,
    b_k=q^(-4 binom(k,2)) sum_(n>=2k) f_n/(c0 rho^k).

These are actual two-adic source values. The first complete pair and
the remaining tail give the exact identity

    b_k=M_k+delta V^k(1+theta U^k)+zeta_k b_(k+1),
    M_k=(W_k/3)(1+eta U^k),
    zeta_k=rho q^(4k), v2(zeta_k)=40k+87.        (B1)

Here W_k=3-epsilon_k and v2(b_k)=epsilon_k. The normalized
first term comes from n=2k and the ordinary V modes from n=2k+1;
no later pair is discarded in (B1). Consequently

    v2(b_k-M_k)>=20k+39.                      (B2)

## Two signed modes, with every normalization paid

Take B=2^m, d=2B,a=2B+1, and m even, m>=2. Let F_1 be the
B by B negacyclic matrix with entry t_(i+j+1), including the
sign on passage through B. Its inverse has entries
the negacyclic coefficients a_(-1-i-j) of Q_B.

Every coefficient of 2Q_B is an integer and S_m=Q_B(1) is odd.
For completeness: at B=2 the doubled coefficients are (1,1).
If L_j=2a_j are paired integers and S=sum L_j/2 is odd,
the new paired integers are sum_(j<=i)L_j-S. Also
S_new=B S-sum j L_j, and sum j L_j is congruent to
sum L_(2j)=S modulo two. This proves both assertions by induction.
In particular v2(F_1^-1)>=-1 entrywise.

For E_z=[diag(z^i); -z^B diag(z^i)], the matrix (M_(a+i+j)) is

    N+G C G^t,
    N=A E_1 F_1 E_1^t+B0 E_U F_1 E_U^t,
    A=-1/6, B0=-eta U^a/6,
    G_i=(1,U^i), C=diag(5/6,5eta U^a/6).       (B3)

The macro signs are exact for indices 2B+1 through 6B-1.
Write tau=U^B. The matrix L=[E_1 E_U] has inverse

    L^-1=(1-tau)^-1 [[-tau I,-I],[D_U^-1,D_U^-1]].

Normalize with S=diag(2^(10i)) and
A_N=2^(-10a-28) S^-1 N S^-1. Its inverse is integral at two:
in the B0 term the factors U^(-i-j) cancel the small powers of
two from the row weights, leaving a coefficient of valuation one
times F_1^-1; the A term is later. This explicitly uses the
half-integrality just proved.

Use integral columns U_1,i=2^(10(d-1-i)) and U_2,i=3^(-6i).
Their diagonal weights in the weighted matrix have valuations

    v2(C'_1)=-10a-20d-9, v2(C'_2)=-1.

Let K=C'^-1+U^t A_N^-1 U. It is integral, and the exact
Woodbury formula supplies the inverse after the two mean modes.
The following two-dimensional normalization makes its cost explicit.
Put x_1=U,x_2=1, f_i=x_i^B+tau,

    Gamma=diag(3^(6(d-1)),1),
    kappa=2^(10a+28)/(B0(1-tau)^2),
    K=kappa Gamma diag(f_i) J diag(f_i) Gamma.

Then v2(kappa)=1, v2(f_1)=10B+1, v2(f_2)=0. In particular
the extra factor two in f_1=2tau must be retained. Write
R(x)=(x^(B-1),...,1) and
r_i=tau(1+x_i^B)/f_i. The exact normalized entries are

    J_ij=R(x_i)F_1^-1 R(x_j)^t
       +eta U^a r_i r_j R(x_i)D_U F_1^-1 D_U R(x_j)^t
       +[i=j] C'_i^-1/(kappa Gamma_i^2 f_i^2). (B4)

The second term has valuation at least 10a+25: r_1 has
valuation -1, r_2 has valuation 10B+1, and F_1^-1 loses at
most one. The first diagonal correction has valuation
10a+20B+6. The second diagonal correction is exactly

    -(1-tau)^2/[5(1+tau)^2]=-1/5+O(2^(10B+2)).

Finally R(U) differs from the final coordinate vector by
entries divisible by 2^10; after F_1^-1 the comparison still
holds modulo 2^9. Thus J is congruent modulo 2^9 to

    [[x_m, -2x_(m+1)],
     [-2x_(m+1), -S_(m+1)-1/5]].              (B5)

Because m is even, x_m=0 and 2x_(m+1)=S_(m+1) is odd.
The determinant of (B5) is -(2x_(m+1))^2, a two-adic unit.
So J and J^-1 are integral, with unit determinants. Restoring
the factors gives

    v2 det K=20B+4,
    min v2(K^-1)>=-(20B+3).

Woodbury now gives the same inverse lower bound for the weighted
matrix of M_k. By (B2), the complete tail changes that matrix
only at entry valuations at least

    10a+11=20B+21>20B+3.

This proves that the entire two-adic determinant has the same
valuation as the two signed modes plus their means. It also proves
that the source value is nonzero. There is no empirical bounded-loss
premise in this step.

## Exact binary precision

The determinant of N in (B3), before weighting, has valuation

    10aB+10B^2+18B-2.

This follows from v2(A)=-1, v2(B0)=10a+27,
v2(det F_1)=B-1 and
v2(det L)=5B(B-1). The determinant lemma adds
v2(det C')+v2(det K)=-10a-20B-6. Therefore, at a=2B+1,

    v2 det(b_(a+i+j))=30B^2-12B-18.           (B6)

Let N=d=2B, a=N+1, and h=a+N-1=2N. With
S=sum_i binom(a+2i,2)=(13N^3-6N^2-N)/6,
the complete primitive polynomial consequently has

    H=v2(P(xi))=40S+87Nh+11N+(30B^2-12B-18)
      =(260/3)N^3+(283/2)N^2-(5/3)N-18.      (B7)

Full odd content does not change H. This formula holds at every
even m>=2, independently of the ternary selection.

## The selected family loses even after full content division

Now restrict to the cofinal even levels selected in L3993.
There k3=-53Nh+v3(det M_ternary), and the replacement height
bound in L3991 applies. The leading coefficient of the fully
primitive original polynomial has three-valuation exactly

    J3=32N binom(h,2)+3N-k3
       =64N^3+74N^2+3N-v3(det M_ternary).      (B8)

This valuation survives division by every six-free gcd. An integer
coefficient with that valuation has absolute value at least 3^J3.
Writing l=log2(3), the L3991 ordinary-height estimate yields

    H-log2||P||_1
      <=(260/3-64l)N^3+(323/2-42l)N^2
        +(log2 C0-3l-5/3)N+log2(N!)-18.       (B9)

Here C0=7*2^42+17*2^19*3^13+21*2^18*3^14+51*3^24<2^47.
Use 3^12>2^19 and log2(N!)<=N log2 N<=N^2/2 for N>=4.
The upper bound is strictly less than

    -(44/3)N^3+(191/2)N^2+(487/12)N-18<0,
    for every N>=8.                           (B10)

For example the polynomial at N=8 is -3272/3. After division
by N its first three terms are already negative at eight and decrease
for N>=8; the remaining term is negative too.
Every cofinally selected order here is N>=32. Hence this selected
family cannot supply positive primitive gain, regardless of C6.
This is stronger than leaving a six-free-content bill for this family.

**Standing: proved at the stated selected-family scope.** It does not
exclude critical pencils at smaller starts (notably L3983's a=1),
other dyadic macro-patterns, derivative operators, independently
shifted pencils, or the source arithmetic itself. It proves neither
that the complete TM word has a positive integer realizer nor that
such a realizer is impossible. In particular it is not a refutation
of L527. The proof uses multiplier-three valuations essentially,
not a claim that the signed or multiplier-five control cycles obey
this grammar. The original prefix, all coefficients, source-zero
guard and one-original-M requirement are unchanged.
