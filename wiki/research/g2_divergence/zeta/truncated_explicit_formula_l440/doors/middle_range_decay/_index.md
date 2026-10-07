---
name: research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay
desc: |
  Open door on L440: prove a decay theorem for the middle range
  L < j < j*(A, L) -- the measured transient collapse of survivor
  counts from the blind extrapolation 2^{A+L-j} down to the atom
  count. That collapse is data only; a proved rate is the
  missing quantitative content of the truncated explicit formula.
tags: []
sources: []
status: open
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T20:42:22Z
---

# research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay

[[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/_index|..]]

***

**The gap.** L440 proves the survivor count
#{y in [1, 2^L] : ell*_A(y) >= j} exactly in the blind range
(A <= j <= L: the count is 2^{A+L-j}) and, under A <= L, exactly in
the deep range (j >= j*(A, L): survivors are the cycle atoms).
Between them -- L < j < j*, a window of width about A log2 3
letters -- nothing is proved. The measured shape (window
[1, 2^16], A <= 12, both signs; L440's `evidence/main.py` re-measures
four of its points in full mode: 1022 at j = 17 and 12 at j = 28 for
d = -1, A = 11, and 2034 at j = 17 and 2 at j = 28 for d = +1,
A = 12) is a near-periodic transient: counts track the blind
extrapolation 2^{A+L-j} for roughly 4-6 letters past L, then
collapse to the atom count N_d(A) by roughly 8-12 letters past L,
with no survivor beyond the transient at any tested depth.

**Why this door is load-bearing.** The middle range is exactly
where a quantitative explicit formula would live: a proved decay
rate for the transient would convert L440's identity into an
asymptotic with an effective error term, and the deep-range cutoff
j* (the crude size bound 2^j > 2^{L+1} 3^A) into a sharp
threshold. Without it the formula is exact but silent between the
two proved ranges.

**What a proof would need.** The survivors at depth j > L are the
y in the window whose A-prefix class {y : Delta(V) y == d C(V)
(mod 2^j)} still meets [1, 2^L] even though the blocks are now
longer than the window -- an equidistribution question about the
points x_d(V) mod 2^j as V ranges over the 2^A branch words. Power
savings on that equidistribution in the middle range
L < j < j*(A, L) would give the decay rate; this is genuinely finer
information than the halo law (which only locates each class), and no
route to it is recorded here. Sharp collapse at j ~ A + L is the same territory.
Any approach through lower bounds on |Delta(V) y - d C(V)| in the
A >> L regime should be weighed carefully: that shape trends toward
linear-forms-in-logarithms input, which this lane deliberately
avoids.

**Status: open.** No attempt on record beyond the measurements; the
door is the natural continuation of the lane, not a walled dead
end.

**2026-10-06.** Two unrefereed 2026 release preprints joined
[[../library/dynamics_rigidity|the rigidity shelf]] as prospective sources
for this door:
[[../library/openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|the
entropy-rate dimension formula for self-similar measures on the line]]
(dim_H mu = min{1, h_RW/chi} for every finite real self-similar measure,
exact overlaps allowed) and
[[../library/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|the
arithmetic classification and non-Pisot singularity of Bernoulli
convolutions]] (a criterion characterizing singular against absolutely
continuous for every unbiased Bernoulli convolution, by one-sided
approximation from finite sets of algebraic units, not a decision
procedure; singularity at the reciprocals of quartic Salem numbers and of
the non-Pisot real root of an explicit degree-31 polynomial).
Both are claims checked at most, proofs not verified. Neither touches the
gap: this door needs power savings on the equidistribution of the class
representatives x_d(V) mod 2^j over the 2^A branch words in the middle
range L < j < j*(A, L), that is, decay of a 2-adic residue law's Fourier
coefficients at an explicit rate, while both preprints state archimedean
results about real measures, one a dimension identity with no effective
scale bound, the other a measure-type dichotomy with no decay rate (its
Salem parameters are singular although their Fourier transforms tend to
zero, so measure type and decay rate come apart there). The hooks remain
prospective; the door's status is unchanged.
