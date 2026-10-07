---
name: theory/g2_divergence/L542_bounded_depth_occupancy_split/_proof
title: Proof of L542 (bounded-depth occupancy split)
desc: |
  Proof of L542's asserted clauses: the word-count recurrence for
  F_B, its generating function and the geometric tail, the exact
  mass identity (M) from G_B(1/2) = 2^{B+2} - 2, and the depth-one
  clause (c) by the x = 4k+1 descent. The open part (a), (b), (d)
  is not proved here.
tags: []
sources: []
created: 2026-10-07T21:50:01Z
updated: 2026-10-07T21:50:01Z
---

# Proof of L542 (bounded-depth occupancy split)

***

Throughout, \(B\ge1\) is fixed, \(T(x)=(3x+1)/2\) for odd \(x\) and \(x/2\)
for even \(x\), and \(t(x)=v_2(x+1)\).  This page proves the two asserted
clauses of the statement, the mass identity (M) and the depth-one clause (c).
It proves nothing about the open part: the occupancy cap (a), the
reciprocal-mass bound (b) and the SAT thin/DRS split (d).

## The word count \(F_B\)

Let \(F_B(n)\) be the number of binary words of length \(n\) with no run
\(1^{B+1}\).  The empty word gives \(F_B(0)=1\).  For \(1\le n\le B\) no word
of length \(n\) contains \(B+1\) letters, so \(F_B(n)=2^n\).

For \(n\ge B+1\), classify a valid word \(w\) of length \(n\) by the length
\(r-1\) of its trailing run of 1s.  Validity gives \(0\le r-1\le B<n\), so the
trailing run is preceded by a 0 and \(w=w'\,0\,1^{r-1}\) with \(w'\) a word of
length \(n-r\) and \(1\le r\le B+1\).  The word \(w'\) is valid, since it is a
factor of \(w\).  Conversely, for every \(r\) in that range and every valid
\(w'\) of length \(n-r\), the word \(w'\,0\,1^{r-1}\) is valid: the 0 separates
the runs of \(w'\) from the trailing run, which has length at most \(B\).  The
decomposition is unique, so
\[
 F_B(n)=\sum_{r=1}^{B+1}F_B(n-r)\qquad(n\ge B+1).
\]

**Geometric tail.**  Appending \(B+1\) letters to a valid word of length \(n\)
gives a valid word only if the appended block is not \(1^{B+1}\), and every
valid word of length \(n+B+1\) arises this way from its valid prefix.  Hence
\(F_B(n+B+1)\le(2^{B+1}-1)F_B(n)\), and with \(q=1-2^{-(B+1)}<1\),
\[
 F_B(n+B+1)\,2^{-(n+B+1)}\le q\,F_B(n)\,2^{-n}.
\]
So \(S=\sum_{n\ge0}F_B(n)2^{-n}\) converges, its terms being dominated by
\(C\,q^{\lfloor n/(B+1)\rfloor}\) with \(C=\max_{0\le n\le B}F_B(n)2^{-n}=1\).

## (M) The mass identity

Put \(F_B(m)=0\) for \(m<0\) and \(D(z)=1-z-\cdots-z^{B+1}\).  For
\(n\ge0\) let
\[
 c_n=F_B(n)-\sum_{r=1}^{B+1}F_B(n-r).
\]
For \(n\ge B+1\) the recurrence gives \(c_n=0\).  For \(0\le n\le B\),
\(c_n=2^n-\sum_{r=1}^{n}2^{n-r}=2^n-(2^n-1)=1\).  As formal power series this
is \(D(z)G_B(z)=1+z+\cdots+z^B\), the generating function displayed on the
card.

Evaluate at \(z=1/2\) using only convergent series.  For each
\(1\le r\le B+1\), reindexing gives
\(\sum_{n\ge0}F_B(n-r)2^{-n}=2^{-r}S\).  The sum defining \(S\) and these
\(B+1\) shifted sums converge, so their finite linear combination may be taken
term by term:
\[
 \sum_{n\ge0}c_n2^{-n}
 =S-\sum_{r=1}^{B+1}2^{-r}S
 =D(1/2)\,S .
\]
The left side is \(\sum_{n=0}^{B}2^{-n}=2-2^{-B}\), and
\(D(1/2)=1-(1-2^{-(B+1)})=2^{-(B+1)}\).  Therefore
\[
 G_B(1/2)=S=(2-2^{-B})\,2^{B+1}=2^{B+2}-2,
\]
and, since \(F_B(0)=1\),
\[
 \sum_{j\ge0}F_B(j+1)2^{-j}
 =2\sum_{n\ge1}F_B(n)2^{-n}
 =2(S-1)
 =2^{B+3}-6 .
\]
This is (M).  For \(B=1\) the value is \(10\).

## (c) Depth one

Every odd \(x\) has \(t(x)\ge1\), and \(t(x)=1\) exactly when
\(x+1\equiv2\pmod4\), that is \(x\equiv1\pmod4\).

Let \(x=4k+1\) be an odd point.  If \(k=0\) then \(x=1\), and \(T(1)=2\),
\(T(2)=1\): the next odd point is 1.  If \(k\ge1\) then
\(T(x)=6k+2\) and \(T^2(x)=3k+1\), and the next odd point is the odd part of
\(3k+1\), reached by halvings.  It is at most \(3k+1<4k+1=x\).

Now take a positive T-orbit with \(t(x_i)\le1\) for every odd point
\(x_i\).  Every positive integer reaches an odd point by halving, so the orbit
has a first odd point \(x_0\), and its values before \(x_0\) are at most its
starting value \(n\).  Each \(x_i\) has \(t(x_i)=1\), so by the step above the
odd points are nonincreasing: \(x_{i+1}\le x_i\), with equality only at
\(x_i=1\).  Between consecutive odd points the orbit takes the value
\((3x_i+1)/2\) and then halves, so every value of the orbit is at most
\(\max\bigl(n,(3x_0+1)/2\bigr)\).  The orbit is bounded and does not diverge.
This is (c).  (The argument also shows that such an orbit reaches 1.)

## Consumption ledger

- Nothing external is consumed.  The blocks \(B_j\) and the distinct-values
  convention of [[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]
  and [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
  enter only the open part (a), (b), (d), which this page does not prove.
- `evidence/main.py` checks the recurrence, the generating-function value and
  the mass identity for \(1\le B\le8\), and the descent for
  \(x=4k+1\), \(1\le k<2^{16}\); those checks corroborate the two proofs above.
