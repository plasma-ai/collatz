---
name: theory/g0_cycles/L2791_integer_residue_transport
desc: "Integer defects give literal same-count targets, an admitted inverse, and exact prime-power denominator cancellation."
tags: []
sources: []
id: L2791
statement: |
  Let m>=3 be odd, d be nonzero odd, and w=(e_j) be a positive exponent
  word of length K and total A with a positive literal rational cycle X
  for 2^e_j X_(j+1)=m X_j+d. Write S_j for its extended prefixes,
  h_j=K S_j-Aj, P_j=2^floor((h_j-min h)/K),
  a_j=2^e_j P_j/P_(j+1), and Q_j=P_j X_j. Choose positive odd p,
  q=2^s with s>=1, and cyclic integer r_j congruent to p Q_j modulo q.
  Suppose P'_j=(p d P_j+m r_j-a_j r_(j+1))/(q d) are positive
  integer powers of two and a_j P'_(j+1)/P'_j=2^f_j with f_j>=1.
  If Y_j=(p Q_j-r_j)/(q P'_j)>0, then Y is a literal target of counts
  (K,A) with the same m,d, common reduced denominator b/gcd(b,p), where
  b is the common reduced denominator of X. The inverse on these
  decorations is X_j=(q P'_j Y_j+r_j)/(p P_j). In particular an integer
  source gives an entire odd integer target. For m=3,d=1 and a primitive
  nontrivial ordinary source, a target of smaller actual primitive period,
  or of the same period and smaller maximum, is nontrivial and decreases
  the original lexicographic rank (primitive odd period, maximum).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# theory/g0_cycles/L2791_integer_residue_transport

[[theory/g0_cycles/_index|..]]

***

## Proof

All suffixes are cyclic; extend S by S_(j+K)=S_j+A. Since
h_(j+1)-h_j=K e_j-A, each a_j is either 2^floor(A/K) or
2^ceil(A/K). In particular it is an integer power of two at least two.
The source equation becomes a_j Q_(j+1)-m Q_j=d P_j. Put
V_j=(p Q_j-r_j)/q. The definition of P' gives exactly

\[
 a_j V_{j+1}-mV_j=dP'_j,
 \qquad 2^{f_j}Y_{j+1}=mY_j+d.
\]

The product of the clock ratios telescopes, so sum f_j=A. The closing
row is one of the assumed cyclic rows, not an inferred symbolic seam.
Closed composition gives Y_j=d C_(f rotated to j)/(2^A-m^K), whose
denominator is odd. The congruence defining r removes the dyadic
denominator from V; dividing by P' can introduce only powers of two.
These powers therefore cancel in the closed target. If X is integral,
this already proves that every Y_j is an integer. The literal equation
then forces Y_j odd because m and d are odd and f_j>=1, so all displayed
valuations are exact.

More generally b divides |2^A-m^K|, and hence is coprime to 2m. Every
source phase has denominator exactly b: a prime dividing b cannot
cancel in mX+d, and division by two is a unit at that prime. Write
X_j=n_j/b in lowest terms. The numerator of Y_j over denominator
b q P'_j is p P_j n_j-b r_j. At each odd prime dividing b this cancels
exactly min(v_p(b),v_p(p)) copies; P_j and n_j are units there. No
other odd prime enters, and closure removes all powers of two. Thus
the target denominator is exactly b/gcd(b,p), including prime powers.
With D=|2^A-m^K| this is equivalently

\[
 \gcd(D,d C_f)=\gcd(D,d C_w)\gcd(b,p).
\]

Solving the forward row gives the displayed inverse. It recovers this
admitted source, its anchor and word. For p>1 it makes no assertion
about the integrality of an arbitrary target with arbitrary decorations.

For an ordinary nontrivial source every X_j>1. Multiplying its literal
edges gives 2^A=product_j(3+1/X_j)<4^K. Thus A<2K. A target with these
counts cannot be a repetition of the trivial odd word (2). Its actual
primitive period divides K. The stated rank conditions now imply strict
descent without treating a repeated presentation as a smaller source.

## Scope and verification

**Standing.** Author-recorded proof, tier 0. No uniform existence of an
admitted state walk is asserted. The hypotheses explicitly enforce
positivity, forcing and closure for one whole orbit. They do not exclude
the minus, multiplier-five, negative-unit or changed-forcing controls.

The [[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|exact evidence replays forward, inverse, conductor and valuation rows]],
including cancellation of 186793 and a separate primitive-period change
from fifteen to five. That rational construction is outside
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392's bounded dyadic two-phase class]].

## Roadmap

The consumer is complete at author standing.
[[theory/g0_cycles/L2792_canonical_residue_parameters/_index|L2792 bounds all same-count parameters]],
while [[research/g0_cycles/nonaffine_words/residue_transducer/_index|the ordinary source coverage argument remains open]].
