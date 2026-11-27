---
name: theory/g1_tower/L3341_bounded_noise_content_barrier/_proof
desc: |
  Two binary cofactor choices keep the first-level minor nonzero at every order, giving an exact quadratic specialized constant coefficient.
tags: []
sources: []
created: 2026-10-26T15:41:08Z
updated: 2026-10-26T15:41:08Z
---

# theory/g1_tower/L3341_bounded_noise_content_barrier/_proof

***

Fix a prime a in {3,5}. All binary choices in the construction are made
in F_a; the two multipliers need not give the same sequence.

### The binary cofactor construction

For a binary sequence b with b_0=0, define

    B_N=(b_(i+3j))_(0<=i,j<N),
    r_i=1+ceil(i/3),
    A_n=[ (b_(i+3j))_(0<=i<n,0<=j<n-1) | (1_(r_i=r_(n-1)))_(i<n) ].

We construct b so that det B_N is nonzero modulo a for every N>=2
and det A_n is nonzero modulo a for every n>=3. Set b_1=b_3=1
and initially set every other entry to zero. An entry not yet visited
has value zero until the stage below that is allowed to change it.
The initial determinants are det B_2=det A_3=-1.

For k=3,4,... perform the following two choices in order.

1. Choose b_(4k-4) in {0,1}, preferring zero, to make det B_k
   nonzero modulo a. This entry occurs only at the bottom-right
   corner of B_k. Changing it from zero to one changes the determinant
   by det B_(k-1), which is already nonzero. At most one of the two
   choices can therefore fail.
2. If k+1 is not congruent to 2 modulo 3, choose b_(4k-3) in
   {0,1}, again preferring zero, to make det A_(k+1) nonzero modulo a.
   This entry occurs only in its bottom row and last nonconstant
   column. Its cofactor is -det A_k: removing the bottom row leaves
   the same maximal-r indicator because the maximum had two or three
   rows. The induction again makes one of the two choices work.
   If k+1 is congruent to 2 modulo 3, its maximal r occurs only
   in the bottom row, so det A_(k+1)=det B_k already.

The indices changed at this stage exceed every index used by the
previously protected matrices. In the second choice they also exceed
the largest index in B_k. Later choices cannot undo an earlier one.
This defines one infinite sequence with both required determinant
properties, rather than a different finite tape for each order.

Set epsilon_0=0 and epsilon_j=1-b_j for j>=1. The exceptional b_0=0
is a boundary convention for the minors, not the value 1-epsilon_0.
The binary sequence is not eventually periodic: if b had eventual
period P, then sufficiently late columns j and j+P of every large
B_N would agree, since their sequence arguments differ by 3P.
That contradicts nonsingularity at every N.

### Exact first-level determinant

Keep q formal and work in Z[1/2,q]. Evaluate X=0 and write

    v_m=2^(-m)w_m(q,0), H_m=v_m+eta.

Then H_0=0 and, for m>=1,

    H_m=(q^d_m/2)(H_(m-1)-eta).

Put beta_m=1+ceil(m/3). Since d_m=beta_m+epsilon_m and all
positive-index H_m are divisible by q,

    H_m=q^beta_m K_m(q),
    K_m(0)=(-eta/2)b_m   (m>=1),  K_0(q)=0.

For m=i+3j, beta_m=r_i+j. Thus the mixed matrix of v-values is

    V=D_r K D_c-eta 11^transpose,
    K_ij=K_(i+3j), D_r=diag(q^r_i), D_c=diag(q^j).

This also holds at (0,0) because H_0=K_0=0. Expanding the rank-one
perturbation gives

    det V=det(D_r K D_c)
          -eta sum_(i,j) (-1)^(i+j) det((D_r K D_c) with row i and column j removed).

Let R=max_i r_i, C=n-1, and

    e_n=sum_i r_i+sum_j j-R-C
       =sum_(i=0..n-2)(1+ceil(i/3))+(n-1)(n-2)/2
       =floor(2n(n-1)/3).

Every cofactor is divisible by q^e_n. Equality in its explicit row
and column powers requires j=n-1 and r_i=R. The full determinant
term has strictly larger order. The coefficient of q^e_n is exactly

    -eta (-eta/2)^(n-1) det A_n.                         (1)

Indeed the sum of the selected cofactors of the binary matrix is the
expansion of det A_n along its last, indicator column. All other
terms have at least one additional q. By the construction (1) is a
unit at a. Specializing q=a/2 therefore gives v_a(det V)=e_n.
The original determinant differs from det V by the power of two
2^(2n(n-1)), which is a unit at a. Hence, for every n>=3,

    v_a(Z_n(a/2,0))=e_n.

The full coefficient gcd divides this nonzero constant coefficient
after dyadic denominators are cleared, so its a-valuation is at most
e_n. The substitution X=-a M leaves the constant coefficient
unchanged, and consequently preserves this upper bound. No conclusion
about the coefficient gcd at any other prime follows from (1).

### A complete formal H1 tape

Set d_j=1+ceil(j/3)+epsilon_j, g_j=1. For completeness, every
positive finite reset word of this infinite type has a compatible
dyadic bank. Define S_0=T_0=0 and

    S_(j+1)=S_j+d_j, T_(j+1)=T_j+1+d_(j+1),
    rho=-eta sum_(j>=0) 2^T_j/a^S_(j+1),
    E_0=0, E_(j+1)=a^d_j E_j+eta 2^T_j.

The series converges in Q_2; its first term is odd and each next
term has larger valuation. The values
m_j=(a^S_j rho+E_j)/2^T_j are odd and satisfy

    2^(1+d_(j+1))m_(j+1)=a^d_j m_j+eta.

In the chart y=(a-2)x+eta=2^d_j m_j this realizes exactly d_j
odd steps followed by one even step. Both the odd run length and the
even run length are exact because the m_j and the next state after
the even step are odd. This is a statement in Z_2, not a construction
of a positive integer. At multiplier 5 an integer state additionally
requires y=eta modulo 3.

Let tau_j be the reset time, so tau_(j+1)=tau_j+d_j+1, and let
B(t)=3 depth(t)-2t. We have d_j=j/3+O(1),
tau_j=j^2/6+O(j), and B(tau_j)=-j^2/3+O(j).
Within an odd run B falls by five per step. Its single even state
has depth zero and is dominated by the next reset, whose score
exceeds it by 3d_(j+1)-2>0. All scores therefore tend to negative
infinity, so every suffix has an attained maximum and pd times recur.

At a pd odd time of residual depth r, the next reset is r+1
steps away. Domination of that reset forces

    5r >= 3d_(j+1)-2.

The right side tends to infinity. Thus the depths tend to infinity
along every cofinal sequence of pd times: the tape has formal H1.

### Controls and logical scope

Changing eta negates the constant moments and leaves their valuations
unchanged. The construction works in F_5 as well as F_3; the exact
multiplier enters only through specialization q=a/2 and the field
used for the binary choices. Neither a positive integer nor a rational
realizer has been constructed or ruled out.

For a=3 the multiplier-prime content divided by n^3 tends to zero
on this one formal H1 tape. The cubic q-divisor of an exact ramp
cannot extend uniformly to all bounded binary perturbations in this
mixed-grid family. An all-prime content mechanism or a different
selection of polynomials is not refuted by this calculation.
