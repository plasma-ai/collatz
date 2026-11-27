---
name: theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_proof
desc: >-
  Defines the two necessary integer tests, verifies the counterexample's
  coverage, and gives two stronger certificates that reject it.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T11:23:17Z
---

# theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_proof

***

The argument and finite calculation are author-recorded. All positions
below are zero-based positions in the literal exponent word in
[the retained input](evidence/assets/fixture.json).

## Necessary tests on the same values

Suppose initially that the states are ordinary odd integers. If positions
share a length-L exponent context u, they occupy the same residue class
modulo M=2^(1+sum(u)). This follows by iterating the affine equations and
requiring the last state to be odd; the multiplier is odd and invertible
modulo M. Consequently every homogeneous combination of these states is
divisible by M. In particular every nonzero

\[
 V=y_a+y_b-y_c-y_d
\]

has |V|/M at least one. Repetitions among a,b,c,d are allowed. At a split
i of the same context, the combination is multiplied by
3^i/2^(sum(u[:i])). Its divisor becomes
2^(1+sum(u[i:])) times 3^i. The normalized absolute value is unchanged.
Thus testing the initial combination covers every transported split of
this same combination; transport is not an additional gain.

For rational states p_i/q in common reduced form with gcd(q,6)=1, define

\[
 Q_{23}(a,b)=
 \frac{|p_a-p_b|}{q\,2^{v_2(p_a-p_b)}3^{v_3(p_a-p_b)}}.
\]

When q=1, this is a positive integer. It therefore supplies another
necessary test, allowing coincidences of residues that need not come from
the same exponent context. Both tests preserve actual integer cycles.

## Construction and exhaustive finite clauses

For the retained word e of length K=306, put E=485, s_j=sum(e[:j]), and

\[
 q=2^E-3^K,\qquad
 p_0=\sum_{j=0}^{K-1}3^{K-1-j}2^{s_j},\qquad
 2^{e_i}p_{i+1}=3p_i+q.
\]

The checker verifies every exact division, closure, gcd(p_0,q)=1, oddness
and positivity p_i>q, and distinctness of all 306 numerators. Distinctness
proves primitivity. No choice of independently lifted incoming and outgoing
values occurs: y_i=p_i/q is the same value in both rows.

For each context length, partition positions by their complete contexts.
In each class, form all unordered pair sums, including repeated positions.
The smallest nonzero difference of pair sums is the smallest difference
between adjacent distinct members of their sorted list. This checks every
four-position combination without a quartic enumeration. Once all contexts
are distinct, longer contexts cannot give a nonzero combination. The checker
obtains

\[
 \frac{13}{10}<Q_4<\frac43,
 \qquad
 \frac75<\min_{a<b}Q_{23}(a,b)<\frac32,
\]

where Q_4 is the minimum over all common contexts and all nonzero four-value
combinations. The two-prime minimum is checked directly over every pair.

Writing Delta=max(y)-min(y), exact integer comparisons give
2 times 3^25 <= Delta < 2 times 3^26. For each position a, form all 27
vertices of the length-26 multiplicative walk

\[
 1,\quad \frac3{2^{e_a}},\quad
 \frac{3^2}{2^{e_a+e_{a+1}}},\quad\ldots.
\]

The minimum, over all 306 starts, of maximum vertex divided by minimum
vertex is exactly 81/16. It exceeds 21/10, so there is no confined context
at this length. These finite inequalities prove the claimed counterexample.

The bridge from sorted pair sums to exhaustive coverage is explicit above.
The checker also compares that algorithm to direct four-position
enumeration on each small integer control. Every check remains active under
Python optimization.

## Two tested repairs and an exact-zero obstruction

For this same rational example,

\[
 V_6=y_{256}+y_{259}+y_{250}-y_{252}-y_{257}-y_{261}
\]

satisfies 19/100 < |V_6|/2 < 1/5. It uses six distinct values and is nonzero.
It therefore excludes an odd-integer realization. Also let

\[
 V_4=y_{258}+y_{261}-y_{255}-y_{263}.
\]

Its numerator has exactly 2-adic valuation 2 and 3-adic valuation 8, and
0 < |V_4|/(4 times 3^8) < 1/200. This stronger test also rejects the
example. The original four-value test divided only by the divisor supplied
by a shared context; it did not use all extra valuations of this sum.

Discarding zero combinations is essential. The literal offset-five cycle
in the retained input has odd states

\[
 187,283,427,643,967,1453,1091,1639,2461,1847,2773,
 2081,781,587,883,1327,1993.
\]

Its exact rows use 3p+5. Dividing every state by five gives a primitive
positive rational unit-offset cycle, all of whose states exceed one.
Nevertheless 187+883=427+643=1070. Hence two distinct unordered pair sums
can coincide even with positivity, unit forcing, and an actual primitive
successor matching. This is a zero relation, not a nonintegrality certificate.

## The unrestricted module does not supply the missing estimate

For any finite set of at least two distinct rationals p_i/q, with
gcd(q,6)=1, the homogeneous integer combinations form (h/q) times the
integers, where h=gcd_i(p_i-p_0). Indeed, each combination
is an integer combination of those differences, and Bezout's identity gives
the converse. Thus the least nonzero absolute homogeneous combination is
h/q. If all powers of 2 and 3 may additionally be removed from its
numerator, the least normalized value is h_0/q, where h_0 is h with those
prime powers removed.

For this example h=2, checked exactly. More generally, for unit-offset rows
with reduced q coprime to six, the numerators have gcd one. They are all
congruent modulo h, and gcd(p_0,h)=1. Comparing two row exponents therefore
gives h dividing 2^e-2^f. If exponents 1 and 2 both occur, h divides two;
oddness makes h=2. In that class the unrestricted normalized test has minimum
1/q. Its success is exactly the condition q>1, which is the nonintegrality
still needing a uniform proof. This explains the limit of increasing the
combination size without a new structural estimate.

The two successful repairs are not refuted by the finite counterexample.
Nor do they prove a uniform supplier. The original whole-cycle exclusion
remains unresolved at that additional obligation.
