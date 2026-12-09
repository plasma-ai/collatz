---
name: theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_proof
desc: "Stopping-subset bijection, safe all-height count and the exact scope of universal avoidance."
tags: []
sources: []
created: 2026-10-29T10:52:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_proof

***

For any positive odd integer x, iterate the ordinary 3x+1 map and let
S_i be its accumulated native exponent. Let N first satisfy S_N>=M.
Iterating 2^(a_i)x_(i+1)=3x_i+1 gives

    2^S_N x_N=3^N x+sum_(i=0..N-1)3^(N-1-i)2^S_i.

Reduction modulo 2^M and division by the odd unit 3^N gives the
residue formula below, with stopping subset
T={S_1,...,S_(N-1)} of {1,...,M-1}. For a general subset with increasing
positions 0=d_0<d_1<...<d_k<M, set

    R_M(T)=-sum_(i=0..k)3^(-i-1)2^d_i modulo 2^M.

At the first differing position d of two subsets, the inverse-three
coefficient has the same index and is odd, while later terms are
multiples of 2^(d+1). Their residues differ. There are 2^(M-1) subsets
and the same number of odd residues, so this is a bijection. (In the odd-start form of the shortcut parity-vector bijection, this corresponds to [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## Native cycles and arbitrary heights

Suppose a nonterminal ordinary cycle has h>=3, maximum X, and
K=ceil(log_2(X/h)). Multiplication of the original unit equations gives
at every n, including repetitions,

    S_n=sum_(i<n)log_2(3+1/x_i)+log_2(x_0/x_n)<7n/4+K,

because 3+1/x_i<=10/3<2^(7/4). If M>=16(K+1), the first crossing
satisfies N>4(M-K)/7, hence

    N-1 > 4(M-K)/7-1 >= 15(M-1)/28.

The last inequality follows since M-16K-13>=3. Thus, when also
2^M>X, every cycle phase equals the least residue of a subset of size
at least ceil(15(M-1)/28). These phases are distinct integers in the
same real window. No alphabet, height ratio or block count is bounded.

Writing p=15/28 and H(p)=-p log_2 p-(1-p)log_2(1-p), the enlarged
language has exactly

    B_M=sum_(k>=ceil(p(M-1))) binomial(M-1,k)
        <=2^((M-1)H(p)),       H(p)<1.

For the inequality choose lambda=p/(1-p)>1, weight each term by
lambda^k and bound the binomial sum by
(1+lambda)^(M-1)/lambda^(p(M-1)). An entropy deficit is not a bound
on the number of residues in a specified real interval.

## The universal avoidance consumer is full Collatz

If an ordinary orbit never reaches 1, all of its phases are at least 3.
The same calculation applies with K=ceil(log_2(x_0/3)), independently
of boundedness, because x_n>=3. Consequently its initial integer lies
in the enlarged dense-subset residue set for all sufficiently large M.
If the orbit does reach 1, the later exponents are all two; N/M tends
to 1/2 and eventually fails the 15/28 threshold. The residue bijection
shows there is no different high-density subset representing that integer.
Therefore universal eventual avoidance by positive odd integers is
equivalent to full Collatz. Even starts reduce to odd starts by powers
of two. This equivalence does not solve that conjecture.

The two complete 3x-1 control cycles meet the stopping-density bound
at the declared native depths; positivity alone is not a sign distinction.
The enlarged language loses full source word, conductor and successor
correlations. A useful cycle consumer must restore them or assume the
stronger full-Collatz conclusion. The exact checks enumerate the bijection
at M=4,8,12,16, with dense counts 4,64,1024,9949; they do not establish
any missing real-window estimate.
