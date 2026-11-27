---
name: theory/g1_tower/L10745_matched_future_stride_payment/_proof
desc: "Complete author argument with every source, denominator, content and scope condition retained."
tags: []
sources: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:27:59Z
---

# theory/g1_tower/L10745_matched_future_stride_payment/_proof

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

For the matched claim allow a=0 as well, and put T_k=w_k sum_(j>=k)f_j.

We match defect futures beforesampling Hankel entries. The favorable cubic calculation has a precise
stride price. In the slope-five calibration put A=10,B0=8,
q=2^A/3^B0, and use the complete source deposits

    f_k=(2/3)^E_k q^binom(k,2)(c0 z0^k+c1 z1^k),
    E_k=sum_(j<=k)epsilon_j,
    z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5.

At sampled indices k=a+t(i+j), normalize a tail by
q^(-binom(k,2))(2/3)^(-E_k). Under a genuinely common complete future
(the periodic first tests have this property), it is a moment sum with
nodes z_u q^ell, raised to the sample stride t, and weights
c_u z_u^ell q^binom(ell,2)(2/3)^E_ell. The binary node and weight
orders are strictly increasing. Cauchy-Binet consequently has a unique
least term, the first N nodes. For N=2n and a=s n+O(1), fixed s>=0,
its cubic value valuation is

    [A s + A(1+4t)/3] n^3.

The convex diagonal clock sum relevant after full binary-content removal is

    E_max=[s^2+4st+16t^2/3] n^3+O(n^2).

The existing coefficient-norm argument therefore certifies, before any
extra odd-content dividend, only the leading gain estimate

    eta_(A,B0)(s,t)
      =(A-B0 log2 3)(s^2+4st+16t^2/3)
          +A s+A(1+4t)/3.                            (M)

Bounded defects affect only the lower-order terms in this periodic matched
calculation. At s=0,t=1, eta is about 2.37493 for (A,B0)=(10,8) and
0.92180 for the held slope-six pair (11,9). At t=2 these estimates are
about -27.16693 and -36.64613. For every t>=2 they are negative and
strictly decrease with s>=0. The signs follow from the exact rational
logarithm bounds 19/12<log2 3<8/5, without a decimal verdict.

For completeness, index the two nodes at layer ell by j=2ell,2ell+1.
Their orders are 38+10ell,43+10ell and their weight orders are
10 binom(ell,2)+38ell+E_ell and that number plus28+5ell.
Both order lists strictly increase. The Cauchy-Binet term for the first
N nodes has strictly least valuation among all node subsets. Each
Vandermonde difference has the order of its earlier node. Thus its
valuation is exactly sum_j[b_j+(a+2t(N-1-j))v_j], and its leading
unit cannot cancel with another subset. The sums converge at two;
their higher subsets have valuations tending to infinity.

Here is the full coefficient payment behind the stated estimate. In the
affine determinant, the identity permutation uniquely maximizes the
strictly convex binary clock sum. Hence it gives the exact binary content
after clearing. All real heads 27+35+c h_k are uniformly bounded.
Bounding the coefficient norm by the sum of the N! permutation products
costs O(N log N) bits. The ternary row denominators from the heads cost
only O(N^2) for fixed t,s. Consequently, after exact binary-content
division, log2 of the norm is at most 8 log2(3) times the convex diagonal
sum plus O(N^2). The primitive value contains 10 times that same sum,
the displayed tail valuation and only quadratic further terms. This
proves the available lower estimate. Dividing additional odd content
can improve it, so its negative cubic term is not an upper obstruction.
