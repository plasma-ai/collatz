---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_surveys_given_start_counts
title: Two surveys of outside mathematics, given a count of exceptional starts
desc: |
  Two surveys of 2026-12-01 asked whether outside mathematics helps
  finish the conjecture or one of L526, L527 and L528 once a count of
  exceptional starts (L13523 or L13524) is granted, or helps prove a
  count: the OpenAI mathematics release, and the Lean proof of the
  Riemann hypothesis for Dirichlet L-functions with the manuscripts
  around it. Neither found a use. The nearest misses are listed by
  claim, each with why it fails. A reading, not a proof of absence.
tags: []
sources: []
created: 2026-12-04T03:42:00Z
updated: 2026-12-06T05:04:04Z
---

# Two surveys of outside mathematics, given a count of exceptional starts

[[research/spine_potential/reaching_one_iff_kills_l315/_index|..]]

***

**Two surveys of outside mathematics, made on 2026-12-01, found no
result and no method that helps finish the Collatz conjecture or one of
its three open kills once a count of exceptional starts is granted, and
none that helps prove such a count. This page records what each survey
read, the answer, and the nearest misses with the reason each one
fails.** A survey is a reading. It is not a proof that nothing useful
exists, and "Standing" below says how far each item was read.

## The question

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) makes the conjecture equivalent to three open claims together]]:
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, that the shortcut map has no nontrivial cycle]],
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, that no divergent orbit has checkpoint depths tending to infinity along its present-dominated times]],
and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, that no divergent orbit has a bounded-depth subsequence of such times]].
The corpus holds two reductions to counts of exceptional starts.
Neither count is proved.

- **The count of L13523.**
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0), clause (d), gives L527 from a power saving in one count]].
  `E_(9/4,32)(H)` is the number of odd starts below `2^H` that keep,
  over about 32 odd terms per bit, more odd terms than `9/4` times the
  gaps on every suffix. If it is `O(2^((1 - delta) H))` for some
  `delta > 0`, then L527 holds, and L526 and L528 remain.
- **The count of L13524.**
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 (tier 0), clause (b), gives the whole conjecture from a second count]],
  conditional on
  [[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3 of Lau's preprint]].
  `N'_kappa(X)` is the number of `n <= X` that reach, within
  `10.46 log n` steps, a value `y >= 3` that stays at or above y for
  `kappa log n` further steps. If `N'_kappa(X_j)/X_j` tends to 0 along
  one sequence, every orbit reaches 1.
- **The passage from rare to none** rests in both on that theorem.
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0) is the corpus's form of it, checked by Lean against the preprint's public formal development: a positive proportion of the odd starts below X reach the odd part of a given t not divisible by 3]].
  So one exceptional value forces a positive proportion of exceptional
  starts, and a count that excludes that proportion excludes the
  value.

The question put to each body of outside work was this. Suppose one
of the two counts is proved. Does anything there help finish the
conjecture, or one of L526, L527 and L528? And, kept apart: does
anything there help prove one of the counts?

## What was read

### The OpenAI mathematics release

The first survey read the public repository
<https://github.com/openai/math> at commit
`3344da59991ed94f9ba711217b29c1d760badfa6` (24 November 2026). The
library holds cards for a number of its manuscripts, each read at a
revision that its card names. No card covers the repository as a
whole, so the commit is named here. A manuscript with a card is cited
below by the card. A manuscript without one is cited by its entry
number on the release's contents page at that commit and by its title.

A later reading, on 2026-12-06, took the repository at its commit
`231fff3d84` (5 December 2026): the six manuscripts of its push of
4 December 2026, new since the survey above, and the twelve pushed from
late October to 24 November 2026 once more, by their introductions and
the statements of their main results, against
[[research/kills_and_linear_floor/next_steps|the next steps of the map of the linear floor and the kills]];
none states a result or carries a method that bears on them; no proof
and no Lean file of those manuscripts was read.

At that commit the contents page lists 373 families of results. The
survey counted 33 further folders that the page does not list,
several of them copies of listed families. That makes 406 families,
in 761 manuscript folders.

- All 406 families were scored from their abstracts. The manuscripts
  of six were opened.
- Seven searches of the full text by keyword followed: direct
  mentions, dynamics, Diophantine terms, digits, L-functions,
  probability, and sums. The hits that were examined were incidental
  uses of the words.
- Seventeen families were read in selected sections. An eighteenth,
  on arithmetic progressions, was noted from its abstract and later
  read in the sections that its entry below names.
- A second pass went over the 389 families not yet read in sections.
  It opened about 150 manuscripts, at their introductions and main
  statements, and set the other families aside by their field without
  opening them. It proposed one family for a closer reading, the
  walks on Gaussian primes, which was then read in its main sections.
- So nineteen families have a reading note. No proof of the release
  was checked, no Lean file of the release was built, and no program
  of the release was run.

Below, **sections** marks a manuscript read in selected sections,
with a reading note, and **opening** marks one opened in the second
pass at its introduction and main statements.

### The Lean proof of the Riemann hypothesis and the manuscripts around it

The second survey read the proofs of the Riemann hypothesis that the
library holds, with the works around them:

- [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development that proves the Riemann hypothesis and its generalization to Dirichlet L-functions]],
  whose five theorems the library accepts under a named exception
  that confers no tier;
- [[../library/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|the manuscript on a zero-free half-plane `Re s > 7/8`]],
  which was on the survey's list of material and from which its
  report files nothing; the first survey read it, with two companions;
- [[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|the manuscript on primitive roots for every admissible base]];
- [[../library/mccorvie_2026_lean_formalization_masullo_music_primes/_index|a community Lean formalization of Masullo's manuscript, whose main claim rests on a statement it leaves unproved]].

It also read outlines, reconstructions and related manuscripts for
which the library holds no card. This page names none of them. Where
a miss below was also read in one of them, the line gives what the
survey read in the Lean development.

The survey worked from 510 pages of working notes on the structure of
the development, which are not in this repository, from seven
searches of the Lean source, and from eight direct readings of
folders of the source. The searches were for valuations and digits,
orders and roots of unity, iteration, heights and logarithms,
counting, sums, and primes. Each search went through the whole
source, and its hits were sorted by reading the statements of the
declarations found. The Lean was not compiled. The survey did not
record the revision of the source that it read.

## The answer

Nothing survives in either survey.

- No result among the 406 families of the release helps finish the
  conjecture or one of L526, L527 and L528 when either count is
  granted, and none helps prove either count.
- No result, method or consequence of the Lean proof, or of the
  manuscripts around it, does either.
- If the count of L13524 is proved, clause (b) of L13524 gives the
  conjecture, on the preprint theorem that it names, and nothing more
  is needed. If the count of L13523 is proved, L526 and L528 remain,
  and neither survey found anything usable for either.
- No reading produced a proposed use of the form "this result,
  applied to this object of the corpus, gives this conclusion,
  provided this condition", with a condition short of the open step
  itself. So no proposed use was examined a second time.

The nearest miss of the first survey is the manuscript on walks
through the Gaussian primes, under L528 below. Every other near miss
needs independence, a free choice of primes or shifts, a
multiplicative structure, or an additive or norm structure that one
Collatz orbit or one cycle does not have.

## Standing

- **A reading, not a proof.** Each entry below says what was read.
  A method that sits inside a proof that was not read, and that no
  abstract or statement shows, would have been missed.
- **The working files are not in the repository.** The reading
  notes, the lists of what was opened and the outputs of the searches
  were kept outside it. The copy of the release that the first survey
  read is not held.
- **Statements about the outside works.** For a manuscript with a
  library card, the card is the corpus's record of its statements,
  and the entry below was compared with the card's description, not
  with the manuscript. For a manuscript without a card, the entry is
  the survey's reading, made once and not checked again. Every
  manuscript of the release is unrefereed. Nothing here takes any of
  them as proved or as refuted.
- **Declarations of the Lean development.** The entries under the
  headings that begin "From the Lean proof", and the list under
  "What was not read", name declarations and folders of the
  development in code spans, as the survey recorded them. Each
  declaration lies outside the five accepted theorems. Its statement
  was read once and its proof was not read. The names were not
  checked against the source for this page.
- **Statements about the corpus.** What a claim needs, and what a
  lead or a door found, was checked for this page against the linked
  pages as they stand.
- **No standing moves.** No claim is created or changed, and no
  entry is an obstruction theorem. An entry says why one reading
  found no use.

## Misses for L526, no nontrivial cycle

[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 (tier 1) gives the exact cycle equation]]:
a cycle with n steps, k of them odd at the positions
`q_1 < ... < q_k`, has
`x_0 (2^n - 3^k) = sum_(i=1)^k 3^(k-i) 2^(q_i)`. Write
`D = 2^n - 3^k`. L526 excludes every such cycle other than the trivial
one, for every k at once: no bound on the number of terms is allowed.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) excludes the cycles with at most 98 circuits, on three published statements]].

Three facts of the corpus decide most of the entries.

- **The primes are given.** The primes in question are the prime
  divisors of the one integer D. Fewer than `n / log2 x` of them lie
  in `(x, 2x)`, since their product is below `2^n`. A count of primes
  in a range, or a prime that a proof chooses, says nothing about
  them.
- **One prime, or the small primes, do not decide a cycle.**
  [[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76 (tier 0): along a ray of cells the valuation of a fixed prime grows only logarithmically]],
  so the small primes do not carry the size of D.
  [[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|Reports that two readers have read give words that are not cycle words and that pass a test at one prime power of D and a test at its small prime powers]].
- **A parity constraint.**
  [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (tier 0), clause (vi), ties the quadratic characters of 2 and 3 at every prime p of D]]:
  the Legendre symbols satisfy `(2|p)^n = (3|p)^k`.
  So when n is odd and k is even, 2 is a quadratic residue at every
  prime of D, and no prime of D has 2 as a primitive root.

### From the release, for L526

- **Primitive roots for every admissible base, with a companion**
  ([[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|card]],
  [[../library/openai_2026_simultaneous_primitive_roots_conditional_lower_bound_prime_bases/_index|card of the companion]];
  sections). The first claims at least `c_a x/(log x)^2` primes in
  `(x, 2x)` with a as a primitive root, for every integer a other
  than -1 and the squares, from a zero-free strip of width `10^(-6)`
  for Hecke L-functions of cyclotomic fields. The companion claims
  as many primes at which every member of a fixed finite set of
  primes, such as 2 and 3, is a primitive root, on four inputs that
  it takes from the first. They would have supplied orders of 2 and
  3 modulo large primes. They fail on the first fact: the count is
  over primes that the proof builds in a dyadic interval, and its
  exceptional sets are far larger than the number of primes of D in
  that interval. By the third fact, no prime of D has primitive root
  2 when n is odd and k is even.
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315 closes its row on Artin's conjecture, for the target under L568, by that clause of L73]].
- **Deterministic polynomial factorization over prime fields** (entry
  142, no card; sections: the introduction and the analytic section
  in full). For a large prime p and each prime q up to the degree,
  its analytic section finds a prime `l = 1 mod 12q`, polynomially
  small in the input, at which p is not a q-th power. This is the
  least prime of a Kummer class, taken from the strip of the
  primitive-roots manuscript. Proved again for a ratio `2^a 3^(-b)`
  in place of p, it
  would give a fact of non-divisibility at one small prime. It fails
  on the first two facts: the proof chooses its prime, and a fact at
  one small prime does not decide a cycle.
- **The zero-free half-planes and the Landau–Siegel gap**
  ([[../library/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|card]],
  [[../library/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|card]],
  [[../library/openai_2026_uniform_exclusion_landau_siegel_zeros/_index|card]];
  sections). They claim that no Dirichlet L-function and no
  finite-order Hecke L-function over `Q(sqrt(-3))` vanishes for
  `Re s > 7/8`, with a second proof for `11/12`, and an absolute gap
  `(1 - beta) log q >= c` for the real zeros of real characters. They
  would have supplied statements on primes in progressions and in
  Chebotarev classes. They fail on the first fact: a zero-free region
  gives densities over all primes. Their Dirichlet part follows in
  stronger form from
  [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Riemann hypothesis for Dirichlet L-functions, which the library accepts as a theorem]].
  Their Hecke part at characters that are not of the form
  `chi o N` is the only part that stays their own, and
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|the import-triviality frontier under L568, which cites the first manuscript, does not use that part]].
- **The circulant Hadamard conjecture** (entry 179, no card;
  sections, read in full). It claims that a circulant Hadamard matrix
  with entries 1 and -1 of order n exists only for n = 1 and n = 4.
  This is the closest in shape: an exact identity indexed by a cyclic
  group has no solution, uniformly in the length. Its proof starts
  from the norm identity `h h* = n` in the group ring of the cyclic
  group. A cycle supplies one linear relation, the cycle equation.
  [[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281 (tier 0) has a word for which D divides the norm of the cycle polynomial and does not divide its value at 3]],
  so a norm condition does not give the divisibility.
  [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_conjugation_wall/_index|A closed lead under L526 records that the classical arguments for vanishing sums, norms among them, use Galois conjugates that the integers modulo D do not supply]].
- **Prime-factor statistics of `p - 1`**
  ([[../library/openai_2026_poisson_dirichlet_law_prime_predecessors/_index|card]],
  [[../library/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|card]],
  [[../library/openai_2026_prime_predecessors_even_number_prime_factors/_index|card]];
  sections). They claim the Poisson–Dirichlet law for the prime
  factors of `p - 1` over the primes p, `x^(1-o(1))` primes with
  `p - 1` smooth, and infinitely many p with `p - 1` squarefree with
  an even number of prime factors. They fail on the first fact. Also
  the factorization of `p - 1` does not fix the orders of 2 and 3
  modulo p, which only divide `p - 1`.
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|A door under L526 records that no instrument of the corpus reads a prime `p >= 5`]].
- **The joint Dickman law for consecutive integers**
  ([[../library/openai_2026_joint_dickman_law_consecutive_integers/_index|card]];
  sections). It claims that the largest prime factors of n and
  `n + 1` are independent in the limit, in natural density, with no
  rate.
  [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/_index|The lead under L526 on start-side moments works with conductors built along one orbit, and its open input is on smooth moduli]].
  The manuscript treats one pair n, `n + 1` drawn from all integers.
  As its card says, it does not treat conductors along an orbit,
  conditioning on survival, or products over many crossings.
- **Hilbert's tenth problem over the rationals**
  ([[../library/openai_2026_hilberts_tenth_problem_rational_numbers/_index|card]];
  opening: the introduction, the five-point height theorem, the start
  of the section on heights and the section on primes). Its
  five-point height theorem is a bound of abc type for an odd-power
  part. It bounds the logarithmic height of a rational point by a
  power of the product of the primes at which the point meets one of
  five fixed points to odd order. The five points are branch points
  of a quotient of a Shimura curve, not 0, 1 and infinity, so the
  theorem does not apply to `2^n - 3^k`.
- **Open homomorphisms of Galois groups** (entry 031, no card;
  opening). Its lemma on the rank of logarithms, a special case of
  the l-adic theorem of Waldschmidt and Masser, and its Kummer bound
  on missed primes are qualitative. They bound no sum of many terms of
  the form `2^a 3^b`, which is what the cycle equation holds.
- **A power saving for planar unit distances** (entry 167, no card;
  opening). It combines a prediction by entropy with the product
  formula and heights of algebraic numbers. Its obstruction is
  particular to ratios of norm one on unit circles. It bounds no sum
  of many units in 2 and 3.
- **Uniform bounds for limit cycles** (entry 143, no card; opening).
  It bounds the limit cycles of planar polynomial systems uniformly
  over the coefficients, at a fixed degree. L526 asks for uniformity
  in the number of terms, which a bound at a fixed number does not
  address.
- **Lower bounds for trace reconstruction** (entry 122, no card;
  opening). It draws cancellation from a signed polynomial of
  Prouhet–Thue–Morse type that vanishes to high order at 1. L526
  concerns the divisibility by D of a sum with positive coefficients,
  not the smallness of a signed polynomial.
- **Four constructions** (opening; each in the same broad area only).
  Entry 059 builds an exact product relation among smooth rationals
  from a rank certificate. Entry 191 uses a digit encoding that
  forces a residue of a determinant away from zero. Entry 138, on
  Subset Sum, uses a checksum modulo a random prime, which is a test
  at one prime.
  [[../library/openai_2026_single_fold_diophantine_representations/_index|The manuscript on single-fold Diophantine representations]]
  encodes computation in polynomial equations and says nothing about
  the cycle equation.
- **Constants.**
  [[../library/openai_2026_irrationality_exponent_of_pi_is_2/_index|The manuscript on the irrationality exponent of pi]]
  is ineffective and concerns pi.
  [[../library/openai_2026_catalans_constant_irrational/_index|The manuscript on Catalan's constant]]
  is qualitative and gives no measure. The interpolation determinants
  of the Landau–Siegel manuscript give no measure for `log2 3`.
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) is the effective measure that the corpus uses]],
  [[../library/chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|Chudnovsky's card records a claimed exponent 3 for `log2 3` with no constant]],
  and by its own card L13510 stops at 98 circuits because the first
  row of a published table ends there.

### From the Lean proof, for L526

The survey sorted what it read by the reason it fails. Five of its
reasons concern L526.

**The proof chooses its primes, and the primes of D are given.**

- `QH.pairEx`, `QH.bad_share`, `QH.stage`: the proof picks auxiliary
  primes from a family so that most are good in mean square. The
  primes of D are forced.
- `OrdPrime`, `KumMove`: one prime `p > B` with `l^k` dividing
  `ord_p(q)`, from the Chebotarev density theorem with no error term.
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|A lead under L568 has the densities of its classes from that theorem already, and what it lacks is a count with a square-root error]].
  These declarations do not give one.
- `hasDirichletDensity_chebotarevSet`, `chebotarevDegreeOne'`: the
  Chebotarev theorem as a Dirichlet density, with no error term and
  nothing uniform in the field.
  [[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|The source notes of the conditional-routes market cite the first]].
- `AdmP`, `admissible_prime_not_dvd_orderOf_and_not_dvd_level`: a
  test at single primes that the proof chooses.
- `FreshPrime` at the bases 2 and 3: primes at which 2 and 3 are both
  n-th power residues. That bounds the orders of 2 and 3 from above.
  The survey took that as the wrong direction for the cycle equation.
- `not_injective_double_primes`: infinitely many primes
  `p = 1 mod q` at which 2 is not a q-th power, with no density and
  nothing uniform in q.
- Large sieves, the Brun–Titchmarsh inequality,
  [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|Linnik's theorem]],
  [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz|the Siegel–Walfisz theorem]],
  primes in progressions and zero-density estimates. These count
  primes in progressions, not orders of 2 or 3.
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/modulus_averaged_repulsion/_index|A closed lead under L568 records that mechanisms averaged over moduli do not reach a statement at one modulus]].
- The primitive-roots manuscript, Theorem 1.1 and Proposition 2.2: as
  under "From the release, for L526".
- The formalization of Masullo's manuscript: its routes through
  Hooley's theorem and through the order bounds that its card names,
  and its theorem on the density of the primes that split completely,
  give densities or averages.

**The valuation bounds go the other way.** The p-adic estimates of
the proof are lower bounds on valuations: they prove that a quantity
is divisible. L526 needs that a sum is not divisible by D.

- `KernelValuationBoundUltrametric`, `KernelBK`,
  `KernelBoundArbitrarySizes`, a valuation bound for theta jets: lower
  bounds on valuations, for `p > 2`.
- The folder `Formalism/LocalToGlobal/Divisibility`, a budget of
  divisors along a sequence of theta lifts: it needs a gain in
  valuation at each step. A Collatz step multiplies by `3/2^e`, which
  is a unit at every prime above 3.
- The window lemmas of Stepanov type in `Formalism.GM`: they concern
  p-adic orders and Gram determinants of polynomials inside the bound
  for theta jets, not subgroups modulo p.

**One prime and one base at a time.** Every valuation, order and
digit statement that the survey found concerns one prime and the
powers of one base. The cycle equation mixes the bases 2 and 3 in a
sum of many terms.

- `hostOrders`, `TwoAdicOrder`, `OrdersIff`,
  `padicValNat_two_three_pow_sub_one_le` and the lemmas on lifting
  the exponent: 2-adic orders and valuations of powers of 3.
- `BBCount`, `RootsOfUnityCount`, `mMin`,
  `sum_primePowerPart_pow_sub_one_le`: statements about `g^d - 1` for
  one base g, not about `2^n - 3^k`.
- `vle_add_of_lt`: a dominant term fixes the valuation of a sum of
  two terms. At a large prime of D every term `2^a 3^b` is a unit, so
  no term dominates.
- `DigitLemma`, also recorded as `padicValIntShiftLe`, and
  `LagrangeBoundT`: the period of the digits in base l against the
  valuation at l, for the modulus `l^a - 1` in the same base. D mixes
  two bases.
- `prod_orderOf_le_card_of_indep`: an upper bound for orders under an
  independence hypothesis. The hypothesis fails at a prime of D
  unless that prime divides both `2^n - 1` and `3^k - 1`.
- `ContractBij`: a contraction principle, which gives the one 2-adic
  fixed point `c/(2^n - 3^k)` of the affine map of a parity word.
  That is the cycle equation itself.
- `norm_sum_free_orbits_le`: it needs a function that stays constant
  when the parity word is rotated. The element of the cycle does not.

**The method stops at abelian fields.** The accepted theorems give
the Riemann hypothesis for Dirichlet L-functions. An argument for the
orders of 2 and 3 by Hooley's method needs the Chebotarev theorem
with an error term in the Kummer fields `Q(zeta_q, 2^(1/q))`, which
are not abelian over Q for an odd prime q.
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|The card of the development records that its theorems do not reach Kummer fields that are not abelian over Q]].
Even that statement in full would be an average over primes, and so
would fail on the first fact.

- `finrank_kummerExtension`,
  `splitsCompletely_kummerExtension_iff`: the degree of a Kummer
  extension and its completely split primes. This is the algebraic
  half of Hooley's method. The survey did not find the analytic half
  in the source.

**No Diophantine tools for 2 and 3.**

- The searches found in the source no lower bound for linear forms in
  logarithms, no theorem on S-unit equations, no theorem of Zsigmondy
  type and no expression of the shape `2^n - 3^k`. The card of the
  development records searches by name with a like outcome for
  linear forms in logarithms and for S-unit equations. A search by
  name is not a proof of absence.
- `house_inv_le`, Liouville's inequality: it gives `|x| >= 1` for a
  nonzero integer and nothing more.
  `exists_bounded_multiple_near_integer`, Dirichlet's approximation
  theorem, is an upper bound, which the survey took as the wrong
  direction for cycles.
- `log_three_le`: an upper bound for `log2 3`, on one side only and
  coarser than L328.
- A bound of Baker type for a linear form in `log 2` and `log 3`, in
  the formalization of Masullo's manuscript. Its card does not record
  this declaration. By the survey's reading it has no explicit
  constant, and one of its inputs is stated without proof.
- Names that suggest more than the statements hold:
  `orbitWindowCount`, a formula in parameters;
  `UpperTheory.Kd.L.reps`, cosets of congruence subgroups;
  `eq_of_pow_near`, a doubling statement with no rate and no factor
  3; a statement on the order of the Teichmüller character; and the
  cyclotomic character in `KatoCoprimality/CoprimePowers`.
- Elementary lemmas, each about one sum or one sequence: a
  dominant-root lemma, Turán's second main theorem, slope
  inequalities, comparisons of Mahler measures and heights, bounds
  for digit sums and Legendre's formula, `FactorialWeightedSumBound`,
  `DivPowInteg`, `IsLac`, `MulLac`, `TorusPt` and `maxPeriod_bounds`.

## Misses for L527, through the count of L13523

A power saving in `E_(9/4,32)(H)` gives L527. Three facts decide the
entries.

- **A start has fewer bits than the count reads letters.**
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0), clause (A): the first N parities of the residue classes modulo `2^N` are every word once]].
  So over the starts of one bit length the letters are independent up
  to that length and not beyond, and the count reads about 32 odd
  terms per bit.
  [[research/g1_tower/power_saving_count_l13523/_index|The research page on the count says the same of its model with independent letters, which it calls a heuristic]].
- **Windows on separate orbits do not add up.** The same research
  page reports a barrier, which a second reader confirmed with one
  repair: estimates on windows that are each realized on an orbit of
  its own do not prove the inequality on visits that would give the
  slope `23/10`. An argument that keeps the same integer on
  overlapping windows is not closed by it.
- **Haar measure.** A statement for almost every 2-adic integer says
  nothing about the positive integers, which have Haar measure zero.

### From the release, for the count of L13523

- **Rokhlin's multiple-mixing problem** (entry 145, no card;
  sections). It claims that a mixing transformation of a probability
  space is mixing of every order, with no rate. On the 2-adic
  integers with Haar measure the parity letters are exactly
  independent already, by the first fact. The count is over the
  integers below `2^H`, followed far past their bit length. The
  theorem says nothing about a measure that is not invariant, about
  rates, or about a number of blocks that grows with H.
- **Pointwise multiple ergodic averages for mixing transformations**
  (entry 154, four manuscripts, no card; sections of the main one,
  the introductions of the others). It claims convergence almost
  everywhere of the averages along `k, 2k, ..., nk` for a mixing
  transformation, with no rate. It fails on the third fact. Also the
  event of the count is a condition on every suffix of a window, not
  an average along progressions. The main theorem rests on three
  companion manuscripts of the release.
- **The entropy-rate dimension formula for self-similar measures**
  ([[../library/openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|card]];
  sections). It claims `dim_H mu = min{1, h/chi}` for self-similar
  measures on the line. It needs independent symbols and real
  contractions over a finite alphabet, and it returns a dimension,
  not a rate or a count.
- **Bernoulli convolutions**
  ([[../library/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|card]];
  sections). It claims a classification of the singular unbiased
  Bernoulli convolutions and two further cases of singularity. Every
  quantitative step rests on independent digits. It gives no rate of
  decay and nothing 2-adic or 3-adic.
- **Mixing of the Thorp shuffle** (entry 238, no card; the main
  manuscript in full, its companions by their abstracts). It claims
  mixing in a number of shuffles of order d for a deck of `2^d`
  cards. Every quantitative step uses fresh fair coins at each step,
  which fails on the first fact. Its Fourier bound gains only through
  the degree of a representation, and a cyclic group of order `2^k`
  or `3^k` has irreducible representations of degree 1 only.
- **Random walk in a random environment** (entry 220, three
  manuscripts, no card; sections). It claims directional zero–one
  laws, and that directional transience implies a positive speed. Its
  independence comes from sites that the walk has not yet visited.
  Its step that bounds the cost of conditioning, applied to the
  count, restates the count: with no power saving, the law of the
  counted starts is itself within the allowed distance of the uniform
  law, and under it the test of the count holds with probability one.
- **Ordinary two-point correlations of multiplicative functions**
  ([[../library/openai_2026_ordinary_two_point_correlations_multiplicative_functions/_index|card]];
  sections). It claims the two-point Chowla conjecture for ordinary
  averages with a saving of a power of `log X`, and a corrected
  binary Elliott conjecture with no rate. It needs a multiplicative
  function that does not pretend to be a character, at two fixed
  affine forms. The multiplicative datum of a step is
  `(-1)^(v_2(n))`, which equals 1 at every odd prime and so does
  pretend. And T does not commute with odd dilations, since
  `T(3) = 5` while `3 T(1) = 6`.
  [[research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement/_index|The lead on the entropy decrement under L534 records the same missing transport for this manuscript]].
- **Power savings for polynomial differences** (entry 182, three
  manuscripts, no card; sections). It claims bounds with a power
  saving for sets with no difference that is a square, a value of an
  intersective polynomial, or such a value at a prime. The method
  needs a set that is defined by a forbidden difference and that
  keeps this property under rescaling. The sets of both counts are
  defined one integer at a time, by the orbit. Its estimate for
  primes in progressions assumes the half-plane `Re s > 7/8` and is
  weaker than what the Riemann hypothesis for Dirichlet L-functions
  gives.
- **Positive metric entropy for the standard map** (entry 146, no
  card; opening). Its estimate across a fast segment of an orbit does
  not assume that segments are independent. That is the closest echo
  of keeping the same integer. It rests on cancellation in products
  of hyperbolic matrices, and the survey found no such cancellation
  in the additive growth of `log x` along a Collatz orbit.
- **Five more** (opening; each in the same broad area only). Entry
  237 proves renewal lower bounds for concatenated independent
  bridges. Entry 277 proves a threshold form of parallel repetition,
  which needs independent repetitions. Entry 104, on mean-payoff
  games, has a threshold that resembles the slope test of the count
  and is decided on finite graphs only. Entry 332, on Markov cotype,
  needs a stationary reversible Markov walk and gives no rate. Entry
  364 proves a central limit theorem for a deterministic gas whose
  randomness is all in the initial data.

### From the Lean proof, for the count of L13523

**The analytic engine needs an L-function.**

- `Deduction.landau_window`, a windowed criterion of Landau type: it
  turns one-sided bounds on windows into a region with no poles. It
  needs a Laplace transform that continues to `Re s > 0` with
  isolated poles. Neither count is known to have one.
  [[research/models_computation/tao_power_rate/_index|The research sketch for Tao's power rate uses the criterion as a conditional premise, for a renewal measure that has such a transform]].
- **What a character expansion of the count leaves.** As on L13523's
  card, let `y_0 = y, y_1, ...` be the odd terms of the orbit of an
  odd y and `e_i = v_2(3 y_i + 1)`. Fix a number q of odd terms and a
  total M of the exponents `e_0, ..., e_(q-1)`.
  The odd y whose first q exponents form a given word w are one class
  `r_w` modulo `2^(M+1)`, and different words give different classes.
  So, for a set W of such words, the number of odd `y < Y` whose word
  lies in W is `2^(-M) sum_chi S_chi(Y) R(chi)`, over the characters
  chi modulo `2^(M+1)`. Here `S_chi(Y)` is the sum of `chi(y)` over
  `y < Y`, and `R(chi)` is the sum over w in W of the conjugate of
  `chi(r_w)`; and the sum of `|R(chi)|^2` over chi is `2^M` times the
  size of W. The Riemann hypothesis for Dirichlet L-functions bears
  on the interval sums `S_chi(Y)`. It says nothing about `R(chi)`, a
  sum over the exceptional words of a character at a residue that the
  word fixes. The identity is orthogonality of characters. It is
  taken from the first survey's notes and was checked for this page;
  no second reader has read it. A heuristic that those notes build on
  it follows this list.

**A reported heuristic on that expansion.** The first survey's notes
carry the expansion one step further. The step bears on one route to
the count of L13523: expand the count in characters as above, and
bound the interval sums by the Riemann hypothesis for Dirichlet
L-functions. It is a heuristic from one reading. No second reader has
read it, and it proves nothing about the count. Its arithmetic was
worked again for this page from the notes, and it is this.

- *What is counted.* Take the starts of H bits and the length
  `q = 32 H`. The test of the count, as on L13523's card, is
  `q - i > (9/4) (G_(q-1) - G_i)` for every `0 <= i < q`, where `G_i`
  is the number of `k < i` with `e_k > 1`. Let W be the set of words
  `e_0, ..., e_(q-1)` with total `M = 2q`, the typical total, that
  pass this test. The identity gives the number of odd `y < Y`, with
  `Y = 2^H`, whose word lies in W. Apart from the condition on repeats
  and the split by bit length, that number is a part of
  `E_(9/4,32)(H)`.
- *What the route needs.* The principal character gives the number
  that the density of the classes predicts. The route bounds the
  other terms one at a time, with `|S_chi(Y)|` at most about
  `Y^(1/2)`. The notes take that bound from the Riemann hypothesis
  for Dirichlet L-functions, and it was not checked here. This gives
  a power saving only if `2^(-M)` times the sum of `|R(chi)|` over the
  other characters is at most `2^((1/2 - delta) H)` for some
  `delta > 0`.
- *What the second identity allows.* By the Cauchy–Schwarz
  inequality, `2^(-M)` times the sum of `|R(chi)|` is at most the
  square root of the size of W. Call that bound the mean-square size
  of the sum. The heuristic step is here: the notes take the sum to
  be of that order when the residues `r_w` have no multiplicative
  structure. Nothing proves that for these residues.
- *The exponent `28 H` is that of a lower bound for the size of W.*
  Take the words whose exponents are 1 except at every third
  position, the second-last position not among these, where they are
  at least 2. A suffix of l terms then has at most `ceil((l - 1)/3)`
  exponents above 1 before its last term, and none when l = 2. Since
  `l > (9/4) ceil((l - 1)/3)` for every l other than 2, every such
  word passes the test at every i. With total `2q`, the
  exponents at the `q/3` chosen positions sum to `4q/3`, so there are
  `C(q - 1, q/3 - 1)` such words. That is more than `2^(9q/10)` for
  large q, and `(9/10) (32 H)` is more than `28 H`. So, for large H,
  W has more than `2^(28 H)` words.
- *The exponent `13 H` is that of the factor to be gained.* The
  square root of the size of W is then more than `2^(14 H)`. The
  route needs at most `2^(H/2)`. So the sum of `|R(chi)|` would have
  to lie below its mean-square size by a factor of more than
  `2^(13 H)`.
- *The interval sums cannot supply that factor.* The sum of
  `|S_chi(Y)|^2` over the characters is `2^M` times the number of odd
  `y < Y`, since these y are distinct modulo `2^(M+1)`. So no bound
  that holds for every character is below about `(Y/2)^(1/2)`.
- *What the notes add and do not use.* With independent letters, the
  fraction of words that pass the test on the whole word is about
  `2^(-c H)` with `c = 32 (1 - H_2(4/9)) = 0.285...`, where `H_2` is
  the binary entropy. The notes did not work out the cost of the
  other suffixes. The two exponents above do not depend on this.

Read as a statement about a proof, the heuristic says this. An
argument for the count on this route cannot bound the terms one at a
time, unless the sizes `|R(chi)|` are spread very unevenly over the
characters. On the notes' reading, that would be a strong
multiplicative structure in the residues `r_w`. The heuristic says
nothing about an argument that uses cancellation between the terms of
different characters, and nothing about any other route.

**A saving at each step needs a free variable at each join.**

- Iterated Parseval, read in footnote 3 of the development's
  announcement: it gains a square root at each coupling, because each
  coupling is a scaled unitary kernel between two variables that are
  each summed over a whole space. The blocks of an orbit are joined
  by deterministic maps, permutations within the bit length and the
  same integer beyond it. So each coupling gives the trivial bound.
- `parsevalSep_bound`, a mean-value inequality at spaced frequencies,
  and the Gram condition `LinkS`: neither the count nor the cycle
  equation has the cyclic Fourier structure on which they act.
- `CountCylAt`: equidistribution of local types of automorphic forms,
  from a spectral gap in a trace formula. No object of the corpus
  plays the part of the spectrum.
- `QH.pairEx`, `QH.bad_share`, `QH.stage` again: for the count, a
  union bound over the auxiliary choices costs a factor L only, and
  the bound on the second moment that the device needs is the open
  step of the count.

**Devices of independence.**

- `tail_le`, `not_good_le`, `topsGroup`, tail bounds for random sets
  with independent members: they say nothing at density 1/2, and they
  concern independent sets, which fails on the first fact.
- `sum_prod_le` in `Mass.SumDev`: it needs bounds for the joint
  density at every set of positions, which is the open step. Its
  factor `2^|D|` leaves nothing at the thresholds of the count, even
  for independent letters.
- `GoodOrbitIntervalTileCondition`, `ThickFrames`, tile conditions
  and random top sets: the proof chooses its set at random. Here the
  set and the orbit are both given.

## Misses for L528, the bounded-depth horn

L528 is a statement about every start. A result for almost every
point, or with no rate, does not reach it.

### The nearest miss: walks with bounded steps on the Gaussian primes

The manuscript is entry 028 of the release's contents page, with the
title *Bounded-Step Walks on Gaussian Primes*. It has no card.
[[../library/vardi_1998_prime_percolation/_index|The library's card for Vardi's paper on prime percolation states the conjecture that no walk with bounded steps through the Gaussian primes is unbounded]];
by the survey's reading the manuscript claims to prove it in a uniform
form.
It was read in sections: its main file and its files on periodicity,
preliminaries, the coverage transfer and information in full, and
its files on geometry and on the schedule for each statement and for
what each estimate costs. Its proof was not checked.

**What it claims.** For every D there is a finite `B_D`, not
explicit, such that every component of the graph on the Gaussian
primes with edges of length at most D has at most `B_D` vertices. The
proof takes one fixed walk through distinct Gaussian primes with
steps at most D. The walk has no probability law. Randomness enters
only through sampled times and auxiliary choices of primes.

**What it would have supplied.** The proof has a budget and a cost.
The budget is a telescoping bound for conditional entropies at one
law of time that is nearly invariant under shifts. Applied to the
orbit `x_t` of a hypothetical start with a divergent orbit and a
bounded-depth subsequence, with the parity letters as letters and
`Q_j(t) = x_t mod m_j` at nested odd moduli as data, it gives that
the sum over j of `I(Q_j; W_(L_j) | Q_(j-1)) / L_j` is at most
`log 2 + o(1)`. This half transfers: modulo an odd m, the next
residue is a function of the residue and the letter. Residues modulo
powers of 2 are not admissible, since `x_(t+1) mod 2^k` needs
`x_t mod 2^(k+1)`.

**Why it fails.** A contradiction needs the cost: a lower bound
`I(Q_j; W_(L_j) | Q_(j-1)) >= c L_j / l_j` along scales with
`sum 1/l_j` divergent. The manuscript gives nothing toward it here.

- In the manuscript the cost comes from the walk's confinement to a
  periodic sieved set, at about `T/log T` primes in each batch: at
  each prime the walk must avoid the class 0. A Collatz orbit is
  known to avoid only the class 0 modulo 3, and `x_t mod 3` is fixed
  by the letters.
- The manuscript bounds the entropy of the displacement over a shift
  of S steps by `2 log S + O(1)`, since bounded steps in the plane
  stay in a disc. The Collatz counterpart is the affine map of a word
  of S letters. Its values spread over a range of size about `2^S`
  and depend on the start.

[[research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement/_index|The lead on the entropy decrement under L534 states the same split, a budget that transfers to one orbit and a cost with no source, and carries a line on this manuscript]].
What the manuscript adds to that lead is one argument of this shape
that runs on a single deterministic sequence with no multiplicative
transport. It shortens no step of L528.

### From the release, for L528

- **Equidistribution of torus packets** (entry 015, three
  manuscripts, no card; sections). It claims that packets of compact
  torus orbits attached to totally real fields of prime degree become
  equidistributed, with quartic and sextic cases, through the
  positive-entropy rigidity of
  [[../library/einsiedler_katok_lindenstrauss_2006_littlewood/_index|Einsiedler, Katok and Lindenstrauss]].
  By its own statement it says nothing of a single orbit and has no
  rate. It averages over whole packets.
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/_index|A closed lead under L528 finds that the natural homogeneous spaces for one Collatz orbit give a constant path or a total escape of mass]].
- **The plane is not five-colorable**
  ([[../library/openai_2026_euclidean_plane_not_five_colorable/_index|card]];
  opening: the introduction, the transfer and the statement of its
  rigidity theorem). Its rigidity theorem says that every probability
  measure on the dual of the algebraic plane that is invariant under
  all algebraic rotations and gives no mass to the continuous
  characters is Haar measure. That resembles rigidity for
  multiplication by 2 and by 3. By the survey's reading the proof
  needs the full divisible group of rotations, which the semigroup
  generated by 2 and 3 is not, and it gives no rate.
- **Weakly reversible mass-action systems** (entry 149, no card;
  opening). It claims that every trajectory stays bounded and away
  from zero, a statement about every orbit. Its Lyapunov function
  rests on the dominance of monomials in logarithmic coordinates,
  which has no counterpart for steps driven by parity.
- **A companion on the 2-adic odometer** (entry 293, no card;
  opening). Its key step says that a strict measurable descent cannot
  persist on a probability space. That is a recurrence statement, and
  it gives conclusions for almost every point only.
- **Progressions and polynomial differences, for two dormant entries.**
  [[../library/openai_2026_quasipolynomial_bounds_arithmetic_progressions/_index|The card of the manuscript on arithmetic progressions]]
  names it as context for two dormant entries on L528's doors, one of
  them on
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|the shallow-hover door]].
  The survey's reading is that the step at degree one which those
  entries would use is the argument of
  [[../library/kelley_2023_strong_bounds_3_progressions/_index|Kelley and Meka, which the library holds]],
  and that the manuscript's higher degrees add nothing for them. The
  manuscripts on polynomial differences, entry 182, do not serve the
  shallow-hover entry either: it works on a set of switching times,
  not on a set that avoids a difference.

### From the Lean proof, for L528

The survey found in the development no dynamics of a map on the
integers or on the p-adic integers. Iteration there is Frobenius
acting on period rings and lattices, and orbits are orbits of group
actions. Its lemmas on orbits fix an orbit abstractly and choose a
random set to meet it.

- `uniformRecBound`, `geom_step`, `norm_pow_le_of_eigenvalues_lt`:
  each has one fixed multiplier or operator. The factors `3/2^e` of a
  Collatz orbit vary.
- `one_le_of_iterate_bounded`: it needs an injective map, and the
  shortcut map on the 2-adic integers is not injective.
- `UpperTheory.V.FW.sinnott`, a form of Sinnott's lemma, which would
  give independence of digits under multiplication: it needs units no
  two of which have a rational ratio.
  [[research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|A lead under L9 states it and records why it carries no independence of digits here]].

## Misses for the conjecture, through the count of L13524 and the passage from rare to none

### The count of L13524

Clauses (c) and (d) of L13524 prove the count small except at the
witness times between `3/log(4/3) = 10.428...` and `10.46` times
`log n`, at starts whose orbit has by then come down below a power of
`log n`. The survey looked for results on witness times above
`3/(2 log 2) = 2.164...` times `log n`, a range that contains those
times.

- **Quasipolynomial bounds for arithmetic progressions**
  ([[../library/openai_2026_quasipolynomial_bounds_arithmetic_progressions/_index|card]];
  sections: the introduction, the set-up and the consequences in
  full, the start of the iteration, the rest through the card).
  Theorem 1.1 claims that a set of integers up to N with no
  progression of k terms has density at most
  `C exp(-c (log N)^eps)`. Applied to the set of starts counted by
  `N'_kappa`, it would give `N'_kappa(X) = o(X)`, and so the
  conjecture by clause (b), provided that set has no progression of k
  terms. The proviso is false for `kappa < 2/log 2 = 2.885...`: the
  starts `2^M m - 1` of the floor on L13524's card are all counted,
  and they form one progression of length about
  `X^(1 - (kappa log 2)/2)`. For larger kappa the proviso is not
  proved. For the count of L13523 the conclusion would be too weak
  even with the hypothesis: by Behrend's construction, a bound from
  the absence of progressions alone cannot save a power, as the
  manuscript says.
- **Nothing else.** No other family that was read controls the time
  at which an orbit falls below a value reached late, or the tail of
  such times, for almost every start.
- `Deduction.landau_window` fails for `N'_kappa` as it does for the
  count of L13523.

### The passage from rare to none

L13522 is the corpus's passage, and no argument read improves it.
Each transfer below gets from "rare" to "none" through a freedom or a
closure that the Collatz map does not have.

- **Short Egyptian fractions** (entry 025, no card; opening). It
  passes from a dense family of numerators to all of them and keeps
  the exceptional sets small by a descent. The passage needs each
  target to be a sum of two members of the dense family. The Collatz
  map has no such additive closure.
- **The Erdős similarity conjecture, dyadic and geometric cases**
  ([[../library/openai_2026_dyadic_case_erdos_similarity_conjecture/_index|card]],
  [[../library/openai_2026_geometric_case_erdos_similarity_conjecture/_index|card]];
  opening). A bound on rare exceptional centres becomes a statement
  about every centre, by a repair on open neighbourhoods. The repair
  works because the avoiding set is built freely and `x + t 2^(-n)`
  tends to x.
- **Covering density of convex bodies** (entry 092, no card;
  opening). Random shifts turn an average into a lower bound at every
  base point, because the shifts can be chosen.
- **No bigeodesics in planar first-passage percolation** (entry 212,
  no card; opening). It closes the gap between "almost surely for
  each fixed direction" and "for every direction" by a budget from
  stationarity, which turns one exceptional bigeodesic into a
  positive density of marked sites. That needs an independent
  environment that can be resampled, and translation invariance. In
  the corpus L13522 already turns one exceptional value into a
  positive density of starts.
- **A group without fixed price** (entry 259, no card; opening). It
  passes from finite permutation models to an infinite
  measure-preserving action. Nothing in it turns rare exceptions into
  none.
- **The reciprocal-sum corollary of the manuscript on progressions.**
  It turns a divergent sum of reciprocals into a progression, which
  is not a passage from rare to none.
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 (tier 0) already gives convergent reciprocal sums on every divergent orbit]].

## Reasons that recur

- **The prime is given here and chosen there.** Results on orders,
  primitive roots and splitting average over primes or pick a
  convenient one. The primes of the cycle equation are the few
  divisors of one integer.
- **Fresh randomness.** The results on mixing and on random
  processes draw their independence from coins, unvisited sites or
  independent digits. A start below `2^H` supplies H bits for about
  32 times as many letters.
- **Haar measure, almost every point, no rate.** The ergodic results
  hold outside a null set and give no rate. The positive integers are
  a null set, and L528 asks for every start.
- **Structure that the map does not have.** Methods of correlation
  and of density increment need multiplicativity or a forbidden
  difference. T does not commute with dilations, and the exceptional
  sets are defined one integer at a time. Methods through norms need
  a quadratic identity, and a cycle gives one linear relation.
- **Freedom of choice.** The transfers from rare to none build or
  choose their set, their shift or their decomposition. For the
  Collatz map everything is given.
- **Growth.** The one argument about a single sequence, on the
  Gaussian primes, bounds the entropy of a displacement over S steps
  by about `2 log S`. The Collatz counterpart spreads over a range of
  size about `2^S`.
- **Direction.** The valuation estimates of the Lean proof prove
  divisibility. The cycle equation needs non-divisibility.

By the first survey's rough count from titles and abstracts, about 34
of the 406 families, in number theory and in dynamics, lie near the
iteration of a map on the integers. It found no family about the
Collatz map, about piecewise affine maps on the integers, about
S-unit equations, or about linear forms in `log 2` and `log 3`.

## What was not read

**In the release.**

- Many families were set aside by their field without being opened.
  In two of its lots of 30 families the second pass opened the
  manuscripts of 3 families and of 4.
- The readings in sections read selected sections, not whole proofs.
- Lean developments of the release that the corpus's own Lean could
  reuse were not searched for systematically.

**In the Lean development.**

- **Proofs.** Almost every verdict rests on a statement read once. A
  method that sits inside a proof that was not read, and that the
  survey's notes on the structure do not describe, would have been
  missed.
- **Folders reached only through the searches**, with the hits
  sorted by the names of the declarations: `InertiaEigenvalues`,
  `TwistedOperators`, `ThirdPlaceSeries`, `HermitianCurvature`,
  `PeriodIntegrals`, the lattice subfolders of `LocalToGlobal` other
  than `Divisibility`, `SiegelWeilFormula`, `PerfectoidPullbacks`,
  `UnitaryDualProof`, `EtaleCohomology/EtaleSheaves`, and the proofs
  under `PositivityTheory`. A lemma there with a misleading name and
  none of the search words would have been missed. Four further
  folders were read directly in part: `IwasawaDecomposition`,
  `GaloisRepresentations`, `GrowthBounds` and `LevelLetterCocycles`.
- **Three small folders with suggestive names** were seen only as
  lists of file names: `Formalism/TowerValuationBounds`,
  `Formalism/LocalToGlobal/ExponentGrids` and
  `Formalism/TorsionNormIteration`, 13 files in all. They are the
  least costly reading that is left.

## What must not be concluded

- **Not that no outside result helps.** Two bodies of work were
  read, to the depths stated.
- **Not a verdict on the outside works.** No proof of any of them
  was checked here, and none is taken as proved or as refuted.
- **Not an obstruction.** An entry gives the reason one reading
  found no use. Only the linked claims and pages of the corpus prove
  or report what they say.
- **Not progress on a count.** Neither count is bounded by anything
  on this page, and no step of L526, L527 or L528 is shortened.
