---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program
desc: |
  The keyhole iff program: the charter conjecture is equivalent, over
  every spread ladder, to three open conjuncts written in the keyhole
  bit of Delta = 2^A - 3^K read at the wild place 2 -- (G0-K), (G1-K),
  (G2P-K), with (DIV-K) their horn partition. Pose, tier 0: no conjunct
  asserted, no kill licensed, no attack launched from it. Deliverable: the
  equivalence held at kernel strength, one declaration
  Collatz.Keyhole.claim, the spread ladder a hypothesis-carrying
  parameter.
tags: []
sources: []
status: open
created: 2026-08-06T00:16:05Z
updated: 2026-10-20T19:41:55Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program

[[research/spine_potential/reaching_one_iff_kills_l315/routes/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|keyhole_attack/]]: G1-K attack by selected-return descent or a smaller seed sharing
the full H1 tail. Carry mergers work on ternary classes; tested
uniform covers and local ranks fail. A finite pd-profile completion
also rejects local Goodstein composition and linear-depth exits.
Continued-fraction lifts fail their denominator and height tests.
Guarded inverses and complete carry grids expose separate missing
whole-H1 availability and consumption laws.
The H1 exclusion link remains open.

***

**Status: pose; tier 0.** The program statement of record for the keyhole
iff: the charter conjecture is equivalent, over every spread ladder, to
three open conjuncts written in the keyhole coordinate — the
sign/integrality bit of `Delta = 2^A - 3^K` read at the wild place 2. The
pose asserts no conjunct's truth, licenses no kill, and moves no tier; its
deliverable is the equivalence held at kernel strength, with the conjuncts
left open by design. Every consumed object is cited at its recorded rung.
This page is a statement, not a plan of attack: nothing launches from it.
Its claim of record — the equivalence as one ledger row, open with no
tier, the bridge to L315 filed as an open obligation — is
[[theory/spine_potential/L714_keyhole_form_conjecture/_index|L714]].

## Conventions

All verbatim from the cited homes.

**Charter.** `C(n) = 3n+1` on odd `n`, `n/2` on even; `CollatzConjectureC`
is the charter statement (kernel shell, as consumed by `Collatz.L315.claim`;
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).

**Tape** ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s kernel
vocabulary; `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/`):
`T(x) = (3x+1)/2` on odd `x`, `x/2` on even, on `Z_{>=1}`; a parity word is
`w : N -> {0,1}`; `O_N = sum_{k<N} w_k`; the cylinder carry `C_0 = 0`,
`C_{N+1} = 3^{w_N} C_N + w_N 2^N` — the exact `+1` sign-site, retained
verbatim and spent nowhere on this page; the seed
`nu(w) = lim_N (-C_N 3^{-O_N}) in Z_2` (kernel-held:
`nuPrefix_eq_neg_carry`); `G_N = (3^{O_N} + C_N)/2^N`;
`DIV*(w) :<=> G_N -> infinity` (the kernel's `divScale`; the cylinder
identity `G_N = P_N(1+S_N)` is `divScale_eq_pValue_mul_one_add_sValue`);
`H1(w)` is L601's `WordH1` verbatim, in the implication-form quantifiers
`forall V exists K forall k >= K: WordIsPd => V < runDepth`. Convention,
disclosed: the inner implication is vacuously satisfied on any tail with no
pd positions — the pd-free-word convention L601's fidelity review flagged as
material. Its rigidity is kernel-pinned for H1 in hypothesis position
(`tifStar_iff_recurrent`), and inherited-and-disclosed, not pinned, where H1
stands in conclusion position ((G2P-K) below).
`Per(w) :<=> exists p >= 1 forall k: w(k+p) = w(k)`.

**Keyhole** (the rigidity chapter's vocabulary;
[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|L690]]): a rung
`(A, K)`, `K >= 1`, has `Delta = 2^A - 3^K` and conductor `D = |Delta|`
(odd); admissible iff `1 < D < 2^A`; `Q = floor(2^A / D)`; tight iff
`Q = 1`. The keyhole reading of `z in Z_2` at an admissible rung is

    r_{A,K}(z) = [D (z mod 2^A)]_{2^A} mod D ,

and the **keyhole bit** is its vanishing — the sign/integrality bit of
`Delta = 2^A - 3^K` read at the wild place 2 (the odd conductor `D` is the
tame side; both signs of `Delta` occur, the anchor `(4, 3)` carrying
`Delta < 0`).

## Spread ladders

A **spread ladder** is `Lambda = ((A_j, K_j))_{j>=1}`: every rung
admissible, `A_j` strictly increasing, carrying a distinguished cofinal
subsequence `S` satisfying

- **(T)** `Q_j -> infinity` along `S`;
- **(S)** `Q_{j'} < 2^{A_j}` at consecutive `j < j'` in `S`

(the recorded condition names of the
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|keyhole_shell_rendering]]
lead beneath L315; the subsequence `S` and the condition (S) are distinct
objects). For a parity word `w`,

    EZ_Lambda(w)  :<=>  exists J forall j in S, j >= J:  r_j(nu(w)) = 0

— the keyhole bit eventually locks along `S`. `EZ` is the word-level
reading of that lead's `NatKR`. Positionality: `r_j(nu(w))` is a function
of `w`'s first `A_j` letters (the classical prefix-residue bijection,
attributed on L601's card), so `EZ_Lambda` is a word predicate; its
unbounded tail quantifier is necessary, not decoration — no function of any
fixed finite family of keyhole readings decides DIV* or H1 (the
finite-reading impossibility theorem, same lead).

## The conjuncts

Statements about parity words only — no orbit quantifier, exact integer
arithmetic throughout, and no measure, density, or height currency in any
hypothesis or conclusion:

    (G0-K)    forall w:  Per(w) and EZ_Lambda(w)  =>  nu(w) in {0,1,2}
    (G1-K)    forall w:  H1(w)  =>  not EZ_Lambda(w)
    (G2P-K)   forall w:  DIV*(w) and EZ_Lambda(w)  =>  H1(w)
    (DIV-K)   forall w:  DIV*(w)  =>  not EZ_Lambda(w)

(G0-K)'s conclusion is the normative seed-frame form — kernel-nearest via
the held `l526_iff_l526SeedForm`, whose `{0,1,2}` absorbs the harmless
seed-0 case (the all-even word, which L526's own domain `1 <= n` excludes);
its word-level restatement via the prefix-residue bijection is
`w in {0^infinity, (10)^infinity, (01)^infinity}`, keeping the words-only
banner exact.

## The iff

**(a) Existence.** Spread ladders exist, unconditionally: for every
`n >= 2` there are infinitely many `K` such that the least `A` with
`2^A > 3^K` gives an admissible rung with `Q in [n, 4n]` (Kronecker density
of `{K log2 3}`, from the bare irrationality of `log2 3`), and greedy
selection with targets `n_m = m+1` yields a spread ladder
(`keyhole_shell_rendering`, density theorem and corollary). No effective
irrationality measure, no Baker-type input, and no effective lower bound on
`|Delta|` is consumed — only upper bounds on `|Delta|` ever enter. Clause
(a) makes clause (b) non-vacuous; it is not load-bearing for the
equivalence, which is hypothesis-carrying.

**(b) The equivalence.** For every spread ladder `Lambda`:

    CollatzConjectureC  <=>  (G0-K) and (G1-K) and (G2P-K) ,

componentwise — `Collatz.L526.statement <=> (G0-K)`,
`Collatz.L527.statement <=> (G1-K)`, `Collatz.L528.statement <=> (G2P-K)`,
`Collatz.L529.statement <=> (DIV-K)` — and
`(DIV-K) <=> (G1-K) and (G2P-K)` (the horn partition, mirroring L688's
`divStarTapeForm_iff_horns`), hence equivalently
`CollatzConjectureC <=> (G0-K) and (DIV-K)`.

**Reading.** The keyhole bit is exactly the tape's one non-positional
demand: L601 proves DIV* and H1 positional in full and isolates integrality
of `nu(w)` as the single non-positional input; the iff re-reads that demand
as eventual locking of the `Delta`-conductor keyhole bit along `S`. On
periodic words the bit specializes to the cycle equation's divisibility
bit — `NatKR` composed with the classical periodic-seed fixed point
`x_w = c_w/Delta` — the same no-integral-closure demand the G0
`corner_window` door reads (the
[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/_index|kc_corner_window_weld]]
lead records the `K_C`/corner-window identity), and the G1 front's open
coordinate meets the same bit through the recorded weld `nu_j = R_{N_j}`
([[research/spine_potential/reaching_one_iff_kills_l315/leads/delta_partition_truth_cell/_index|delta_partition_truth_cell]]).
The three fronts' working coordinates meet in the one bit.

**Strength clause** (the deliverable made exact). The program's deliverable
is this equivalence held at kernel strength: one declaration
`Collatz.Keyhole.claim : CollatzConjectureC ↔` the displayed conjunction,
with the spread ladder and its distinguished subsequence — carrying (T) and
(S) — a hypothesis-carrying parameter, never internally quantified, and the
four componentwise iffs as sibling declarations; all passing the universal
axiom audit, plus non-author whole-statement fidelity. Tier 2 by the tier
law; nothing less cashes "kernel-verified Collatz `<=>` keyhole".

**Scope fences, part of the pose.** This is an equivalence, never a
reduction: no conjunct is asserted, no kill is implied; the three conjuncts
are exactly L526/L527/L528 re-coordinated and stay open by design — proving
the iff proves no shell. The `+1` enters only through the carry `C_N` (and,
at stage 2, the decoder's odd branch) and is spent nowhere; a consumer of
any conjunct must spend the sign at its own transfer identity. Neither
direction's proof obligations contain: a measure or density clause about
orbits; a windowed coset-minimum lower bound; an L568 inventory hypothesis;
an effective irrationality input; or an odd-conductor coset read of orbit
data (refuted as a class function — the five-conductor witnesses on
`keyhole_shell_rendering`). The orbit-selection functional recorded beneath
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
(`Read <=> S = 0`, on the tier-0
[[research/g2_divergence/coset_minimum_reduction_l568/leads/orbit_selection_functional/_index|orbit_selection_functional]]
lead) is a distinct
object — a completion-reading score — and is not consumed: the integrality
predicate here is `NatKR`/`EZ`. The CV1-gated discharge of (LC)/(S) on the
transport spine
([[research/spine_potential/reaching_one_iff_kills_l315/leads/measure_discharges_lc_s/_index|measure_discharges_lc_s]],
a tier-0 lead consuming the tier-1 instrument L328) is deliberately
unconsumed: the pose survives either scoping ruling. The `{0,1}` collision
is carried exactly, never waived.

## Decomposition

Status legend: **kernel-held** — the declaration exists in `lean/` and
passes the universal axiom audit. **kernel-liftable-now** — a tier-0
candidate proof is recorded with runnable evidence and the kernel
statement is writable in a kernel-held vocabulary (finite case
analysis, per-rung integer arithmetic, or elementary induction over
kernel-held cores).
**needs-theorem** — the candidate or its kernel statement still requires
infrastructure or standing not in the tree. **open** — acts owed, or the
post-pose fight.

| # | piece | direction | status |
|---|---|---|---|
| P0 | Shell assembly: `CollatzConjectureC <=> L526 and L527 and L528`, with the horn partition (`Collatz.L315.claim`, tier 2; `Collatz.L527.h1_iff_not_h2`) | both | kernel-held |
| P1 | Tape/seed bridges: `l526_iff_l526TapeForm`, `l526_iff_l526SeedForm`, `l527_iff_tifStarMinimal`, `l528_iff_l528TapeForm`, `l529_iff_divStarTapeForm`, `divStarTapeForm_iff_horns`, `collatzConjectureC_iff_tape_forms_split`, `collatzConjectureC_iff_seed_forms` (cards L684–L689 `proved`, tier 0; the seed form is uncarded — its fidelity rides the L601 re-audit; the class's whole-statement fidelity audits are the owed tier gate, not new mathematics) | both | kernel-held |
| P2 | Spread-ladder existence — clause (a): density of moderate rungs plus greedy selection (candidate with runnable evidence, `keyhole_shell_rendering`); kernel shape: an irrational-rotation density import plus a finite interleave lemma, neither in the tree | instantiation only | needs-theorem |
| P3 | `NatKR`, per-rung half: `n in N and Q_j >= n => r_j(n) = 0` (`D_j n <= D_j Q_j < 2^{A_j}`, one integer inequality per rung; with (T): `nu(w) in N => EZ_Lambda(w)`); extends `Collatz.KeyholeRigidity`'s `res`/`xhat` vocabulary over `N` | keyhole => Collatz | kernel-liftable-now |
| P4 | `NatKR`, consolidation half: `EZ_Lambda(w) => nu(w) in N` — the (S)-consuming cross-rung lift-index consolidation; recorded candidate proof with the exhaustive `2^{19}` converse certificate; thin `Z_2` wrapper and adversarial audit owed; P3+P4 jointly are the reserved-L695 rendering | Collatz => keyhole | kernel-liftable-now |
| P5 | Propositional glue: `EZ_Lambda <=> HasFiniteBinarySupport(nu(w))` (P3+P4 plus `finiteBinarySupport_iff_exists_nat`); each conjunct is then its kernel form verbatim — (G0-K) from `L526SeedForm`, (G1-K) from `TIFStarMinimal`, (G2P-K) from `L528TapeForm`, (DIV-K) from `DivStarTapeForm`, the horn mirror from L688; no Koenig argument anywhere in stage 1 | both | kernel-liftable-now |
| P6 | Stage 2 — two-rung decoder faithfulness: `kappa_A = (r_{4,3}, r_{A,1})` cuts `Z/2^A` into singletons plus the sole pair `{0,1}`, every `A >= 5` (L692 with L691(iv)); one finite case-analysis core over `N` serves both kernel boxes (`shared_decoder_kernel_target`, first act at `A = 5`); core clauses `res_succ_iff`, `res_zero_eq_res_one` kernel-held; `Z_2` wrappers owed | both (intrinsic form) | kernel-liftable-now |
| P7 | Stage 2 — tight renderings: `KPER/Phi_DIV/Phi_H1 <=> Per/DIV*/H1` through the decoder, constant on the `{0,1}` fiber, with the eventually-periodic sharpenings; candidates recorded; decoded-word kernel infrastructure not in the tree | both (intrinsic form) | needs-theorem |
| P8 | Stage 2 — fiber composition: lift-filter exactness, Koenig validity = realizability, (LC)-injective bonding, support constancy, empty straddling census (L693(i)–(iii); L694 on the explicit L(6) spine); the L690 Theorem 2 interval extension is L690's open kernel box; the L693/L694 pairing audits are owed | both (intrinsic form) | needs-theorem |
| P9 | The three conjuncts themselves — the kills, in keyhole coordinates; outside the iff; a proof of any conjunct must spend the `+1` at a named carrier | neither (post-pose) | open |
| P10 | Warrant ledger (acts, not theorems): the L601 non-author re-audit gating the bridge class's tier motion and the L695 mint; the L684–L689 fidelity countersign class; the independent pairing audits for L693/L694; the terminal declaration's own non-author whole-statement fidelity | both (warrant) | open |

Stage 1 — the deliverable — is P0+P1 (held) plus P2, P3, P4, P5: over the
kernel-held chapter the entire iff reduces to two new lemmas (P3+P4, the
`NatKR` rendering) and ladder existence, plus propositional rewriting. That
is the smallest new-mathematics footprint of any Collatz-keyhole
equivalence shape in the corpus, and it is why the statement is posed
before any attack on the conjuncts begins.

## Binding design constraint 1 — the consolidation frame

Carried as a frame only; no proof imported. The frame: 2 is the only prime
whose fiber-split leaves a single consolidable room — even moduli are the
unique consolidation license; every odd prime forces divided,
non-transferable budgets. Mapped onto `Delta = 2^A - 3^K`: the even-modulus
side of every rung lives in one tower — the cylinders `Z/2^{A_j}` form a
single inverse system inside `Z_2` — while the odd side's conductors `D_j`
are pairwise unrelated odd moduli forming no inverse system, so each
reading `r_j mod D_j` is a per-fiber budget consumed at its own rung only.
Nothing in the statement or in either direction's obligations ever
transfers data between distinct odd conductors.

**The direction that leans on 2-adic consolidation is Collatz => keyhole,
and only that direction.** Every forward leg factors through exactly one
non-propositional step, P4: eventually-vanishing readings must reconstitute
one natural number. Its proof consolidates the per-rung lift indices
`i_j` — each confined to its own cylinder, `r_j = 0` yielding only
`nu == i_j (mod 2^{A_j})` with unknown `i_j <= Q_j`, a divided budget —
through the nested even-modulus tower into a single integer; the license is
(S), and (S) alone at stage 1 ((LC) binds only in the stage-2/L694 chapter).
The reverse direction, keyhole => Collatz — the direction a future
keyhole-side theorem must cross to pay the conjecture — spends no
consolidation: its only coordinate step is P3's per-rung lock
(`D_j n < 2^{A_j}` once `Q_j >= n`, one integer inequality at a time),
after which it rides the kernel-held P0/P1 trunk. That polarity is the
design's guarantee: no hidden 2-versus-3-adic budget transfer is ever
demanded of a keyhole-side theorem.

Counting convention, declared: cross-scale transfer between rungs is the
counted consolidation spend; per-height finite rigidity is not. Under this
convention the stage-1 polarity is exact; at stage 2 the decoder — itself
an even-modulus rigidity product — is consumed by both directions of the
coordinate-intrinsic form, so the clean polarity is a stage-1 fact
(seam 5).

Tested against the alignment-index record
([[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]]):
THEOREM A's index is exactly `2^D` with the hidden `O(1)` equal to zero — a
depth-`D` window's completion demand consolidates into one even-modulus
room with zero odd part — and N2's toll index `2^{g_i + d_{i+1}}` pins the
same pure-2 index a second, independent time: the frame's signature
prediction for the even side, confirmed. The odd-side prediction —
per-fiber, non-transferable budgets — is confirmed three ways in-corpus: no
function of any fixed finite family of readings decides DIV* or H1 (the
finite-reading impossibility theorem); the H1 depth is not a class function
of the odd-conductor coset (five-conductor witnesses
`(13, 1), (5, 1), (7, 1), (11, 3), (25, 9)`); and the would-be odd-side
consolidation license — L568's bidirectional inventory — is refuted as
stated, with a defect record identifying exactly the per-fiber lift-and-anchor
haulage. Fence (ii) of
[[research/spine_potential/g1_tower_kill_l527/leads/merged_immune_geography/_index|merged_immune_geography]]
is respected by construction: consolidation is spent only on coordinate
faithfulness — deciding which 2-adic points are integers — never as a
pointwise kill; `2^D` is a count across free completions, never a pointwise
obstruction; both sides of the iff leave all three kills open.

The asymmetry is why an iff should exist at all, and where: an equivalence
between orbit dynamics and a static reading needs the reading faithful with
a computable inverse, and faithfulness-with-one-defect is available only
at the unique consolidation prime 2 — where the dynamics' own wild datum,
the `+1`, is spent at the same place (`v2(x+1)`), so orbit predicates
re-encode losslessly there.

## Binding design constraint 2 — integral currency

Corroborated independently by two separate lines of attack: no
measure-currency argument closes the towers; the missing instrument must
account for reuse and phase compatibility in an integral,
relocation-surviving currency. Binding
consequence for this page: neither direction of the iff may demand, quietly
or otherwise, a measure-currency proof.

Compliance, checkable clause by clause. Stage 1's obligations are exact
congruence bookkeeping plus propositional substitution — no Koenig
argument, and no measure, density, or height currency in any hypothesis or
conclusion; stage 2 adds finite case analysis (the decoder) and one Koenig
argument (L693(ii)). The only density input anywhere is Kronecker density
of `{K log2 3}` — topological pigeonhole from the irrationality of
`log2 3` — confined to clause (a), outside the iff proper. The CV1-gated
transport-spine discharge stays unconsumed (fences above). And the
consolidation reading describes the post-pose fight consistently with the
constraint: the open conjuncts demand per-odd-conductor nonvanishing
exactly where no consolidation license exists, so no consolidable room is
available there to carry a measure argument — a measure statement cannot
exclude one point — which is why the missing instrument must be integral
and relocation-surviving. Every functional on this page (readings, carries,
`G_N`, run depths) is exact-integer or 2-adic.

## Stage 2 — the coordinate-intrinsic upgrade (named; not part of the deliverable)

A **master ladder** is a spread ladder additionally carrying: **(LC)**
`Q_j + Q_{j+1} < 2^{A_j}` at every consecutive pair (L693's recorded form;
L690 Theorem 2's `ell_j + ell_{j+1} - 2 < 2^{A_j}` is its per-reading
sharpening); the anchor rung `(4, 3)` (`D = 11`); and a distinguished
cofinal tight subsequence drawn from the family `(A, 1)`, `A >= 5`
(`D = 2^A - 3`). The `(A, 1)` pinning is load-bearing: the recorded decoder
theorem (L692 with L691(iv)) is `(r_{4,3}, r_{A,1})`-specific, and generic
tight rungs admit permanent adjacent collisions beyond `{0,1}` — at
`(12, 5)`, `D = 3853`, the pair `{16,17}` reads `r = 208` at both points,
and the anchor collides every pair congruent to `{0,1}` modulo 16 (seam 6).

On master ladders two coordinate-intrinsic upgrades are posed, inheriting
jointly the bridges' and the candidates' standing, never exceeding either:

1. **Tight coordinate-only forms** (G0-KR)/(G1-KR)/(G2P-KR): quantified
   over valid readings only — validity intrinsic via the lift filter,
   equivalent to realizability by Koenig (L693(ii)) — with every
   substituted predicate constant on the sole `{0,1}` fiber
   (`keyhole_shell_rendering`'s conditional composition;
   [[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/_index|keyhole_coordinate_intrinsics]]
   removes `Z_2` from the domain).
2. **Bare-spine variant** (L694; no tight subsequence): quantified over
   valid readings and enumerated fiber members, with `Inf_L` in place of
   the negated integrality bit. The member quantifier is load-bearing (the
   `-6/-5` H1 split witness): a variant dropping the tight subsequence must
   keep it or is false as posed.

Reserved claim id **L695** is the `NatKR` rendering's; its mint waits on
the L684–L689 bridge-class countersign (dependent on the L601 re-audit) or
independent joint verification of those dependencies.

## Named open seams

The pose discloses its seams rather than hiding them. Six are open and not
repairable by drafting:

1. **The `{0,1}` collision.** `res_zero_eq_res_one` holds at every
   admissible rung: injectivity of the reading on `Z_2` is impossible, and
   the sole double fiber is `{0,1}`. A permanent defect of the coordinate —
   carried exactly (EZ plus the `{0,1,2}` conclusion at stage 1;
   fiber-constant predicates at stage 2), never waived.
2. **Vacuity pin asymmetry.** The pd-free vacuity convention is
   kernel-pinned rigid only for H1 in hypothesis position
   (`tifStar_iff_recurrent`, covering (G1-K)); (G2P-K) carries H1 in
   conclusion position, where the convention is inherited-and-disclosed,
   not pinned. A consumer of (G2P-K) on arbitrary words must handle the
   convention itself.
3. **The warrant gap.** The strength clause's tier 2 is unreachable until
   acts run: the L601 non-author re-audit gates the bridge class's tier
   motion and the L695 mint; `l526_iff_l526SeedForm` is kernel-held but
   uncarded, its fidelity riding that re-audit entirely; the L693/L694
   pairings await their independent audits. Only the recorded
   audit acts close this.
4. **Ladder existence at candidate standing.** Clause (a) is a tier-0
   candidate; until it lands at kernel strength, non-vacuity of the outer
   quantifier is author-recorded only. Deeper: (S) along the convergents
   themselves would need an effective irrationality measure — no elementary
   route is known — so a transport-spine-resident spread subsequence stays
   behind the CV1 gate, unconsumed; the pose survives either ruling but
   cannot retire the gate.
5. **Stage-2 polarity blur.** The decoder is consumed by both directions of
   the coordinate-intrinsic form; the clean consolidation polarity is a
   stage-1 fact under the declared counting convention and is not claimed
   for stage 2.
6. **Decoder scope boundary.** The recorded decoder is
   `(4, 3)+(A, 1)`-specific; generic-tight decoding is a new theorem, not a
   rewording, and any variant loosening the `(A, 1)` pinning — or dropping
   the tight subsequence without the member quantifier — is false as posed.

## Candidate mathematical targets

The following targets build on the keyhole material. L695 is reserved,
unminted, for the `NatKR` rendering and must not be reused.

1. **The `NatKR` kernel pair** (P3+P4), as statements in the held
   vocabulary: the per-rung lock over `N` extending
   `Collatz.KeyholeRigidity`'s `res`/`xhat` clauses
   (`lean/Collatz/SpinePotential/L690_KeyholeLadderRigidity/KeyholeRigidityCore.lean`),
   and the (S)-consolidation converse with its thin `Z_2` wrapper — shaped
   and proved without minting; the L695 mint stays gated as recorded.
2. **The shared decoder core at `A = 5`**
   ([[research/spine_potential/two_rung_decoder_l692/leads/shared_decoder_kernel_target/_index|shared_decoder_kernel_target]]'s
   posed first act): one finite case analysis over `N` paying L692's and
   L691(iv)'s kernel boxes — stage 2's opener, independent of stage 1.
3. **The glue target** (P5): `EZ <=> HasFiniteBinarySupport` and the four
   conjunct substitutions, assembling the terminal declaration
   `Collatz.Keyhole.claim` once P2–P4 land.

These targets assert no conjunct and do not use a CV1-gated discharge.
The independent adversarial audit of the
`keyhole_shell_rendering` lead (the integrality Proposition, the spread
construction, the renderings) and the warrant obligations of P10 remain
separate requirements.
