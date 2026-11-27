---
name: theory/models_computation/sparse_transport/L5178_pade_margin_counterexamples/_proof
title: "Certified negative margins for evaluated Padé forms"
desc: "Exact primitive integer pairs and unique least remainder terms refute the stated uniform positive margins without ruling out other approximants."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Certified negative margins for evaluated Padé forms

This is the author proof of
[[theory/models_computation/sparse_transport/L5178_pade_margin_counterexamples/_index|L5178's finite counterexamples]].
All numerical conclusions below are exact finite rational calculations;
the tail argument states precisely why they concern the infinite values.

## The direct construction

For a code k_i>=19 put K_0=0, K_n=sum_(i=1)^n k_i and

    f_n=2^(K_n+11n)/3^K_n,   H(X)=sum_(n>=0) f_n X^n.

For given m>=n>=1 solve the rational linear equations for
`Q(X)=sum_(j=0)^n q_j X^j`, q_0=1,

    sum_(j=0)^n q_j f_(t-j)=0,    m+1<=t<=m+n.

Only nonsingular systems are used in the counterexamples. Let P be the
degree-m truncation of QH, evaluate at X=1, and clear the two rational
numbers Q(1),P(1) to primitive integers A,B. Thus for a nonzero rational
scale s, `A=sQ(1)`, `B=sP(1)` and `gcd(A,B)=1` up to sign. Write

    h=bit_length(max(|A|,|B|)),
    r_t=sum_(j=0)^n q_j f_(t-j),
    AH(1)-B=sum_(t>m) s r_t.

The retained irregular code is the 96-term integer list in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/assets/pade_witnesses.json`.
The other direct code is `k_i=20+(i-1)+(-1)^(i-1)`.

## The paired construction

For the latter code put q=c=2/3, u=2048(2/3)^20. Then

    f_n=q^(n(n-1)/2)u^n c^[n odd],
    g_n=f_(2n)+f_(2n+1)
       =(q^4)^(n(n-1)/2)(u^2q)^n(1+cu q^(2n)).

The series `sum g_n` equals `sum f_n` in Q_2. Apply the preceding scalar
Padé construction to `sum g_n X^n`, then evaluate at X=1 and reduce to
primitive A,B. The factors `1+cu q^(2n)` are binary units, so
`v2(g_n)=v2(f_(2n))` and the successive valuation increments are at least 60.

## The common even denominator

For the same q,c,u let

    H_0(X)=sum_(t>=0) c^[t odd]q^(t(t-1)/2)X^t,
    Q_(m,s)(X)=sum_(j=0)^s (-1)^j [s;j]_(q^2)
                    q^(j(2m-j))X^(2j),

where m>=2s>=2 and the bracket is the Gaussian binomial polynomial.
Let P be the degree-m truncation of QH_0, evaluate Q,P at X=u, and
reduce to primitive integers A,B. Here the relevant infinite value is
`H_0(u)=sum f_n`. The product identity

    [X^t]QH_0=c^[t odd]q^(t(t-1)/2)
                    (q^(2(m+1-t));q^2)_s,   t>=2s,

cancels t=m+1,...,m+s. It follows directly by an even shift of the
parity weight and the finite q-binomial formula. At t=m+s+1 the
coefficient is

    (-1)^s c^[t odd]q^((m^2+2ms-s^2+m-s)/2)
                    prod_(j=1)^s(1-q^(2j)).

This also gives the displayed least valuation independently of solving
a linear system. The finite coefficient sums still have to be evaluated
and reduced to obtain the claimed primitive height.

Treating the fixed factor c as a separate constant, the largest q-degree
among coefficients of P is

    D=(m^2-m+2s^2+2s)/2.

Indeed the term indexed by j in coefficient t has degree
`binom(t,2)+2j(m+s-t)-j^2+j`. For t<=m this increases up to
`j=min(s,floor(t/2))`; its maximum over t is the displayed D at t=m.
The largest Q degree is `2ms-s^2<=D`. Substituting c=q adds at most
one to the degree. Including the evaluation at u adds only a term
linear in m. Thus the leading valuation/degree ratio of this estimate is

    (m^2+2ms-s^2)/(m^2+2s^2)
      <=(1+sqrt(17))/4<4/3<log2(3).

The maximum occurs at `m/s=(3+sqrt(17))/2`. The weaker bound by 4/3
also follows directly from `(m-3s)^2+2s^2>0`; `2^4<3^3` proves
the last comparison. This only diagnoses that degree-clearing estimate;
additional cancellation in evaluated integer pairs is not ruled out.

## Remainder certificates and the four witnesses

For direct coefficients, `v2(f_(t+1))-v2(f_t)>=30`. If terms through
f_T are computed, every coefficient with index greater than T has
valuation, after the fixed polynomial and scaling, at least

    min_(j:q_j!=0) [v2(s q_j)+v2(f_(T-j))+30].

The analogous paired bound uses 60. If the computed nonzero remainder
terms have a unique least valuation below this bound, no uncomputed
term can cancel it. This proves the exact infinite remainder valuation.

| Construction | Degrees | h | Exact v2 | Unique least index | Uncomputed-tail lower bound |
| --- | --- | --- | --- | --- | --- |
| Irregular direct code | m=21,n=14 | 1374 | 1233 | 36 | 3482 |
| Perturbed affine direct code | m=24,n=16 | 1965 | 1964 | 41 | 6558 |
| Paired perturbed code | m=9,n=6 | 1482 | 1404 | 16 | 19495 |
| Common even denominator | m=52,s=13 | 4017 | 4009 | 66 | 18574 |

The executable suite reconstructs the coefficients, checks the cancellation
equations, evaluates and reduces A,B, and checks these heights and
valuations. It reads no cached success result. It reports singular systems
explicitly and does not include them among these four witnesses.

Thus v2-h is negative in every row. A claim of a positive margin for
every code and size in any of the three displayed constructions is false.
This does not show that every large size fails, or that other degrees,
subsequences, common-content savings or constructions must fail. It proves
no rationality statement about the infinite seed.

Every finite center list here has entries at least 19.
[[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 realizes each such finite list on one positive original pair]].
That source can depend on the list; it is not asserted to realize an
infinite continuation. The legality observation explains the relevance
of the witnesses to integer transport, rather than proving convergence.
