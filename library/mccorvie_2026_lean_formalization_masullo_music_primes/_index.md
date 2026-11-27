---
name: mccorvie_2026_lean_formalization_masullo_music_primes
title: "mccorvie/riemann-masullo (2026): a community Lean formalization of Masullo's The Music of the Primes"
desc: |
  An unrefereed community Lean 4 formalization of Masullo's manuscript, read
  at one commit and not built here. Its main claim rests on a statement it
  leaves unproved and is not used. The library cites two definitions as
  statements (the Riemann hypothesis for Dedekind zeta functions and for
  unitary Hecke L-functions) and one theorem with a Lean proof in the
  development: the rational primes splitting completely in a number field
  have Dirichlet density 1/[L:Q], L its normal closure.
tags: []
sources: []
license: Apache-2.0
created: 2026-11-25T15:10:31Z
updated: 2026-11-25T16:02:27Z
---

# mccorvie/riemann-masullo (2026): a community Lean formalization of Masullo's The Music of the Primes

[[_index|..]]

[[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|dedekind_zeta_zeros_on_line]]: A Lean definition, stated and not proved: for every number field K, every
zero with 0 < Re s < 1 of any meromorphic continuation of the Dedekind zeta
function of K has real part 1/2. The development derives it only from a
statement it leaves unproved; the library cites only the definition, as a
reference form of a hypothesis.

[[mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line|hecke_l_zeros_on_line]]: A Lean definition, stated and not proved: for every number field K and
every unitary Hecke character chi of K, every zero with 0 < Re s < 1 of any
meromorphic continuation of L(s, chi) has real part 1/2. The development
derives it only from a statement it leaves unproved; the library cites
only the definition, as a reference form of a hypothesis.

[[mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|tendsto_split_prime_ideal_zeta_sum_div]]: For every number field F with normal closure L over Q, the rational primes
that split completely in F have Dirichlet density 1/[L:Q], and by the
companion theorem there are infinitely many. The development contains a
Lean proof of both, independent of its main claim; it was read as text
with its import closure and not built here.

***

A community Lean 4 formalization of Alessandro Maria Masullo's manuscript
*The Music of the Primes*, public at
<https://github.com/mccorvie/riemann-masullo> and read at its commit
`72a10ffc48c00276d45acb98b24a10816b253c54` of 2026-11-25. It is an outside
development, unrefereed, and nothing of it was built here. Its main claim,
the generalized Riemann hypothesis for the Hecke $L$-functions of every
number field, rests on one statement that the development leaves unproved;
this library does not use that claim or anything derived from it. The
library cites two of the development's definitions as statements, not as
theorems, and one theorem as a Lean proof that the development contains,
read as text and not built here.

## Source and version

**Authorship.** The README names no author of the formalization as a whole;
its Acknowledgments credit individual contributions. It calls the
repository "A Lean 4 formalization of Alessandro Maria Masullo's *The Music
of the Primes* (940 pp.), built in the open by people and their coding
agents", says that about ninety people have had pull requests merged, and
says that "The pull requests and issues show who stated, proved and reported
what." Of Masullo it says that he "wrote the manuscript and asked readers to
check and formalize it." The `LICENSE` file carries no copyright notice
beyond the license's unfilled template line. The
repository is hosted under the GitHub account `mccorvie`, after which this
card's folder is named.

**The manuscript.** The README describes the manuscript as an unrefereed
draft that claims the generalized Riemann hypothesis for the Hecke
$L$-functions of every number field, and says that its author calls it
unfinished. The manuscript is held in the repository's `paper/` folder; it
was not read for this card.

**The commit and its pins.** Every citation on this card and its result
pages names a file and a declaration at commit
`72a10ffc48c00276d45acb98b24a10816b253c54`; the repository changes, and later
commits may differ. At that commit `lean-toolchain` pins Lean `v4.36.0`, the
lake manifest pins Mathlib at the tag `v4.36.0`, and the README says
"Pinned to Lean `v4.36.0` / Mathlib `v4.36.0`." Mathlib definitions named on
the result pages were read at the revision the manifest pins.

**Terms.** The README, section "License", says: "The Lean code and
everything else written for this project is released under the Apache
License 2.0, the license of Mathlib. The manuscript in `paper/` belongs to
its author and is not covered by it. Code vendored under
`RiemannMasullo/External/` keeps its own license and notices." The root
`LICENSE` file is the text of the Apache License 2.0, and `lakefile.toml`
declares `license = "Apache-2.0"`. The term recorded is `Apache-2.0`, for the
code written for the project. The docstring of `Statements.lean` says that
its first four definitions are "copied verbatim" from the Comparator setup
for Alpoge's formalization, naming the repository `Deicyde/riemann-hypothesis`
and its file `src/Statements.lean`; the README's license does not establish
terms for them, and this library does not quote them. The result pages quote,
with attribution, the two definitions of `Statements.lean` that the
docstring does not say were copied, and the statements of two theorems of a
module outside `RiemannMasullo/External/` that the repository's attribution
file for adapted material, `RiemannMasullo/External/ATTRIBUTION.md`, does not
list.

No file of this source is held. The Apache License 2.0 that the README and
the `LICENSE` file state is open, but no file is held, and the card cites the
commit it names above.

## Standing

**The main claim is not used.** The README, section "Status", says that the
paper's main claim and the theorems for Dedekind zeta functions, Dirichlet
$L$-functions and the Riemann zeta function derived from it "use exactly one
statement that has no proof: the cancellation of the zeros outside the
strip in Theorem 12.5.1.1." Its table of the route names that statement
`traceFormula_exteriorZeros`, in `RiemannMasullo/Ch12_TraceGeometric/Sec5.lean`,
where its proof at the commit read is `sorry` (read at that declaration
only). Of that statement the README says: "It is proved in Lean that this
cancellation, for every width, is equivalent to the main claim, so nothing
weaker can supply it." `Main.lean` states seven target theorems, among them
`dedekindZeta_zeros_re` and `heckeLFunction_zeros_re`, each obtained in one
line from the development's library, and the README says that Comparator
rejects them with "Illegal axiom detected: 'sorryAx'". The README also says
that Chapter 13 of the manuscript, which should deduce the hypothesis from
the trace formula, "does not yet state its main theorem", and that concerns
about gaps in the proof of the main theorem were raised outside the project.
No page of this library may take any of these targets as proved.

**Two definitions, stated.** `DedekindZetaZerosOnLine` and
`HeckeLZerosOnLine` are definitions of propositions in `Statements.lean`, a
file that imports only Mathlib. They are statements, not theorems, and the
library cites them only as reference Lean forms of hypotheses that results
elsewhere in the library assume. The restriction of
`DedekindZetaZerosOnLine` to number fields abelian over $\mathbb Q$ follows
from the Riemann hypothesis for Dirichlet $L$-functions, a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
through the classical factorization of their zeta functions into Dirichlet
$L$-functions; for a Hecke $L$-function, that theorem places all its zeros
with $0<\operatorname{Re}s<1$ on $\operatorname{Re}s=1/2$ only where it is,
up to finitely many Euler factors and a shift of $s$ by a real multiple of
$i$, a product of Dirichlet $L$-functions. Beyond those cases both
definitions remain hypotheses.

**One theorem with a Lean proof in the development, not built here.** For
`RiemannMasullo.tendsto_split_primeIdealZetaSum_div` and its companion
`RiemannMasullo.infinite_rational_primes_splitting_completely`, the
development contains a proof. Its import closure inside the repository, three
modules, was read as text and scanned for the escape hatches listed on the
result page; nothing was built here, no kernel check or axiom report was
made, and the closure does not reach the unproved statement above. The
library cites the theorem as an outside Lean proof read statically; it
confers no tier and supports no claim.

**Read status: claims checked.** The two definitions were read against
Mathlib's definitions of `NumberField.dedekindZeta`,
`NumberField.HeckeCharacter`, `NumberField.HeckeCharacter.LSeries` and
`meromorphicOrderAt`, and the two theorems against
`NumberField.Set.primeIdealZetaSum` and
`NumberField.Set.HasDirichletDensity`, at the Mathlib revision the manifest
pins. The plain readings on the result pages are this library's own. The
three modules of the theorem's closure were read in full as text, but no
step of their proof was checked here. The README was read in full, with the
`LICENSE` file, `lean-toolchain`, the lake manifest, `lakefile.toml`,
`Statements.lean`, `Challenge.lean`, `Main.lean` and the attribution file
named above.

## The cited declarations

- [[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|DedekindZetaZerosOnLine]]
  (stated): for every number field $K$, every zero with
  $0<\operatorname{Re}s<1$ of a meromorphic continuation of $\zeta_K$ has
  real part $1/2$.
- [[mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line|HeckeLZerosOnLine]]
  (stated): the same for the $L$-series of every unitary Hecke character of
  every number field.
- [[mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|tendsto_split_primeIdealZetaSum_div]]
  (the development contains a Lean proof; not built here): for every number
  field
  $F$ with normal closure $L$ over $\mathbb Q$, the rational primes that split
  completely in $F$ have Dirichlet density $1/[L:\mathbb Q]$, and by its
  companion there are infinitely many.

## Bears on

Each row says what the cited declaration gives the page it names. No claim's
tier and no problem's standing rests on this card, and none of the pages
below takes the definitions as proved.

- [[moree_2012_artin_primitive_root_conjecture_survey/equation_9|Hooley's theorem as Moree states it]],
  [[kurlberg_2003_order_unimodular_matrices_modulo_integers/_index|Kurlberg's order bound]],
  [[kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/_index|Kurlberg and Pomerance's average order]],
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|the GRH-ARTIN obligations of the conditional-routes market under L315]]
  and
  [[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p1_gcd_citations|the Cohen–Sonn row of the P1 citation audit]]:
  each names `DedekindZetaZerosOnLine` as a reference Lean form of its
  Riemann hypothesis for Dedekind zeta functions, the whole definition for
  Kurlberg and its restriction to a family of Kummer fields for the others.
- [[openai_2026_primitive_roots_every_admissible_integer_base/_index|The primitive-roots release preprint]]:
  its card names `DedekindZetaZerosOnLine`, at the Kummer fields of the
  preprint's Lemma 9.1, and `HeckeLZerosOnLine`, at the Kummer characters of
  that lemma, as reference forms of the hypothesis that would supply the part
  of its Hecke input that is not a theorem.
- [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/reprice_by_s_discriminator/_index|The re-pricing route under L528]]
  and
  [[tschebotareff_1926_density_primes_substitution_class/_index|Tschebotareff's card]]:
  the theorem states the over-all-primes density of complete splitting in
  $\mathbb Q(\zeta_S,3^{1/S})$ formally, as a Dirichlet density, for the
  field $\mathbb Q(3^{1/S})$; the degree $S(S-1)$, for prime $S$, is supplied
  separately, and the theorem says nothing about the prime divisors of
  $3^\Delta-2^S$.
