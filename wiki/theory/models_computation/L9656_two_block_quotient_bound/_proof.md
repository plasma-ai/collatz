---
name: theory/models_computation/L9656_two_block_quotient_bound/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9656_two_block_quotient_bound/_proof

***

Let

    w=(1^(k-1),m+1,1^(l-1),n+1),
    k,l,m,n>=1, K=k+l, A=K+m+n, D=2^A-3^K>0.

Let q_1,q_2 be its two maximal-block quotients. Direct source recurrence gives

    3^k q_1 = 2^(m+l) q_2 -(2^m-1),
    3^l q_2 = 2^(n+k) q_1 -(2^n-1),

and hence the **full original numerators**

    D q_1 = C_1 = 3^l(2^m-1)+2^(m+l)(2^n-1),
    D q_2 = C_2 = 3^k(2^n-1)+2^(n+k)(2^m-1).

Put r_1=3^k/2^(k+m), r_2=3^l/2^(l+n),
delta=1-r_1 r_2=D/2^A>0. Then

    delta q_1 = 2^-k[(1-2^-n)+r_2(1-2^-m)],
    delta q_2 = 2^-l[(1-2^-m)+r_1(1-2^-n)].

**Proved bound.**

    min(q_1,q_2) * delta < 2^(1-K/3).                 (T)

If both r_i<=1, the larger of k,l is at least K/2 and its displayed
quotient has delta q<2^(1-K/2). Otherwise suppose r_1>1, so r_2<1.
If k>=K/3, then delta q_1<2^(1-k)<=2^(1-K/3).
If k<K/3, then

    delta q_2 < 2^(1-l)r_1 <=3^k/2^K
                 <3^(K/3)/2^K <2^(-K/3).

The case r_2>1 is symmetric. This proves (T) for every positive two-block
source, without integrality, gcd assumptions, or an external theorem.

**Literal consequence, proved.** If delta>=2^(1-K/3), choose the smaller
q. This premise forces K>3, so one of the two blocks contains an
exponent-one edge and supplies u. Then 0<q<1, so v=u-e_q has even coefficient sum,
0<v.a=1-q<1, mass at most six, coefficient height at most three and support
at most three. Thus this condition gives the literal residual with
small explicit cost. No division or assumed noncollision remains in this
conditional family construction.

The finite two-block first test covers all 1962 ordered primitive parameter
quadruples with 2<=K<=17, D>0 and 4A<7K. The source formulas and (T) were
checked using integer arithmetic (cube (T) to avoid fractional powers).
1956 cases have a block quotient with 3-free numerator below D. The six
remaining ordered cases are the rotations of

    (k,l,m,n)=(1,2,1,1), (1,4,1,2), (2,3,1,2).

All have a support-two odd certificate; the shared evidence reconstructs
all six original sources and exhausts their odd support-two vectors. No numerical solver or negative timeout
is used. This proves just that finite coverage, plus (T) for arbitrary
parameters. It does not by itself prove the all-length family corollary.
