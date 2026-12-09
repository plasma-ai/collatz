---
name: theory/g2_divergence/L4833_integer_window_and_shell_bounds/_proof
title: "Proof of L4833"
desc: "Author proof of L4833: Exact affine words identify past decoding with a binary size cutoff; a separate ternary entropy charge gives summable reciprocals on distinct positive histories."
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L4833

## Exact word and fixed-return bounds

At an odd step j, the affine numerator acquires c2^j; each later odd step multiplies that contribution by a. This proves the stated formula for B. Since j_i<=h-k+i,

    |B|<=2^(h-k)sum_(i<k)a^(k-1-i)2^i
        =2^(h-k)(a^k-2^k)/(a-2)<=a^h.

If T^h(x)=x+delta, then (a^k-2^h)x=2^h delta-B. The coefficient is a nonzero integer, because a is odd. The size bound follows, and each word specifies at most one state. Distinctness then limits the number of such returns to the 2^h words.

In particular, for F_N=sum_(t<N)s^t u^(x_t), the probability measures |F_N|^2/N times Haar measure converge weakly to Haar on any distinct positive history. Every fixed nontrivial Fourier coefficient tends to zero by the preceding bound (and the h=0 coefficients vanish). Trigonometric approximation proves weak convergence. This is not a uniform estimate at the growing frequencies selected by the phase banks.

## Past decoding is precisely the binary cutoff

Every length-ell parity word specifies one residue modulo 2^ell. This follows inductively: changing a seed by 2^j changes its j-th iterate by an odd multiple of one and hence flips its next parity, while leaving earlier parities unchanged. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Write x=r+q2^ell, 0<=r<2^ell. Its first ell parities agree with those of r, so

    T^ell(x)=T^ell(r)+q a^k.

If o_j counts odd steps before j, induction gives

    0<=T^j(r)<=a^o_j 2^(ell-j)-1,       0<=j<=ell.

At an even step the upper integer is odd, so an even state is at least one below it before division by two. At an odd step the loss in the bound is (a-c)/2>=1. Nonnegativity is preserved, including at zero. Hence 0<=T^ell(r)<a^k, which proves T^ell(x)<a^k exactly when q=0, or x<2^ell.

The word also gives T^ell(x)=B2^(-ell) modulo a^k. Thus two copies of the same word whose endpoints lie in (0,a^k) have the same endpoint. On a distinct transient they cannot both occur. A fixed length eventually decodes no state of a divergent history; increasing the length increases the repertoire of possible words. No shallow-word counting bound overcoming that loss is established here.

## Ternary shell charge

Assume all x_t are positive and distinct. For m>=98 let k=m+1 and Y=2^(49m/50). A start in [2^m,2^(m+1)) either falls below Y within k steps or stays at least Y for that whole window.

Charge each falling start to its first arrival below Y. There are fewer than Y possible positive integer arrivals and at most k starts per arrival, so these starts number at most kY. This is where positivity and distinctness enter.

For a non-falling start with o odd steps, exact forcing gives

    x_(t+k)=x_t 3^o/2^k product_(odd i in [t,t+k))(1+1/(3x_i)).

The product is at most exp(k/(3Y))<2; for example Y>k for m>=98 suffices. Since x_t<2^k and x_(t+k)>=Y,

    o/k >=(49m/50-1)/((m+1)log_2 3)>=3/5.

For the last inequality use 3^5<2^8 and 49m/50-1>=(24/25)(m+1), valid for m>=98. Distinct shell starts have distinct length-k parity words, because they are all less than 2^k.

Let p=3/5. Each binary word with at least pk ones has Bernoulli(p) probability at least p^(pk)(1-p)^((1-p)k)=2^(-k h(p)). The probabilities sum to at most one, so there are at most 2^(k h(p)) such words. The exact integer inequality

    5^50<2^69 3^30

is equivalent to h(3/5)<49/50. Thus the non-falling count is less than 2^(49(m+1)/50)<2Y. Together the two counts give N_m<=(m+3)Y.

Low shells contain only finitely many distinct positive integers, and

    sum_(m>=98) N_m 2^(-m)
       <=sum_(m>=98)(m+3)2^(-m/50)<infinity.

This proves reciprocal summability. Exact multiplication along the orbit gives

    x_t=(3^o_t/2^t)sigma_t,
    sigma_t=n product_(odd i<t)(1+1/(3x_i)).

The summable reciprocals bound this increasing product above and keep it positive. Thus sigma_t tends to sigma in (0,infinity). Distinct positive states tend to infinity, so 3^o_t/2^t also tends to infinity.

The shell proof also allows the signed ternary map on distinct positive histories, since its product correction is smaller. Positive signed cycles are excluded by distinctness. For five, the critical odd fraction lies below one half and this entropy-tail saving is unavailable.

## A failed local use and the remaining repair

For n=2081751768559, the complete source reaches the 1,2 cycle after K=896 steps. Every same-lag displacement is distinct through cut 853, so all original nonconstant return columns and their products are absent at every preceding cut. At r=4 the minima are N/(N+256). Consecutive full-pd cuts 165 and 166 have

    x_165=26662997341343568653,
    w_166-w_165=128/88831,
    sum_(165<=t<166)1/x_t=1/26662997341343568653.

The ratio is 3412863659691976787584/88831. A coefficient-one local reciprocal payment is therefore false, even after the permanent source cutoff r=3. A permanent C(n,V) can pay a finite head; no cofinal amortized exclusion follows.

Relative shadowing also does not make the uncorrected phase displacement vanish. In sigma(3^o_t/2^t)-x_t, the current odd branch alone contributes 1/3. A separately constructed phase correction is not excluded.

The quadratic non-orbit x_t=4(t+5)^2+1 has summable reciprocals and a stronger shell saving but divergent logarithmic mass. Its first transition is 101 to 145 instead of the required 152. The conclusions above must therefore be coupled to the actual successor equations again to pay a mixed-density estimate.
