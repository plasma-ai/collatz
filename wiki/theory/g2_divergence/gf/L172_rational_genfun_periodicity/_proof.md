---
name: theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof
desc: |
  Proof of L172 (Lemma A + C1-C3): Fatou's normalization gives an integer
  linear recurrence, mod-2 pigeonhole makes the parity word
  eventually periodic, the period-composite affine return map has
  e >= 1 halvings, and the 2-adic valuation escape pins the
  subsequence to the fixed point; assembly by determinism. With the
  expanding-cycle realization table, the Bell-Lagarias sec.-7
  instantiation, and an independent Skolem-Mahler-Lech spine.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof

***

## Setting

Fix an odd integer a >= 3, an odd integer k, and sigma in {0, 1}.
The parity-driven affine map U on Z is U(x) = (a x + k) / 2^sigma
for x odd and U(x) = x / 2 for x even. Oddness of a and k makes
a x + k even for odd x, so U maps Z to Z. sigma = 0 is the
unshortened normalization (at a = 3, k = 1 this is the Collatz map
C); sigma = 1 is the shortened normalization (T). For n in Z write
a_m = U^m(n) and F_n(z) = sum_{m>=0} a_m z^m.

**Step 0 (radius; the two readings of "rational" coincide).** One
step multiplies |x| by at most a + |k| (odd case, already before the
halving) or 1/2 (even case), so |a_m| <= (a + |k|)^m |n| + m-fold
accumulated |k|-terms, and in particular |a_m| grows at most
exponentially: F_n has positive radius of convergence. "F_n
rational" may therefore be read analytically (F_n agrees on a
neighborhood of 0 with a rational function) or formally (Q F_n = P
as an identity of formal integer power series for polynomials P, Q
with Q != 0); for a series of positive radius the readings coincide.

## Proof of Lemma A

**Step 1 (Fatou 1906).** A power series with integer coefficients
that is a rational function equals P(z)/Q(z) with P, Q in Z[z]
coprime and Q(0) = 1. [Published result:
[[../library/fatou_1906_series_trigonometriques/integer_coefficients_lemma|P. Fatou,
Series trigonometriques et series de Taylor, Acta Math. 30 (1906),
pp. 369-370]], where the normalization is an unnumbered step of the
determination of the rational series with integer coefficients and
radius one; its congruence argument does not use the radius, and the
general form is a reading of that argument. Modern references state it
generally: Everest-van der Poorten-Shparlinski-Ward, Recurrence
Sequences, AMS 2003, or van der Poorten 1989. Cited, not re-derived.]

**Step 2 (integer linear recurrence, leading coefficient 1).** Write
Q(z) = 1 + q_1 z + ... + q_d z^d (q_i in Z, d >= 0) and N = deg P.
Comparing coefficients in Q F_n = P: for every m > max(N, d),

    a_m = -(q_1 a_{m-1} + q_2 a_{m-2} + ... + q_d a_{m-d}).

If d = 0 then F_n is a polynomial, so a_m = 0 eventually; 0 is a
fixed point of U (0 is even and U(0) = 0), so the orbit is
eventually periodic and we are done. Assume d >= 1 below.

**Step 3 (the parity word is eventually periodic).** Reduce Step 2
mod 2: for m > max(N, d) the state vector
s_m = (a_{m-d+1} mod 2, ..., a_m mod 2) in F_2^d evolves by a fixed
linear (companion) map F_2^d -> F_2^d -- deterministic, on a finite
set of at most 2^d states. By pigeonhole some state recurs, and
determinism then cycles the state sequence from its first recurrence
on. Hence there are K > max(N, d) and P >= 1 with

    a_{m+P} = a_m  (mod 2)   for all m >= K:

the parity word w_m = a_m mod 2 is eventually periodic with onset K
and (a) period P. [Only eventual periodicity is claimed: the
companion map need not be invertible mod 2, so the state sequence
need not be purely periodic from the start; K is chosen past the
transient.]

**Step 4 (single affine return map; e >= 1; q != 1; x* is
2-adically integral).** For m >= K the branch of U applied at time m
is determined by w_m, and the word segment (w_m, ..., w_{m+P-1}) is
the same for every m in K + P Z. So the P-step composite from time K
is one affine map applied repeatedly: setting b_j = a_{K+jP},

    b_{j+1} = psi(b_j),   psi(x) = (a^o x + c) / 2^e,

where o is the number of odd steps in the segment, c is an integer
(composing (A_1 x + B_1)/2^{E_1} then (A_2 x + B_2)/2^{E_2} gives
(A_2 A_1 x + A_2 B_1 + 2^{E_1} B_2)/2^{E_1+E_2}, so integrality of
the additive part is preserved by induction), and e counts halvings:
an odd step contributes sigma and an even step contributes 1, so
e = sigma o + (P - o).

*Claim: e >= 1 in every case.* If sigma = 1, every step contributes
1, so e = P >= 1. If sigma = 0 and o < P, some step is even and
e = P - o >= 1. If sigma = 0 and o = P, the word is 1 on a full
period, so w_m = w_{m+1} = 1 for some m >= K; but under sigma = 0 an
odd value a_m maps to a a_m + k, which is even (odd times odd plus
odd), so w_m = 1 forces w_{m+1} = 0 -- contradiction. [This uniform
e >= 1 replaces any o = 0 / e = 0 case split and makes the next
consequences one-liners.]

Consequences of e >= 1: the multiplier q := a^o / 2^e has odd
numerator and even denominator in lowest terms (a is odd), so
**q != 1** and v_2(q) = -e <= -1; the fixed-point denominator
2^e - a^o is even minus odd, hence **odd**, so

    x* := c / (2^e - a^o)

is a rational number with odd denominator: x* lies in the local ring
Z_(2) (2-integrally: v_2(x*) >= 0). Finally, psi(x) - x* =
q (x - x*), so by induction, for j >= 0,

    b_j - x* = q^j (b_0 - x*).          (*)

**Step 5 (the 2-adic valuation escape: b_0 = x* is forced).**
Suppose b_0 != x*. Apply the 2-adic valuation v_2 (on Q^x) to (*):

    v_2(b_j - x*) = j v_2(q) + v_2(b_0 - x*)
                  = -e j + v_2(b_0 - x*) -> -infinity.

But b_j in Z and v_2(x*) >= 0 give b_j - x* in Z_(2), so
v_2(b_j - x*) >= 0 for every j with b_j != x* -- contradiction for j
large. Hence b_0 = x*, and then b_j = x* for all j by (*); in
particular x* is an integer. [Everything happens in Q; no 2-adic
completion is needed. Note the argument is blind to whether q < 1 or
q > 1: v_2(q) = -e <= -1 holds in every branch. The classical
real-contraction argument for q < 1 -- |b_j - x*| = q^j |b_0 - x*|
-> 0 forces the integer sequence (b_j) to be eventually constant --
is subsumed; see the realization remark below for why the q-split
retains expository value.]

**Step 6 (assembly, and the preperiod bound).** By Step 5,
a_K = b_0 = x* = b_1 = a_{K+P}. U is deterministic, so equal values
have equal futures: by induction a_{m+P} = a_m for all m >= K. The
orbit is eventually periodic (minimal period dividing P). **QED
Lemma A.**

*Corollary (onset sharpening; by-product of Step 5).* Once the
parity word is periodic, the orbit already is: if
a_{m+P} = a_m (mod 2) for all m >= K, then a_{m+P} = a_m outright
for all m >= K. So the orbit's preperiod is at most the parity
word's periodicity onset, and (combining with the trivial converse
-- a periodic orbit has a periodic word, onset for onset and period
for period) the eventual minimal period of the word EQUALS the
eventual minimal period of the orbit, and the minimal onsets agree.
Eventual word-periodicity cannot precede eventual
orbit-periodicity.

## Realization remark: the contraction/expansion split

The escape in Step 5 is branch-free, but the classical split on the
real size of q locates real orbits, so it is kept as a remark. Write
q = a^o / 2^e for the terminal cycle's return map.

- q < 1 (contracting cycle, 2^e > a^o): realized by the trivial
  3x+1 cycle 1 -> 4 -> 2 -> 1 (C-norm: P = 3, o = 1, e = 2,
  q = 3/4, x* = 1).
- q > 1 (expanding cycle, 2^e < a^o): REALIZED -- a naive "q > 1
  always escapes" claim is false, and this branch is load-bearing
  for k = -1 and for negative seeds at k = +1. Machine-certified
  data (`evidence/main.py`, exact rational arithmetic; C-norm,
  sigma = 0):

| cycle (a=3, k=-1) | period | o, e | q = 3^o/2^e | x* |
|---|---|---|---|---|
| 1 -> 2 -> 1 | 2 | 1, 1 | 3/2 > 1 | 1 |
| 5 -> 14 -> 7 -> 20 -> 10 -> 5 | 5 | 2, 3 | 9/8 > 1 | 5 |
| 17 -> 50 -> 25 -> 74 -> 37 -> ... -> 68 -> 34 -> 17 | 18 | 7, 11 | 2187/2048 > 1 | 17 |
| (a=3, k=+1) 1 -> 4 -> 2 -> 1 | 3 | 1, 2 | 3/4 < 1 | 1 |

(The 17-row elides the full period-18 member list 17, 50, 25, 74,
37, 110, 55, 164, 82, 41, 122, 61, 182, 91, 272, 136, 68, 34; the
evidence harness certifies the member list, the word data
(o, e) = (7, 11), q = 2187/2048, and x* = 17 exactly, along with the
k = +1 negative-seed mirrors -1, -5, -17, whose cycles are the
sign-flipped images of these.)

Every orbit whose terminal cycle has q > 1 is an expanding-cycle
orbit: 2^e < a^o along the cycle word. For a = 3 the
expanding/contracting classification of the terminal cycle is
exactly the sign of 2^e - 3^o -- the same integer-power separator
that governs cycle arithmetic throughout the corpus. Within the
KNOWN 3x+-1 cycle inventory on positive integers the expanding
cycles are exactly the three 3n-1 cycles above (the trivial 3n+1
cycle is contracting); completeness of that inventory is open and
neither claimed nor used -- the lemma needs only the witnesses.

## Dichotomy of fates, C1, and C2

**Dichotomy.** If (a_m) is not eventually periodic it revisits no
value (a revisited value gives a cycle), so no infinite subsequence
is bounded (a bounded one repeats a value by pigeonhole); hence
|a_m| -> infinity. Divergence is the only alternative to eventual
periodicity.

**C1, easy half.** An eventually periodic orbit with preperiod s and
minimal period p has

    F_n(z) = sum_{m<s} a_m z^m +
             z^s (a_s + a_{s+1} z + ... + a_{s+p-1} z^{p-1}) / (1 - z^p),

rational with poles among the p-th roots of unity, each simple: at
any root zeta of 1 - z^p the pole order is at most the multiplicity
of zeta as a zero of 1 - z^p, which is 1 (the p-th roots of unity
are distinct). Rational-with-simple-poles-at-roots-of-unity trivially
implies rational; rational implies eventually periodic by Lemma A.
The three conditions of C1 are equivalent. **QED C1.**

**C2.** A divergent orbit is not eventually periodic, so by Lemma A
its F_n is not rational. **QED C2.**

## C3: the Bell-Lagarias section-7 resolution

Bell-Lagarias, "3x+1 inverse orbit generating functions almost always have
natural boundaries", Acta Arithmetica 170 (2015), no. 2, 101-120
(arXiv:1408.6884; carded in the
library), Section 7 "Concluding remarks", discussing the forward orbit
generating functions h_{k,n}(w) = sum_{m>=0} T_k^m(n) w^m (their (7.2), which
Berg and Meinardus introduced for k = 1; T-norm; the open problem is posed for
given T_k, k = +-1 mod 6):

> "These power series have integer coefficients, but their radii of
> convergence are not known in general. For given T_k and starting
> value n >= 1, if the forward orbit of n is eventually periodic
> then the power series for h_{k,n}(w) will converge on {|w| < 1}
> and h_{k,m}(w) [sic] will be a rational function of w. In particular if
> the 3x+1 Conjecture is true, then all h_{1,n}(w) will be rational
> functions. In the remaining case that the forward orbit O_k^+(n)
> is a divergent trajectory, Berg and Meinardus only assert that the
> radius of the disk on which the series converges must be at least
> 2/3. One might expect that h_{k,n}(w) will not be a rational
> function of w in this case, but justifying this expectation is an
> open problem."

Lemma A at sigma = 1, a = 3, k = +-1 (the mod-6 unit values of k are
odd, so in scope) gives exactly the missing implication: h_{k,n}
rational => orbit eventually periodic; contrapositive: divergent
trajectory => h_{k,n} not rational. Combined with the easy half
quoted above, rationality of h_{k,n} is *equivalent* to eventual
periodicity. **QED C3.** The same holds for the unshortened
normalization (sigma = 0), and the two normalizations transfer to
each other anyway: the C-orbit and T-orbit of n enter a cycle
together (T is C with the halvings fused; entering a cycle is a
property of the underlying orbit set).

## Remark: an independent second proof (Skolem-Mahler-Lech spine)

Lemma A has a second proof with an entirely different front half.
Suppose F_n is rational, F_n = P/Q with Q(0) != 0 (no Fatou
normalization needed here). Then (a_m) satisfies a linear recurrence
with constant rational coefficients (C-finite), and so does the
stream u_m := 2 a_{m+1} - a_m. The stream vanishes exactly at the
even steps: if a_m is even then a_{m+1} = a_m / 2 and u_m = 0; if
a_m is odd then under sigma = 1, u_m = (a - 1) a_m + k is odd (even
plus odd), and under sigma = 0, u_m = (2a - 1) a_m + 2k is odd (odd
times odd plus even) -- nonzero either way. By the classical
Skolem-Mahler-Lech theorem (char 0), the zero set of a C-finite
sequence is a finite set together with finitely many full arithmetic
progressions; so the even-step set is eventually periodic as a
subset of N, i.e. the parity word is eventually periodic -- the
conclusion of Step 3 -- and Steps 4-6 finish as before. SML replaces
Fatou + the companion-matrix pigeonhole; the back half is shared.
This spine is recorded as an independent cross-check of the front
half, not as the canonical proof (SML is a deeper citation than
Fatou).

## Attribution and prior art

- The object F_n / h_{k,n} is **Berg-Meinardus's** at k = 1: [[../library/berg_meinardus_1994_functional_equations/_index|L. Berg and G.
  Meinardus, "Functional equations connected with the Collatz
  problem", Results in Mathematics 25 (1994), 1-12 (card claims checked)]],
  introduced the
  forward orbit generating functions (T-norm), the m-th-iterate
  generating functions, the bivariate F(z, w), and the functional
  equations; see also Berg-Meinardus, Rostock. Math. Kolloq. 48
  (1995), 11-18. Bell-Lagarias write h_{k,n} for every T_k with
  k = +-1 (mod 6). This claim adds no new object; it is a
  statement ABOUT their object. The radius >= 2/3 assertion for
  divergent T-norm series quoted in the Bell-Lagarias passage is
  Berg-Meinardus's.
- Bell-Lagarias is published: Acta Arithmetica 170 (2015), no. 2,
  101-120; arXiv:1408.6884 [math.CV] (2014-08-28, single version).
- **Prior-art positioning.** The back half of the chain (Steps 4-6: eventually
  periodic parity word => integer orbit eventually periodic, via the affine
  return map and the 2-adic escape) is close in spirit to known arguments in the
  2-adic 3x+1 literature around Lagarias's periodicity conjecture (cf. Lagarias
  1985; Lagarias, Acta Arith. 56 (1990); Bernstein-Lagarias 1996; Wirsching, LNM
  1681). A citable prior statement of essentially the Steps-4-6 half, for the
  3x+1 function T (a = 3, k = 1, sigma = 1) on the rationals with odd
  denominator and so on the integers, is
  [[../library/lagarias_1990_rational_cycles/_index|Lagarias, Acta Arith. 56
  (1990) (card claims checked)]], Cor. 2.1b (p. 38), "Any divergent trajectory
  must have an aperiodic parity sequence", together with the p. 37 statement
  that "any trajectory is either eventually periodic or divergent" (the
  periodic-point formula, Theorem 2.1 there, going back to
  [[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Bohm-Sontacchi 1978 (card claims checked)]];
  corroborated by Bernstein-Lagarias 1996, pp. 2-3); both statements were read
  against the held scan, and the corollary's proof, which rests
  on the injectivity of the parity-sequence map proved in that paper's
  reference [10], was not verified. The (a, k, sigma)-uniform form of Steps 4-6
  is not stated there. The open door
  [[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior_art_positioning]]
  keeps the post-2015 resolution sweep. The content this page contributes is
  therefore the FRONT half -- rationality of F_n => the parity word is
  eventually periodic (Steps 1-3), the finite-state deduction applied to this
  series --
  plus the assembly with the published parity result; the first appearance of
  that application and priority for the assembled resolution are not
  established. Bell-Lagarias citing Lagarias 1990 and still calling the sec.-7
  problem open in 2015 shows what those authors put in print and leaves that
  priority unsettled. The lemma and its
  Bell-Lagarias consequence are unaffected by where the novelty line falls.
- **Novelty scan (dated evidence of novelty, never of
  correctness).** A five-probe literature scan (arXiv identity and
  venue check; a direct read of section 7 from the paper PDF; a
  citation sweep of arXiv:1408.6884; a Berg-Meinardus follow-up
  sweep, in which the two substantive post-2014 works found --
  Siegel, arXiv:2111.07882, since withdrawn by its author, and
  Efrem, arXiv:2510.06736 -- do not address forward-orbit
  rationality; and direct open-problem searches) located no
  resolution of the sec.-7 problem. Residual risk,
  stated honestly: citation-index gaps and non-indexed folklore can
  hide a resolution.

## Abel-sum convention (remark; no claim here uses it)

Where the reformulation "Collatz <=> Abel mean
lim_{x->1^-} (1-x) F_n(x) = 7/3 for all n >= 1" is cited alongside
this claim, the Abel mean is read in the extended range
[0, infinity]: for an eventually periodic orbit (1-x) F_n(x) tends
to the terminal cycle's mean (Abel summability of an eventually
periodic sequence); for a divergent positive orbit a_m -> +infinity
forces (1-x) F_n(x) -> +infinity. The biconditional is exact only
under this convention.

## Transport

Statement and proof are uniform in (a, k, sigma) and in the sign of
n. The transport identity F_n under 3x-1 = -F_{-n} under 3x+1
(coefficientwise, since the k = -1 orbit of n is the negation of the
k = +1 orbit of -n) maps the k = -1 statement to the k = +1
statement at negative seeds; both are directly covered anyway.
Lemma A holds verbatim for a = 5: the proof nowhere uses a = 3. This
is expected, and it is the fence: rationality <=> eventual
periodicity is universal across parity-driven affine systems, so
nothing on this page is a D2-exclusion or density-window-contraction
claim -- the divergence-half discrimination (where a = 3 versus
a = 5 must matter) lives strictly downstream.
