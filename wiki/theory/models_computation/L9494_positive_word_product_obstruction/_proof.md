---
name: theory/models_computation/L9494_positive_word_product_obstruction/_proof
title: "Positive separators and literal affine windows"
desc: "A local lower bound avoids nonlocal gaps between missing separators."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Positive separators and literal affine windows

For b=2^a*3^c with a,c>=1, read canonical digits low to high with
nonnegative integer matrices M_d and integer vectors v,o. Let the
dimension be d and assume some nonempty word s has M_s>=J entrywise.
Suppose h(n)=o*M_word*v pays h(n)>=h(Tn)+[n odd] on every unit n>1.
Here a unit is an ordinary integer not divisible by three.

First, payment forces every word product to be nonzero. Any word can be
placed above a low digit 1 and below a nonzero top digit, producing an odd
unit greater than one. A zero product would give h=0 there. For a nonempty
word w, put F(w)=log ||M_w||, with entry-sum norm. Thus F(w)>=0 and
F(w)<=C*|w|, where C=max_d log ||M_d||. Set F(empty)=log d when needed;
empty pieces contribute only harmless constant boundary terms.

Submultiplicativity gives F(uv)<=F(u)+F(v). The separator identity is

    ||A M_s B|| >= ||A J B|| = ||A|| ||B||.

If a positive scalar readout contains separators around disjoint retained
segments, replacing the separators by J shows that the scalar is at least
the product of the norms of the retained segments. End factors are positive
integers. Products in the discarded gaps are nonzero and have norm at least
one. This is a deterministic inequality; no independent track ratios are
being multiplied.

Let a_l=E F(U_l) for an iid uniform word. Subadditivity gives
lambda=lim a_l/l=inf a_l/l>=0. Fix a spacing m>4|s|. Divide a word into
cells of length m. In the first floor(m/2) positions of each cell, take
the first full occurrence of s, if one exists, as its anchor. For each
pair of *adjacent cells both having an anchor*, retain the intervening
segment, from the end of the first anchor to the beginning of the second.
Let Lambda_m be the sum of F over these retained segments. Each summand
is a function of at most 2m+|s| consecutive digits, is nonnegative, and
is at most 2mC+O_s(C). Disjoint separators give

    log h(word) >= Lambda_m(word)                    (A)

whenever h(word)>0, allowing any unexamined canonical top digits.

The probability that a uniform cell has no anchor is at most

    q_m=(1-b^(-|s|))^floor(m/(2|s|)).

Subadditivity decomposes the entire word into retained segments, anchors,
and omitted parts. The total length of omitted parts is at most
6m times the number of missing-anchor cells, plus O(m). This accounts
also for runs of missing anchors and both ends. Hence, for a uniform word
of length L,

    E Lambda_m >= a_L - (F(s)/m)L - 6C q_m L - O_m(1)
                 >= (lambda-epsilon_m)L-O_m(1),       (B)

where epsilon_m=F(s)/m+6Cq_m tends to zero. Increasing the harmless
constant 6 handles the anchor-window endpoint conventions. This proof
does not assert that the nonlocal gap at a failed anchor is itself local.

The common logarithmic rate is positive if d>=2. Partition a uniform word
into blocks of length 3|s|. Every block equal to sss can retain its middle
s between its two outer separators. The scalar norm version of (A) gives

    a_L >= floor(L/(3|s|))*b^(-3|s|)*F(s).

Here F(s)>=log(d^2)>0. Nonzero arbitrary gaps cause no loss. If d=1,
all digit weights are positive integers. Rate zero makes all of them one,
so h is constant and cannot pay an odd edge. Thus payment would force
lambda>0 in every remaining case.

## Literal AP transfer, with the quantifier order explicit

For z uniform on [b^R,2*b^R), use the single ordinary-integer trajectory

    n_j=3^(j+1)*2^(R-j)*z-1,       0<=j<=R.

Every source j<R is an odd unit and T(n_j)=n_(j+1). Payment therefore
implies h(n_0)>=h(n_R)+R, and

    E log h(n_0) >= E log max(1,h(n_R)).              (C)

Let L_0 and L_R be the minimum canonical lengths over this parameter
interval. Actual lengths differ from their minima by O(1), and

    L_0=R+R log_b 2+O(1),
    L_R=R+R log_b 3+O(1).

For every fixed window width l, L9491 section 2 gives total variation
error bounded by min(1,D/b^i+b^(i+l)/(D b^R)), with
D=gcd(M,b^(i+l)). Here M is 3*2^R or 3^(R+1). Summing these errors over
window positions in the canonical range is O_l(1), uniformly in R:

* The first terms are bounded respectively by
  3*2^(a*l)*3^(-c*i) and 3^(c*l)*2^(-a*i), a summable geometric tail.
* Before the growing prime valuation is exhausted, the second terms sum
  to an exponentially small quantity. At the exhaustion threshold they
  are at most O(2^(-R)) for the source and O(3^(-R)) for the target,
  since a,c>=1 and the random parameter has R radix digits.
* Beyond that threshold D=M. The remaining errors form a geometric
  series increasing toward the top boundary, with bounded sum. Windows
  intersecting either end cost O_l(1).

The statement remains valid on the cell grid and for the local summands
in (A), with l=2m+|s|. It uses the marginal law of each entire window;
independence of different windows is unnecessary.

Upper-bound log h(n_0) by F of l-digit blocks plus a constant for o,v and
the bounded top remainder. Transfer block expectations to iid words:

    E log h(n_0) <= (a_l/l)L_0+O_l(1).               (D)

Apply (A), (B), and the local AP transfer to the target:

    E log max(1,h(n_R)) >= (lambda-epsilon_m)L_R-O_m(1).  (E)

Payment makes h positive on every unit which is not a power of two:
halve to its odd part, where the odd margin forces positivity. At most
two target values in the parameter interval are powers of two. Discarding
them costs O(R/b^R), using the deterministic bound Lambda_m=O(R).

Combine (C)--(E), fix l,m, and let R tend to infinity. Then let l and m
tend to infinity. The result is

    lambda*(1+log_b 2) >= lambda*(1+log_b 3),

contradicting lambda>0. This proves the stated positive-product exclusion. Only L9491's explicit one-window AP count is imported;
the local separator argument is supplied above. It needs neither the
unproved residual classification nor a concentration theorem.


## One expanding parity block


The same separator argument has a stronger specialization. The word
1101110 has map F0(n)=(243n+287)/128 and domain n=91 mod128. A nonnegative integer base-six matrix readout possessing
a strictly positive word product cannot satisfy

    h(n)>=h(F0(n))+1

on EVERY unit source n=91 mod128. This is a statement about the
certificate class, even though infinite repetition of M0 is elementary
to exclude. It does not exclude arbitrary sparse matrices.

First, any finite base-six digit word can occur in a canonical source in
this congruence: choose a fixed low block of at least seven digits with
residue 91 mod128 and residue 1 mod3, append the desired word, then a
nonzero top digit. Therefore payment implies every word product is
nonzero. F(w)=log(entry sum M_w) is nonnegative and subadditive. A positive
separator gives the same local lower bound as proved above.
Its uniform mean rate lambda is positive, apart from the one-dimensional
constant case, which cannot pay even one block.

For k>=1 choose the unit residue r_k in [0,3*128^(k+1)) for M0^(k+1),
with residue 1 mod3. Put H=8(k+1), N=6^H and

    n_0 = 3*128^(k+1)*z+r_k,   N<=z<2N.

After k actual blocks,

    n_k = 3*128*243^k*z+s_k,   0<s_k=O(128*243^k).

Both n_0 and n_k remain in the M0 source congruence, so both h values
are positive. The same source parameter z is used throughout. Their
base-six lengths, up to O(1), are

    L0 = (8+7 log_6 2)k,
    Lk = (8+5 log_6 3)k.

For a fixed digit-window width ell and B=6^(i+ell), use the L9491
AP bound with D=gcd(M,B):

    TV <= D/6^i + B/(D*N).

For the source slope M=3*2^(7k+7), the first term is at most
O_ell(3^(-i)). Before its 2-adic valuation saturates, the sum of the
second terms is O_ell(3^(7k+7)/6^H), hence bounded; after saturation
it is a geometric series up to the top length, also bounded. For the
target slope M=128*3^(5k+1), the analogous bounds are O_ell(2^(-i))
and O_ell(2^(5k+1)/6^H), followed by the same top geometric sum.
Thus the total fixed-window error is O_ell(1), independent of k and
of the offsets. Extra top digits contribute only O_ell(1).

Apply the fixed-block subadditive upper bound to log h(n_0), and the
adjacent-successful-cell separator lower bound to log h(n_k). First
send k to infinity, then send the fixed block parameters to infinity.
Payment implies log h(n_0)>=log h(n_k), whereas the two bounds require

    lambda*(8+7 log_6 2) >= lambda*(8+5 log_6 3).

This is impossible since lambda>0 and 243>128. Every input in this
comparison is an ordinary positive integer. No infinite tape is
asserted. This extension explains why merely bounding the ordinary
v2(n+1) on the two-block language does not restore the excluded positive-product route.


## Exact free bulk after subtraction


For H>R and z uniform on [6^H,2*6^H), both endpoint variables
3*2^R*z-1 and 3^(R+1)*z-1 have iid uniform digits at positions
R+1,...,H-1, independent of their admissible low R+1 digits. This is
stronger than bounding the exceptional borrow probability in Lemma B.

Indeed their residues modulo 6^H are uniform on one coset of
D Z/6^H Z, where D respectively equals 3*2^R or 3^(R+1).
Since D divides 6^(R+1), membership in the coset is determined by the
low block alone. The remaining digits are exactly a free product, even
after the offset -1. This is a finite group counting identity, not an
independence assertion about a source automaton state.

## Controls and standing

The inequalities are on literal positive integer trajectories, not independent suffix lifts. Native cycles prohibit complete all-edge well-founded payment, not partial invariants. This author argument is not a convergence or divergence result.
