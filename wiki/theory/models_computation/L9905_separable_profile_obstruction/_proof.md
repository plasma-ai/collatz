---
name: theory/models_computation/L9905_separable_profile_obstruction/_proof
desc: "A positive integer cancellation of indicator coordinates obstructs all separable profile functions."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# theory/models_computation/L9905_separable_profile_obstruction/_proof

***

[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies f and its canonical terminal machine]].
[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893 supplies the complete signed profile and exact exit E]].
Put e_n=E(n/2). The retained certificate assigns a positive integer w_n
to each of 2713 distinct even units n>2. Its 1640 groups store equal
weights once. All observations are rebuilt from those integers.

For every local observation a and profile coordinate z, exact replay gives

```text
sum_n w_n (1_[f(n)=a]-1_[f(e_n)=a]) = 0,
sum_n w_n (sum_(h=2..H(n)) 1_[(H(n),h,P_h(n))=z]
           -sum_(h=2..H(e_n)) 1_[(H(e_n),h,P_h(e_n))=z]) = 0.
```

There are 3433 coordinates with occurrences in this finite support.
No assertion about unused coordinates is needed: their coefficients are
zero by definition. The replay separately checks all 6300 native steps,
including parity, positivity, unit and halt guards. Every positive weight
is an exact integer; the largest has 491 decimal digits. The certificate
is a retained mathematical input, independent of the numerical process
that suggested its support.

Multiply each first identity by A(a), each second identity by g(z), and
sum. Only finitely many terms occur, so no convergence assumption is
needed. The result is

```text
sum_n w_n (S(n)-S(e_n)) = 0.
```

If every displayed edge had positive drop, the sum would be strictly
positive, a contradiction. The stronger odd-lift payment obligations
S(n)-S(e_n)>=k(n/2)+1 have positive weighted demand and are likewise
impossible. For a finite lexicographic tuple the sum of finitely many
lexicographically positive vectors with positive real weights is
lexicographically positive: take the smallest index at which any vector
is nonzero. At that index all contributing entries are positive and all
other entries are zero. Coordinatewise cancellation again contradicts it.

The theorem permits arbitrary local corrections at every height. It
includes additive sums of any finite list of Q_p but not nonlinear
joint functions of those sums, and not a term coupling P_h to P_(h+1).
The exact checker finds nonzero adjacent-coordinate balances, so those
terms cannot be canceled by this certificate. These precise distinctions
are essential: no general impossibility for nonlinear reserves follows.
The balance principle is map-independent; cycles in the control maps
remain obstructions and no control convergence is inferred.
