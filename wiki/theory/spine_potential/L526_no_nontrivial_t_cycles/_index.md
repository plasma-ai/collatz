---
name: theory/spine_potential/L526_no_nontrivial_t_cycles
desc: |
  L526 (G0 kill, no nontrivial T-cycles): the only T-cycle in
  Z_{>=1} is {1, 2} -- every positive T-periodic point is 1 or 2.
  One of the three fronts of the L315 decomposition. Open; map: T.
tags: []
sources: []
id: L526
statement: |
  Every positive T-periodic point is trivial: for every n >= 1, if
  T^p(n) = n for some p >= 1, then n = 1 or n = 2 -- the only
  T-cycle in Z_{>=1} is {1, 2}. [map: T]
status: open
lean: Collatz.L526.statement
depends_on: []
created: 2026-07-23T20:35:00Z
updated: 2026-10-26T19:32:14Z
---

# theory/spine_potential/L526_no_nontrivial_t_cycles

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/_index|evidence/]]: Shared evidence for the no-nontrivial-cycle claim and its related
reductions: carry-spectrum calculations, exact witnesses, and independent
verification dossiers consumed by linked theory claims.

***

**Significance.** The G0 front of the program: the charter conjecture
fails if a positive orbit enters a cycle other than the trivial one, and
this claim says no such cycle exists. Through
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] it is one of
the three conjuncts jointly equivalent to the conjecture. The T-side
formulation is the standard one (the trivial T-cycle is `1 → 2 → 1`);
cycle statements do NOT transfer across maps step-for-step -- only
reaching-1 transfers (see
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]]) -- but a
T-cycle and its C-image determine each other, so the T-form is the
sanctioned representative. The problem itself is tracked at
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles
problem page, with the literature's exclusion ladder as its claims]].

**Non-vacuity.** The statement's `{1, 2}` is genuinely a cycle: the
sanity theorem `Collatz.L526.collatzT_trivial_cycle`
(kernel-checked next to the statement shell) exhibits `T^[2] 1 = 1` and
`T^[2] 2 = 2`, so the claim excludes exactly the nontrivial cycles and
nothing else.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of this front lives in the
[[theory/g0_cycles/_index|g0_cycles area chapter]] -- the cycle-exclusion
corpus this shell names as its target.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's cycle front (G0): a kill
shell open by design, whose mathematics lives in the cycle-exclusion
corpus it names]].

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L526.statement` passes the
  axiom audit, with non-vacuity kernel-checked
  (`Collatz.L526.collatzT_trivial_cycle`); no tier rides a statement
  shell.
- [x] Wired as the G0 conjunct of the
  [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] equivalence; the
  front's mathematics lives in the [[theory/g0_cycles/_index|g0_cycles]] chapter.
  Walled:
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/recorded_ideation_kills_corner/_index|recorded_ideation_kills_corner]].
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner_window]]
  (rank 1): the corner cell at m = 92 -- where the cycle equation and the
  Hercher ladder pin the band frontier's cycles -- is excluded either by its
  one-bit-slack integrality residue or by raising the verification floor,
  both finite certified computations; beyond the cell lie the band-scale gaps
  above m = 92.
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/new_arithmetic/_index|new_arithmetic]]
  (rank 2): a uniform-in-m instrument consuming Delta = 2^A - 3^K > 0 past the
  proved barrier theorems, which show that whole method families can never
  exclude a nontrivial cycle.
- [ ]
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|wild_primes]]
  (rank 3, no handle): the p >= 5 isometry wall -- the word map is a p-adic
  isometry at those primes and no instrument in the corpus reads it --
  recorded so silence is not mistaken for coverage.
- [ ] Dormant:
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|unexplored_leads_cycles]]
  -- cycle-side mechanisms recorded with their wall answer and a stated first
  test, none yet pushed past that test.

**Next:**

1. Work the corner window in order: exclude the one-bit-slack integrality
   residue, then raise the verification floor, then close the band-scale gaps
   above m = 92; each step removes the corner cell, or the band it names,
   from the candidate set.
2. Open the next stratum of new arithmetic: the two-defect corner/straddle
   four-term S-unit word family above the closed area-1 shell, whose
   exclusion would be a further uniform-in-m result on a primitive word
   family after
   [[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's one-defect
   circuit-word exclusion]] (author-recorded, tier 0).
3. Run one dormant lead's stated first test; a mechanism that survives its
   wall answer becomes a route.

## Research

Approaches and exploratory work concerning L526 are collected in
[[research/spine_potential/no_nontrivial_t_cycles_l526/_index|its research collection]].

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support cycle argument]]
retains the exact positive integer lattice in a polynomial identity.
Its proposed Hardy-index supplier is false by the author-recorded
L1130 construction; the polynomial rigidity itself remains equivalent
to this open claim.

The [[research/g0_cycles/rotation_fourier_counting/_index|rotation-counting
argument]] uses the least period as the zero-residue exclusion threshold.
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|L1132]]
gives an exact three-block family defeating both its aggregate Fourier
bound and its centered collision repair. The union restricted to two
blocks remains unproved here; on single necklaces either strict bound is
equivalent to integer nonclosure. This is a failure of the specified
suppliers, with no change to the standing of L526.

The [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|Diophantine
cycle sketch]] retains the author-recorded L1050--L1056 results. Its
repeated-motif exclusion allows arbitrarily many repeated blocks, but
does not cover arbitrary interleavings. The rational counterexamples,
norm criterion, compression obstruction and proper-prefix gcd bound
leave a uniform construction using positive integer closure unproved.

The [[research/g0_cycles/integer_cycle_divisibility/_index|integer
divisibility sketch]] retains the author-recorded L1090--L1097 results:
full-tail nonvanishing, exact denominator recovery, a necessary jump
bound and exclusions for one or two level arcs in their stated ranges.
The finite remainders are executable. These exclusions do not bound the
arc count, conductor gcd or jump complexity of an arbitrary integer
cycle. Both arithmetic sketches preserve the recorded qualification of
Rhin's published lower bound; the first also uses Levin's published gcd
theorem at its recorded source standing. No result here supplies the
missing admissible reduction or changes the open standing of L526.

The [[research/g0_cycles/changing_mass_trace/_index|changing-mass trace argument]] gives a conditional
literal descent on an explicit multi-phase source family. Its positive-mixture
and binary-target extensions have exact rational obstructions; full ordinary
integer source coverage remains open.

The [[research/g0_cycles/small_seed_return_composition/unequal_regrouping|complete-return regrouping argument]]
uses two integer centerings and a bound retaining both seed lengths.
[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906]]
excludes the entire recursive unequal-seed family under the qualified L328
premise, and specified defect pairs admit a further exact certificate. Arbitrary
word selection and coverage of original source intervals remain open. These
author-recorded exclusions do not change the standing of L526.

[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|Complete near and far words refute the coarse all-splits supplier]].
[[theory/g0_cycles/L2908_exact_three_split_barrier/_index|A further far word refutes its exact-three replacement]],
while an interval argument excludes that entire contracting-token family.
These distinguish a valid fixed-pair consumer from a uniform supplier;
ordinary-source selection and representation are still required.

The exact dyadic-interval representation keeps the lowbit forcing and every
ordinary integer vertex. Its cycles are the odd cycles below the interval's
height ceiling, so uniform graph acyclicity is another equivalent form of
this target. [[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_index|L2907]]
constructs actual returns between lifted exits with identical residues and
fixed prime-valuation features, ruling out strict rankings of that form.
It also excludes one fixed continuous profile of normalized hole height.
[[theory/g0_cycles/L2909_finite_adic_profile_obstruction/_index|L2909]]
excludes fixed continuous normalized-height profiles combined with any fixed
finite residue modulus, including powers of two and three. The full boundary
must account for new-odd-only cycles, handled by L368(i), and every remaining
old-hole return. No uniform acyclicity theorem is held.

The [[research/g0_cycles/outside_cycle_mechanisms/_index|finite-set S-unit and sum-product tests]]
retain exact integer controls and primitive rational diagnostics. Prime
inventories telescope, the attempted fixed-support operation introduces new
primes, and the needed upper bound on pair sums and products has not been
obtained from permutation closure. These failures concern the tested
interfaces; no general
obstruction to arithmetic operations on integer orbit sets is claimed.

The [[research/g0_cycles/ordered_gap_transport/_index|ordered-gap rounding and
matching comparison]] supplies a different finite-set diagnostic. A rational
cycle with every rank gap above 163 satisfies every original-row fractional
cut with signed multipliers bounded by eleven, at every rounding modulus.
Residue-filtered local integer edges also admit perfect rank matchings without
consistent shared values. Narrower residue domains and value propagation
settle the tested finite instances; their uniform supplier remains missing.

The [[research/g0_cycles/shared_integer_values/_index|shared integer-value
argument]] retains that consistency and uses repeated contexts of the
actual successor permutation. L2170 gives an author-recorded period bound
for cycles whose largest-to-smallest odd-value ratio is at most 209/100,
with a separate source-qualified exclusion corollary. The argument has no
uniform exclusion for cycles of unrestricted spread.

The [[research/g0_cycles/dyadic_hole_lifting/_index|dyadic hole-lifting sketch]]
keeps exact integer maps at successive scales and accounts separately for
cycles wholly in the new odd boundary. Its author-recorded
[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/_index|short-return exclusion]]
eliminates all mixtures of the return words (1,2) and (1,1,3), with no
scale or period bound. Acyclicity after retaining the other literal
return edges remains equivalent to the whole cycle problem and open.
[[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_index|The P/Q dwell bound]]
controls every eliminated path by 2 ceil(H/3)+1 and excludes a cycle with
exactly one additional return (1,3,1), retaining L328's source qualification.
It also bounds the physical odd period by 128 r log_2(4r) when r counts
that additional return and no other return types occur. Arbitrary r and the
remaining return alphabet still require a full integer-closure argument.

[[theory/g0_cycles/L2912_fixed_division_path_bound/_index|Complete
fixed-division return paths]] have physical length at most 5H. This
excludes cycles of words (1,k,1^r) with exactly two cyclic changes
in k, retaining qualified L328; unrestricted changes remain open.
[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_index|An
integer-preserving expansion of (1,3,1,1)]] supplies a full decorated
context bound for the guarded P/R/V family, a period bound using
L328, and a separate exclusion using the published all-m cycle floor
with its computational qualification. Rational controls defeat an
automatic geometric supplier of its order guard. Neither result
covers arbitrary old suffixes or proves the whole boundary acyclic.
