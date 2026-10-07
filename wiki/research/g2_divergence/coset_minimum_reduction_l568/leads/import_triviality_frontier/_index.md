---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier
desc: |
  The triviality frontier for counting-shaped analytic imports at
  S-unit conductors, term-matched to published theorems: per-factor
  Burgess is the deepest published selection-shaped control and
  still dies strictly before the deep regime at every recorded
  rung; the p_max^(1/4) display is refuted at mixed cells and the
  corrected bar is lower, so the import bar strengthens.  Carries
  the generic-demand refutation record (330 distinct argmin
  exponents over the 475 exact Zone-II heads at (27,17)).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T17:30:00Z
updated: 2026-10-07T20:57:29Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/evidence/_index|evidence/]]: One two-leg exact driver plus a separate verifier for the frontier
map: the character-cell boundary engine at the recorded mixed cells
(primitive conductors 7153 and 1015513, corrected depth gaps
1.130890 and 1.537437 bits, the 80/88 aggregate versus 88/88
structural deletion pair) and the (27,17) full-period demand census
(475 heads, 330 argmin exponents, one ladder-union hit).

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
3. **GRH** (Ankeny, Ann. of Math. 55 (1952) 65–72): conditional control
   from interval length `~ (log D)^{2+eps}`; at `(149,94)` that is
   `~ 9.9e3` against a deep cut of 1223 -- even GRH-conditional control
   fails below the deep cut there.  Constant-length intervals are beyond
   every conjectural analytic bound; the deep-regime question is
   per-element, not statistical.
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
7. **Unconditional zero-free half-plane** (release manuscript, noted
   2026-10-06): *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane
   Re(s) > 7/8*, OpenAI Math Release preprint, September 30, 2026, at
   <https://github.com/openai/math> under
   `preprints/The-Quasi-Riemann-Hypothesis-September-30-2026` -- an
   unrefereed manuscript for which the corpus holds no card and keeps no
   read record; the two statements below were read, unrecorded, on its
   pages 4 and 7, and its proof is not verified.  Theorem 1.1 (page 4)
   claims that every Dirichlet
   `L`-function, `zeta` included, and every finite-order Hecke
   `L`-function over `Q(sqrt(-3))` has no zero in `Re s > 7/8`, the
   principal pole at `s = 1` allowed; the manuscript says this does not
   touch the Riemann hypothesis itself.  Its printed consequence
   (Corollary 1.2, page 7) is the least quadratic nonresidue bound
   `n(p) <= C (log p)^A` for odd primes `p`, with absolute `C` and an
   unoptimized `A = 32`, by the weak-GRH argument.  For this table it is
   the unconditional Ankeny-type row: a fixed zero-free half-plane makes
   row 3's polylogarithmic control unconditional at the price of a larger
   absolute exponent, which the manuscript states only in the
   prime-modulus quadratic case and which neither it nor this page derives
   for the composite conductors and general characters of the ladder.
   Any such exponent `A >= 2` fails below the deep cut exactly as row 3
   does -- at `(149,94)`, where `(log D)^2` is already `~ 9.7e3` against a
   deep cut of 1223, the printed 32nd power is `~ 1e64` -- and the
   interval is longer than Burgess's `D^{1/4}` (`~ 5.1e10` there) even at a
   quarter of the printed exponent (`A = 8`, `~ 1e16`), so at every
   recorded rung the row is weaker than row 2 and sits between rows 2 and
   3 only in the asymptotic order of its hypothesis.  One row added; no
   verdict changes: the deep regime's constant-length intervals stay
   beyond every analytic row, conditional or not.

**The per-factor boundary, in corrected per-term form.**  Termwise, a
character cell is controlled by Burgess at the PRIMITIVE conductor of
the character appearing in that term.  Where the active character lives
mod a single prime factor this reduces to the per-factor reading, whose
envelope over cells is governed by the largest prime factor -- the
displayed boundary `v* = log2 D - (1/4) log2 p_max(D)`, which tracks the
deep threshold `v_deep` to within 0–6 bits at every recorded rung (gap
0.00 at `(19,12)`, 1.11 at `(27,17)`, 0.76 at `(46,29)`, 1.91 at
`(65,41)`, 4.67 at `(84,53)`, 5.94 at `(149,94)`) and still dies
strictly before deep at every one of them.  But where a cell's character
is jointly nonprincipal at two distinct prime factors, its primitive
conductor is the PRODUCT, not `p_max`: at the recorded mixed cells the
primitive conductors are exactly `7153 = 23 · 311` and
`1015513 = 71 · 14303`, and the displayed `p_max` depth overstates the
ordinary termwise value by exactly `1.130890` and `1.537437` bits
(corrected versus displayed gap to `log2 P = 19.933212` at the second
cell: `2.645951` versus `1.108514`).  The corrected bar is LOWER, so the
frontier conclusion STRENGTHENS: deep begins strictly past the last
published theorem, sooner than the `p_max` display suggested.  What died
is the `p_max^{1/4}` display as a theorem transfer; the two-boundary
frontier map survives in per-term primitive-conductor form.  Burgess is
asymptotic (its constants depend on `eps` and are not made explicit in
the statement used), so even inside its range the boundary is a
calibration, never a per-rung certificate.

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
mixed-cell witnesses, not the full expansion); any published short-sum
theorem at mixed conductors below Burgess range would move the bar and
is not known to exist at this record's standing.

**What is not claimed.**  No import is performed and no counting theorem
is asserted -- the frontier is a triviality map (where published bodies
die), never a control statement; no statement about the repulsion
species; no demand law (the record here is a refutation, and the
special-family re-entry is a pose, not a result); no divergence or cycle
statement; no Collatz implication.
