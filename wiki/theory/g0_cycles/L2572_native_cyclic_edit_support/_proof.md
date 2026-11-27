---
name: theory/g0_cycles/L2572_native_cyclic_edit_support/_proof
desc: "Ordinary grid spacing bounds shared parity blocks and forces a necessary support for a changed periodic word."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2572_native_cyclic_edit_support/_proof

***

At a cut where the two future binary words agree for ell steps, subtracting
their affine recurrences gives

    x_(i+ell)-y_(i+ell) = m^k (x_i-y_i)/2^ell,

where k counts the common odd branches. After multiplication by q all
differences are integers. Because m is odd, 2^ell divides q(x_i-y_i).
This difference is nonzero: equality at one phase would force identical
future parities under the deterministic native map and hence identical
aligned periodic words. Its absolute value is at most B. Thus ell<=L.

The h mismatching positions delimit h cyclic matching runs whose lengths
sum to A-h. Each has length at most L, so A-h<=hL and
h>=ceil(A/(L+1)). Equal weights make h even. The scaled grid is essential:
ordinary integer spacing is the case q=1, not an estimate to be used on an
unscaled rational orbit. For example 1 and 165/101 share the odd exponent
prefix (2,2), with difference 64/101.

For the envelope, assume the native fixed phases are positive, equivalently
b/(2^A-m^K)>0. Among binary words of length A and weight K, the largest
carry places all K ones last. Its value is

    2^(A-K)(m^K-2^K)/(m-2).

Every shortcut phase is the fixed phase of a rotated word of these counts,
so multiplication by b/(2^A-m^K) gives the claimed bound for every phase.
Positive phases on the q-grid have integer numerators at least one. Hence
floor(q*envelope)-1 bounds their combined range. For distinct admitted words
this number is positive; otherwise no such pair exists.

If gcd(K,A)=1, a target presented at these counts has primitive odd period
K: any repetition count divides both totals. Thus a lower-rank target in
that case also has smaller maximum and one may use a source-height bound.
For noncoprime totals a shorter primitive target may have a larger maximum;
the full-cell envelope remains valid in that case. No rank reduction is
earned by presenting a shorter word repeatedly.

The evidence checks all 29 lower-target pairs in the declared native cells
and extended rational family, at every binary relative rotation and cut.
It checks the actual nonzero differences, divisibility, support and envelope,
rather than checking only the rounded inequality. This finite evidence
supplements the general argument.
