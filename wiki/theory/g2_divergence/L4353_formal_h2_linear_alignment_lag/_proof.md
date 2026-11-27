---
name: theory/g2_divergence/L4353_formal_h2_linear_alignment_lag/_proof
title: "Proof: Linear alignment lag on nonrepeating formal H2 tapes"
desc: "Formal shallow-pd tapes can have logarithmic repetition length and linear alignment lag even at cofinal odd Hankel normal orders; no integer orbit is supplied."
tags: []
sources: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:11:02Z
---

# Proof: Linear alignment lag on nonrepeating formal H2 tapes

***

## Construction and the formal H2 property

Independently choose bits X_j and form blocks `1^(2+X_j) 0`.
Alternate phases A_l,B_l with the same number M_l of blocks in each,
using probabilities 1/4 and 3/4 for X_j=1, respectively. Take, for
example, `M_l=2^(2^l)`; the total number of preceding blocks is o(M_l).
Every choice has depths in {2,3}. Formal depth d(t) is the number of
consecutive ones beginning at t, with depth zero at an even symbol.

A time a is formally present-dominated when
`3d(a+s)-2s<=3d(a)` for every s>=0, the tape version of the convention
in L527. Within its own odd block this expression decreases. The next
boundary is at least three steps away, and every later depth is at most
three; hence at every later boundary it is at most `9-2*3=3<=3d(a)`.
Interior positions only decrease it further. Every block boundary is
therefore pd at depth at most three. Each complete block has multiplier
9/8 or 27/16, so the products tend to infinity. These are formal
geometric assertions, not assertions of an infinite ordinary integer seed.

## No long repetitions

Two k-block depth words beginning at distinct i<j agree with probability
at most `(3/4)^k`. Expose X in increasing order. Each later variable
X_(j+r) must match an already exposed X_(i+r), even when the words
overlap, and its conditional probability is at most 3/4. A union
bound over starts in the first N blocks gives `N^2(3/4)^k`.
Set k=C log N with a fixed sufficiently large C and sum over dyadic N.
The sum is finite, so with probability one only finitely many such
repetition events occur. This is the elementary summable-event lemma:
the probability of any event after index H is bounded by the tail sum,
which tends to zero.

A repeated parity word of length l contains matching complete depth
words of length at least `floor(l/4)-2`. The zeros mark their common
block boundaries, with at most a partial block at each end. The number
of blocks and the number of parity symbols differ by factors between
three and four. Thus the longest repeated parity word in the first N
symbols is O(log N) almost surely. This also excludes eventual periodicity.

## Different odd densities force linear lag

For a Bernoulli variable the logarithm of its centered exponential
moment has value and derivative zero at zero and second derivative at
most 1/4. Its value is at most t^2/8. Exponential Markov bounds give
`Pr(|S_k-pk|>=a)<=2 exp(-2a^2/k)` for independent common-mean bits.
The union bound over k<=M with a=M^(3/4) gives at most
`2M exp(-2 sqrt(M))`. These probabilities are summable for the chosen
phase lengths. Almost surely every phase has all its prefix counts
within M^(3/4) of their means, eventually.

An A phase therefore has `9M/4+o(M)` odd symbols in
`13M/4+o(M)` shortcut positions; a B phase has `11M/4+o(M)` in
`15M/4+o(M)`. The corresponding odd densities are 9/13 and 11/15.
The uniform prefix estimates give the same densities on phase
subintervals of length comparable with M.

Let n_l be the shortcut time at the end of A_l, and initially take
`m_l=floor(2n_l/3)`. The interval [0,m_l) lies in A_l apart from
o(M_l) earlier symbols. The interval [n_l,n_l+m_l) lies in B_l.
Consequently

```text
O(n_l+m_l)-O(n_l)-O(m_l)
    = ((11/15)-(9/13))m_l+o(m_l)
    = (8/195)m_l+o(m_l).
```

Replacing n_l by `ceil(3m_l/2)` changes it by at most one. Since this
row is available among 0,...,n, the difference lower-bounds
Omega_m-O_0(m).

## The lag persists at leading normal orders

Write D_h for the leading parity Hankel determinant over F_2. At a
normal order h, condition on the first 2h parity symbols and fit the
unique order-h recurrence. The first-defect identity, reproduced in
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_proof|the alignment proof's normal-order argument]],
says that if e_J, J>=h, is its first later residual, then the next
normal order is exactly J+1: all intermediate determinants vanish
because the transformed lower-right block has a zero first row.
Thus a next-normal gap of at least g forces this fixed recurrence to
predict the next g-1 parity symbols after the conditioned prefix.

Ignore the block intersecting the cut. Among g-1 future positions,
the specified parity word determines at least
`floor((g-1)/4)-1` new independent depth choices. Conditional on the
prefix, a specified pattern of these choices has probability at most
`(3/4)^(floor((g-1)/4)-1)`. This holds uniformly in h, including when
the cut is within a block or near a phase boundary. The future
probabilities are still between 1/4 and 3/4.

For h<=N the union bound multiplies this probability by N. Choose
g=C log N sufficiently large and sum over dyadic N. Almost surely all
normal-order gaps starting before N are O(log N), eventually.
Cofinal normal orders exist by aperiodicity and the elementary
finite-state argument in the same alignment proof. Hence m_l+1 can
be moved to a normal order within O(log m_l). Adjusting n to
`ceil(3m/2)` changes the interval endpoints by O(log m), so the
linear lower bound survives on these cofinal indices.

Among the four positions m-1,...,m+2 there is a zero, because the
maximum odd run is three. Choose its corresponding row i<=3.
Sliding a length-m odd-count window by i changes its count by at most
i, so `Omega_m-O_i(m)>=Omega_m-O_0(m)-3`. At column m-1 the even
deposit multiplier of this row is exactly `3^(Omega_m-O_i(m))`.
This proves that an active matrix entry has the asserted exponential
size, rather than only an unused clock weight.

The repetition, concentration and normal-gap events hold simultaneously
with probability one. In particular at least one deterministic tape
has all the stated properties.

## Evidence and scope

The retained finite depth word uses A/B phase lengths 32,512,8192,
generated by the specified probabilities with pseudorandom seed 4361.
The word itself, not merely its generator, is an exact input. The
normal orders m+1 at m=67,1256,20302 have lags 3,55,829 and longest
parity repeats 38,85,163, respectively. All corresponding length-m
windows are distinct. The checker validates the retained recurrence
and first defect exactly, compares the normal-order algorithm with
660 small integer determinants, and compares its suffix-array repeat
length with 36 exhaustive small checks.

The infinite conclusion rests on the probabilistic proof. Every finite
prefix has positive integer lifts, but those lifts need not be one
integer across prefixes. The theorem refutes a geometry-only small-lag
replacement. It neither refutes a selected weighted-height bound nor
precludes cancellation of the powers of three by controlled saturation.
