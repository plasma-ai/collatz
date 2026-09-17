---
name: theory/wall/foundations/L44_obstruction_stratification
desc: |
  L44 (obstruction stratification): sign dichotomy (a periodic
  point is negative iff its word is expanding iff D(w) > 0); germ
  closure within 5 letters; exponentially many negative periodic
  points, each with Z+-inhabited shadows at every depth; the exact
  discrepancy identity M(w) = 6^D(w); the marginal Sturmian stratum
  at level 1; the exact orbit identity x_p = 6^D_p (x_0 + S_p/3)
  and the two-regime theorem, with the regime-II bounded-above kill
  named open in-statement. Proved; map: C on Z_2.
tags: []
sources: []
id: L44
statement: |
  C is the charter map on Z_2 (the shared tools package fixes the
  definition); itineraries are the parity words of L30's conjugacy
  with the golden-mean shift (no factor 11). For a finite word w:
  k(w) = number of 1s, e(w) = number of 0s, p(w) = |w|;
  alpha := log2/log6 (irrational; 6^alpha = 2); the DISCREPANCY is
  D(w) := k(w) - alpha p(w); the MULTIPLIER is
  M(w) := 3^{k(w)}/2^{e(w)}; w is EXPANDING iff M(w) > 1. For an
  itinerary prefix of length p write k_p, D_p, M_p. A "window" is
  any factor of the itinerary. (i) SIGN DICHOTOMY: for every
  nonempty cyclically admissible golden-mean word w (ww has no 11)
  with k(w) >= 1 there is exactly one x in Z_2 with C-itinerary
  w^inf, namely the rational x_w = A_w/(2^{e(w)} - 3^{k(w)}) where
  A_w >= 1 is the integer making one w-pass the affine map
  F_w(x) = (3^{k} x + A_w)/2^{e}; and x_w < 0 iff 3^{k} > 2^{e} iff
  M(w) > 1 iff D(w) > 0 iff k(w)/p(w) > alpha. M(w) = 1 is
  impossible; purely periodic points of C with an odd step are
  exactly these x_w, negative for expanding words and positive for
  contracting ones (k = 0 gives the fixed point 0). (ii) GERM
  CLOSURE: every expanding golden-mean word w is an initial subword
  of w'^inf for some cyclically admissible expanding golden-mean w'
  with |w'| <= |w| + 5; hence every expanding finite window is the
  initial germ of the itinerary of a negative rational periodic
  point of period at most |w| + 5. (iii) INFINITENESS; ATLAS
  CAVEAT: for every m >= 1 there are at least binom(2m, m) distinct
  negative rational purely periodic points of period 5m (period =
  a period, not necessarily least; the point count is unaffected),
  growing exponentially; and every negative rational periodic point
  has, at every depth d >= 1, a nonempty residue class of POSITIVE
  integers whose itinerary agrees with w^inf for at least d steps
  (the depth-d cylinder is exactly one residue class mod 2^{E+1},
  E = zeros among the first d - 1 symbols). Integer orbits are
  therefore not distinguished from rational cycles at any finite
  germ depth: a finite obstruction atlas can exist only per bounded
  truncation, never absolutely. (iv) DISCREPANCY IDENTITY; MARGINAL
  STRATUM: M(w) = 6^{D(w)} for every word. The marginal stratum at
  level W is the set of infinite golden-mean itineraries all of
  whose windows w' have |D(w')| <= W. The Sturmian word s(alpha)
  (rotation coding: s_j = 1 iff floor((j+1) alpha) >
  floor(j alpha)) lies in the stratum at level 1, is aperiodic, and
  is automatically golden-mean; its orbit closure is minimal and
  contains no periodic point, so the stratum strictly exceeds the
  shadows of periodic points. Along any positive integer n whose
  itinerary agrees with a level-W marginal word to depth p:
  x_q >= 6^{-W} n for all q <= p (n/6 at W = 1), with no additive
  bookkeeping. (v) EXACT ORBIT IDENTITY; TWO-REGIME THEOREM: for
  any positive real x_0 following a golden-mean word for p steps,
  exactly x_p = 6^{D_p} (x_0 + S_p/3) with S_p := sum over odd
  steps j < p of 6^{-D_j}. Consequences: (A) LINEAR CEILING: if
  every window of the prefix has D <= W then
  x_p <= 6^W (x_0 + k_p/3) <= 6^W (x_0 + p/3); (B) LINEAR FLOOR:
  if in addition every window has D >= -W then
  x_p >= 6^{-W} (x_0 + k_p/3) with k_p >= alpha p - W;
  (C) REGIME TRICHOTOMY: for any infinite golden-mean itinerary
  exactly one of — REGIME I, window discrepancy unbounded above:
  the itinerary contains expanding windows of arbitrarily large
  discrepancy, i.e. (via (ii)) initial germs of negative periodic
  points at unbounded depth, and superlinear growth of a realizing
  orbit forces this regime; CRASH STRATUM, window discrepancy
  bounded above but unbounded below: a realizing orbit grows at
  most linearly, trailing-ones runs still obey
  (3/2)^{t-1} <= 6^W, and the downward excursions come from
  even-heavy stretches — deep even runs or long runs dense in
  v >= 2 — while v itself may stay bounded ((100)^inf has window D
  bounded above by 1 - alpha, prefix D -> -infinity, and v = 2
  identically; v unbounded forces window D unbounded below via the
  windows "1 0^v", not conversely); REGIME II, all-window
  |D| <= W < infinity: a realizing divergent orbit grows EXACTLY
  linearly, and the (v,t) alphabet is finite with exact bounds —
  every trailing-ones run has (3/2)^{t-1} <= 6^W and every
  valuation 2^{v+1} <= 6^{W+1}; at W = 1: t <= 5, v <= 4; at
  W = 2: t <= 9, v <= 6; window-interior t-runs obey the sharper
  closed-factor bound 2 * 3^t <= 6^W 2^t, giving t <= 2 at W = 1.
  (D) NAMED GAP (open; stated as a target, not a claim): prove
  that no divergent positive C-orbit has window discrepancy
  bounded above (the "bounded-above kill"; its balanced core,
  regime II proper, is the sharpest sub-target). No density-type
  hypothesis can close it: the level-1 marginal stratum satisfies
  every density constraint of L31 and attains L45's depth-2 bound
  with exact equality (the v = 1 limiting frequency along s(alpha)
  is log2(4/3)), so a kill must consume positivity/integrality.
  (vi) SIGN-BLINDNESS: (i)-(v) are invariant under the 3n-1 mirror
  (negation conjugacy, L45): the dichotomy swaps signs (expanding
  periodic points of 3n-1 are positive) and the regime split
  transfers verbatim; the +1-specific content enters only at
  (v)(D). This package is stratification, not wall consumption —
  it localizes the wall [map: C on Z_2]
status: proved
tier: 1
depends_on: [L30, L31, L45]
created: 2026-07-23T21:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/foundations/L44_obstruction_stratification

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L44_obstruction_stratification/_proof|_proof]]: Proof of L44 (obstruction stratification): (i) by the affine
algebra of one word-pass plus L30's conjugacy and the odd
denominator of the fixed point, (ii) by a five-letter suffix
construction, (iii) by block counting and cylinder arithmetic,
(iv) by the power identity and the telescoping rotation-coding
computation, (v) by induction for the identity and exact window
bookkeeping for the regimes and alphabet boxes, (vi) by negation
conjugacy.

[[theory/wall/foundations/L44_obstruction_stratification/evidence/_index|evidence/]]: Machine evidence for L44: the affine and orbit identities as
exact rationals, the sign dichotomy and germ closure exhaustively
over golden-mean words, the block-stratum count, the exact
Beatty-floor Sturmian generator with the all-window discrepancy
sweep and the v=1 frequency bracket at log2(4/3), the alphabet
boxes, the crash witness (100)^inf, cylinder tightness mod
2^(E+1), and the congruence-lifted shadow integer inside the
exact linear envelopes.

***

**Significance.** The stratification of everything that locally
defeats decrease. The sign dichotomy (i) identifies the obstruction
germs exactly — an expanding window is always the beginning of a
negative rational cycle's itinerary, never certifiably an integer's —
and germ closure (ii) makes the identification effective within five
letters. The infiniteness clause (iii) rules out the tempting finite
program: obstruction atlases exist only per truncation, because
negative cycles are exponentially numerous and each casts positive
integer shadows at every depth. The discrepancy identity (iv) is the
single lens: multiplier and letter-count bookkeeping are the same
number, M(w) = 6^{D(w)}. On top of it the two-regime theorem (v)
converts "no divergent orbit exists" into exactly two kill targets —
unbounded expanding-germ re-entry (regime I) and exactly-linear
additive-channel divergence over a finite (v,t) alphabet (regime II)
— and (v)(D) names the second as the open one, with the marginal
Sturmian stratum standing as the proof that no density hypothesis
will ever close it. The stratum attains
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]]'s depth-2 bound with
exact equality: that bound is tight, and the wall sits at
positivity/integrality, precisely located.

**Conventions.** C is the charter map; the shared `tools` package
fixes the definition (`collatz_c`). Itineraries, the golden-mean
shift, and the conjugacy are
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s; the density window
quoted in (v)(D) is
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]'s; the depth-2
forcing bound and the negation conjugacy are
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]]'s. alpha = log2/log6
throughout; every discrepancy comparison in the proofs is carried as
an exact inequality between integer powers (D(w) < 1 iff
3^{k} < 6 * 2^{e-1} and so on), never floating point. The Sturmian
facts used with load are derived on-page from the rotation coding
(the telescoping window-discrepancy computation); the classical
minimality of Sturmian orbit closures is cited only for the
non-load-bearing remark that the stratum exceeds periodic shadows.

**Scope.** Everything here concerns divergence structure; cycles are
untouched. The named gap (v)(D) is stated as a target inside the
claim so that its boundary is part of the record: what is PROVED is
the trichotomy and the exact envelopes; what is OPEN is that the
bounded-above regimes are uninhabited by divergent positive orbits.
The sign-blindness clause (vi) is the honesty marker: since every
structural statement survives the 3n-1 mirror, nothing in (i)-(v)
can by itself exclude divergence — the exclusion must consume the
sign of the +1 against positivity, and (v)(D) is where.

**Area frame.** [[theory/wall/_index|The wall chapter carries this claim on
its shift-side face at the instance-supported grade, and reads it
as a localization of the wall rather than a brick: the
sign-blindness clause (vi) proves that nothing in (i)-(v) can by
itself exclude divergence, so the +1 consumption the chapter
demands is pinned to exactly one named place, the (v)(D)
bounded-above kill]].

**Standing.** Proved (see
[[theory/wall/foundations/L44_obstruction_stratification/_proof|_proof]]); depends on
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (conjugacy: uniqueness
in (i), cylinders in (iii)),
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]] (density
window, quoted in the (v)(D) tightness observation), and
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]] ((v,t) dictionary and
negation conjugacy; the depth-2 bound attained by the marginal stratum). One
door stands open:
[[research/wall/foundations/obstruction_stratification_l44/doors/regime_ii_kill/_index|regime_ii_kill]],
the (v)(D) bounded-above kill. Machine evidence green in quick and full modes:
the affine-pass and orbit identities as exact rationals, the sign dichotomy and
realization exhaustively over cyclically admissible words, germ closure
exhaustively over expanding words, the block-stratum count against binom(2m, m),
the exact Beatty-floor Sturmian generator with the all-window discrepancy sweep
and the t <= 2 interior box, the v = 1 frequency bracket at log2(4/3), the
alphabet-box boundaries at W = 1, 2, the crash witness (100)^inf, cylinder
tightness mod 2^{E+1}, and the congruence-lifted shadow integer following
s(alpha) inside the exact linear envelopes. Holding at tier 1: an independent
fresh-context refutation review re-derived (i)-(vi) by hand — the per-term
affine coefficients, the odd-denominator/Z_2 uniqueness, the suffix multipliers
M/2, 3M/4, 9M/8 with suffix-code block distinctness, the cylinder modulus
2^{E+1}, the Sturmian telescope with both induction steps, the alphabet boxes,
the stratum frequency f = 3 - 1/alpha = log2(4/3), and the -5/+5 mirror pair —
re-ran the evidence green with the realization checked by running C on the
rational and two planted mutants (an inverted sign, truncated germ suffixes)
both caught, and pressed three attack legs without refutation: an exhaustive
realization hunt through word length 16 finding zero misrealizations or sign
contradictions; a germ atlas certifying the all-suffix closure horizon (worst
closure exactly 5, so the statement's bound is attained), a block-atlas
collision hunt through m = 5, positive-integer shadows at every depth, and the
(100)^inf sup-window value D = 1 - alpha; and an original integer-cycle
inventory in which the integer-valued realizations through period 18 recover
exactly the four known integer C-cycles ({1, 4, 2}, {-1, -2}, the -5 five-cycle,
the -17 period-18 cycle) with nothing missing or extra, while all 15037
non-integer periodic points are denominator-stable (coprime to 6) over a full
period — rational cycles are permanently non-integer. The layering with
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]] is acyclic from both
ends: this proof consumes L45 only at the (v)(D) tightness target (the constant
re-derived on-page), the negation-conjugacy definition, and the (v,t)
dictionary, while L45's proof consumes this claim nowhere. No record of that
verification (revision, scope, verdict) is retained in this repository; the tier
rests on this card's assertion until a record is filed under `evidence/verify/`
or the tier is revised.

## Roadmap

- [x] Proved: the sign dichotomy, germ closure within five letters,
  infiniteness with the atlas caveat, the discrepancy identity
  M(w) = 6^{D(w)} with the marginal Sturmian stratum, and the
  two-regime theorem with exact envelopes and alphabet boxes.
- [x] Holding at tier 1 — a fresh-context review re-derived
  (i)-(vi) by hand, re-ran the evidence green with both planted
  mutants caught, and pressed three attack legs (including the
  integer-cycle inventory through period 18) without refutation.
- [x] Machine evidence green in quick and full modes.
- [ ]
  [[research/wall/foundations/obstruction_stratification_l44/doors/regime_ii_kill/_index|regime_ii_kill]]
  — the (v)(D) bounded-above kill, the divergence-boundary family's live target.

**Next:**

1. Press the regime_ii_kill door at its balanced core (regime II
   proper: all-window |D| <= W, exactly linear growth, finite (v,t)
   alphabet) with an argument that consumes positivity/integrality —
   the marginal Sturmian stratum proves density hypotheses can never
   close it.
2. Separately press the crash stratum (window D bounded above,
   unbounded below), whose downward excursions come from even-heavy
   stretches per the trichotomy's own description.

## Research

Approaches and exploratory work concerning L44 are collected in
[[research/wall/foundations/obstruction_stratification_l44/_index|its research collection]].
