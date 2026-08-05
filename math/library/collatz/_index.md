---
name: library/collatz
desc: |
  Papers on the 3x+1 problem itself: the surveys and annotated
  bibliographies, analytic reformulations (generating functions,
  transfer operators), cycle exclusion and computational
  verification, Collatz-like functions as computation,
  averaging/stochastic structure, and real-line extensions of the
  map. The index body carries the catalog-level synthesis: map
  conventions, frontier edges by family, and the per-tool interface
  caveat.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-08-05T21:00:58Z
---

# library/collatz

[[library/_index|..]]

[[library/collatz/analytic/_index|analytic/]]: Analytic reformulations of the
3x+1 problem: inverse-orbit generating functions and their natural
boundaries (Bell-Lagarias, with the Bell-Miles-Ward Polya-Carlson
dichotomy shelved beside it), the transfer-operator/functional-analysis
reading of cycles and divergence (Neklyudov), the density-bounds line
(Applegate-Lagarias I/II to the Krasikov-Lagarias x^0.84), Tao's
almost-all-orbits log-density theorem, and the Bernstein/Bernstein-Lagarias
2-adic conjugacy pair.

[[library/collatz/computation/_index|computation/]]: Collatz-like functions as
computation: De Mol's tag systems computing the Collatz iteration and her survey
of the solvability/unsolvability frontier for small tag systems.

[[library/collatz/cycles/_index|cycles/]]: Cycle exclusion for the 3x+1 problem:
Hercher's m-cycle exclusion for m <= 91 (the current frontier), Knight's
high-cycles exclusion, the Halbeisen-Hungerbuhler optimal bounds for the length
of rational Collatz cycles, and Barina's computational convergence verification.
The map-convention caution of library/collatz applies with force -- every cycle
bound travels with its map (C, T, or Syr).

[[library/collatz/garcia_tal_1999_dossier/_index|garcia_tal_1999_dossier/]]: The custody-frozen primary source behind the FLOOR import: Garcia-Tal
(1999), the published collision-free-transversal density theorem for
generalized 3n+1 maps, held byte-frozen beside its 13-payload
adjudication manifest. The official PDF held here carries the digest
the consuming pages' custody assertions rest on.

[[library/collatz/real_dynamics/_index|real_dynamics/]]: Extensions of the 3x+1
system to the positive real line: Chamberland's entire extension f_C (the
primary source of the smooth-flow family's central object), the
Misiurewicz-Rodrigues free-semigroup action of the two branch maps, and the
Konstadinidis single-map interpolation.

[[library/collatz/stochastic_models/_index|stochastic_models/]]: Averaging and
density structure of 3x+1 orbits: Terras's stopping time distribution (the
founding density theorem), Korec's n^theta density estimate, Chamberland's
averaging-structure paper on weighted orbit averages and the functional
equations they satisfy, and the Kontorovich-Lagarias stochastic models paper
(3x+1 versus 5x+1 as the canonical negative control).

[[library/collatz/surveys/_index|surveys/]]: Surveys and annotated
bibliographies of the 3x+1 problem: the Chamberland survey (results to 2003) and
the two Lagarias annotated bibliographies covering 1963-1999 and 2000-2009.

***

The 3x+1 literature proper. Surveys and bibliographies map the field;
the other folders hold primary attacks grouped by the mathematics they
run on: analytic reformulations, cycle exclusion and computational
verification, tag-system and computability encodings, averaging
structure, and extensions of the map to the real line. Below the
holdings, this index carries the
catalog-level synthesis: the conventions a quoted bound travels with,
the exact edge each classical approach family has reached, and what
each published tool can and cannot read.

## Maps and conventions -- read before citing any bound

Three maps appear across the literature. C, the charter map (n/2 for
even n, 3n + 1 for odd n), is the map the corpus's target theorem
quantifies over. T, the Terras shortcut (n/2 for even n, (3n + 1)/2
for odd n), hosts most of the stopping-time and cycle literature
(Terras, Simons-de Weger, Hercher). Syr, the Syracuse odd-to-odd map
(odd n to (3n + 1)/2^v with 2^v the exact power of 2 dividing 3n + 1),
hosts Tao's density work. The three are trivially interconvertible as
dynamical statements -- "the orbit reaches 1" transfers across all of
them -- but step counts, cycle lengths, stopping-time constants, and
m-cycle constants all change meaning: a bound quoted without its map
is not yet a datum. Inside the corpus the bridge is a claim, not a
footnote -- cycle exclusion and odd-element counts transfer verbatim
between C and T while cycle lengths do not
([[g0_cycles/L1_cycle_bijection/_index|L1]]) -- and the parity-vector
engine that powers most published partial results is likewise held as
claims ([[g0_cycles/L2_cycle_equation_admissibility/_index|L2]],
[[g0_cycles/L6_cycle_algebra_package/_index|L6]]) rather than quoted.

## Frontier edges by family

The cross-family view: the strongest published result per attack
family, the wall it stalls on, and what crossing would look like. The
corpus-side development of each family lives in its area chapter,
which states the wall exactly; this list is the literature-facing
summary in one place.

**Density and stopping times** (Terras, Acta Arith. 30 (1976); Everett, Adv.
Math. 25 (1977); Korec 1994; Tao, Forum Math. Pi 10:e12 (2022),
arXiv:1909.03562). Strongest known: Tao's log-density almost-boundedness --
minimal orbit value below any f(N) tending to infinity, for almost all N in
logarithmic density -- and the Krasikov-Lagarias x^0.84 count
([[library/collatz/analytic/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
catalog's copy]]). Wall: every method in the family is a
first-moment/large-deviation argument over parity prefixes and loses a null set
structurally; nothing in print constrains the exceptional set. Crossing: a
pointwise monovariant, or an exceptional-set structure theorem forcing
emptiness. The corpus proves this wall as a theorem at both the Terras-Korec and
the Tao input grades -- the statistics no-go program of
[[g2_divergence/_index|g2_divergence]].

**Diophantine cycle exclusion** (Steiner 1977; Eliahou, Discrete
Math. 118 (1993); Simons-de Weger,
[[library/diophantine/linear_forms/simons_de_weger_2010_mcycles_bounds.pdf|the
catalog's copy]]; Hercher, arXiv:2201.00406). Strongest known: no
m-cycles of the shortcut map with m <= 91 blocks. Wall: Baker-type
bounds degrade exponentially in m, so each increment costs more and
"all m" is out of the mechanism's reach. Crossing: a uniform-in-m
Diophantine mechanism (S-unit equations, subspace theorem, bounded
heights on a family) or a structural replacement for transcendence.
The corpus carries the ladder's exact anatomy, its stall at m = 92,
and the priced endgame past it ([[g0_cycles/_index|g0_cycles]]); the
linear-forms inputs live at [[library/diophantine/_index|diophantine/]].

**2-adic and ergodic formulations** (Lagarias, Amer. Math. Monthly
1985; Bernstein, Proc. AMS 121 (1994); Bernstein-Lagarias 1996;
Matthews-Watts). Strongest known: full conjugacy of T on Z_2 to the
Bernoulli shift, Haar measure preserved. Wall: Z is Haar-null in Z_2,
so almost-everywhere statements are blind to the integers --
true-for-the-shift is not true-for-Z. Crossing: a rigidity or
structure theorem for T-closed subsets of Z_2 whose conclusion
intersects Z nontrivially without quantifying up to null sets. The
corpus carries the conjugacy and the blindness kills as claims
([[wall/foundations/_index|wall/foundations]]).

**Transfer operators and functional equations** (Berg-Meinardus,
Results Math. 25 (1994); Wirsching, LNM 1681 (1998); Neklyudov,
[[library/collatz/analytic/neklyudov_2021_functional_analysis_collatz.pdf|the
catalog's copy]]). Strongest known: exact equivalences -- the
conjecture restated as a functional-equation or spectral statement.
Wall: the equivalences are as hard as the original, and the spectra
live on spaces where only densities are visible. Crossing: a function
space where the spectral statement is decidable by actual computation
and sees individual points. The corpus's forward generating-function
framework, including the binding attribution ledger on Berg-Meinardus
quotation (their Theorem-4 packaging holds for the shortcut map only),
lives in [[g2_divergence/_index|g2_divergence]].

**Automata and rewriting** (Conway 1972; Kurtz-Simon 2007; De Mol,
TCS 2008; Shallit-Wilson, EATCS Bull. 1992). Strongest known:
faithful tiny encodings -- De Mol's 2-tag system computes the shortcut
map exactly -- and regularity fragments for bounded-iteration data.
Wall: the generalized class is undecidable (Pi^0_2-complete), and the
known decidable fragments do not cover the instance. Crossing: a
decidable fragment provably containing the actual system. The corpus
carries the tag bridge, the exact regularity boundary, and the
certificate-class kills ([[models_computation/_index|models_computation]]).

**Backward tree and counting** (Applegate-Lagarias; Wirsching;
Krasikov-Lagarias,
[[library/collatz/analytic/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
catalog's copy]]). Strongest known: lower density x^0.84 for the tree of
preimages of 1. Wall: difference-inequality methods cap strictly below
density 1. Crossing: an exact cover -- a self-similar decomposition of the
positive integers by predecessor classes. The corpus consumes the bound
([[g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]]) and proves the
method's exponent-complete transport wall
([[g2_divergence/kl/L102_kl_profile_transport/_index|L102]]).

**Monovariants.** Strongest known: none -- no provable orbit-decreasing
quantity beyond n itself on average appears in print, and any such
quantity valid for all n > 1 would be instantly decisive. The corpus
prices the family from below by proving whole certificate classes
empty ([[g0_cycles/L167_marf_no_decrease_certificate/_index|L167]];
[[models_computation/L139_tie_forcing_theorem/_index|L139]] and its
cluster).

**Computational verification** (Barina, J. Supercomputing 2020,
extended by the same project to all n <= 2^71). Never closes anything
alone: divergence and huge cycles live beyond every finite check. What
it feeds: base cases for any eventual induction, and the floor input
of the conditional cycle-length and window bounds
([[g0_cycles/L4_conditional_cycle_length_floor/_index|L4]] and the
m = 92 endgame chain of [[g0_cycles/_index|g0_cycles]]).

## The interface caveat

A per-tool reading of the published machinery against the corpus's
divergence-side questions: what each tool reads, and the exact blocker
between it and a forward statement about a named integer orbit. The
sweep is bibliographic and author-recorded -- nothing in it is
machine-checkable, and it binds nothing. Its use is economy: a future
reader re-checks this frontier by naming a tool row and refuting its
blocker, instead of re-sweeping the literature.

- **Krasikov-Lagarias / Applegate-Lagarias difference inequalities**
  read backward-tree occupancy counts over residue classes mod 3^j.
  Blocker: no forward interface -- the conclusions are counting
  statements about the tree of 1, a conclusion-type gap away from any
  statement about a named forward orbit.
- **Tao's ensemble method** (arXiv:1909.03562) reads a seed-ensemble
  measure (the Syracuse random variables). Blocker: the ensemble
  discards the divergence face exponentially -- the exceptional set is
  null by construction, and divergence lives inside it. Korec's
  a.e. n^theta dip carries the same gap at lower grade.
- **Closure-Diophantine machinery** (Steiner, Eliahou, Simons-de
  Weger, Hercher) reads the cycle equation. Blocker: it needs a
  period; divergent tails have none, so the lane reads the cycle
  question only.
- **Baker / linear forms in logarithms** delivered exactly one live
  import beyond the cycle lane: effective irrationality measures for
  log2(3) as scheduling constants. The corpus's in-force measure is
  derived from scratch (L328) per the rule below.
- **Matthews-Watts / Lagarias ergodicity** on Z_2 is a wall-hardening
  obstruction, not a tool: Haar genericity is precisely the blindness
  the wall area formalizes, imported as an obstruction and never as
  leverage.
- **The two Z-vs-Z_2 separators in print** -- Bell-Lagarias generating-function
  rationality
  ([[library/collatz/analytic/bell_lagarias_2014_genfun_natural_boundaries.pdf|the
  catalog's copy]]) and the Bernstein-Lagarias 2-adic parity-vector isometry --
  are already held as claims: the rationality-forces-periodicity dichotomy
  ([[g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]) and the
  adelic pin
  ([[wall/adelic/L218_adelic_dichotomy_void/_index|L218]]-[[wall/adelic/L221_deep_agreement_rigidity/_index|L221]]).
- **The Terras/Everett parity-vector bijection** is consumed, not
  blocked: the engine is in-house as claims (the map section above).
- **Wirsching's gamma-function and functional machinery** (LNM 1681)
  reads backward density. Blocker: the same conclusion-type gap as the
  difference inequalities.

After the one live import, the published record is empty against the
corpus's divergence-side open faces: each tool's blocker above is the
whole story, and the open questions sit past the frontier of print.
The operational rule that survived this reading, binding wherever the
catalog is used: derive constants from scratch rather than mining them
by citation -- a published constant becomes load-bearing only through
re-derivation or primary-source re-verification, with its map
convention pinned.
