---
name: theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_proof
desc: "Four-child mass bounds make the literal cut boundary positive and give an exact convergent future correction."
tags: []
sources: []
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:24:00Z
---

# theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_proof

***

## Four-child domination

Put p=3^(1/4)/(1+3^(1/4)). The exact inequality (4/3)^4>3 implies
1/2<p<4/7. Every parent's actual four-child probabilities, in their
actual original-source permutation, have multiset

    (1-p)^2, p(1-p), p(1-p), p^2.

The largest masses of k=0,1,2,3,4 children are
S_0=0, S_1=p^2, S_2=p, S_3=2p-p^2, S_4=1.
Each S_k is nondecreasing for 1/2<=p<=4/7.

For threshold t in [ell/4,(ell+1)/4), ell=1,2,3, the ideal packet
of a parent with phase in (0,1) contains k=ell or ell+1 children.
Its fair CDF contribution is k/4 of that parent's mass. Every actual
child lies to the right of its matching ideal phase. Thus the full
actual biased CDF is at most 4S_k/k times the ideal fair CDF for that
parent. This statement preserves the actual suffix permutation.

In the first copy, a leaked child has original-source wrap j>=1.
The j=0 child remains at its parent source, which is <=M, so is never
leaked. Among the k ideal children counted on this strip, j=0 is always
one. Hence at most k-1 can leak, and their biased CDF is at most
4S_(k-1)/k times the ideal first-copy fair CDF. Retaining additional
wrapped children within a larger cut only reduces leakage.

For each strip take the maximum of these two ratios separately over
k in {ell,ell+1}, and bound p by 4/7. The exact values are:

| ell | first-copy ratio | second-copy ratio | product |
| --- | --- | --- | --- |
| 1 | 32/49 | 64/49 | 2048/2401 |
| 2 | 16/21 | 8/7 | 128/147 |
| 3 | 40/49 | 160/147 | 6400/7203 |

Every product is less than 8/9. The parentwise estimates sum against
the positive parent masses, including arbitrary subprobability cut
mass in the first copy. Multiplying the two CDF bounds and integrating
against kappa^(2n+4)dt/t^3 bounds the leaked cross energy by (8/9)I_n.
Below 1/4 leakage is zero, so no further term occurs. Endpoints of the
three strips have measure zero. The proof retains source births and
all four wraps at every n.

This is also a declared-class lemma: positive parent measures with
phases in (0,1), these four-child weight multisets with 1/2<=p<=4/7,
rightward actual-to-ideal phase coupling, and first-copy leakage only
from j>=1 satisfy the same bound. No larger class is asserted.

## Past and future boundary budgets

L10692's identity is now E_(n+2)-E_n=Rhat_n+J_n, with
0<=J_n<=u_n. Its parity sum gives

    E_(r+2K)^[M]=E_r^[M]+Bhat_(r,K)+U_(r,K),
    0<=U_(r,K)<=A_r.

The geometric majorant makes F_n=sum_(j>=0)J_(n+2j) convergent and
F_n-F_(n+2)=J_n. Substitution proves the corrected difference identity.
This constructs an actual future correction from the same fixed cut;
it does not show that corrected energy decreases.

After M<3*2^n, every first-copy source has been born. Each ordinary
weight w can increase by at most a^2 in two steps, so
W_(n+2j)(M)<=a^(2j)W_n(M). The sharper strip bound from L10692 gives
I_(n+2j)<=q^j b_n, where q=kappa^2 a^2/4<5/16 because kappa<1
and a^2=sqrt(3/2)<5/4. Therefore F_n<=b_n/(1-q)<=(16/11)b_n.
Before the whole cut is born, keep the finitely many exact birth terms
or use the coarser geometric bound A_r. No orbit convergence premise
is used in this bound or in the finite-sum remainder estimate.

## Verification and limitations

Author-recorded. The retained boundary module checks all twelve rational
strip-count bounds and twenty-five literal full-law packets: n=0,1,4,8,14,
M=2,5,31,47,95. The universal assertion follows from the count argument,
not extrapolation from those packets. Negative carry breaks its coupling;
the five-map loses the summable kappa majorant. The signed biased current
Rhat remains outside the bound.
