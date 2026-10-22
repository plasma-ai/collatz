---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/repeated_factor_selector
title: A repeated cyclic factor selects from the whole conductor
desc: |
  Two occurrences of one actual exponent factor give a nonzero integer
  divisible by the original whole gcd, with exact local valuation
  subtraction. A factor of length at least two fifths of the word
  gives a qualified uniform exclusion, without a whole-word run
  decomposition or a contracting partition.
tags: []
sources: []
created: 2026-10-20T22:51:34Z
updated: 2026-10-20T22:51:34Z
---

# A repeated cyclic factor selects from the whole conductor

**Standing.** Author-recorded arguments by Plasma AI. The divisor
identity and its size bound are elementary. The uniform cycle exclusion
uses the qualified L328 width input and the separately qualified
published all-cycle period floor. No statement here extracts a long
repeated factor from every word in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|original
integral complement]].

## An exact integer from two occurrences

For a positive exponent word \(V=(v_0,\ldots,v_{r-1})\), use
the original numerator
\(\rho(V)=\sum_{h=0}^{r-1}3^{r-1-h}2^{\sum_{t<h}v_t}\).
Let \(w=(e_0,\ldots,e_{K-1})\) be a primitive positive exponent
word, with \(K\ge2\), \(A=\sum e_i\), and

\[
 \Delta=2^A-3^K,\quad D=|\Delta|,\quad
 \rho_i=\rho(e_i,e_{i+1},\ldots,e_{i+K-1}),\quad
 g=\gcd(D,\rho_0).
\]

Indices on the word and the rotated numerators are cyclic. Suppose
the same factor \(R\), of length \(1\le n<K\) and sum \(b\),
occurs at two distinct positions \(i,j\). Overlapping occurrences
are allowed. Then

\[
 \boxed{
 T=\frac{\rho_i-\rho_j}{2^{b+1}}
   =\frac{\rho_{i+n}-\rho_{j+n}}{2\,3^n}
   \ \in\mathbb Z\setminus\{0\},\qquad g\mid T.}       \tag{1}
\]

To prove the divisions, the common factor gives two exact identities

\[
 2^b\rho_{i+n}=3^n\rho_i+\Delta\rho(R),\qquad
 2^b\rho_{j+n}=3^n\rho_j+\Delta\rho(R).
\]

Every rotated numerator is odd. Subtraction therefore proves that
\(2^{b+1}\mid\rho_i-\rho_j\) and
\(2\,3^n\mid\rho_{i+n}-\rho_{j+n}\), and that the quotients
agree. Also \(g\) is prime to 6 and divides every \(\rho_i\), by
the rotation identity. Thus the cancellation loses no component of
the **original** gcd.

For nonvanishing, the rational states \(x_i=\rho_i/\Delta\)
are odd in \(\mathbb Q_2\) and obey
\(2^{e_i}x_{i+1}=3x_i+1\). Consequently the state recovers its
next exponent as \(v_2(3x_i+1)\). Two equal states have the same
entire future itinerary. Equality \(\rho_i=\rho_j\) at distinct
positions would make \(w\) periodic with a proper period, contrary
to primitivity. This proof works for either sign of \(\Delta\).

Both expressions in (1) matter. One follows the common factor
forwards, the other backwards; no rescaling of the rational states
or their denominator is made. In particular,
\(q=D/g\) remains their common reduced denominator.

## Exact prime-power selection, including a nonunit multiplier

Put \(s=j-i\pmod K\), with \(1\le s<K\), and let \(P\)
be the intervening factor from \(i\) to \(j\), of sum \(c\).
The rotation identity, combined with (1), is

\[
 F\rho_i=2^{c+b+1}T+\Delta\rho(P),\qquad F=2^c-3^s.    \tag{2}
\]

For a prime \(p\mid D\), write
\(e=v_p(D)\), \(t=v_p(T)\), and \(f=v_p(F)\). If
\(t<e\), then the two terms on the right have different
valuations, so

\[
             \boxed{v_p(\rho_0)=t-f<e.}                 \tag{3}
\]

The identity itself gives \(t\ge f\). Rotation transports this
valuation from \(\rho_i\) to \(\rho_0\), because it is below
\(e\) and all endpoint multipliers are units at \(p\).
The selected original divisor is \(p^{t-f+1}\). Orders of 2, 3,
and any block ratios must be taken modulo this divisor or the
specified full power \(p^e\); a shorter cell supplies no order
relation in the completed quotient without an additional check.

No assertion follows from (3) when \(t\ge e\). All other
components are retained in

\[
                g\mid\gcd(D,T),\qquad g\le |T|.         \tag{4}
\]

If \(0<|T|<D\), some prime has \(t<e\), so (3) supplies a
selection. This is constructive after factoring any deficient
component of \(D\), or an existence theorem without that
factorization. It is sensitive to the actual word.

For the same-cell controls \((K,A)=(17,27)\), take
\(U=(1,1,1,1,4)\) and the words \(UUV\), with

\[
 V=(1,1,1,1,1,1,5)\quad\hbox{or}\quad
 V=(1,1,1,1,1,4,2).
\]

Use the two occurrences of \(U\). The conductor is
\(D=5077565=5\cdot71\cdot14303\), and respectively

\[
 (\rho_0,T,g)=(365205667,28048,1),\qquad
 (\rho_0,T,g)=(394565795,30960,5).
\]

The first selects 5. The second saturates 5 and selects 71.
Both selected numerator valuations are zero and conductor
valuations one. For \((2,3,2^c/3^s,2^b/3^n)\), the orders
are \((4,4,4,4)\) modulo 5 and \((35,35,35,35)\) modulo 71.

A genuine nonunit lifting control uses
\(U=(1,2,2)\), \(V=(2,1,2)\), and \(w=U^5V^{20}\).
For the first two occurrences of \(U\),

\[
 (K,A)=(75,125),\qquad
 (v_5(D),v_5(T),v_5(F),v_5(\rho_0))=(3,2,1,1).
\]

The selected divisor is 25. The orders of the four quantities
above are \((20,20,5,5)\) modulo 25 and
\((100,100,25,25)\) modulo 125. Treating \(F=5\) as a unit
would give the wrong numerator valuation.

## A size bound independent of the arrangement outside the factor

For every positive composition of \(A\) into \(K\) parts,
the numerator lies between

\[
 m_{K,A}=3^K-2^K,\qquad
 M_{K,A}=3^{K-1}+2^{A-K+1}(3^{K-1}-2^{K-1}).
\]

Indeed, every internal prefix lies between \(j\) and
\(A-K+j\). The two extreme compositions attain all these
bounds simultaneously. Hence

\[
 M_{K,A}-m_{K,A}
       =2(2^{A-K}-1)(3^{K-1}-2^{K-1}).
\]

Applying the same range bound to both differences in (1) gives

\[
 \boxed{
 g\le |T|\le
 \frac{(2^{A-K}-1)(3^{K-1}-2^{K-1})}
      {\max\{2^b,3^n\}}.}                              \tag{5}
\]

The factor's position, separation, overlap, and the signs of
individual block conductors are unrestricted. This is a bound on
the whole gcd, not just a torsion component.

In particular, if \(n\ge2K/5\), then

\[
 g<2^{A-K}3^{K-1-n}<2^{A-K/25}.                         \tag{6}
\]

The last inequality uses \(3^5<2^8\). Its constant is a
convenient sufficient margin, not an optimal repetition threshold.

**Qualified cycle consequence.** No nontrivial primitive positive
integral word can have two equal cyclic factors of length at least
\(2K/5\), on the following source inputs. The
[[theory/g1_tower/L328_rhin87_effective_measure/_index|qualified
L328 measure]] and its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width
derivation]] give

\[
 \log_2\Delta>A-10-14\log_2K.
\]

For \(K\ge8192\), this contradicts \(g=\Delta\) and (6):
\(K/25-10-14\log_2K\) is \(3392/25\) at 8192 and has
positive derivative there and above, using \(\log2>1/2\).
The separately qualified
[[../library/hercher_2023_no_mcycles_91/_index|published all-cycle
odd-period floor]], Corollary 24, Table 1, final row, excludes
the remaining actual cycles with \(K<8192\). The consumed JIS
row is \(K>7.20\cdot10^{10}\); its cited source proof and
computation remain unverified here. The JIS and held arXiv versions
have different Definition 4 constants, as the card records. No
stronger verification floor is used. Without that period-floor
input the finite range remains an obligation.

L328 is tier 1 for its recorded derivation and retains Rhin's
published-proof and computation qualification. Neither this
argument nor its finite evidence re-verifies those source inputs.

The [two long literal runs](long_two_runs.md) with both repetition
counts at least six satisfy this new structural condition: one
run occupies at least \(K/2\) letters, and contains a repeated
factor occupying at least five sixths of that run. The resulting
factor has length at least \(5K/12>2K/5\). More general words
also qualify; no two-run decomposition is required. For example,
\(R(1)R(3)\), with \(R=(1,2,1,2,2)\), has

\[
 (K,A)=(12,20),\quad D=517135,\quad
 \rho_0=1505333,\quad T=-3639,\quad g=1.
\]

Its two occurrences of \(R\) give an immediate strict mismatch.

## Controls and the remaining extraction

The original \((6,10)\) control \((1,1,1,2,1,4)\) has
\(T=-65\) from its two occurrences of \((1,1)\).
It retains \(g=5\) and selects 59 from the full conductor 295.
The attained twin \((1,1,1,2,1,1,4)\) gives
\(\Delta=-139\), \(\rho_0=2363\), \(T=-417\), and
\(g=139\). The strict size and valuation tests correctly fail.
On a nonprimitive word, equal states can give \(T=0\), so
primitivity cannot be removed from the nonvanishing argument.

The [mixed expansion analysis](mixed_return_capacity.md) gives
a second use of (1): a controlled real expansion permits a much
shorter, logarithmic-length repeated factor. It also records why
the first contracting-return construction can collapse to the
whole word, and why growth control alone cannot force the needed
repetition. A general original-integrality extractor remains open.

The [exact evidence](evidence/_index.md) checks the formulas,
complete small composition domains, the retained original factors,
nonunit valuation subtraction, selected-power orders, and the sign
and zero controls. Finite corroboration is not the proof of the
uniform assertions above.
