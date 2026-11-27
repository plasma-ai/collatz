---
name: theory/g0_cycles/L1093_one_arc_coprime_shell/_proof
title: "One cyclic level arc cannot close in a coprime cell: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# One cyclic level arc cannot close in a coprime cell: proof

***

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

## Coordinates and endpoint identity

Use zero-based indices and the lower Christoffel prefixes

    C_i=floor(Ai/K), r_i=Ai-K C_i, 0<=i<K.

The r_i permute `0,...,K-1`. A binary decoration b_i gives the candidate
prefixes and exponents

    q_i=C_i+b_0-b_i,
    e_i=(C_(i+1)-C_i)+b_i-b_(i+1),
    C_K=A, b_K=b_0.

The word is admissible exactly when every e_i>=1. Let S be the level-order
set `{r_i:b_i=0}`; its arcs are cyclic intervals in r, not in i.
Write `tau_r=3^(K-1-i(r))2^C_i(r)` and `tau_K=3^(K-1)/2`.
In the conductor quotient let `xi=G^-1`, so `xi^K=1/2`, `xi^A=1/3`.
Then

    tau_r = 3^(K-1) xi^r (mod Delta),
    2^(2-b_0)(1-xi) rho(q)
      = 3^(K-1)[1+2(1-xi)sum_(r in S)xi^r] (mod Delta).       (S1)

All multipliers used here are units modulo Delta: in particular
`(1-xi)sum_(r<K)xi^r=1/2`.
For a nonwrapping one-arc set S=[a,b), closure is equivalent to

    I=3^(K-1)+2tau_a-2tau_b = Q Delta.              (S2)

For a wrapping set S=[a,K) union [0,b), it is equivalent to

    I=3^(K-1)+tau_a-tau_b = Q Delta.               (S3)

Before division by the common 2, (S3) has constant `2*3^(K-1)`.
Treating a wrapping arc as just `tau_a-tau_b` with the old constant is wrong.

There is an exact bridge to the standard phase used in the deviation coordinates. Let
`E_i=floor((Ai+t)/K)`, `t=A-K-1`, and let
`m(s)=K-1-((As+t) mod K)`. Define the level-indexed deviation by
`q_s=E_s+d_(m(s))`, and suppose it has two adjacent levels.
Choose i_0 with `Ai_0+t=0 (mod K)`, extend indices periodically by
`q_(i+K)=q_i+A`, and rotate to the odd entry at q_i0. Then

    E_(i+i_0)-E_i0=floor(Ai/K)=C_i,
    q'_i=C_i+d_(m(i+i_0))-d_(m(i_0)).

Writing b as one minus the normalized high-level indicator gives exactly
the binary decoration above. Moreover `m(i+i_0)=K-1-r_i`. Complementing and
reversing a proper cyclic binary set preserves its arc count. Thus the
fixed-phase and lower-prefix definitions are different coordinate descriptions
of the same cyclic two-level family. No identification with m=1 or m=2 follows.

## Norm and energy input

Let alpha=2^(1/K), R=Z[alpha], beta=alpha^A-3. Coprimality gives
`N(beta)=+/-Delta`. The quotient R[1/2]/(beta) is Z/|Delta|, with
alpha sent to G satisfying G^K=2,G^A=3. For h,u with Ah-Ku=1 one
can take G=3^h2^(-u). Both two and three are units modulo Delta.

For any nonzero `f=sum_(m<K) f_m alpha^m` in R[1/2] divisible by beta,
put

    v=min_(f_m!=0)(K v_2(f_m)+m),
    E(f)=4^(-v/K) sum_m f_m^2 4^(m/K).

The minimum is unique. Dividing f by alpha^v yields an integral
power-basis polynomial with odd constant coefficient; its norm is odd,
as reduction of X^K-2 modulo two is X^K. Hence v_2(N(f))=v.
The K embeddings send alpha to alpha times a K-th root of unity.
Parseval and AM-GM give

    |Delta| <= |N(f)|/2^v <= E(f)^(K/2).

The first inequality uses divisibility by beta and denominator one.
It does not use the sign of Delta. The nonwrapping and wrapping
polynomials below are unit multiples, in this quotient, of the shell
numerator. Their displayed monomials have distinct exponents, so they
are nonzero. Thus a closing integer word must satisfy the energy bound.


## Uniform comparison and finite remainder

Put `ell=A-K`, `bnd=2K-A`. In level order, admissibility says

    r in S and r<bnd => r+ell in S.

For S=[a,b), a proper nonwrapping interval, this holds exactly when b=K
or a>=bnd. A proper prefix [0,b) is therefore invalid. If b=K, (S2)
is the unit `2tau_a`, so cannot close when |Delta|>1.
For a wrapping interval `[a,K) union [0,b)`, `0<b<a<K`, the condition
is exactly a<=ell. These descriptions include the boundaries and do not
replace level order by word order.

For an interior nonwrapping arc, a representative in the alpha ring is

    alpha^b+2 alpha^(b-a)-2,

whose normalized energy is `1+4^((K-a)/K)+4^((K-b)/K)`.
For a wrapping arc use `1+alpha^a-alpha^(a-b)`, with energy
`1+4^(a/K)+4^((a-b)/K)`. Both are at most

    Q_max(A,K)=1+4^(ell/K)+4^((ell-1)/K).           (S4)

A global bound Q_max<=5.51 is false. For example the admissible one-arc family `A=2K-1` has Q_max tending
to 9. The comparison uses the cell as well as the energy.

Let `A0=bit_length(3^K)`. Outside A=A0-1 and A=A0:

* If `2^A<3^K/2`, then `|Delta|^(2/K)>9/4^(1/K)>11/2` for K>=3,
  while Q_max<11/2.
* If `2^A>2*3^K`, set X=2^(A/K)>3. Then
  `|Delta|^(2/K)>X^2/4^(1/K)>1+X^2/2>Q_max` for K>=3.

Both strict comparisons follow from `4^(1/3)<18/11`; this is checked as
`4*11^3<18^3`. The K=2 cell in the range has |Delta|=1 and is excluded.

For the two neighboring cells, Rhin and `1-e^-x>=x/2` for 0<=x<=1 give

    |Delta|^(2/K) >= 9 [2(2K)^13.3]^(-2/K).

For K>=512 this exceeds 6. At K=512 the exact comparison is
`3^128>2^195`; the logarithmic loss divided by K decreases thereafter.
At the positive neighboring cell, (S4) is less than
`1+(9/2)4^(1/K)<6`; the exact K=512 comparison is `4*9^512<10^512`.
At the negative neighboring cell Q_max<11/2 already.

`evidence/util/shell_reconstruction.py` in the shared research evidence performs the complete smaller comparison by
rational upper bounds on the radicals, computed by integer K-th roots with
40 fractional binary bits. There are 620 coprime comparisons. The only
cells not excluded by the energy bound are

    (A,K,Delta)=(5,3,5), (8,5,13), (11,7,-139), (19,12,-7153).

The direct one-arc census at these four cells checks respectively 4, 10, 18,
53 admissible arcs, with no closure. Identity hits at (5,3) and (8,5) are
letter-invalid words; the exact endpoints and integer Q are in
the regenerated output `shell_exact.json`. This proves the theorem for either sign in its
specified range and closes the exceptional cells without a floating-point
margin assumption.
