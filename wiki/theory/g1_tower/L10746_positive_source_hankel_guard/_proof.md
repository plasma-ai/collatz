---
name: theory/g1_tower/L10746_positive_source_hankel_guard/_proof
desc: "Complete author argument with every source, denominator, content and scope condition retained."
tags: []
sources: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:27:59Z
---

# theory/g1_tower/L10746_positive_source_hankel_guard/_proof

***

After the complete fixed original prefix `1110`, use the ordinary blocks

    1^(7+5i+epsilon_i) 0(11010)^(5+i), epsilon_i in {0,1}.

The fixed prefix ends at the bank s=(27X+19)/16; the first variable block
starts there. No shallow letters are omitted. The block index starts at
zero, and E_k includes epsilon_0. Put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5,
    E_k=sum_(j<=k)epsilon_j,
    f_k=r^E_k q^binom(k,2)(c0 z0^k+c1 z1^k),
    h_k=sum_(j<k)f_j, c=16r^7.

The complete-word composition gives the formal original source

    xi=-(35+c sum_(k>=0)f_k)/27 in Q_2.

Its real counterpart is a different sum in a different field. The original
integer hypothesis would say that this same xi is one fixed positive ordinary
integer. Define rational affine forms, for k>=1,

    w_k=q^(-binom(k,2)) r^(-E_k),
    A_k(X)=w_k(27X+35+c h_k),
    D_(N,a)(X)=det(A_(a+i+j)(X))_(0<=i,j<N), a>=1.

Every full original head remains inside A_k. Let I_(N,a) be obtained by
clearing each entire row by its least common denominator, with positive
clearing factors, and let P_(N,a) be its full primitive polynomial with
positive leading coefficient. This definition keeps the original variable;
it is not a restart at a later bank.

The full-word composition can be checked symbolically. Write O(x)=(3x+1)/2
and E(x)=x/2. The five-letter block 11010 is

    C(x)=(27x+23)/32,
    C^m(x)=(27/32)^m x+(23/5)(1-(27/32)^m).

For d_i=7+5i+epsilon_i and m_i=5+i, let z_i be the state before
the i-th variable block and put

    t_i=(27/32)^m_i,
    alpha_i=3^(22+8i+epsilon_i)/2^(33+10i+epsilon_i),
    Gamma_0=1, Gamma_k=product_(i<k)alpha_i.

Composing O^d_i, then E, then C^m_i gives exactly

    z_(i+1)+1=alpha_i(z_i+1)+28/5-(51/10)t_i.

Direct substitution of the displayed powers gives

    [28/5-(51/10)t_i]/Gamma_(i+1)=r^7 f_i.

Since the literal fixed prefix gives z_0=(27X+19)/16, induction yields

    (z_k+1)/Gamma_k=(27X+35+c h_k)/16.

For an actual infinite integer orbit, v2(1/Gamma_k) tends to infinity
and z_k+1 is integral. The left side consequently tends to zero in Q_2,
giving precisely X=xi as defined above. This argument keeps every parity
letter and the original variable. It does not assert that xi is a positive
ordinary integer, or that an arbitrary H1 orbit has this block grammar.

The positive deposits decrease, f_1<4/5, and c<1. These statements follow
directly from the displayed formula: c1>2|c0| and
f_(k+1)/f_k<=2z1 q^k<1. For X>=0, put B_k(X)=27X+35+c h_k. At k>=2,

    B_(k-1)(X)/B_k(X) > 175/179,
    B_(k+1)(X)/B_k(X) >= 1.

Since epsilon_(k+1)-epsilon_k is in {-1,0,1},

    A_(k-1)(X) A_(k+1)(X)/A_k(X)^2
      > (r/q)(175/179)
      =382725/91648 > 25/6.                         (P1)

Craven and Csordas, *A sufficient condition for strict total positivity
of a matrix*, Linear and Multilinear Algebra 45 (1998), 19-34,
Theorem 2.2, state that positive entries with every adjacent cross ratio
at least c_* give a strictly totally positive matrix, where c_* is the
unique real root of t^3-5t^2+4t-1 and c_* is approximately 4.079596.
The chosen rational 25/6 is above c_*: the cubic is negative at 4,
positive at 25/6 and increasing there. Thus (P1) proves

    D_(N,a)(X)>0 for every real X>=0.                (P2)

There is a stronger useful fact. The leading matrix (27w_(a+i+j)) and
the constant matrix (w_(a+i+j)(35+c h_(a+i+j))) are both symmetric
positive definite by the same criterion. Therefore the determinant pencil
is det(W) times the characteristic product of X plus the positive
generalized eigenvalues of the pair. It has degree exactly N, every root
is negative real, and every coefficient is positive. In particular

    P_(N,a)(M)>0 for every positive integer M,
    ||P_(N,a)||_1=P_(N,a)(1).                       (P3)

This does not require irrationality of xi. It does not prove a high value
valuation or a small primitive norm. The root guard holds before any
particular finite realizer is chosen.


**External premise and reading scope.** The exact adjacent-entry theorem
is recorded at [[../library/craven_csordas_1998_strict_total_positivity/theorem_2_2|Craven-Csordas Theorem2.2]].
Its statement and constant are claims checked against the author edition;
the full external proof is not independently reconstructed here. The
positivity and root conclusions are author deductions on that premise.
