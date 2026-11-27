---
name: theory/models_computation/annular_gluing/L9297_burst_source_clock/_proof
title: "Proof of the repeated-burst source clock"
desc: "Positive integer divisibility pays repetitions; transported source bounds pay a bounded number of changes."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Proof of the repeated-burst source clock

***

Set delta=alpha-B>0 and C=alpha-2^ell>0. The affine formula for k
repetitions is

    alpha^k(delta q+C)=B^k(delta n_end+C).

The rightmost parenthesis is even, while alpha is odd. Thus
2B^k divides the positive integer delta q+C. In particular it is
at least 2B^k. Also q+1 is divisible by 2^ell: the ell-1 valuation-1
steps and the final valuation >=2 mean v2(q+1)=ell.

Since delta q+C<alpha(q+1), B>=2^(ell+1), and
3^ell<2^(5ell/3), for k>=3

    log2(q+1)>(k-5/3)ell+k+1>=4kell/9.

For k=1,2 the bound log2(q+1)>=ell suffices. This proves
kell<=9log2(q+1)/4. The strictly positive dividend also excludes
an infinite repetition from any fixed positive integer source.

Every odd 3n+1 step satisfies n_next+1<=(3/2)(n+1).
Using log2(3/2)<2/3, a run starting with logarithmic source bound L_j
ends with bound at most L_j+(2/3)(9/4)L_j=(5/2)L_j.
Induction and a geometric sum give

    ell_j<=(5/2)^(j-1)L,
    T<=sum_(j=0)^(R-1) (9/4)(5/2)^j L
      =(3/2)((5/2)^R-1)L.

For R<=5, (5/2)^4<40 and (3/2)((5/2)^5-1)<145.
The endpoint after the body has n+1<=(3/2)^T(p+1).
On a tail of valuations >=2, n_next-1<=(3/4)(n-1).
After 2T+3 such steps its distance above 1 is less than

    (3/4)^(2T+3)(3/2)^T(p+1)
      <=(27/64)(p+1)<p-1,  p>=3.

Thus the descent occurs within that many tail steps and sigma<=3T+3.

These are actual sources on one orbit; the argument supplies no new bank
at a run boundary. Positive rationals may have delta q+C arbitrarily
small and do not satisfy the integer separation. For 3n-1 the corresponding
dividend is delta q-C and vanishes on its positive periodic sources.
The 5n+1 valuation-2 step lacks the tail contraction used here.

## Verification record

Author-recorded argument. The shared evidence replays the native source
conditions, actual scale exchanges and duration inequalities on the
specified two-run and five-run families. These are construction tests,
not the basis for the unbounded quantifiers or independent verification.
