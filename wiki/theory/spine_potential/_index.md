---
name: theory/spine_potential
desc: |
  Monovariant certificates for the Collatz system: the windowed
  descent schema and map bridges, the certificate schemas and the
  impossibility theorems that closed the symbol-reading family, and
  the entry-sequence family line, together with the three-front
  decomposition L315 (the conjecture is equivalent to the kills G0,
  G1, and G2') and its open kill shells L526 to L529.
tags: []
sources: []
created: 2026-07-23T11:43:30Z
updated: 2026-10-22T05:36:39Z
---

# theory/spine_potential

[[theory/_index|..]]

[[theory/spine_potential/L112_germ_channel_lockin/_index|L112_germ_channel_lockin/]]: L112 (germ channel lock-in, stage 2): entry at exact depth d
locks the orbit to the germ's channel through a divergence
block at consumed = d + (A-B)^+ >= d; in-horizon arrivals at
other germ points are capped at the local height except at
ties (depth >= H+1, unbounded), and the boundary consumed = d
is inhabited at every target depth. Episode budget
sum(d_i - r_i) <= e(K), r_i <= H_max = 5, and 2^{e(K)} <= 4^p
n_0 exact on prefixes. Proved; map: Syr.

[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142_syracuse_wedge_price/]]: L142 (Syracuse wedge price): on 3n+1, every off-base
non-descending span of p odd steps has total halvings
4e <= 7p - 1 (certificate 10^4 < 3^4 * 2^7) -- a quarter-bit
deficit per odd step below the 2-bit line; at or above natural
rate (e >= 2p) descent is forced. On 5n+1 the line flips
(ceiling 2e <= 5p - 1): the deficit is 6-specific. Composed
with the L112 episode budget it is the LP hook. Proved; map:
Syr, 5n+1 mirror in-statement.

[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143_negation_mirror_transfer/]]: L143 (negation mirror transfer): no valid descent certificate
for 3n+1 over the ingredient dialect has a check set invariant
under the mirror substitution (cells r -> -r, valuation anchors
c -> -c, step data b -> -b): a sign-invariant valid certificate
would certify 3n-1 descent on Z_{>=1}, refuted by the realized
3n-1 cycle {5, 7, 10}. Kills b-blind (word-only) certificates
outright and forces every candidate to spend a mu-breaking
check. Proved; map: shortcut T_{a,b}, 3n-1 falsifier
in-statement.

[[theory/spine_potential/L24_windowed_descent_schema/_index|L24_windowed_descent_schema/]]: L24 (windowed descent schema): windowed/amortized strict decrease
of a well-founded-valued potential forces every orbit of an
abstract map to its target. The reduction interface for all
monovariant certificates. Proved; map: abstract.

[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25_reaching_one_equivalence/]]: L25 (map bridges): reaching 1 is equivalent across the charter map
C, the shortcut map T, and the Syracuse odd-to-odd map Syr; hence a
windowed-descent certificate for T or Syr proves the charter
conjecture. Proved; map: C/T/Syr.

[[theory/spine_potential/L26_schema_v1_reduction/_index|L26_schema_v1_reduction/]]: L26 (schema v1 reduction): a schema-v1 certificate -- a finite,
exactly-checkable list of residue-class window obligations for the
gauged size potential, with verified base cases -- implies that
every C-orbit reaches 1. The finite-obligation framework theorem.
Proved; map: Syr -> C.

[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27_schema_v1_impossibility/]]: L27 (schema v1 impossibility): for every alpha > 0 the potential
n^alpha * gamma(n mod 2^tau) strictly increases over every L-block
window from odd n with t(n) >= L + max(tau, 1), and no schema-v1
certificate (the alpha = 1 member) exists -- the trailing-ones
chains (integer shadows of the 2-adic fixed point -1 of T) defeat
every finite partition, every window choice, and every
bounded-depth gauge. Proved; map: Syr.

[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28_excursion_obstruction_105/]]: L28 (excursion obstruction at 105): on the class 105 mod 128 the
first-return-to-t=1 window strictly increases EVERY potential
n^alpha * g(t(n)) -- run-based amortization is dead for all
trailing-ones gauges -- while a straddling window passes, so the
potential family itself survives. Proved; map: Syr.

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315_reaching_one_iff_kills/]]: L315 (reaching-one iff): the charter conjecture is equivalent to
the conjunction of the three kills -- G0 (no nontrivial T-cycles,
L526), G1 (tower kill, L527), and G2' (top-density kill, L528).
The program's three-front decomposition as one claim; the
equivalence is kernel-proved (`Collatz.L315.claim`, tier 2: the
whole-statement fidelity audit and its grade are filed under
evidence/verify/) while all four component targets stay open.
Proved; map: C/T.

[[theory/spine_potential/L37_vt_transition_structure/_index|L37_vt_transition_structure/]]: L37 ((v,t)-transition structure): trailing-ones t is read off
exactly t+1 low bits; the spine t >= 2 is deterministic (v = 1, t
drops by one) precisely for maps with a - b = 2; branching lives
only at t = 1, and each landing (v,t') is exactly one residue
class mod 2^(v+t'+1), all realized, densities tiling the odds.
Proved; map: Syr.

[[theory/spine_potential/L38_schema_v2_reduction/_index|L38_schema_v2_reduction/]]: L38 (schema-v2 reduction): certificates built from symbol-reading
stopping rules -- firing (O1), one uniform margin (O2), base cases
(O3) -- imply the conjecture; fixed-length global rules are the
bounded special case; all unbounded arithmetic is localized into
(O1). Proved; map: Syr -> C.

[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39_negative_cycle_shadows/]]: L39 (negative-cycle shadows kill the give-back rule): on both
negative recharge cycles of Syr the give-back rule never fires;
their integer shadow classes, realized at every depth, carry
non-firing windows on which every potential n^alpha g(t(n)) grows
geometrically, so give-back (O1) cannot be discharged by congruence
input within the finite-residue fragment of the schema-v2 partition
scope. Proved; map: Syr.

[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526_no_nontrivial_t_cycles/]]: L526 (G0 kill, no nontrivial T-cycles): the only T-cycle in
Z_{>=1} is {1, 2} -- every positive T-periodic point is 1 or 2.
One of the three fronts of the L315 decomposition. Open; map: T.

[[theory/spine_potential/L527_g1_tower_kill/_index|L527_g1_tower_kill/]]: L527 (G1 tower kill): no divergent positive T-orbit has its
checkpoint depths v2(x_k + 1) tending to infinity along pd times
-- the cascade/tower horn of divergence, stated on the repaired
H1 form. One of the three fronts of the L315 decomposition. Open;
map: T.

[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528_g2_prime_top_density_kill/]]: L528 (G2' top-density kill): no divergent positive T-orbit has a
bounded-depth pd subsequence -- the top-density horn of
divergence, qualitative form. One of the three fronts of the L315
decomposition. Open; map: T.

[[theory/spine_potential/L529_no_divergent_orbit/_index|L529_no_divergent_orbit/]]: L529 (no divergent orbit, G-div): no positive T-orbit tends to
infinity. Equivalent to the conjunction of the two horn kills
(L527 + L528); the divergence notion the spine shells share lives
here. Open; map: T.

[[theory/spine_potential/L606_halving_realizer_correctness/_index|L606_halving_realizer_correctness/]]: L606 (the halving realizer): the five-state division-by-two relation
on the base-3/2 tape is correct on ALL of L_{3/2} — externally
restricting both tapes to canonical words, its graph is exactly
{(⟨2n⟩, ⟨n⟩) : n >= 0} — and the restricted halving function is
strictly right-sequential: a total 9-state deterministic
transduction with no final-output function and output delay exactly
2, optimal. Five and nine states are realization counts, not
minimality claims. Map: T.

[[theory/spine_potential/L607_transducer_carry_sustainability/_index|L607_transducer_carry_sustainability/]]: L607 (carry sustainability on the halving machine): the exact
restatement of L527's kill demand as terminal-carry accounting on
the base-3/2 halving machine — divergence is exactly the deficit
tending to infinity, and L527 is equivalent to: no positive orbit
has both an H1-TENDING printed schedule (L577(E) form) and deficit
tending to infinity. With the mean pin, the height-fenced 11-ban,
and the realized-side laws through the thin-set (G3) structure, as
recorded on the working lead. Map: T.

[[theory/spine_potential/L608_occupancy_residue_pincer/_index|L608_occupancy_residue_pincer/]]: L608 (the occupancy-residue pincer): the drift arm of the three-arm
composition is empty, by an entropy/residue pincer with explicit
absolute constants — a high-odd parity prefix is entropy-rare and
residue-thin (N22), so divergent-orbit class occupancy is sublinear
(`V_k < s_k/k^2`, `k >= 4000`), forcing `sum_i d_i < 6001` and
`|D_N| < 6003` and making N20.2 effective. All
divergence-conditioned; H1 consumed nowhere; critical slowness NOT
excluded; the arm-2 wall untouched. Map: T.

[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609_lifetime_occupancy_density/]]: L609 (lifetime occupancy density): every divergent positive
shortcut orbit has geometrically sparse class occupancy
(`V_k < s_k lambda^k`, `lambda = 199/200`, `k >= 4078`), lifetime
occupation below `V` in `O(V^(1-eta))` with explicit `eta > 1/81`
(never quoted without the additive `n_4078`), superlinear running
maximum (`liminf log X_T/log T >= gamma > 81/80`), and lifetime
image below `V` of relative density `O(V^(-1/81))`. All
divergence-conditioned; H1 consumed nowhere. Map: T.

[[theory/spine_potential/L62_t_gauge_capstone/_index|L62_t_gauge_capstone/]]: L62 (t-gauge capstone): no schema-v2 certificate exists for
n^alpha g(t(n)) under symbol-reading stopping rules -- global or
class-adaptive, over any finite residue partition of any moduli,
and over the admitted memoryless/uniform-family scopes. Mechanism:
in-class expanding words plus a case dichotomy (never fires: L39's
two-pronged kill, density prong L31-conditional; fires: outright
(O2) violation on a realized window). Residual gaps stated on-page.
Proved; map: Syr.

[[theory/spine_potential/L683_garcia_tal_floor/_index|L683_garcia_tal_floor/]]: L683 (the Garcia-Tal FLOOR): every divergent positive shortcut-T
orbit has convergent reciprocal sum over its odd points, and in
fact the full actual-orbit reciprocal sum converges. Imported
composition on Garcia-Tal (1999); survived a sealed independent
six-rung verification; kernel triple Collatz.L683.claim plus an
ungraded non-author fidelity audit; author-recorded (tier 0). No
downstream kill sentence is part of the claim. Proved; map: T.

[[theory/spine_potential/L684_tape_form_cycle_shell/_index|L684_tape_form_cycle_shell/]]: L684: the G0 cycle shell in tape coordinates. The orbit statement L526 is
equivalent to saying that every periodic parity word with a positive
integral 2-adic seed has seed 1 or 2. Equivalent, never a reduction; the
coordinate is the tape coordinate, not the keyhole coordinate. Map: T.

[[theory/spine_potential/L685_tape_form_divergence_shell/_index|L685_tape_form_divergence_shell/]]: L685: the no-divergence shell L529 in tape coordinates. L529 is equivalent
to saying that every parity word satisfying DIV* has a 2-adic seed with
infinitely many nonzero binary digits. Equivalent, never a reduction; the
coordinate is the tape coordinate, not the keyhole coordinate. Map: T.

[[theory/spine_potential/L686_tape_form_g2p_horn/_index|L686_tape_form_g2p_horn/]]: L686: the G2-prime horn L528 in tape coordinates. L528 is equivalent to
saying that every DIV* parity word whose 2-adic seed has finite binary
support satisfies the positional H1 condition. Equivalent, never a
reduction; tape coordinate, not keyhole coordinate. Map: T.

[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687_tape_form_g1_horn_minimal/]]: L687: the minimal G1 tape form. L527 is equivalent to TIF*_min: every parity
word satisfying positional H1 has a 2-adic seed with infinitely many
nonzero binary digits. The DIV* hypothesis is absent. Equivalent, never a
reduction; tape coordinate, not keyhole coordinate. Map: T.

[[theory/spine_potential/L688_tape_form_horn_partition/_index|L688_tape_form_horn_partition/]]: L688: the divergence tape form partitions exactly into the minimal G1 tape
horn and the G2-prime tape horn. DivStarTapeForm is equivalent to
TIF*_min and L528TapeForm. Equivalent, never a reduction; tape coordinate,
not keyhole coordinate. Map: T.

[[theory/spine_potential/L689_tape_form_conjecture/_index|L689_tape_form_conjecture/]]: L689: the charter conjecture entirely in tape coordinates. It is equivalent
to L526TapeForm and DivStarTapeForm, and equivalently to the split conjunction
L526TapeForm, TIF*_min, and L528TapeForm. Equivalent, never a reduction;
tape coordinate, not keyhole coordinate. Map: C/T.

[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690_keyhole_ladder_rigidity/]]: L690: keyhole ladder rigidity. At a single admissible rung the seeds
sharing the keyhole residue with a given seed form exactly a run of
consecutive integer translates, and under the ladder condition (LC) the
whole residue family determines the 2-adic seed up to a translation
ranging over an explicit interval of at most min_j ceil(2^{A_j}/D_j)
values. Coordinate mathematics on the keyhole surface; no kill, no sign
spend.

[[theory/spine_potential/L691_keyhole_ladder_optimum/_index|L691_keyhole_ladder_optimum/]]: L691: the exact optimum of the keyhole translation group. The seeds 0 and
1 share the zero residue family at every admissible rung (the universal
adjacent collision, kernel-backed), so no ladder makes the reading
injective on Z_2; the floor is attained — on the explicit tight ladder L*
the residue family has exactly one non-singleton fiber, the unavoidable
pair {0,1}, hence is faithful on Z_2 minus {0} and on the whole Collatz
domain. No kill, no sign spend.

[[theory/spine_potential/L692_two_rung_decoder/_index|L692_two_rung_decoder/]]: L692: the sharp two-rung decoder. For every height A >= 5 the joint
keyhole reading (r_{4,3}, r_{A,1}) partitions Z/2^A into singletons plus
the single unavoidable pair {0,1} — heightwise-finite faithfulness: one
fixed anchor rung plus a single tight rung per height already decodes,
so any cofinal set of tight heights carries the full parity word of
every seed outside {0,1}. No kill, no sign spend.

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|L693_bare_spine_fiber_enumeration/]]: L693: reading-only fiber enumeration on bare spines. On any cofinal
admissible (LC) spine the readings plus the public rung schema
enumerate the exact seed fiber — the lift filter is exact at every
depth, validity equals realizability (Koenig), bonding is injective
and stabilizes, and the fiber is a run of consecutive integer
translates of size at most min lift count. Finite binary support is
constant on every fiber; the exceptional census is exactly empty.
No orbit content, no kill.

[[theory/spine_potential/L694_bare_spine_composition/_index|L694_bare_spine_composition/]]: L694: the conditional bare-spine composition. On the explicit lossy
spine L(6) — proved cofinal, admissible, (LC), no tight rung — the
Collatz conjecture is equivalent to three bare-spine iff-components
G0 and G1 and G2P, quantified over valid readings and every
enumerated fiber member, with no lift index; per-shell L526/L527/
L528/L529 iffs componentwise. Conditional, in-statement, on exactly
the tier-0 rows: L601 and L684-L689 statement fidelity plus L690.

[[theory/spine_potential/L714_keyhole_form_conjecture/_index|L714_keyhole_form_conjecture/]]: L714 (the keyhole iff): the charter conjecture is equivalent, over
every spread ladder, to three open conjuncts in the keyhole coordinate
-- the sign/integrality bit of Delta = 2^A - 3^K read at the wild
place 2 -- (G0-K), (G1-K), (G2P-K), with (DIV-K) their horn partition.
The conjunction is the keyhole form of the conjecture; this row's
proposition is the equivalence -- L315 re-coordinated, direction
equivalent, the bridge an open obligation. Open, no tier; no conjunct
asserted. Map: C/T.

[[theory/spine_potential/L92_renormalized_value_identity/_index|L92_renormalized_value_identity/]]: L92 (renormalized value identity): along any Syracuse orbit the
renormalized value y_p = x_p 2^{e_p}/3^p satisfies an exact
additive identity; on a level-W marginal prefix the orbit grows
linearly two-sided with explicit rational constants. Foundation
of the entry-sequence family line. Proved; map: Syr.

[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93_entry_sequence_realizer/]]: L93 (entry sequence realizer, stage 1): every finite valuation
word is exactly one nonempty odd residue class, with exact
divergence depth at the first differing block; hence for any
fixed expanding word and any finite depth schedule an explicit
positive integer orbit chains shadow entries at the prescribed
depths with certified exits. Finite symbolic chaining is
unobstructed. Stage 2 (mixed words) open; map: Syr.

[[theory/spine_potential/L976_floor_no_cofinal_tameness/_index|L976_floor_no_cofinal_tameness/]]: L976: no divergent positive T-orbit is cofinally tame -- for every
start and every fixed W it has only finitely many W-tame times. The
composition of L683 (FLOOR, tier 0) with L325(e) (DIV-CLOSE, tier 1),
bounded by L683's standing. Map: T.

***

The spine-potential area asks the oldest question one can ask of the Collatz
system in modern dress: is there a potential -- a well-founded-valued
quantity, allowed to descend in amortized windows rather than at every step
-- whose descent certificate would force every orbit to 1? The area's
mathematics has three strata.

**The reduction interface.** An abstract windowed-descent schema
([[theory/spine_potential/L24_windowed_descent_schema/_index|L24]]) converts any
certificate (W, Phi, m) with pointwise window verification into global
convergence; it is proved once, is equivalent to convergence rather than a
step toward it, and is therefore an interface, never evidence. The map
bridges ([[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]]) prove
that reaching 1 is equivalent across the charter map C, the shortcut map T,
and the Syracuse odd-to-odd map Syr, so a certificate stated for T or Syr --
where the arithmetic is cleanest -- transfers to the charter conjecture.
Conventions fixed by these two pages hold across the area: C(n) = n/2 or
3n+1; T(n) = n/2 or (3n+1)/2; Syr(n) = (3n+1)/2^{v(n)} on odd n with
v(n) = v2(3n+1); odd(n) the odd part. Step counts and cycle lengths are not
comparable across the three maps; only the reaching-1 predicate transfers.

**Certificate schemas and their impossibility theorems.** On top of the
interface the area erects concrete finite certificate schemas -- residue
classes crossed with block windows and bounded-depth gauges, then stopping
rules as certificate data -- and proves them empty: trailing-ones chains
defeat every finite partition, window choice, and bounded-depth gauge, and
the closure extends through the (v,t)-transition structure, negative-cycle
shadows, and a capstone impossibility for symbol-reading orbit gauges.
Killed here means a theorem, not a failed search.

**The entry-sequence family line.** Beyond symbol-reading rules the area
holds the renormalized-value identity, the entry-sequence realizer,
germ-channel lock-in, the Syracuse wedge price, and the negation-mirror
transfer -- the machinery of the one direction the impossibility theorems
leave live: a mechanism tracking the orbit's actual entry sequence within an
explicit budget.

**What stands.** The interface stratum is complete: L24 and L25 are proved by
self-contained arguments with green machine evidence and stand at tier 1 on
the refutation reviews filed under their `evidence/verify/` -- the
declarations named in their `lean:` fields exist in the Lean corpus and pass
the axiom audit, and tier 2 stays open because no independent whole-statement
fidelity audit of either is retained. The three-front decomposition
([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]) is
kernel-proved (`Collatz.L315.claim`) and holds at tier 2, its whole-statement
fidelity audit and grade retained under its `evidence/verify/`, relating the
charter conjecture to the three kill shells, which remain open by design. The certificate stratum is closed through its capstone:
the framework theorem ([[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]),
its emptiness theorem
([[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]]), the excursion
obstruction ([[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]]), the
shared (v,t)-frame ([[theory/spine_potential/L37_vt_transition_structure/_index|L37]]),
the schema-v2 reduction
([[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]), the negative-cycle
shadows ([[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]), and the
t-gauge capstone ([[theory/spine_potential/L62_t_gauge_capstone/_index|L62]]) are
proved, with the capstone's residual family gaps stated on its page. Of the
family line, the foundational renormalized-value identity
([[theory/spine_potential/L92_renormalized_value_identity/_index|L92]]), the stage-1
entry-sequence realizer
([[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]]), germ-channel
lock-in ([[theory/spine_potential/L112_germ_channel_lockin/_index|L112]]), the Syracuse
wedge price ([[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]]), and the
negation-mirror transfer -- the family line's outer fence
([[theory/spine_potential/L143_negation_mirror_transfer/_index|L143]]) -- are proved,
the identity and the wedge price additionally kernel-checked
(`Collatz.L92.claim`, `Collatz.L142.claim`); L93 stands at tier 1 on the
refutation review filed under its `evidence/verify/`, and the other four are
author-recorded at tier 0. The claims named above carry green machine
evidence. The later rows -- the halving realizer and the occupancy line
([[theory/spine_potential/L606_halving_realizer_correctness/_index|L606]]-[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609]],
whose evidence lives under the `derivation/evidence/` packages their cards
name), the Garcia-Tal floor
([[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], kernel triple
`Collatz.L683.claim`), the tape forms
([[theory/spine_potential/L684_tape_form_cycle_shell/_index|L684]]-[[theory/spine_potential/L689_tape_form_conjecture/_index|L689]])
and the keyhole and bare-spine rows
([[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]]-[[theory/spine_potential/L694_bare_spine_composition/_index|L694]])
-- are proved and author-recorded at tier 0; the keyhole iff
([[theory/spine_potential/L714_keyhole_form_conjecture/_index|L714]]) is open.

**What remains.** No claim of the area is unfiled. What remains is
carried on the claims' own pages: the three kill shells and the
divergence shell (L526-L529), open statements by design; the
keyhole iff (L714), open on its bridge obligation;
the honest doors out of the closed certificate family --
adaptive rules over unbounded families reading non-symbol structure,
positional and mixed-adic potentials, value-reading rules -- and the
family line's open programs (stage-2 mixed words, the regime-II
obligation search, the per-floor deficit sharpening, the
component-level blindness and break-localization programs behind the
mirror transfer).

**The amortization interface layer.** The amortization interface
layer has no claim folder here: its entire content is a pointer to a
proved Lean artifact rather than a stated proposition, so it is not
filed as a claim. The mechanism it points at — D3's attained max
with certified stopping, the pd (present-dominated) predicate, and
the potential Phi(x) = x^24 2^{5 D3(x)} — is consumed as defined
objects by the wall corridor pages that read it; those objects are
kernel-defined in L527's statement shell, and their kernel warrant
flows through the corpus audit manifest. No claim of this area or
any other asserts tier on the interface layer's account.
