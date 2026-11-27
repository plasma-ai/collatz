---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/primitive_polynomials
desc: "A fully primitive source polynomial and exact congruence-class fixed divisor give a constant-free integer bound; sparse nonvanishing leaves its quantitative height open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/primitive_polynomials

***

Retain the raw complete identities

    2^K_i m_(i+1)=3^D_i m_i+A_i, A_i>0,
    F_j(M)=3^S_j M+T_j=2^N_j m_j,
    S_j=sum_(i<j)D_i, N_j=sum_(i<j)K_i, M=m_0,
    T_0=0, T_(j+1)=3^D_j T_j+2^N_j A_j.

All shallow letters remain inside A_i,D_i,K_i. Define
v_j(M)=F_j(M)/2^S_j=(3/2)^S_j(M+C_j), where C_j=T_j/3^S_j.
For I={i_0<...<i_(n-1)}, form the determinant

    D_I(M)=det(v_(i_a+i_b)(M))_(a,b<n).

Multiply row a by 2^S_(i_a+i_(n-1)); since S is nondecreasing this
clears every denominator. The resulting Q_I lies in Z[M], with degree
at most n. If nonzero, divide by the positive gcd of every coefficient,
not merely its binary or ternary part, obtaining primitive P_I. Let
e=degree(P_I) and H_I=sum_k |[M^k]P_I|.

## Exact source-class divisor

At the last used prefix h=2i_(n-1), the terminal bank is odd. Therefore

    M=r mod 2^K,
    K=N_h+1,
    r=(2^N_h-T_h)3^(-S_h) mod 2^(N_h+1), 0<=r<2^K.

The inverse is taken modulo the displayed power of two. This is a
congruence for the original M, not a new source at h. For a valid
positive odd source, r is odd and positive, and M=r+2^K t with t>=0.
Define R(t)=P_I(r+2^K t) and

    nu_I=min_(0<=k<=e) v2(Delta^k R(0)),

omitting zero entries. Newton's integer-valued polynomial expansion

    R(t)=sum_(k=0..e)Delta^k R(0) binom(t,k)

proves that 2^nu_I divides every integer value. Conversely each finite
difference is an integer combination of R(0),...,R(k), so this is the
exact binary valuation of the fixed divisor on the whole class. The
first e+1 evaluations suffice. It includes all cancellation forced by
the source code; it is not only a minimum-assignment bound.

If P_I(M)!=0 and e>=1, ordinary positive integrality now gives

    2^nu_I <= |P_I(M)| <= H_I M^e,
    log2 M >= mu_I=(nu_I-log2 H_I)/e.

No external dimension-dependent constant appears. Constant primitive
polynomials are discarded. The open supplier must select positive-degree
nonzero polynomials whose fully paid mu_I tends to infinity cofinally.
The coefficients and congruence modulus can both grow; neither is free.

## Nonvanishing and its limits

[[theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing/_index|L12061]]
proves that a positive nondecreasing sequence with log(a_j)/j tending to
infinity admits nested positive-definite sparse Hankel matrices of all
sizes. For a complete H1 chain, D_i>=d_i implies S_j/j tends to infinity,
and v_j(M)>=(3/2)^S_j M. The lemma therefore proves nonvanishing on
the same original M, including shallow-burst chains. It gives no index
bound, positive degree in this general case, or coefficient-height saving.

For toll-one runs r_j tending to infinity, use indices starting after the
first even letter. The equivalent arrays are

    sigma_j=sum_(l<=j)r_l,
    tau_(-1)=0,
    tau_j=3^r_j tau_(j-1)+2^(j+sigma_j-r_0),
    F_j=3^sigma_j M+tau_j,
    F_j=2^[j+1+sigma_j+r_(j+1)-r_0] m_(j+1).

The terminal source modulus includes r_(j+1), not only the last row's
odd count. Write v_j=a_j M+b_j, with a_j=(3/2)^sigma_j and
b_j=a_j C_j. The positive C_j are bounded above and below because the
real run series converges. L12061 then selects word-only indices for
which both coefficient matrices are positive definite. The primitive
polynomial has degree n and strictly positive coefficients.

## Normalization first test

Consecutive indices of size n=12 give the following rounded mu_I.
Both columns use the exact source-class divisor and full coefficient
content; only the kernel changes. The input schedules are retained in
the evidence assets. These finite words have changing positive realizers.

| Schedule | Raw F_j | Normalized F_j/2^sigma_j |
|---|---:|---:|
| r_l=3+l | -66.539 | 73.040 |
| r_l=3+floor(3l/2) | -99.051 | 41.578 |
| retained random increments {0,1,2} | -55.394 | -26.324 |
| retained random increments {0,2} | -60.610 | -26.396 |
| r_l=3+floor(sqrt(8l)) | -55.124 | -29.151 |

All 60 comparison rows are certified nonzero on their entire positive
source class by checking that P_I(r+t) has coefficients of one sign
and a nonzero constant term. The latter condition is essential.
At n=12 the normalized ladder content has ternary valuation 433 and
125 bits prime to six. The retained {0,1,2} row has ternary valuation
109 and no prime-to-six content; the {0,2} row does have 24 bits of such
content. A universal absence-of-content assertion on irregular words
would therefore be false.

The earlier raw-kernel test uses the minimum of sum_i N_(i+pi(i))
over permutations, rather than the exact class divisor. After the full
coefficient gcd, it gives a valid lower binary valuation. A unique
minimizing permutation gives equality because all banks are odd.
The 40 retained rows include mixed-sign polynomials, explicitly marked
as lacking that sign-based nonvanishing certificate. The normalization
and exact divisor improve the construction, rather than turning its
earlier failure into a theorem against nonlinear methods.

## First positive sparse selection

Greedily choose the earliest next index making both coefficient matrices
positive definite. The previous leading principal minors remain positive,
so each accepted positive determinant is sufficient by Sylvester's
criterion. L12061 proves this procedure terminates at every stage of an
infinite toll-one H1 word, without bounding the next index. All skipped
indices are still included in the paid source prefix.

| Schedule | Degree-ten selected indices | Rounded mu_I |
|---|---|---:|
| ladder | 0,1,3,4,5,6,8,9,10,12 | 54.076 |
| two-phase slope 3/2 | 0,1,2,3,4,5,6,7,8,9 | 29.845 |
| random {0,1,2} increments | 0,2,4,5,6,8,11,12,14,16 | -63.755 |
| random {0,2} increments | 0,1,4,7,8,9,11,12,13,15 | -66.733 |
| square root | 0,1,2,4,6,8,12,16,19,21 | -86.652 |
| retained random {-1,1,2} increments | 0,1,3,9,12,13,14,15,17,19 | -124.459 |

All 54 selected polynomials have strictly positive coefficients. This
settles nonvanishing for the construction but leaves its price objective
unsatisfied on these irregular finite tests. It does not establish an
asymptotic failure for all sparse selections.
