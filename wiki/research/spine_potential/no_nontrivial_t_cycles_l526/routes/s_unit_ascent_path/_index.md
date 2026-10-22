---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path
desc: |
  Open end-to-end map: the S-unit ascent to the G0 kill -- from the
  exact cycle equation through the Christoffel kernel and the
  closed defect shells (area 1 held; area 2 candidate, rows
  open with no tier) to a global moving-target gcd upper bound
  composed with a certified finite remainder. Genuinely distinct
  from corner_integrality_path: no m = 92 pinning, no corner
  window, no per-m ladder. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T16:45:00Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/evidence/_index|evidence/]]: Exact GF(2)[t] verification of the link-8 function-field falsifier:
at the cells (K, A) = (2^k - 1, 2(2^k - 1)) primitive words exist
whose gcd with Delta_t = t^A + (1+t)^K has degree >= A/2 (k = 3, 4;
exhaustive at k = 3, pinned witness at k = 4), against exhaustive
off-family controls where the ratio stays small. The char-2
Frobenius is the mechanism.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|parse_collapse/]]: Literal two-standard-block parse identity, its conditional exclusion cap,
and exact limits of its proposed global use. The block count and cell
factor are unbounded even in a narrow corridor; every such parse stays
at m=A-K. Includes a shell-containment counterexample, the function-field
comparison, and the fixed-K Levin specialization with an effective K=2
base case. Author-recorded.

***

**Status: open.**

An end-to-end map on the G0 kill, per the map form of `docs/anatomy.md`:
an ordered chain from the corpus as it stands to the fall, one link per
numbered entry — held links to live rows (tier read live, never
strengthened, scope-qualified), gap links naming their owners. Lead
language throughout — the map asserts navigation, never standing. It is
genuinely distinct from
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|corner_integrality_path]]:
it does not pin cycles to m = 92, close the corner window by
computation, or iterate Hercher's band — it ascends from exact
Bohm-Sontacchi divisibility toward a global moving-target gcd bound.

## The chain

1. **Held — [[theory/g0_cycles/L1_cycle_bijection/_index|L1]], the cycle
   bijection (tier 1).** Positive charter-map cycles and shortcut-T
   cycles determine each other with odd elements preserved and the
   trivial cycle corresponding, so excluding every nontrivial shortcut
   cycle proves exactly L526 and, through L315, supplies the G0
   conjunct. No stepwise orbit identity across the two maps is
   inferred.
2. **Held — [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]],
   the exact cycle equation (tier 1).** Every positive T-cycle supplies
   positive integers A, K, an admissible word w, and
   x_0 (2^A - 3^K) = rho(w) with 2^A - 3^K > 0. A global proof that
   gcd(rho(w), 2^A - 3^K) < 2^A - 3^K for every nontrivial cycle-shaped
   word excludes every such cycle — this is where the route consumes
   the integrality defect Delta = 2^A - 3^K > 0.
3. **Held — [[theory/g0_cycles/L375_c1_kernel/_index|L375]], Christoffel-base
   coprimality and the loophole cells (tier 0).** At every reduced
   slope in the corridor, every rotation of the lower Christoffel word
   has gcd(rho, D) = 1, and concatenation powers can support integer
   cycles only for the three classical |D| = 1 words. This supplies the
   exact zero-defect base and isolates the allowed loopholes. L337's
   broader transport catalog is live only at tier 0 and is not part of
   this map's warrant; the consecutive Wronskian identity the next
   links need is carried inside L372.
4. **Held — [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368]] and
   [[theory/g0_cycles/L372_area1_shell/_index|L372]], the closed initial
   shells (tier 0, in their stated scopes).** L368 excludes positive
   cycles wholly contained in one dyadic block; L372 excludes every
   seam/wrap rotation with one signed unit height defect at every
   convergent level j >= 3, consuming L328 only for its tail. These are
   complementary low-complexity closures, not a partition of all cycle
   words. The composed held prefix carries tier 0 and warrants nothing
   about the target while the gaps below stand.
5. **Gap — close the complete metric area-2 shell (owner:
   [[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|the
   two_defect_frontier door]]).** The two halves have swapped states.
   The single-seam component is landed stronger than posed:
   [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]
   (candidate proof awaiting audit, `depends_on: [L328, L372]` —
   L328 tier 1, L372 tier 0, read live) closes it at EVERY magnitude
   mu <= mu_max(j), not just mu = 2, at every convergent level
   satisfying L372's master condition Cond+(j), with every mu >= 2 word
   letter-invalid — zero cycle-exclusion content above the unit
   case, and the shell's true difficulty index shown to be the seam
   count r (r moved seams give exactly r + 1 collapse monomials),
   not the metric area. The two-distinct-unit-defect component's
   dossier ([[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]])
   is CANDIDATE-REPAIRED, its filed audit ungraded: after the
   commissioned audit refuted the old bridge (Lemma SZ underived, margins short
   by an exact 0.003433), Lemma SZ was re-derived at exact integer
   predicates (49 q_{j+1} / 16 q_{j+1}) with every constant carrying
   its integer witness; the repaired cover closes the whole family —
   per-configuration verdicts on the full residual including all
   2514 resisting straddles at j = 7 (the straddle instrument turned
   out to be the mixed X2 = (1,0) shift already in the three-shift
   cover); the straddle-class census stands on
   [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/_index|the
   lead]]. Both halves of this link hold candidate uniform proofs on
   open rows with no tier. The link flips to held when the repaired
   L576 and L587 both hold verified tiers. Verification state: L576's
   repaired dossier survived one independent fresh-context audit
   (refutation failed; harness and report at its `evidence/verify/`),
   filed pre-adjudication and ungraded, and a second-cycle verdict
   found the repaired Lemma SZ's "j >= 4" header refuted-as-stated,
   narrow, restated to j >= 6 with j = 4, 5 closed by the finite scans;
   L587's first-cycle statement-surface refutations are repaired in
   place, its wrap nu = -1 size estimate is written at candidate (the
   verifier's 922-row scan is corroboration, not the warrant), and its
   second and third cycles returned narrow refuted-as-stated verdicts
   on dossier record surfaces with no counterexample, the
   keeper-currentness repair still owed.
   Instrument note (amended): the endpoint-uniformity mechanism
   "margins grow with j" is FALSE —
   exhausted at j = 15 (10,590,715 inner-edge rows + 8 terminals,
   factor-4 certificate passing at floor ratio 14 < the 24.99 of
   j = 13) — so uniformity must ride the fixed coefficient
   inequality itself: the binding comparison is (K1) with decision
   number 1.3119622768538688 (the 197/60 display carries factor-5.26
   slack), L328 enters exactly twice ((S) tail + Cond tail), and a
   direct audit of that inequality is the theorem route. Audit
   fence: the top-pair 32|D''| branch (e_2 = 3) first attains at ODD
   a_j = 1 levels, which the j = 6 machine layer never exercised —
   any audit range must contain an odd a_j = 1 level; and
   q_{j+1} < 360 q_j at every known level, so instance sampling can
   never audit the tail exponent — sampling-shaped tail audits are
   rejected at design time.
6. **Gap — area-3 ascent with the sign boundary explicit (owner:
   [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/new_arithmetic/_index|the
   new_arithmetic door]]).** What must exist: a faithful collapse and
   exclusion for the area-3 partitions (three units; a unit plus a
   magnitude-2 defect; one magnitude-3 defect), with the statement of
   where sign or solutionhood first enters. Regrading fold (scoped):
   the one-magnitude-3-defect partition is letter-invalid whole
   (r = 1, mu = 3 — inside L587, cycle-vacuous); the
   unit-plus-magnitude-2 partition RETAINS letter-valid content
   (witness at j = 4: seams (4, 5), deltas (+2, +1) give the
   letter-valid word (2,1,2,3,1,1,1,2,1,2,2,1), metric area 3); the
   three-units partition is the r = 3 frontier that L372 clause (ii)
   names. The staircase law (n+1 normalizations for n defects) is
   the recorded first construction step; L372's Theorem S forbids
   silently extending a sign-uniform shell claim through area 4, and
   the twin-area convention (fixed 4 vs minimized 3) must be pinned
   first. Closing it tests whether the normalization instrument
   scales beyond one stratum. The exact three-component statement
   now exists, with the r = 3 reduction
   U_3(j) <== Cond_3(j) OR UC_mS(j,3) OR B_3(j) and the mixed
   stratum's exact obligation (the two (M+)/(M-) families of Lemma
   M21), all on the
   [[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
   door — the r = 3 executor; this gap's owner is unchanged. The
   magnitude-3 partition being cycle-vacuous (L587's row) narrows
   this gap's "what must exist" to the two live strata: the
   three-unit component (the door's UC_mS obligation at
   Cond_3-failing levels) and the mixed component (the door's bar
   item 6).
7. **Gap — convert bounded-defect ascent into a global word
   decomposition (owner:
   [[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|the
   bcz_gcd_upper_bound door]]).** Theorem M keeps every fixed-area
   shell inside a top block-count band, so closing areas 2 and 3 alone
   never approaches arbitrary cycle words. What must exist: a finite
   rank/run decomposition or exceptional-locus theorem writing every
   remaining cycle-shaped rho(w) as a controlled moving-target S-unit
   sum with complexity parameters acceptable to a gcd theorem — the
   step that turns the low-area mechanism into base cases of a genuine
   global induction. The
   [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|literal two-block reconstruction]]
   supplies a valid conditional identity and cap, but its literal term count
   and cell factor are unbounded and its language omits every word with a
   letter above 2. It therefore does not supply this global link. The
   associated source comparison gives the fixed-K Levin specialization and
   an elementary effective K = 2 bound off A = 2b. The live replacement
   interface is control of the exceptional loci or complexity of the general
   1-run collapse; a K = 3 small-group test probes the arithmetic input
   before any claim at unbounded rank.
8. **Gap — effective moving-target gcd upper bound (owner: the
   bcz_gcd_upper_bound door).** What must exist: an effective estimate,
   off the classified trivial-necklace powers,
   log gcd(rho(w), 2^A - 3^K) <= eps A, with constants strong enough
   that L328's lower control on |2^A - 3^K| makes the gcd strictly
   smaller than the conductor outside a computable finite range. It
   would exclude every sufficiently large nontrivial cycle directly by
   L2. First step: quotient/nondegeneracy control for the collapsed
   two-defect family — the recorded obstruction is that an unrestricted
   quotient t blocks direct application of the published effective
   4-term results (Bajpai–Bennett), and L184's proper-subsum theorem
   cannot be imported until the sums are proved proper subsums of an
   actual cycle equation.
9. **Gap — certify the effective finite remainder (owners:
   [[research/g0_cycles/conditional_cycle_length_floor_l4/doors/kernel_verified_floor/_index|L4's
   kernel_verified_floor door]] and the BCZ door).** The gcd theorem
   must emit an explicit numerical threshold; a verified
   falls-below-start certificate through that threshold — or an
   exhaustive exact word certificate derived from it — closes the
   finite complement. L4 is proved only as a conditional implication on
   its named computational inputs and does not promise its present
   2^71 floor exceeds the future threshold. First step: threshold
   extraction, then a kernel-audited floor matched to that exact
   number.
10. **Gap — compose to L526 (owner: L526).** Once links 5–9 exist, any
    hypothetical positive nontrivial T-cycle supplies the L2 equation:
    below the certified threshold it dies at link 9, above it it
    violates the gcd bound at link 8, and L1 returns exactly the
    sanctioned G0 statement. The first composition audit checks
    positivity, rotation, the trivial-necklace exceptions, and every
    threshold inequality before this final link can flip to held.

## Ordered gap list

The posed sub-problem of record is link 5's residue (the audit + the
magnitude-2 leg). Dependency order: 5 -> 6 -> 7 -> 8 -> 9 -> 10; link 8
can be attacked in parallel as theory but cannot be consumed before
link 7 supplies the uniform family and quantifiers.

## Sign-site

At links 2 and 5 the +1 enters through rho, the accumulated
inhomogeneous carry; its fingerprint after the unit collapse is the
Wronskian monomial (-1)^j 2^{p_j + p_{j-1} - 2}. At link 8 positivity
enters through D = 2^A - 3^K > 0 and the nondegeneracy/sign structure
of an actual cycle equation. Area 4 is a sign wall, never another
sign-blind shell rung.

## Weakest joint and first probe

The weakest joint is the jump from link 5 to link 8: a fixed-rank
collapsed congruence is not a fixed-coefficient S-unit equality, and
arbitrary cycle words have unbounded rank. L576's evidence records the
concrete falsifier of the shortcut (the moving quotient and the generic
five-monomial count), so link 7 is mandatory — without it this is a
bare arrow-chain, not an end-to-end map.

The literal standard-block proposal has a precise boundary: its telescoping
identity survives exact checks, while global coverage and a uniform bound on
its own positive block sum fail. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/scope_and_uniformity|quantified obstruction]]
exhibits omitted words at every fixed m and distinguishes the top m-band
from the smaller metric shells. For m >= 2 the displayed omitted family
is a one-defect circuit word, so the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral circuit argument]]
already excludes its integer realizations at its stated source-qualified
standing. The parser obstruction concerns the unrestricted word domain;
it does not demonstrate failure on the surviving integral target.
Additive carry merging and reductions using integer solutionhood remain
open, as does the unbounded-run link.

## Conditional hypotheses (the Vojta/moving-gcd overlay)

What the strongest conditional hypotheses would and would not yield at
links 7–9, recorded so nobody repeats the survey. The subspace-school
moving-gcd family (Bugeaud–Corvaja–Zannier, Corvaja–Zannier, Levin;
conditional completion = Vojta for blowups, Silverman 2005, with Levin's
Theorem 1.14, p. 503, unconditional for blowups of nonsingular
projective toric varieties in general position) is the ONLY
conditional family in the published record aimed at this route's
integrality channel `gcd(ρ, Δ)` — the channel that size estimates cannot
fake. Even granting Vojta IN FULL: link 7 stands (the entire conditional
inventory is RANK-BLIND — it covers fixed-rank families, and
unbounded-rank decomposition is exactly what link 7 must supply — the
lane's hardest mapped fact), and link 9 stands (there is no explicit
Vojta; the BCZ genre's ineffectivity — its own Remark 5 — is inherited
by every conditional completion, and its Remark 2 shows fixed-shape gcds
not `O(n)` — infinitely often superpolynomial under standard prime
conjectures, and unconditionally by Adleman–Pomerance–Rumely as Levin,
p. 495, recalls — so the slack is tight, not lazy).
Unconditionally the family is mean-only at this site: the target height
violates every `o(h)` moving-target hypothesis, and the anchor-zone
windowed form is conditional and covers only the planted stratum.
Direction of the overlay: weaker-but-informative; its bridge obligation
is links 7 and 9 exactly — a conditional-hypothesis attack on this route
that does not first pose those two links is already ruled dead here.

## The function-field fence at link 8

Link 8's target shape — `log gcd(rho(w), 2^A - 3^K) <= eps A` off the
trivial-necklace powers — is FALSE over F_2[t], with committed witnesses.
Transcribe `2 -> t`, `3 -> 1 + t`, so a word `w = (l_1, ..., l_K)` has
carry `rho_t(w) = SUM_i (1+t)^{K-i} t^{e_{i-1}}` (`e_j` the partial
letter sums) and conductor `Delta_t = t^A + (1+t)^K` — the exact
analog of the integer pair. At the cells
`(K, A) = (2^k - 1, 2(2^k - 1))` primitive words exist whose gcd with
`Delta_t` has degree a bounded fraction of the cell size: exhaustively,
`deg gcd = 8 >= A/2` at `k = 3` (witness `(6, 2, 1, 1, 1, 1, 2)`, 14
attainers), and the pinned primitive witness
`(1, 1, 1, 1, 1, 1, 1, 2, 2, 6, 5, 2, 2, 3, 1)` reaches
`deg gcd = 18 >= A/2` at `k = 4`; at the base cell `k = 2` the maximum
is degree 2, attained i.a. by `(1, 1, 4)` whose ENTIRE carry divides the
conductor. Off the family the same exhaustive computation stays small —
maxima 4, 0, 4, 2 at the control cells `(7, 13)`, `(7, 15)`, `(6, 12)`,
`(5, 10)`, every one strictly below `A/2` — so the linear-in-`A` gcd
degree is a property of the cell family, not of function-field words at
large. The mechanism is the char-2 Frobenius
`(1+t)^{2^k} = t^{2^k} + 1`, which has no integer analog; `evidence/`
re-verifies all of it in exact GF(2) arithmetic.

What the fence yields (a standing negative-space instrument on the gcd
channel): every RING-GENERIC link-8 mechanism — any argument that would
be valid verbatim over F_2[t] — is pre-killed by these witnesses, so an
attack on link 8 must explicitly consume the archimedean place, char-0
p-adic analyticity, or BCZ-torsion smallness, and a proposed mechanism
that cannot name which of the three it consumes is already ruled dead here.
The fence is twin-safe (a statement about mechanism shape, never about
the sign of Delta), and it is itself a lens instrument: it names the
required +1/archimedean consumption. Upgrade path: transcribe the
[[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|bcz_gcd_upper_bound]]
door's Padé-staircase rung through the fixture — a staircase argument
that survives the transcription is ring-generic and dead on arrival; one
that breaks exactly at the Frobenius names its char-0 consumption.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/function_field|literal parse comparison]]
applies this fence to the conditional link-7 cap. Its formal identity
transports, with Wronskian factor 1+t retained, but the two primitive
witnesses have no such parse and the integer corridor does not imply its
degree-norm analogue. Thus the restricted cap survives this test without
supplying the global gcd bound that the witnesses refute.
