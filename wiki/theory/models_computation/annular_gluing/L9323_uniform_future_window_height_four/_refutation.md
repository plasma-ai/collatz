---
name: theory/models_computation/annular_gluing/L9323_uniform_future_window_height_four/_refutation
title: "Uniform height four for a future comparison window: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Uniform height four for a future comparison window: argument

***

The retained 256-digit word, in `assets/height_four.json` at the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|shared evidence owner]], has
K=255,d=191 and one positive native source of 1798 bits. Its literal
digits are the input of the check, not a cached success value.
Let M have entries M_(k,j)=epsilon_(k-j), d<k<K, 0<=j<=d.
Enumerate every integer vector of l1 norm at most 2: zero, the signed
unit vectors, twice each signed unit vector, and sums of two signed
unit vectors on different coordinates. For q=d+1=192 there are
1+2q+2q+4 binom(q,2)=74113 such vectors.

Their M-images are all distinct, checked by exact integers. Encode an
image v by sum_i v_i 9^i. A difference of two such images has coordinates
in [-4,4]; its highest nonzero digit dominates the total absolute value
of all lower digits, so a zero code means the zero vector. Thus this
encoding introduces no false distinctness or collision.

Every integer vector of l1 norm at most 4 is a difference of two vectors
of l1 norm at most 2, by distributing its signed unit summands between
the first vector and the negative of the second. A nonzero kernel vector
would therefore give a collision in the checked list. There is none,
which refutes the stated universal claim, even without asking for a
nonzero first failure coefficient.

The source is recomputed from the exact Q^N congruence in the positive
class 106 modulo 115, and its complete integer path is replayed. The
comparison test does not mix sources from different words.

This obstruction has a scoped repair. The retained row of height 106
annihilates the same window and has c_K not divisible by 128. Two retained
full-word rows of heights 156 and 147 have distinct evaluated ratios.
Their literal coefficients, divisibility, first-failure valuation and
source bounds are rechecked without rerunning the search. They were
constructed from a saturated integer kernel: if H=T M^T is a Hermite
form with unimodular T, the rows of T corresponding to zero rows of H
span the integral kernel. Indeed, every integral null vector has integral
coordinates in the T basis; independence of the nonzero H rows forces
their coefficients to vanish. Lattice reduction then selects usable rows.
This construction gives attained rows, not a uniform height bound or
minimum-height claim for the repaired rows.
