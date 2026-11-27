---
name: theory/models_computation/pair_trace/L10426_prerepeat_weighted_carry/_proof
desc: "Conditional distinct-prefix shell counting pays the low-exponent pre-repeat carry."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10426_prerepeat_weighted_carry/_proof

***

There is a useful source-side estimate at a smaller exponent. It does not prove L7799 at s=1/4.

Let alpha=1/40 and 0<s<alpha. Let r(m) be the first repeated-state time
of one actual positive orbit, with infinity permitted. For n<r(m), set

    a_n(m)=lambda_n(m)^s[1/theta_n(m)-1/theta_(n+1)(m)] >=0.

It vanishes on even steps. On odd steps the exact identity and bound are

    a_n=lambda_n^(s+1)/[x_n(3x_n+1)]
          <=x_n^(s-1)/(3m^(s+1)).                    (6.1)

L6000's distinct-prefix count, summed over dyadic shells, gives

    sum_(n<r(m)) x_n^(s-1)
       <=8/(1-2^(s-alpha)).

For a finite prefix this follows from
4*2^((1-alpha)(j+1))*2^((s-1)j) in shell [2^j,2^(j+1)); then use
monotone convergence. The input states through the transition closing a
cycle are still a distinct prefix, so that final transition is included.
Summing (6.1) over every fixed positive integer source yields

    sum_(m>=1) sum_(n<r(m)) a_n(m)
       <=8(1+1/s)/[3(1-2^(s-alpha))] < infinity.       (6.2)

The interchange is of nonnegative terms, and sum_m m^(-1-s)<=1+1/s.
This is a proved conditional estimate, with precisely L6000's standing.
For example s=1/80 has an explicit finite bound. No finiteness of r(m),
no orbit maximum and no moving CRT source is assumed.

Its connection with the harmonic current is exact before killing. With
b_s=2^(-s), c_s=3^s,

    (b_s/2)^n sum_words c_s^h Delta(r_w,q_w)
      =6 sum_(m>=1,m=2 mod 3) a_n(m),                (6.3)

where on the right a_n is defined without the n<r(m) cutoff. To derive it,
use an odd endpoint y=r or r+q and its lifts y+2qj. Their source stride
is 2*(3*2^n), q=3*2^n*lambda, and
1/theta-1/theta'=lambda/[x(3x+1)]. The series terms then agree.
The check recomputes 127 finite fibers through n=6 directly from their
ordinary source lifts.

The cutoff cannot be inserted into the uncut identity without applying its literal mask to every source lift and keeping its removal boundary.

## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
