---
name: theory/g0_cycles/L2562_aligned_center_incidence_obstruction/_proof
desc: "Mixed adjacent exponent levels obstruct aligned arithmetic centers above an exact integer threshold."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2562_aligned_center_incidence_obstruction/_proof

***

Write the selected neighbors as

    s*y_i = sum_{j=0}^{s-1} x_(i+j) - r_i,
    s*y_(i+1) = sum_{j=0}^{s-1} x_(i+j+1) - r_(i+1).

Adjacent odd rounding gives |r_i|,|r_(i+1)|<=2s, including the stated exact-center convention. Summing the s actual source equations shows that a target edge m*y_i+b=2^e*y_(i+1) is equivalent to

    sum_j (2^a_(i+j)-2^e)*x_(i+j+1) = m*r_i-2^e*r_(i+1).     (1)

The forcing cancels because both sides use the same b and the same number of source rows. Its cancellation does not turn the source into a homogeneous orbit.

Let X be the least successor phase. If 1<=e<=u, every summand on the left is nonnegative and one is at least 2^e*X. The right has absolute value at most 2s(m+2^e). The inequality X>s(m+4) exceeds 2s(m/2^e+1), so equality is impossible. If e>=u+1, every summand is nonpositive and one has absolute value at least 2^(e-1)*X. Now e>=2, and

    2s(m+2^e)/2^(e-1) = 4s+s*m*2^(2-e) <= s(m+4).

Again (1) is impossible. These alternatives exhaust the integer exponents.

The finite unit-orbit check verifies that every positive odd integer at most 27 reaches 1. A nontrivial positive ordinary cycle therefore has minimum at least 29. For m=3 and s=3,4 the thresholds are 21 and 28. A nonconstant cyclic word using two adjacent exponent levels has a mixed window, so it cannot support this aligned arithmetic-center construction at every phase.

This is an obstruction to a specific aligned operation. It does not exclude the source word, arbitrary phase lags, harmonic centers or a seed followed through unrestricted actual edges. The local implication already fails below the sufficient threshold on the ordinary prefix 7,11,17,13: centers 35/3 and 41/3 have neighbors {11,13} and {13,15}, but the actual images of the first pair are 17 and 5. The source here is a prefix, not a periodic counterexample.

The proof also applies to appropriate windows of 3x-1 and 5x+1; it claims no cycle exclusion for them. The replay checks 35 ordinary windows, eleven meeting the threshold, and tests the harmonic and lag-union alternatives separately.
