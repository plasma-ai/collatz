---
name: theory/spine_potential/L714_keyhole_form_conjecture
desc: |
  L714 (the keyhole iff): the charter conjecture is equivalent, over
  every spread ladder, to three open conjuncts in the keyhole coordinate
  -- the sign/integrality bit of Delta = 2^A - 3^K read at the wild
  place 2 -- (G0-K), (G1-K), (G2P-K), with (DIV-K) their horn partition.
  The conjunction is the keyhole form of the conjecture; this row's
  proposition is the equivalence -- L315 re-coordinated, direction
  equivalent, the bridge an open obligation. Open, no tier; no conjunct
  asserted. Map: C/T.
tags: []
sources: []
id: L714
statement: |
  Map convention: `C(n) = 3n+1` for odd `n` and `C(n) = n/2` for even
  `n`; `CollatzConjectureC` is the charter statement that every positive
  C-orbit reaches 1. `T(x) = (3x+1)/2` for odd `x` and `T(x) = x/2` for
  even `x`, on `Z_{>=1}`; a parity word `w : N -> {0,1}` records parity
  before each T-step. TAPE (L601's kernel vocabulary, verbatim):
  `O_N = sum_{k<N} w_k`; the cylinder carry `C_0 = 0`,
  `C_{N+1} = 3^{w_N} C_N + w_N 2^N`; the seed
  `nu(w) = lim_N (-C_N 3^{-O_N}) in Z_2`; `G_N = (3^{O_N} + C_N)/2^N`
  and `DIV*(w) :<=> G_N -> infinity`; the run depth
  `runDepth(w, k) = min{r >= 0 : w_{k+r} = 0}` (`infinity` when the tail
  from `k` is all ones); position `k` is pd (present-dominated),
  `WordIsPd(w, k) :<=> forall j >= 0:
  3 runDepth(w, k+j) <= 3 runDepth(w, k) + 2j`; `H1(w)` is L601's
  `WordH1` in implication form, `forall V exists K forall k >= K:
  WordIsPd(w, k) => V < runDepth(w, k)`, the inner implication vacuously
  satisfied on any tail with no pd positions; `Per(w) :<=> exists p >= 1
  forall k: w(k+p) = w(k)`. KEYHOLE: a rung `(A, K)` with `K >= 1` has
  `Delta = 2^A - 3^K`, conductor `D = |Delta|` (odd), is admissible iff
  `1 < D < 2^A`, and has `Q = floor(2^A / D)`; the keyhole reading of
  `z in Z_2` at an admissible rung is
  `r_{A,K}(z) = [D (z mod 2^A)]_{2^A} mod D`, with `z mod 2^A` and
  `[.]_{2^A}` the least non-negative residues modulo `2^A`, and the
  keyhole bit is its vanishing. A SPREAD LADDER is
  `Lambda = ((A_j, K_j))_{j>=1}` with every rung admissible and `A_j`
  strictly increasing, carrying a distinguished cofinal subsequence `S`
  of indices such that (T) `Q_j -> infinity` along `j in S`, and (S)
  `Q_{j'} < 2^{A_j}` at every pair `j < j'` consecutive in `S`. Writing
  `r_j = r_{A_j,K_j}`, `EZ_Lambda(w) :<=> exists J forall j in S,
  j >= J: r_j(nu(w)) = 0` (the keyhole bit eventually locks along `S`).
  The four keyhole conjuncts -- statements about parity words only, with
  no orbit quantifier, exact integer arithmetic throughout, and no
  measure, density, or height currency in any hypothesis or conclusion
  -- are
  (G0-K) `forall w: Per(w) and EZ_Lambda(w) => nu(w) in {0,1,2}`;
  (G1-K) `forall w: H1(w) => not EZ_Lambda(w)`;
  (G2P-K) `forall w: DIV*(w) and EZ_Lambda(w) => H1(w)`;
  (DIV-K) `forall w: DIV*(w) => not EZ_Lambda(w)`.
  CLAIM (the keyhole iff). For every spread ladder `Lambda` with
  distinguished cofinal subsequence `S` satisfying (T) and (S):
  `CollatzConjectureC <=> (G0-K) and (G1-K) and (G2P-K)`; componentwise,
  the L526 statement `<=> (G0-K)`, the L527 statement `<=> (G1-K)`, the
  L528 statement `<=> (G2P-K)`, and the L529 statement `<=> (DIV-K)`;
  and `(DIV-K) <=> (G1-K) and (G2P-K)`, hence equivalently
  `CollatzConjectureC <=> (G0-K) and (DIV-K)`. An equivalence, never a
  reduction: no conjunct is asserted, and the existence of spread
  ladders is not load-bearing for it and not part of the claim. [map:
  C/T; keyhole coordinate]
status: open
depends_on: [L315, L526, L527, L528, L529, L601]
created: 2026-09-04T07:07:45Z
updated: 2026-10-07T22:43:01Z
---

# theory/spine_potential/L714_keyhole_form_conjecture

[[theory/spine_potential/_index|..]]

***

**Status: open (author-recorded; no tier).** The unified statement of the
program's three fronts, minted as the claim of record from the program
statement
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/_index|keyhole_iff_program]]
(the L315 route that poses the keyhole iff and holds its decomposition,
design constraints, and seams). This card asserts exactly what that page
asserts and nothing more: no conjunct's truth, no kill, no tier movement.
The approach ladder for the iff stays under L315's route and the kills'
own ladders on their shells; this folder carries no `leads/` or `routes/`.

## Significance

The three kills of the
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 decomposition,
kernel-proved at tier 2: the charter conjecture is equivalent to the
conjunction of the three kills]] -- the cycle kill
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]], the tower
kill [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], and the
top-density kill
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] -- are
orbit statements in three working coordinates. This claim rewrites all
three as statements about parity words alone, every one reading the same
single bit: the keyhole bit, the vanishing of the reading `r_j(nu(w))`
along the spread subsequence `S` -- the sign/integrality bit of
`Delta = 2^A - 3^K` read at the wild place 2, the odd conductor `D` being
the tame side (both signs of `Delta` occur; the anchor `(4, 3)` carries
`Delta < 0`). The keyhole bit is exactly the tape's one non-positional
demand: [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] proves `DIV*`
and `H1` positional in full and isolates integrality of `nu(w)` as the
single non-positional input; the iff re-reads that demand as eventual
locking of the keyhole bit along `S`. On periodic words the bit
specializes to the cycle equation's divisibility bit -- the same
no-integral-closure demand the G0 `corner_window` door reads (the
[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/_index|kc_corner_window_weld]]
lead records the `K_C`/corner-window identity), and the G1 front's open
coordinate meets the same bit through the recorded weld `nu_j = R_{N_j}`
([[research/spine_potential/reaching_one_iff_kills_l315/leads/delta_partition_truth_cell/_index|delta_partition_truth_cell]]).
The three fronts' working coordinates meet in the one bit; this row is
where that meeting is a proposition with an id.

The keyhole vocabulary (rung, conductor, admissibility, `Q`, the reading
`r_{A,K}`) is the rigidity claim's,
[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]], consumed
here as definitions; the condition names (T) and (S) and the integrality
rendering `NatKR`, whose word-level reading `EZ_Lambda` is, are the
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|keyhole_shell_rendering]]
lead's (the subsequence `S` and the condition (S) are distinct objects).
Positionality: `r_j(nu(w))` is a function of `w`'s first `A_j` letters
(the classical prefix-residue bijection, attributed on L601's card), so
`EZ_Lambda` is a word predicate; its unbounded tail quantifier is
necessary, not decoration -- no function of any fixed finite family of
keyhole readings decides `DIV*` or `H1` (that lead's finite-reading
impossibility theorem). (G0-K)'s conclusion is the normative seed-frame
form, kernel-nearest via the held `l526_iff_l526SeedForm`, whose
`{0,1,2}` absorbs the harmless seed-0 case (the all-even word, which
L526's own domain `1 <= n` excludes); its words-only restatement via the
prefix-residue bijection is
`w in {0^infinity, (10)^infinity, (01)^infinity}`.

## Relation to L315 -- the open bridge obligation

**Kind and direction.** The two objects on this card are kept distinct.
The *keyhole form* is the right-hand conjunction
`(G0-K) and (G1-K) and (G2P-K)`, the three kills re-coordinated; by the
corpus law's reformulation rule it is a restatement in other vocabulary
of the kill conjunction L315 binds to the conjecture -- neither a
weakening nor an import of an outside tool -- and its implication
direction is *equivalent*: posed neither stronger nor weaker than that
conjunction, conjunct by conjunct with L526, L527, L528, neither side a
reduction of the other. The *proposition of this row* is the equivalence
(the keyhole iff): this row is the bridge claim the rule requires the
reformulation to file as its own claim, filed open, and it is this row
that turns proved when the equivalence lands, the conjuncts staying open.

**The bridge, and its recorded strength: open.** Given L315 kernel-held,
the bridge between L315 and this row is exactly the componentwise iffs
displayed in the statement -- each kill equivalent to its keyhole
conjunct, the L529 shell to (DIV-K) -- and those iffs are this row's
whole remaining proof obligation: `Collatz.L315.claim` supplies
`CollatzConjectureC <=> L526 and L527 and L528`, and the equivalence
follows by substitution. The bridge is held at no recorded strength as a
whole. Its deliverable -- one declaration
`Collatz.Keyhole.claim : CollatzConjectureC <->` the displayed
conjunction, the spread ladder and its distinguished subsequence a
hypothesis-carrying parameter never internally quantified, the four
componentwise iffs sibling declarations, all passing the universal axiom
audit plus non-author whole-statement fidelity (tier 2 by the tier law;
nothing less cashes "kernel-verified Collatz `<=>` keyhole") -- is not
delivered. What is held, read at each row's recorded rung: the shell
assembly (`Collatz.L315.claim`, tier 2, with the horn partition
`Collatz.L527.h1_iff_not_h2`) and the tape/seed bridges in L601's
namespace -- `l526_iff_l526TapeForm`, `l526_iff_l526SeedForm`,
`l527_iff_tifStarMinimal`, `l528_iff_l528TapeForm`,
`l529_iff_divStarTapeForm`, `divStarTapeForm_iff_horns`,
`collatzConjectureC_iff_tape_forms_split`,
`collatzConjectureC_iff_seed_forms` -- are kernel-held, their cards
L684-L689 `proved` at tier 0 with whole-statement fidelity audits owed
(the seed form uncarded, its fidelity riding the L601 re-audit); the
keyhole half -- that eventual vanishing of the readings along a spread
subsequence is exactly integrality of the seed -- is a recorded candidate
proof at lead standing, tier 0. Until the declaration exists and passes
its audits, this row warrants nothing about L315, and L315 lends this
row no tier: it reduces the row to the componentwise iffs and no
further; by the reformulation rule the keyhole form and the kills are
two open problems, and any grade on this row prices the bridge, not just
the reformulation. The bridge obligation is filed here, on the
reformulation's own card.

**The pose's argument for the bridge, tier 0.** Summarized from the
route; no step exceeds the standing the route records. Over the
kernel-held results the entire iff reduces to two new lemmas, ladder
existence, and propositional rewriting:

- Held: the shell assembly and the tape/seed bridges above (the route's
  P0 and P1).
- Kernel-liftable-now, candidate proofs recorded on
  `keyhole_shell_rendering`: the `NatKR` rendering in two halves. The
  per-rung lock -- `n in N and Q_j >= n => r_j(n) = 0`, one integer
  inequality per rung, `D_j n <= D_j Q_j < 2^{A_j}`, so the reading of
  `n` at rung `j` is `D_j n mod D_j = 0`; with (T) this gives
  `nu(w) in N => EZ_Lambda(w)` -- and the (S)-consuming consolidation
  converse `EZ_Lambda(w) => nu(w) in N`: `r_j = 0` buys only
  `nu == i_j (mod 2^{A_j})` for an unknown lift index `i_j <= Q_j`, a
  divided budget, and (S) forces consecutive lift indices in `S` to
  coincide, so the `i_j` are one natural number `n`, and
  `nu == n (mod 2^{A_j})` with `A_j -> infinity` along the cofinal `S`
  forces `nu = n` (recorded candidate proof with an exhaustive `2^{19}`
  converse certificate; thin `Z_2` wrapper and adversarial audit owed;
  the two halves jointly are the `NatKR` rendering, which has no
  claim row yet). Then the propositional glue, the equivalence
  `EZ_Lambda <=> HasFiniteBinarySupport(nu(w))` via
  `finiteBinarySupport_iff_exists_nat`, after which each conjunct is
  its kernel form verbatim -- (G0-K) from `L526SeedForm`,
  (G1-K) from `TIFStarMinimal`, (G2P-K) from `L528TapeForm`, (DIV-K)
  from `DivStarTapeForm` -- the horn partition mirrors L688, and the
  L315 shell assembly closes the iff. No Koenig argument anywhere at
  this stage.
- Needs-theorem, outside the iff proper: spread-ladder existence
  (clause (a) of the route). For every `n >= 2` infinitely many `K` make
  the least `A` with `2^A > 3^K` an admissible rung with `Q in [n, 4n]`
  (Kronecker density of `{K log2 3}`, from the bare irrationality of
  `log2 3`), and greedy selection with targets `n_m = m+1` yields a
  spread ladder. No effective irrationality measure, no Baker-type
  input, and no effective lower bound on `|Delta|` is consumed -- only
  upper bounds on `|Delta|` ever enter. Existence makes the outer
  quantifier non-vacuous and is not load-bearing for the equivalence,
  which is hypothesis-carrying.

Stage 1 -- the deliverable -- is therefore P0 and P1 of the route's
decomposition (held) plus P2, P3, P4, P5. Every item is read at its
recorded rung: the held items are kernel-held; the candidates are tier 0
on the lead; the whole argument is author-recorded and carries no tier of
its own.

**The horn form.** (DIV-K) is the L529 shell in keyhole coordinates --
the no-divergent-orbit statement the two horn kills conjoin to in L315's
kernel assembly, which the route relates as
`Collatz.L529.statement <=> (DIV-K)`:
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, the shared
no-divergent-orbit shell]], whose tape-form bridge
`l529_iff_divStarTapeForm` is carded at
[[theory/spine_potential/L685_tape_form_divergence_shell/_index|L685, the
divergence shell in tape form]]. The keyhole horn partition
`(DIV-K) <=> (G1-K) and (G2P-K)` mirrors `divStarTapeForm_iff_horns` of
[[theory/spine_potential/L688_tape_form_horn_partition/_index|L688, the horn
partition in tape form]], so the conjunction reads equivalently
`(G0-K) and (DIV-K)`. (DIV-K) is
not a fourth independent conjunct but the two divergence conjuncts
assembled; its keyhole-side partition is part of the bridge (the route's
P5), posed, not held. The tape-coordinate counterpart of this whole row
is [[theory/spine_potential/L689_tape_form_conjecture/_index|L689, the charter
conjecture entirely in tape coordinates]]; nothing on this card
identifies the tape and keyhole coordinates beyond what the bridge
argument states.

## The move this statement enables

The program page argues, and this card carries, what one keyhole
statement lets the program do that the three separate kills do not. The
concrete move: past the pose, the three kills are prosecuted as (G0-K),
(G1-K), (G2P-K) in one coordinate -- the single integrality predicate
`EZ_Lambda`, at which the G0 corner-window bit, the G1 weld
`nu_j = R_{N_j}`, and the divergence horns meet -- each conjunct
demanding nonvanishing of the one bit per odd conductor and each spending
the `+1` at its own named carrier, with the cash-out direction
keyhole `=>` Collatz priced in advance to spend no 2-adic consolidation.
Three arguments from the page price that move:

1. **The smallest new-mathematics footprint.** Over the kernel-held
   results the whole bridge is two new lemmas (the `NatKR` pair), ladder
   existence, and propositional glue -- the smallest footprint of any
   Collatz-keyhole equivalence shape in the corpus, and the reason the
   statement is posed before any lane arms.
2. **A common coordinate where the fronts already meet.** The keyhole
   bit is the tape's one non-positional demand; on periodic words it is
   the cycle equation's divisibility bit that the G0 `corner_window` door
   reads, and the G1 front's open coordinate meets it through the
   recorded weld `nu_j = R_{N_j}` (the two leads cited above). Three
   fronts prosecuted in three vocabularies become one bit.
3. **A priced cash-out direction in integral currency.** Only
   Collatz `=>` keyhole leans on 2-adic consolidation -- the single step
   P4, licensed by (S) alone at stage 1 -- while keyhole `=>` Collatz,
   the direction a future keyhole-side theorem must cross to pay the
   conjecture, spends none: its only coordinate step is the per-rung
   lock (`D_j n < 2^{A_j}` once `Q_j >= n`, one integer inequality at a
   time), after which it rides the kernel-held L315/L601 trunk. No
   hidden 2-versus-3-adic budget transfer can be called due at cash-out.
   Neither direction may demand a measure-currency proof, and none of
   its obligations contains a measure or density clause about orbits, a
   windowed coset-minimum lower bound, an L568 inventory hypothesis, an
   effective irrationality input, or an odd-conductor coset read of
   orbit data. The same frame prices the post-pose fight: the open
   conjuncts demand per-odd-conductor nonvanishing exactly where no
   consolidation license exists, so no consolidable room is available
   there to carry a measure argument -- a measure statement cannot
   exclude one point -- which is why the missing instrument must be
   integral and relocation-surviving.

**The bridge's construction obligations.** The bridge requires the
`NatKR` kernel pair (the per-rung
lock over `N` extending `Collatz.KeyholeRigidity`'s `res`/`xhat` clauses,
and the (S)-consolidation converse with its thin `Z_2` wrapper, shaped
and proved without minting) and the glue target assembling
`Collatz.Keyhole.claim` once P2-P4 are established. A separate construction,
the shared decoder core at `A = 5`
([[research/spine_potential/two_rung_decoder_l692/leads/shared_decoder_kernel_target/_index|shared_decoder_kernel_target]]),
is independent of this bridge and outside this claim. These construction
targets consume no CV1-gated discharge (the fence named under Scope and
sign-site below), assert no conjunct, and warrant no tier promotion.

## Scope and sign-site

An equivalence is posed, never a reduction: no conjunct is asserted, no
kill is implied, and proving the iff proves no shell -- the three
conjuncts are exactly L526/L527/L528 re-coordinated and stay open by
design. The `+1` enters this statement only through the cylinder carry
`C_N` inside `nu(w)` and `G_N` -- the term `w_N 2^N` of
`C_{N+1} = 3^{w_N} C_N + w_N 2^N` -- and is spent nowhere on this card;
the keyhole reading `r_{A,K}` itself carries no orbit content. A consumer
of any conjunct must spend the sign at its own transfer identity. The
odd-conductor coset read of orbit data is refuted as a class function
(the five-conductor witnesses on the rendering lead); the only density
input anywhere is Kronecker density of `{K log2 3}`, confined to ladder
existence, outside the iff. The orbit-selection functional recorded on
the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/orbit_selection_functional/_index|orbit_selection_functional]]
lead beneath
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] is a
distinct object -- a completion-reading score -- and is not consumed; the
integrality predicate here is `NatKR`/`EZ_Lambda`. The discharge by an
effective irrationality measure of (LC) -- `Q_j + Q_{j+1} < 2^{A_j}` at
every consecutive pair, the stage-2 master-ladder condition -- on the
transport spine (the Stern-Brocot path to `log2 3`, the bare-spine lead's
pinned ladder) and of (S) between consecutive admissible convergents of
`log2 3`
([[research/spine_potential/reaching_one_iff_kills_l315/leads/measure_discharges_lc_s/_index|measure_discharges_lc_s]],
a tier-0 lead) is gated on the CV1 scoping ruling -- the corpus fence
under which anchored effective-irrationality estimates are survey
frontier only -- and is deliberately unconsumed: the pose survives either
ruling. The `{0,1}` collision is carried exactly, never waived. Stage 2
-- master ladders, the two-rung decoder on tight rungs (`Q = 1`), the
coordinate-intrinsic and bare-spine variants -- is named on the route and
is not part of this claim.

## Posed sub-problems -- the named open seams

The program page discloses six seams; none is repairable by drafting, and
every one stands until the recorded act closes it. Seams 1-4 concern the
statement and its bridge and are the sub-problems this card poses; seams
5-6 concern stage 2, outside this claim, and are carried as disclosed,
not posed.

1. **The `{0,1}` collision.** `res_zero_eq_res_one` holds at every
   admissible rung: injectivity of the reading on `Z_2` is impossible, and
   the sole double fiber is `{0,1}` -- a permanent defect of the
   coordinate, carried exactly (`EZ_Lambda` plus the `{0,1,2}` conclusion
   of (G0-K) here; fiber-constant predicates in the stage-2 forms).
2. **Vacuity pin asymmetry.** The pd-free vacuity convention is
   kernel-pinned rigid only for `H1` in hypothesis position
   (`tifStar_iff_recurrent`, covering (G1-K)); (G2P-K) carries `H1` in
   conclusion position, where the convention is inherited-and-disclosed,
   not pinned. A consumer of (G2P-K) on arbitrary words prices the
   convention.
3. **The warrant gap.** Tier 2 for the bridge is unreachable until acts
   run: the L601 non-author re-audit gates the bridge class's tier motion
   and the minting of the `NatKR` pair as a claim; `l526_iff_l526SeedForm`
   is kernel-held but uncarded, its fidelity riding that re-audit entirely;
   the L693/L694 pairings
   ([[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|L693]],
   [[theory/spine_potential/L694_bare_spine_composition/_index|L694]]) are gated
   on the batch verification of the keyhole package; the terminal
   declaration owes its own non-author whole-statement fidelity. Only the
   recorded audit acts close this.
4. **Ladder existence at candidate standing.** Clause (a) is a tier-0
   candidate; until it lands at kernel strength, non-vacuity of the outer
   quantifier is author-recorded only. Deeper: (S) along the convergents
   of `log2 3` themselves would need an effective irrationality measure
   -- no elementary route is known -- so a transport-spine-resident
   spread subsequence stays behind the CV1 gate, unconsumed; the pose
   survives either ruling but cannot retire the gate.

Disclosed, stage 2, outside this claim:

5. **Stage-2 polarity blur.** The two-rung decoder is consumed by both
   directions of the coordinate-intrinsic forms; the clean consolidation
   polarity (argument 3 above) is a stage-1 fact under the route's
   declared counting convention (cross-rung transfer counted, per-height
   finite rigidity not) and is not claimed for stage 2.
6. **Decoder scope boundary.** The recorded decoder is
   `(4, 3)+(A, 1)`-specific; generic-tight decoding (tight: `Q = 1`) is a
   new theorem, not a rewording, and any variant loosening the `(A, 1)`
   pinning -- or dropping the tight subsequence without the member
   quantifier of the bare-spine variant -- is false as posed.

## How to verify

This is an open proposition and carries no evidence leg of its own. The
bridge's candidate evidence -- the integrality Proposition, the spread
construction, the exhaustive converse certificate, and the renderings --
runs from the `keyhole_shell_rendering` lead's `evidence/`; the held
trunk builds with the corpus (`lake build` and `lake exe audit --check`
from `lean/`). Neither verifies this claim; both bear on the bridge.

## Current standing

Open. Author-recorded (no tier) as a pose: the statement carries the
program page's iff (b) clause for clause, with its conventions, the
spread ladder and its distinguished subsequence a hypothesis-carrying
parameter. No Lean declaration of this row's own exists -- the target is
`Collatz.Keyhole.claim` with the componentwise iffs as sibling
declarations, the bridge's undelivered deliverable -- so the ledger row's
lean cell is empty. Nothing on this card carries a tier except the cited
rows, read at their own recorded tiers and never strengthened. The card
ranks nothing and arms nothing: kill lanes in keyhole coordinates are
the post-pose fight, outside the bridge.

## Roadmap

- [x] The statement of record minted: the equivalence over every spread
  ladder, the four conjuncts in the keyhole coordinate, the horn
  partition, the componentwise iffs, and the scope fences -- as one
  claim, asserting no conjunct; direction and bridge obligation filed.
- [x] Held prefix, read live: the shell assembly (`Collatz.L315.claim`,
  tier 2) and the tape/seed bridges (kernel-held in L601's namespace;
  cards L684-L689 proved at tier 0).
- [ ] The `NatKR` kernel pair (the per-rung lock and the
  (S)-consolidation converse) in the held `res`/`xhat` vocabulary, with
  its thin `Z_2` wrapper -- the `NatKR` rendering, its mint gated as
  [[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/_index|the route]]
  records.
- [ ] The glue: `EZ_Lambda <=> HasFiniteBinarySupport(nu(w))` and the
  four conjunct substitutions, assembling `Collatz.Keyhole.claim`.
- [ ] Spread-ladder existence at kernel strength: an irrational-rotation
  density import plus a finite interleave lemma, neither in the tree.
- [ ] The warrant acts: the L601 non-author re-audit, the L684-L689
  fidelity audit class, the terminal declaration's own
  whole-statement fidelity audit.
- [ ] The conjuncts themselves -- (G0-K), (G1-K), (G2P-K) -- refuted or
  proved in keyhole coordinates, each spending the `+1` at a named
  carrier; outside the bridge, on the owning claims' own pages
  ([[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]).

**Next:**

1. Refute the `NatKR` rendering adversarially at the
   [[theory/spine_potential/L692_two_rung_decoder/derivation/_index|keyhole_shell_rendering]]
   derivation -- the Proposition, the spread construction, the renderings --
   before any kernel send.
2. Shape and prove the `NatKR` kernel pair and the glue target against
   this row, the spread ladder a hypothesis-carrying parameter, never
   internally quantified; mint the `NatKR` pair as a claim only when its
   gate clears; then run the warrant acts that let the bridge's tier move.
3. Kill a conjunct in keyhole coordinates -- the post-pose fight -- with
   the sign spent at a named carrier; this equivalence itself licenses no
   Collatz conclusion.
