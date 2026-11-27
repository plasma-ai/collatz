---
name: theory/g0_cycles/L2792_canonical_residue_parameters
desc: "All same-count outputs with dividing denominator have canonical finite residue parameters; ordinary outputs need only p=1,q=2."
tags: []
sources: []
id: L2792
statement: |
  In the source notation of L2791, let Y be any positive literal target
  with the same m,d and presented counts (K,A), whose reduced denominator
  b' divides the source denominator b. It has an L2791 representation
  with q=2, odd 1<=p<=2b-1, min P'=1, max P'<=H=2^(A-K), and integral
  r_j=p Q_j-2 P'_j Y_j. Here gcd(b,p)=b/b'. If Y_j<=U, every defect has
  absolute value at most max((2b-1)max Q,2 H U). Thus for b=1, p=1,q=2
  suffice for every same-count ordinary target. For a primitive ordinary
  source of m=3,d=1 and rank (K,M), every smaller-rank same-count target
  satisfies Y_j<=U, where U is the maximum of M-2 and
  floor(Cmax(K/t,A/t)/(2^(A/t)-3^(K/t))) over t>=2 dividing gcd(K,A),
  with Cmax(k,a)=3^(k-1)(1+2^(a-k+1))-2^a. The empty maximum of proper
  period terms is omitted. This is finite completeness for available
  same-count targets, not a theorem that a smaller target exists.
status: proved
tier: 0
depends_on: [L2791]
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# theory/g0_cycles/L2792_canonical_residue_parameters

[[theory/g0_cycles/_index|..]]

***

**Dependency role.**
[[theory/g0_cycles/L2791_integer_residue_transport/_index|L2791 supplies the literal transport and exact denominator consumer]].
The proof here constructs its decorations for a target assumed to exist.

## Canonical representation

Write a_j=2^c_j. Solve t_(j+1)-t_j=f_j-c_j cyclically and subtract
min t. The solution exists since both exponent totals are A. Along an
arc from a maximum of t to a minimum, its decrease is sum(c_j-f_j),
at most sum(c_j-1) over that arc and hence at most A-K. Therefore
P'_j=2^t_j has minimum one and maximum at most H.

The integers u=bQ_0 and v=bP'_0Y_0 satisfy gcd(u,b)=1. Choose the
unique odd representative 1<=p<=2b-1 of p u=2v modulo b, taking p=1
when b=1. Then r_0=pQ_0-2P'_0Y_0 is integral. Source and target rows
give

\[
 a_j r_{j+1}=m r_j+p dP_j-2dP'_j.
\]

If r_j is integral this makes r_(j+1) dyadic. Its defining expression
also has odd denominator, so it is integral. Induction proves every
row. It also proves the required residue congruences: the difference
pQ_j-r_j=2P'_jY_j is zero modulo two in the odd-denominator ring.
At the anchor gcd(b,2v)=b/b'; multiplication by the unit u preserves
this gcd, proving gcd(b,p)=b/b'. These are full prime-power statements.

The two terms in r_j=pQ_j-2P'_jY_j are positive. Consequently its
absolute value is bounded by their maximum, yielding the stated bound.
Taking its ceiling gives a finite search radius. Conversely L2791
proves denominator divisibility for every accepted representation, so
none of the other p,q choices enlarge this same-count output set.
This assertion does not classify changed-count or other non-affine maps.

## A bound that respects the original rank

For positive exponent words of length k and total a, each proper prefix
is at most the corresponding prefix of (a-k+1,1,...,1). All coefficients
in C are positive; this word therefore maximizes C, and a geometric sum
gives Cmax(k,a). Applying the same bound at every rotation bounds the
whole rational cycle maximum by Cmax(k,a)/(2^a-3^k) when the denominator
is positive.

A same-period ordinary target with smaller maximum has maximum at most
M-2, since all odd phases are odd integers. A target of proper primitive
period repeats t times with t>=2 dividing K and A. Its primitive counts
are (K/t,A/t); the preceding numerator bound applies to that root.
These are all possibilities, proving the stated finite U. In particular
a smaller primitive period must be admitted even if its maximum rises.

The necessity of this last clause is witnessed by the positive integer
3x+295 cycles

    w=(1,1,2,2,1,3), X=(977,1613,2567,1999,1573,2507),
    f=(1,1,3)^2, Y=(1121,1829,2891)^2.

Their ranks are (6,2567) and (3,2891). Canonical defects are
(-2530,-2045,-3215,-2485,-2085,-3275), with
P=(2,1,1,1,1,1), a=(4,2,4,4,2,4), P'=(2,1,1,2,1,1).
A maximum-only filter loses this valid rank decrease.

## Standing and roadmap

**Standing.** Author-recorded proof, tier 0. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|evidence verifies every retained canonical representation and target rotation]].
It also retains a deterministic small-cell normalization census.

## Roadmap

Parameter completeness is proved. Existence of a lower-rank target is
still the [[research/g0_cycles/nonaffine_words/residue_transducer/_index|uniform ordinary supplier gap]];
enlarging p,q or the radius alone supplies no new existence principle.
