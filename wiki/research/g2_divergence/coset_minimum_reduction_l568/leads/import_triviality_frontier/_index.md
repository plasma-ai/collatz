---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier
desc: |
  The triviality frontier for counting-shaped analytic imports at
  S-unit conductors.  On initial intervals the Riemann hypothesis for
  Dirichlet L-functions, a theorem, controls character sums far below
  Burgess range, yet an orthogonality barrier keeps per-character
  counts out of the deep regime at every recorded rung; Burgess's
  p_max^(1/4) display fails at mixed cells.  Carries the
  generic-demand refutation record (330 argmin exponents over 475
  Zone-II heads at (27,17)).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T17:30:00Z
updated: 2026-11-25T07:28:20Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/evidence/_index|evidence/]]: One two-leg exact driver plus a separate verifier for the frontier
map: the character-cell boundary engine at the recorded mixed cells
(primitive conductors 7153 and 1015513, corrected depth gaps
1.130890 and 1.537437 bits, 80/88 aggregate versus 88/88
structural deletion pair) and the (27,17) full-period demand census
(475 heads, 330 argmin exponents, one ladder-union hit); and the
row-3 table (index, deep cut, orthogonality and window barriers,
analytic onsets, Burgess gaps) at six rungs.

***

**Status: open.**  A frontier map on
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s ladder
serving import decisions: where each published counting-shaped body
becomes trivial against the deep regime of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]],
term-matched to actual published theorems at primitive conductors.
Every body here is non-anchored (character sums and equidistribution);
the anchored effective engines are out of scope by standing order.  The
repulsion-species frontier at prime-power conductors is a different
axis, recorded on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|prime_power_conductor_frontier]];
the cardinality/supply floors every selection functional pays are
canonical on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/_index|selection_independent_floors]].

**The object.**  The deep-head count per coset is a short character sum:
membership of `y a^{-1}` in `<2> mod f` is cut out by the
`I_f = [(Z/f)^* : <2> mod f]` characters trivial on the local subgroup,
so the count over the candidate interval expands into character cells
over the divisors of `D`.  An import is nontrivial exactly while some
published theorem controls those cells at the interval length the deep
regime dictates.

**The theorem-matched frontier.**  Each body matched to its published
statement, with its triviality onset on this ladder's conductors:

1. **Pólya–Vinogradov**: nontrivial only for intervals `>= D^{1/2+eps}`
   -- trivial past depth `v ~ (1/2) log2 D`.
2. **Burgess** (Proc. LMS (3) 12 (1962) 179–192; 13 (1963) 524–536), in
   the composite cube-free form of Iwaniec–Kowalski, Analytic Number
   Theory (AMS 2004), Thm 12.6: nontrivial for intervals `>= D^{1/4+eps}`.
   The recorded spine conductors are squarefree except `7^3 || D` at
   `(149,94)` -- cube-free, so the form applies.  Read at the full
   conductor: trivial past `v ~ (3/4) log2 D`, a gap of
   `~ (1/4) log2 D` to deep (36 bits at `(149,94)`).  The base rung
   `(19,12)` sits inside Burgess range at its witness depth -- which is
   why it feels tractable and is a trap: the regime that matters is
   `cut = O(index)`, where Burgess says nothing.
3. **The Riemann hypothesis for Dirichlet `L`-functions**, a theorem
   ([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
   Lean proof of the Riemann hypothesis for every Dirichlet
   L-function, which turns this row's GRH-conditional sources into
   theorems]]), through Lamzouri–Li–Soundararajan and
   Granville–Soundararajan, on initial intervals `[1, y]` only, in three
   parts: an existence onset `(ln D + B(D))^2` for a prime outside
   `<2>`, which controls no count; per-character cancellation far below
   Burgess range in the asymptotic sense, which, inserted character by
   character, reaches a coset count only from about `y = (h-1)^2` on;
   and a fill-in ceiling on the least prime of every coset.  Each part
   that applies lies above the deep cut at every recorded rung -- at
   `(149,94)` the onset is 9722, `(h-1)^2` is 3682561 and the ceiling
   about `3.80e10`, against a deep cut of 1223.  Statements, sources and the rung table
   are below the list.
4. **Complete-sum subgroup bodies** -- Bourgain–Glibichuk–Konyagin
   (J. London Math. Soc. 73 (2006) 380–398), Heath-Brown–Konyagin
   (Quart. J. Math. 51 (2000) 221–235), Shkredov (Finite Fields Appl. 30
   (2014) 72–87 and successors), and Bourgain's composite-modulus
   version (J. Anal. Math. 97 (2005) 317–355): all bound COMPLETE
   subgroup sums, i.e. equidistribution at box scale `>= p^{1-delta}`
   -- dead below `D^{3/4}` here, and doubly irrelevant because the
   subgroup is huge (index `<= 30720` on the recorded spine): subgroup
   size was never the obstruction, interval length is.
5. **Graham–Ringrose** (Progr. Math. 85, Birkhäuser 1990, 269–309),
   iterated Burgess for smooth moduli: inapplicable -- every recorded
   rung from `(46,29)` on carries a certified block `> 10^7`, and
   `(233,147)` a 160-bit block; the ladder's conductors are anti-smooth
   where it matters.
6. **Postnikov/Gallagher** (Invent. Math. 16 (1972) 191–201) for
   prime-power factors: relevant only to the `7^3` block at `(149,94)`.
7. **Zero-free half-plane manuscript**:
   [[../library/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|OpenAI
   (2026), *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane
   Re(s) > 7/8*, an unrefereed release manuscript whose Dirichlet claims
   row 3's theorem contains]] (claims checked on its card, proof not
   verified).  Its Theorem 1.1 claims that every Dirichlet `L`-function,
   `zeta` included, and every finite-order Hecke `L`-function over
   `Q(sqrt(-3))` has no zero in `Re s > 7/8`, and its Corollary 1.2 the
   least quadratic nonresidue bound `n(p) <= C (log p)^A` for odd primes
   `p`, with absolute `C` and an unoptimized `A = 32`.  The Dirichlet
   half-plane is contained in row 3's theorem, and the corollary in
   Lamzouri–Li–Soundararajan's
   [[../library/lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/corollary_1_1|Corollary 1.1,
   the comparison bound]] (`n(p) < (log p)^2` for primes `p >= 5`)
   and, for every modulus from 3000 on and every proper
   subgroup, in their Theorem 1.1, so the row adds nothing to row 3.  Its
   Hecke claims for characters of `Q(sqrt(-3))` not of the form
   `chi o N`, with `N` the norm, stay the manuscript's (those of that
   form follow, as its card records); no character cell of this page is
   a Hecke character of that field.

**Row 3 in full.**  The theorem is one of the five of the Lean proof
cited in row 3: for every modulus `q` and every Dirichlet character
`chi` mod `q`, primitive or not, `L(s, chi) != 0` when `Re s > 1/2`,
the trivial character at `s = 1` excepted.  The two sources below
state their theorems on GRH.  Their proofs, read for the hypothesis
they use and not for their constants, apply it only to `zeta` and to
Dirichlet `L`-functions (Lamzouri–Li–Soundararajan §§ 2–4;
Granville–Soundararajan § 8, where it is the Riemann hypothesis for
`L(s, chi)` itself), so their theorems hold outright.  That transfer is
this page's reading and is not independently reviewed.  Logarithms are
natural.

- *(a) Existence onset.*  Lamzouri, Li and Soundararajan, *Conditional
  bounds for the least quadratic non-residue and related problems*,
  Math. Comp. 84 (2015)
  ([[../library/lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|its
  source card, which records the claims-checked read of the statements
  rows 3 and 7 consume]]), read on arXiv:1309.3595v3, whose revision
  leaves Theorems 1.1 and 1.4 as v1 states them (the journal print was
  not compared).  Its
  [[../library/lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Theorem 1.1(1),
  the source of the existence onset]] (p. 2): for an integer `q >= 3000` and
  a proper subgroup `H` of `(Z/qZ)^*`, the least prime `l` with `l` not
  dividing `q` and `l` not in `H` satisfies `l <= (ln q + B(q))^2`;
  here `omega(q)` counts the distinct prime factors of `q`, the first
  auxiliary quantity is
  `A(q) = max(0, 2 ln ln q - 8/5 - sum_{p | q} (ln p)/(p - 1))`, and
  then `B(q) = max(0, 2 ln ln q + 3 + 2 omega(q) (ln ln q)^2 / ln q - 2 A(q))`.
  Applied to a proper subgroup containing `<2>` mod `D`, it puts a prime
  below the onset outside that subgroup: no nonprincipal character
  trivial on `<2>` is trivial on every prime `l` not dividing `D` up to
  the onset.  That is a statement about the subgroup the small primes
  generate, and it controls no count.
- *(b) Count control.*  Granville and Soundararajan, *Large character
  sums*, J. Amer. Math. Soc. 14 (2001)
  ([[../library/granville_soundararajan_2001_large_character_sums/_index|its
  source card, which records the claims-checked read of the two
  statements this part consumes]]), read on arXiv:math/9903196v1,
  [[../library/granville_soundararajan_2001_large_character_sums/theorem_2|Theorem 2,
  the per-character bound]] (p. 4): for a nonprincipal character `chi`
  mod `q` and `1 <= y <= q`, `S_chi(y) = sum_{n <= y} chi(n)` is
  `<< Psi(y, (log q)^2 (log log q)^20)`, where `Psi(y, z)` counts the
  `z`-smooth integers up to `y`; so `S_chi(y) = o(y)` once
  `log y / log log q` tends to infinity
  ([[../library/granville_soundararajan_2001_large_character_sums/corollary_a|Corollary A,
  the range of cancellation]], p. 2).  The same
  corollary states that this is best possible: for every prime `q` and
  fixed `A > 0` some nonprincipal character mod `q` has
  `|S_chi(y)| >> y` at `y = (log q)^A`, a part the paper proves without
  any hypothesis.  The Lindelöf hypothesis, which the Riemann hypothesis
  implies (Lamzouri–Li–Soundararajan § 1.3), gives
  `S_chi(y) << y^{1/2} (qy)^eps` for every `eps > 0` by Perron's
  formula, a standard step that this page takes from no source read for
  it and that is not independently reviewed.  In the asymptotic sense
  both reach far below Burgess's `q^{1/4 + eps}`, and neither has
  explicit constants.
  A count of a coset `a<2>` over `[1, y]` is `c(y)/h` plus `1/h` times
  a sum of the `S_chi(y)` weighted by `chi-bar(a)` over the `h - 1`
  nonprincipal characters trivial on `<2>`, where `c(y)` counts the
  `n <= y` prime to `D`.  For `y < D` orthogonality gives
  `sum |S_chi(y)|^2 = c(y) (phi(D) - c(y))` over the `phi(D) - 1`
  nonprincipal characters mod `D`, so a bound valid for all of them, as
  both theorems are, is at least the square root of
  `c(y) (phi(D) - c(y)) / (phi(D) - 1)`, and inserting it term by term
  makes the error smaller than the main term only when
  `(h - 1)^2 (phi(D) - c(y)) < c(y) (phi(D) - 1)`: essentially
  `y > (h - 1)^2`, and with the Lindelöf form `y` about
  `h^2 D^{o(1)}`.  This barrier is the corpus's own deduction, not
  independently reviewed, and binds only arguments that bound the
  `h - 1` terms one at a time by a bound valid for every character
  mod `D`.
- *(c) Fill-in ceiling.*  Lamzouri–Li–Soundararajan
  [[../library/lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_4|Theorem 1.4,
  the source of the ceiling]] (p. 3):
  for `q >= 20000` and a subgroup `H` of index `h > 1`, the least prime
  `p` in a coset `aH` satisfies `p <= 10^9` or
  `p <= ((h - 1) ln q + 3(h + 1) + (5/2)(ln ln q)^2)^2`.  With
  `H = <2>` mod `D`, every coset therefore holds an odd member at most
  the ceiling `C(D, h)`, the larger of the two bounds, and so a `v`-bad
  chain head at every depth `v` with `2^v C(D, h) < D`: up to depth 10,
  28, 45 and 107 at `(46,29)`, `(65,41)`, `(84,53)` and `(149,94)`,
  against 132, the least depth with `2^v >= P`, at the last.  At
  `(27,17)` the ceiling `10^9` exceeds `D` and says nothing, and at
  `(19,12)`, where `D = 7153`, the theorem does not apply.  This fills
  cosets in; it bounds no minimum from below.

**Row 3 at the recorded rungs.**  Here `P = ord_D(2)`,
`h = [(Z/D)^* : <2>]`, and the deep cut `y_deep` is the largest `y`
with `2^v y < D` at the least `v` with `2^v >= P`, so that `[1, y_deep]`
is the minimal-deep interval and `y_deep < D/P`.  The figures are the
row-3 leg of `evidence/`; the onset column is the integer part of
`(ln D + B(D))^2`, and `B(D) = 0` at `(149,94)`.

| rung | `h` | `y_deep` | `c(y_deep)` | existence onset | `(h-1)^2` | ceiling `C(D, h)` |
|:---|---:|---:|---:|---:|---:|:---|
| (19,12) | 4 | 3 | 3 | 173 | 9 | not applicable (`D < 20000`) |
| (27,17) | 4 | 4 | 4 | 400 | 9 | `10^9`, above `D` |
| (46,29) | 48 | 25 | 25 | 857 | 2209 | `10^9` |
| (65,41) | 112 | 93 | 86 | 1818 | 12321 | `10^9` |
| (84,53) | 32 | 34 | 31 | 2836 | 961 | `10^9` |
| (149,94) | 1920 | 1223 | 1049 | 9722 | 3682561 | about `3.80e10` |

The deep cut falls short of the existence onset by 5.9, 6.6, 5.1, 4.3,
6.4 and 3.0 bits in rung order, of `(h - 1)^2` by 1.6, 1.2, 6.5, 7.0,
4.8 and 11.6 bits, and of the ceiling by more than 23 bits wherever
Theorem 1.4 applies.  At every rung the orthogonality condition of (b)
fails at `y_deep`, and `c(y_deep) <= h`: the main term of a coset
count over the minimal-deep interval is at most one element.  So row 3
is a theorem row, and its verdict stands: none of row 3's parts reaches
the deep regime, and the deep-regime question is per-element, not
statistical.

**The per-factor boundary, in corrected per-term form.**  Termwise, a
character cell is controlled by Burgess at the PRIMITIVE conductor of
the character appearing in that term.  Where the active character lives
mod a single prime factor this reduces to the per-factor reading, whose
envelope over cells is governed by the largest prime factor -- the
displayed boundary `v* = log2 D - (1/4) log2 p_max(D)`, which tracks the
deep threshold `v_deep` to within 0–6 bits at every recorded rung (gap
0.00 at `(19,12)`, 1.11 at `(27,17)`, 0.76 at `(46,29)`, 1.91 at
`(65,41)`, 4.67 at `(84,53)`, 5.94 at `(149,94)`, with `v_deep = log2 P`,
recomputed by the row-3 leg of `evidence/`) and still dies
strictly before deep at every one of them.  But where a cell's character
is jointly nonprincipal at two distinct prime factors, its primitive
conductor is the PRODUCT, not `p_max`: at the recorded mixed cells the
primitive conductors are exactly `7153 = 23 · 311` and
`1015513 = 71 · 14303`, and the displayed `p_max` depth overstates the
ordinary termwise value by exactly `1.130890` and `1.537437` bits
(corrected versus displayed gap to `log2 P = 19.933212` at the second
cell: `2.645951` versus `1.108514`).  The corrected bar is LOWER, so the
frontier conclusion STRENGTHENS: deep begins strictly past Burgess
range, sooner than the `p_max` display suggested.  What died
is the `p_max^{1/4}` display as a theorem transfer; the two-boundary
frontier map survives in per-term primitive-conductor form.  Burgess is
asymptotic (its constants depend on `eps` and are not made explicit in
the statement used), so even inside its range the boundary is a
calibration, never a per-rung certificate.  Burgess's bound holds on
intervals in any position.  On the initial intervals `[1, y]` that the
deep-head counts use, row 3's theorem gives per-character cancellation
far below Burgess range in the asymptotic sense, for every character
mod `D`, and depends on the modulus only through `log D` or a factor
`D^{o(1)}`, so the mixed-cell correction does not touch it; there
Burgess is not the deepest control.  Neither bound is explicit at the
recorded rungs, and row 3's orthogonality barrier keeps every argument
that bounds the character terms one at a time out of the deep regime.

**The mixed character is load-bearing -- with both mutation conventions
recorded.**  Deleting the mixed term's coefficient from the pointwise
four-cell indicator changes all 88 recorded sign-cell formulas (88/88
structural).  Deleting the mixed term after interval summation changes
80/88 aggregate counts -- the four cells at base depths `v = 6` and
`v = 13` are unchanged because the mixed character sum is exactly zero
there.  An earlier record quoted "all 88" for the aggregate convention;
that figure is not reproducible and is superseded by this reproducible
pair, same verdict: the mixed term is indispensable, so the
per-term primitive-conductor reading is forced.

**The generic-demand refutation record (canonical copy).**  At
`(27,17)`, for every one of the 475 distinct Zone-II heads (`v >= 12`)
of the full exact period: compute the unique service exponent and exact
lift of every in-coset label, take the minimum-absolute-lift argmin, and
compare its exponent with the registered ladder set
`{A_i} ∪ {A_i + A_j} ∪ {A_i + A_j - 2}`, `A_i in {3,5,8,19,27}`.  The
census returns 330 distinct argmin exponents; exactly one of 475 lies in
the entire ladder union; neither `t* = 44` nor `t** = 25` occurs;
per-coset argmin medians are `28446, 31136, 18215, 17602`.  Reading:
WHICH anchors the orbit demands is not ladder-arithmetic at generic
heads -- the easy demand reading is dead at full fidelity on an
exhaustive rung census.  N5's proved special event is untouched; the
licensed re-entry is a special-family demand law with a pre-registered
enumeration.  The selection component this record leaves standing is the
cover of
[[research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|nonlift_congruence_cover]].

**Lens.**  A frontier map serving import decisions: counting bodies are
sign-blind -- they serve counting demands only, never the kill's sign
leg, declared.  The `+1` enters at the demand layer -- which anchors the
orbit reads -- and the refutation record above is exactly the death of
that layer's generic reading; no instrument here consumes a sign.

**What would sharpen this.**  Completing the per-term primitive-conductor
expansion at every recorded rung (each term matched to a published
theorem or honestly marked unmatched -- the two recorded cells are the
mixed-cell witnesses, not the full expansion).  A short-sum theorem
below Burgess range exists on initial intervals at every conductor,
row 3's, and moves the bar there in the asymptotic sense; an explicit
form of it at the recorded conductors would make that bar a per-rung
one, and the orthogonality barrier of row 3 keeps it out of the deep
regime either way.  The barrier binds only arguments that bound the
`h - 1` character terms of a coset count one at a time by a bound
valid for every character mod `D`.

**What is not claimed.**  No import is performed and no counting theorem
is asserted -- the frontier is a triviality map (where published bodies
die), never a control statement; no statement about the repulsion
species; no demand law (the record here is a refutation, and the
special-family re-entry is a pose, not a result); no divergence or cycle
statement; no Collatz implication.
