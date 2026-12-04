---
name: theory/models_computation/L9660_pair_triple_supplier_counterexample/_proof
desc: "A complete positive rational source defeats the pair-or-bounded-triple supplier but admits a guarded quadruple."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# theory/models_computation/L9660_pair_triple_supplier_counterexample/_proof

***

## Source and finite statement

Let e be the exact list in the [retained word](../../../research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json).
This list is the exact mathematical input. All indices are zero-based
and are interpreted modulo K along the source.
Its entries belong to {1,2,3}. Write K=len(e), A=sum e and retain
D=2^A-3^K without cancelling any common factor. Compose the affine
recurrences to obtain rho_0, and then compute

    rho_(i+1)=(3 rho_i+D)/2^e_i,  x_i=rho_i/D.

Every displayed division is exact, rho_K=rho_0, and all rho_i are odd
and positive. At every start s of a maximal block 1^(k_s-1),e>=2,
adjoin N_q=(rho_s+D)/2^k_s and q_s=N_q/D. These are also odd positive
original numerators. The exact arithmetic checks recover K=15601,
A=24727, 9045 blocks and 24646 total coordinates. D has 24712 bits.
The coprimality gcd(K,A)=1 implies that e is primitive. The least
rotation is x_160>90820, the least coordinate is q_160>5676, and
4A<7K. Original recurrence and gcd calculation give gcd(D,rho_0)=1.

For a nonzero rational y=N/D define

    sigma(y)=|N|/(D 2^v_2(N) 3^v_3(N)).

D is prime to six, so this is the product of the real, two-adic and
three-adic absolute values. PS asks for a nonzero coordinate difference
with sigma<1. PS_3 asks for an odd coefficient sum, support at most
three, coefficient height at most two, and sigma<1. In PS_3 the
original numerator is odd and automatically nonzero.

## Complete pair coverage

Sort all original numerators n_i. There are 303700335 unordered pairs.
Set a=40, b=24 and U=2^39 3^23. Cut the sorted list at every adjacent
gap at least UD. Check every pair inside each resulting cluster, and
every pair congruent modulo 2^40 or modulo 3^24, by its full original
numerator. Any pair omitted by both congruence tests has v_2<=39 and
v_3<=23. If its endpoints lie in different clusters, its difference is
at least UD, so its norm is at least one. Thus every possible PS
witness is checked. No equal pair occurs. The integer implementation
checks 108008 candidates, counting repeats across these covering sets,
and none succeeds. It uses integer comparisons, with no height rounding.

## Complete bounded odd coverage

Up to global sign, the tested family has

    n+2n(n-1)+16 binomial(n,3)=39917967123266

coefficient vectors. A singleton has coefficient one. A support-two
form has coefficients 1 and either 2 or -2. At support three, order
i<j<k by coordinate height and normalize the coefficient at k to be
positive. The magnitudes are (1,1,1), (1,2,2), (2,1,2), (2,2,1),
with four independent sign choices at i,j.

Set T=17, M=3^T and B=3^(T-1). If v_3(N)>=T, the form appears in the
exact residue enumeration modulo M. Otherwise a norm below one requires
|N|<BD. The integer implementation covers this latter band as follows.

* Singletons and support-two forms use exact divisibility buckets and
  exact integer intervals for their real band.
* If n_k<BD, enumerate every triple below that maximum and all sixteen
  normalized coefficient patterns.
* If n_k>=BD and the two largest terms have positive signs, each
  allowed pattern has total at least n_k, even if the smallest term
  is negative. Such a form cannot be in the band.
* Otherwise the last two signs are negative, positive. Write
  N=sign*c_i*n_i-c_j*n_j+c_k*n_k. A necessary condition is
  c_k*n_k<(c_i+c_j)*n_j+BD. This restricts j by exact bisection.
  For each such j, solve |c_k*n_k-c_j*n_j+sign*c_i*n_i|<BD for i
  by exact integer bisection. Evaluate all candidates at full precision.

When c_k*n_k-c_j*n_j equals D or -D exactly, caching the corresponding
one-coordinate affine tests is valid only after checking that equality.
The retained implementation does so. The high-valuation enumeration
checks all sixteen residue patterns independently, still requiring
three distinct indices. It cannot lose a high-valuation cancellation
because the low-band filtering is not used there.

The full integer replay rejects all candidates. A second author
implementation uses floating enclosures only after verifying each
endpoint by exact integer cross-products; its interval operations
round outward and its final predicates are exact. It reaches the same
complete result. Brute-force small cases test this coverage separately.
Neither implementation is an independent review.

## A successful form outside the refuted family

The same unchanged source has

    P=x_161-x_159,       v_2(P)=1,
    Q=q_181-x_167,       v_2(Q)=2,
    F=P+Q,              v_2(F)=1, v_3(F)=7.

Unequal two-adic valuations prove that F is nonzero. Direct original
numerator evaluation gives 0<F<4374=2*3^7; its norm is approximately
0.67229834. The vector has mass four, height one, support four and
coefficient sum zero. It is outside both refuted families.

For completeness, L* is obtained by exact comparison of 2*3^L*D with
the full rotation-numerator span, and every cyclic length-L* factor is
compared as an exact byte string. All 15601 factors are distinct at
L*=156. Thus unique factors at this scale do not rescue PS OR PS_3.

## Limits and controls

This is a rational source counterexample to the universal bounded
supplier. It is not an integer cycle and does not refute L526 or a
supplier with growing coefficients. On an ordinary source every
nonzero integer combination has sigma>=1, and every balanced or
even-sum literal combination is an even integer. Native 3x-1 and
5x+1 cycles, terminal repetitions and one-block tests are retained
with the [evidence](../../../research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index.md).
The repaired quad and two-fibre count are discussed in the
[source-transfer page](../../../research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/two_fibres.md).
