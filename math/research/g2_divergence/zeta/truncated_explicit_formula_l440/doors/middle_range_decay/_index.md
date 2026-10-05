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
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay

[[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/_index|..]]

***

**The gap.** L440 proves the survivor count
#{y in [1, 2^L] : ell*_A(y) >= j} exactly in the blind range
(j <= L: the count is 2^{A+L-j}) and exactly in the deep range
(j >= j*(A, L): survivors are the cycle atoms). Between them --
L < j < j*, a window of width about A log2 3 letters -- nothing is
proved. The measured shape (window [1, 2^16], A <= 12, both signs;
re-measured in `evidence/main.py`, full mode) is a near-periodic
transient: counts track the blind extrapolation 2^{A+L-j} for
roughly 4-6 letters past L, then collapse to the atom count
N_d(A) by roughly 8-12 letters past L, with no survivor beyond the
transient at any tested depth.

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
savings on that equidistribution in the regime A < j <= A log2 3
would give the decay rate; this is genuinely finer information than
the halo law (which only locates each class), and no route to it is
recorded here. Sharp collapse at j ~ A + L is the same territory.
Any approach through lower bounds on |Delta(V) y - d C(V)| in the
A >> L regime should be weighed carefully: that shape trends toward
linear-forms-in-logarithms input, which this lane deliberately
avoids.

**Status: open.** No attempt on record beyond the measurements; the
door is the natural continuation of the lane, not a walled dead
end.
