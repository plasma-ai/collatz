---
name: theory/g0_cycles/L15014_two_units_of_displacement
desc: |
  For all coprime counts 4 <= k < l < 2k, moving one or
  two units among the positions floor(j l/k) gives no integer
  cycle with positive gaps. There are five formal exceptions, all
  with a zero gap at (5,8). A bound for one displacement of any
  magnitude also gives the single-seam result at convergents.
tags: []
sources: []
id: L15014
statement: |
  Let 4 <= k < l < 2k, gcd(k,l)=1, D=2^l-3^k, U=max(2^l,3^k),
  E_t=floor(t l/k) and p_t=t l mod k in [0,k). For k-periodic
  integers d_t put H_t=E_t+d_t, e_t=H_(t+1)-H_t. Write q for
  the odd part of the reduced denominator of
  x_0=sum_(0<=t<k) 3^(k-1-t) 2^(H_t-H_0)/D.
  (i) For a single nonzero displacement d_s of magnitude mu, mark
  times of phases 0,p_s and (p_s+1) mod k. Let G be the greatest
  distance in forward time between consecutive marks on the circle
  of k positions. Then q>3^G |D|/(2(2^(mu+1)-1) U), G>=ceil(k/3).
  If l/k is a continued fraction convergent of log_2 3 with
  preceding and following denominators k_- and k_+, q>1 when
  16*2^mu k_+ <= 3^max(k/3,(k-k_-)/2).
  (ii) For two distinct displacements of magnitude one, take the
  inverse length h l=1 mod k and mark exactly the times where B_t
  of L15013 at c=4 is nonzero. The integer M of L15013 is nonzero
  for every gap between marks and q>3^ceil(k/5) |D|/(14 U).
  (iii) If sum_(0<=t<k)|d_t| is one or two then
  q>3^ceil(k/5)/(28(2k)^13.3). The only cases q=1 are at (k,l)=(5,8).
  The lists of nonzero (t,d_t) are {(1,2)}, {(0,1),(2,-1)},
  {(1,-1),(2,1)}, {(1,-1),(4,-1)}, {(2,1),(4,1)}. Each has
  a zero gap, so no positive gap list here gives integer closure
  for either sign of the initial state or of the constant term.
  The effective bound uses Rhin's published inequality through
  L15013. [map: odd returns of shortcut T and formal gap lists]
status: proved
tier: 0
depends_on: [L15013]
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:35:06Z
---

# theory/g0_cycles/L15014_two_units_of_displacement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15014_two_units_of_displacement/_proof|_proof]]: The integer for a cut in L15013 does not vanish.
For one displacement compare the two valuations. For two,
read the first and last terms modulo eight and nine.
The effective bound leaves 37 pairs for integer arithmetic.

[[theory/g0_cycles/L15014_two_units_of_displacement/evidence/_index|evidence/]]: Check the effective cutoff, the 37 remaining pairs of counts,
all 7,536 displacements there and the zero gaps of the five
exceptional lists.

***

**Move the ones at $\lfloor t\ell/k\rfloor$ by one or two
units in total, keeping their cyclic order. A positive list of
gaps cannot give an integer cycle at these coprime counts.**

## Statement

Let $4\le k<\ell<2k$ and $\gcd(k,\ell)=1$. Write
$D=2^\ell-3^k$ and set $H_t=\lfloor t\ell/k\rfloor+d_t$ for
a $k$-periodic displacement list. A displacement $d_t$ adds
$d_t$ to the preceding gap and subtracts it from the next.
Clear powers of two in

$$
 x_0=\frac1D\sum_{0\le t<k}3^{k-1-t}2^{H_t-H_0}.
$$

The remaining denominator $q$ equals one exactly when $D$
divides the displayed numerator in the dyadic rationals.
For $1\le\sum_{t<k}|d_t|\le2$,

$$
           q>\frac{3^{\lceil k/5\rceil}}{28(2k)^{13.3}}.
$$

At $(5,8)$ exactly five formal lists have $q=1$, and at every
other pair none does. The proof also gives a bound for arbitrary
size at a single position.

## What it says

This gives the results at convergents of
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576 on two distinct signed changes]]
and [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587 on one change]].
No condition on the signs of $D$ or $x_0$ is needed.
Changing the odd rule from $3x+1$ to $3x-1$ negates the states.

## What it does not give

The formal test allows zero and negative gaps. Its five
exceptions have a zero gap. Neither the finite classification
nor the denominator bound in part (iii) covers arbitrary lists
of three changes.

## What was on file and what is new

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_index|L15010 counts the two-position exceptions through 430 and restricts larger pairs to three classes]].
Its coefficients give the first and last terms used here.
The tests modulo eight and nine rule out exact cancellation
also in those three classes. They apply directly to a cut of
the difference equation, without a separate modular root.
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 also excludes three distinct unit changes at convergents when all gaps are positive]].

## Standing

Author-recorded proof, tier 0. The
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|denominator identity, size estimate and effective logarithm bound in L15013]]
supply the general argument. Only the last size comparison uses
Rhin's published result. The new finite check is independent of
the earlier census.

## How to verify

Check each end of the sum separately, including phase zero and
coincident contributions. Then run the
[[theory/g0_cycles/L15014_two_units_of_displacement/evidence/_index|exact calculation of the 37 remaining pairs]].
The source and a second check in the paper use different evaluations
of the numerator.

## Roadmap

- [x] Classify formal closure at total displacement one and two.
- [x] Deduce the single-position bound at convergents.
- [ ] Determine which further formal lists allow the lifted sum
  to vanish. The argument for positive primitive gaps alone does
  not decide this.
