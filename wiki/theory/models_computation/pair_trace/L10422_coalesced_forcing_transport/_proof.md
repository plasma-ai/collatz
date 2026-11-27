---
name: theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_proof
desc: "Exact source pole comparison and complete one- and two-step forcing recurrences."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_proof

***

Combine every mark into one signed state measure before taking its positive primitive.

Take the ORIGINAL s=1/4, b=2^(-s), c=3^s, kappa=b(1+c)/2 and
p=(c-1)/(c+1). Let sigma_n^p be the actual word law
c^h/(1+c)^n, let sigma_n^0 be the fair law, and put

    zeta_n=sigma_n^p-sigma_n^0,
    Q_n=kappa^n N(zeta_n).

The finite binomial identity gives

    zeta_n=sum_(k<n) tau_(n,k)(p) eta_(n,k).

This grouping is before the positive part. It retains all terminal
phases, all original-source multiplicities and the all-even word. Its
signed logarithmic boundary is exactly

    sum zeta_n log q = (np/2)log3.

Consequently the signed root value w_n=(K^nD_0)(2,3) of L7778 satisfies

    w_n <= [kappa^n/3][M_(n,0)-(np/2)log3]+Q_n/3.   (11.1)

The linear upper bound on M_(n,0) is already proved. Hence bounded Q is
a sufficient supplier for the bounded-source L529 consumer of L10427.

There is also a quantitative comparison with the positive pole sum,
using only ordinary positive-source arithmetic:

    0<=3S_n-Q_n<=kappa^n(1+3H_n^*) ->0.             (11.2)

Indeed the negative part of zeta is bounded by sigma_n^0, so
0<=N(-zeta)<=sum sigma_n^0 L<=3H_n^*. Meanwhile
kappa^n sum sigma_n^p L=3S_n-kappa^n sum sigma_n^p U, with 0<=U<=1.
The identity N(zeta)-N(-zeta)=sum zeta L therefore gives exactly

    3S_n-Q_n=kappa^n[sum sigma_n^p U+sum sigma_n^0 L-N(-zeta)].

The bracket lies between zero and 1+3H_n^*, proving both bounds.
Thus Q is asymptotically the positive-source sum, rather than a new
unpaid norm inflation. This equivalence does not settle either bound.

Write J=(E+O)/2, F=(O-E)/2 and J_p=J+pF, with the ACTUAL shifted odd
child. The exact measure recurrence is

    zeta_(n+1)=J zeta_n+pF sigma_n^p.

Since (zeta_n)_-<=sigma_n^0, L10419 and L10421 give

    Q_(n+1)<=kappa Q_n+Phi_n+Cbar_n,
    Phi_n=p kappa^(n+1) N(F sigma_n^p),
    0<=Cbar_n<=kappa^(n+1)ell_n/2
                   <=3kappa^(n+1)H_n^*.            (11.3)

The carry errors are again summable, now at s=1/4 directly and without
any coefficient estimate. The positive carry in the forcing is kept
inside F, where it reduces the current; it is not replaced by F^ideal.
The CDF used for Phi is the complete signed sum

    (1/2)sum_w sigma_n^p(w)
                  [1_(alpha_O(w)<=x)-1_(alpha_E(w)<=x)].

For an odd r this is positive on [alpha_O,alpha_E); for an even r it
is negative on [alpha_E,alpha_O). Every fine offset and end cut is
literal. The remaining estimate is on this whole ordered sum.

## Two-step transport

Combine two actual steps BEFORE taking their positive primitive. The
identity, with no omitted intermediate boundary, is

    zeta_(n+2)=J^2 zeta_n+(J_p^2-J^2)sigma_n^p.

Let

    B_n=kappa^(n+2)N((J_p^2-J^2)sigma_n^p).

Positivity of J implies (J zeta_n)_-<=J sigma_n^0=sigma_(n+1)^0.
Applying L10419 twice therefore proves

    Q_(n+2)<=kappa^2 Q_n+B_n
               +kappa^(n+2)(ell_n+ell_(n+1))/2.     (12.1)

The last term is summable by L10421. A uniform B_n bound would close the
two parity subsequences and give L529 by L10427, without L6000.
This is the remaining two-step aggregate estimate, still open.

## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
