---
name: theory/g2_divergence/L4821_persistent_source_mass_lower_bound/_proof
title: "Proof of L4821"
desc: "Author proof of L4821: Powers of two and their odd completions have logarithmic mass lower bounds at every later cut, ruling out even delayed seed-uniform mass bounds."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Proof of L4821

***

For n=2^m split the original polynomial exactly as

    F_N=P_m+s^m R_(N-m),
    P_m=sum_(0<=t<m)s^t u^(2^(m-t)),
    R_L=sum_(0<=t<L)s^t u^(1+(t mod 2)).

Fix any time phase s on the unit circle. The spatial second moment of P_m is m. An unordered pair of positive powers of two is uniquely determined by its sum: unequal powers give two binary digits, and equal powers give one. Thus the only terms surviving the spatial fourth moment are the two orderings of each unequal pair and the identical equal pairs. Their time phases cancel within each unordered pair. For every fixed s,

    integral_u |P_m|^2=m,
    integral_u |P_m|^4=2m^2-m.

Let A_s be the set where |P_m|^2>=m/2. Its complement contributes at most m/2 to the second moment. Cauchy-Schwarz therefore gives

    m/2<=integral_(A_s)|P_m|^2
        <=measure(A_s)^(1/2)(2m^2-m)^(1/2),
    measure(A_s)>=1/8.

Every terminal term of the periodic tail is retained in

    (1-s^2)R_L
      =u+s u^2
       -s^L u^(1+(L mod 2))
       -s^(L+1)u^(1+((L+1) mod 2)).

This identity holds also for L=0 and L=1, including cancellations. The time set B={s:|1-s^2|>=1} has normalized measure 2/3. On it, |R_L|<=4, uniformly in L and u. If m>=128 then sqrt(m/2)>=8. Consequently on the set of pairs s in B and u in A_s,

    |F_N|>=sqrt(m/2)-4>=(1/2)sqrt(m/2).

This set has product measure at least 1/12 by Fubini. Nonnegativity of the logarithmic integrand on its complement proves

    M_N>=(1/12)log(1+m/8).

For even m, the odd source (2^m-1)/3 is an integer whose successor is 2^(m-1). Its first m terms consist of one initial monomial followed by m-1 distinct powers of two. Its continuation from time m is the same cycle beginning at 1. Apply the preceding spatial-moment argument to those m-1 powers, including their common time shift. The initial monomial costs at most 1 and the tail at most 4 on B. Since m-1>=200, sqrt((m-1)/2)>=10, and subtraction of 5 leaves at least half the initial lower bound. This proves the second inequality.

Both histories eventually follow 1,2. The times at state 1 have depth v2(1+1)=1 and every later depth is at most 1, so they are full pd times of depth 1. Thus both families are H2(1). As m tends to infinity their displayed lower bounds tend to infinity, while each holds at every cut beyond m. No seed-independent bound can be restored by a seed-dependent delay or subsequence.

The proof is consistent with the signed and quinary positive-cycle controls. For any periodic tail of period p,

    (1-s^p)R_L
      =sum_(t<p)s^t u^(y_t)
       -sum_(t<p)s^(L+t)u^(y_((L+t) mod p)).

On |1-s^p|>=1, again a time set of measure 2/3, its norm is at most 2p. A halving prefix of length m>=32p^2 therefore satisfies the same lower-bound argument. This allows signed-three's fixed point 1 and the quinary cycle 1,3,8,4,2; it proves no exclusion of positive cycles.
