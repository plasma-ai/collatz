---
name: spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy
desc: |
  The base-3/2 second-tape route: printed rational-base numeration
  (Akiyama-Frougny-Sakarovitch) gives the orbit a second tape on which
  every odd shortcut step appends the digit 1 — anchor runs write
  their depth blocks verbatim — and whose length IS the orbit height,
  so the height-arrival failure pattern is structurally void in this
  coordinate. The route's single gate is the divide-by-two tape lemma:
  suffix-local edits are refuted as probed, but the wall branch's
  reopening condition is met at probe level by an explicit five-state
  rational halving relation — the gate's open form is the proof-grade
  lemma pair (all-of-L_{3/2} correctness; right-sequentiality), after
  which the kill re-poses as carry-sustainability on one finite
  machine. Carries the Z-number calibration and the state-conditioned
  push-out as the lawful residue of Mahler's mechanism. Lead language
  throughout.
tags: []
sources: []
status: open
created: 2026-07-31T06:10:00Z
updated: 2026-07-31T12:46:32Z
---

# spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy/evidence/_index|evidence/]]: The div-by-2 probes behind the gate's state: the edit-profile probe
(base-3/2 words by the EVG25 convention, append-1 law verified on
odd controls; global edits, empty common suffixes) and the
five-state rational halving relation (carry closure {0,1,2},
transition tables, exact replay on the same corpus) that meets the
wall branch's reopening condition at probe level.

***

**Status: open. Tier 0 — a priced bridge with one decisive gate;
nothing here is a claim of record.** Printed base: Akiyama–Frougny–
Sakarovitch, Israel J. Math. 168 (2008) 53–91 (the 3/2-number system:
unique finite expansions of integers; the language `L_{3/2}` is not
context-free; no real's expansion is eventually periodic);
Frougny–Klouda, RAIRO-TIA 46 (2012) 87–106 (the p-adic side);
Eliahou–Verger-Gaugry, C. R. Acad. Sci. 363 (2025) 329–336,
arXiv:2504.13716; Andrieu–Eliahou–Vivion, arXiv:2510.11723 (the
normality program, with the printed attestation that no implication
between that web and Collatz is known).

## The bridge facts (printed, cited)

- **The append-1 law** (Eliahou–Verger-Gaugry, Cor. 3.2): for odd `n`,
  `⟨T(n)⟩_{3/2} = ⟨n⟩_{3/2}·1`. An anchor run of depth `d` writes the
  literal block `1^d` onto the base-3/2 tape of the orbit value — the
  sign-site in this coordinate is the forced middle digit `a = 1` at
  odd nodes (the map's +1 verbatim).
- **Scale IS height**: `len⟨x⟩_{3/2} ≈ log_{3/2} x`, so scale-K
  statements on this tape are height-synchronized — the door's
  height-arrival diagnosis (every filed Ψ failure lost the race
  between a word-supplied exponent and the height) cannot fire here by
  construction. This is the only coordinate system on record with that
  property.
- **The tail-criterion twin** (Frougny–Klouda, Lemma 3.3 and
  Thm 3.26): on the integer slice, finite (3/2)-expansion ⟺
  nonnegative; negative rationals never terminate; eventually periodic
  ⟺ rational in `Q_r` — proved by CONTRACTION pigeonhole (the MD
  algorithm divides by 3/2). L601's tail criterion is the same
  classification shape on the other completion, where the dynamics
  EXPANDS — the entire difficulty of TIF* is the contraction/expansion
  asymmetry, and the numeration literature has banked the contracting
  half. (General-rational caveat: the finite class on Q is larger than
  N — their Prop. 3.17 governs; any consumer carries this.)
- **The pumping obstruction** (AFS Lemma 8): `uv^k ∈ L_{3/2}` forces
  `q^{(k−1)|v|}` to divide `π(uv) − π(u)` — a printed 2-adic valuation
  obstruction, the corpus's two-prime pinch in numeration clothes; it
  is the citation-grade killer for any claimed sequential realizer
  that would pump. Companion receipts: expansions are unique; no
  real's expansion is eventually periodic; the odometer is sequential;
  and AFS Prop. 10 reads base-3 residues off the LSD end — the two
  ends of the tape are the two completions.

## The gate: the ÷2 tape lemma

The even step `n ↦ n/2` has no printed edit characterization on
`L_{3/2}` (the printed transducers connect sibling p/q-systems, never
÷2). The route's whole fate is the locality profile of ÷2 edits on
`⟨n⟩_{3/2}`:

- **Suffix-local** (bounded or log-bounded lookback): the full
  T-dynamics becomes a bounded-lookahead tape process; the H1 grammar
  (unbounded written 1-blocks at pd anchors, `Q → ∞` by L577(E), tier
  1) transports into a world with genuine rigidity theorems
  (non-context-freeness, minimal/maximal-word machinery, subtree
  structure) — promote and re-pose the demand there. A positive answer
  would be surprising (base-2/base-3/2 transversality is the 2↔3
  rigidity wall in numeration clothes).
- **Edit-global with positive density** (expected): file the
  obstruction as a wall with the reopening condition "any transducer
  class realizing ÷2 on `L_{3/2}`", and the lane stays
  import-structure-only as currently fenced.

First probe (decisive, exact integers): edit-distance and common
prefix/suffix profiles of `⟨n⟩_{3/2}` vs `⟨n/2⟩_{3/2}` over ~10⁵ even
`n` across sizes, plus a T-orbit replay confirming the append-1 law
and recording even-step edit statistics conditioned on anchor
position.

**Probe outcome (a reduced instance of the probe above; exact
integers, convention verified against EVG25 Cor 3.2 on 20 odd
controls):** on 200 odd `m` across eight size bands (comparing
`⟨2m⟩` to `⟨m⟩`) plus 345 even positions among the first 250
shortcut-orbit positions of seeds 27, 703, 26623, the ÷2 edit region
is GLOBAL — for 64–128-bit `m` the median common-prefix proportion is
0.0181, the median edit-width proportion is 0.9816, and the common
suffix is empty in every size band
([evidence/util/div2_edit_profile.py](evidence/util/div2_edit_profile.py)).
The suffix-local branch is falsified as probed on this sample; the
route stands on the expected edit-global branch — the wall above with
its reopening condition ("any transducer class realizing ÷2 on
`L_{3/2}`"), and the lane stays import-structure-only as fenced. A
proof-grade closure of the dichotomy (not a sample) remains the gate's
open form.

**The reopening condition is met at probe level: an explicit
five-state rational relation realizes ÷2 on the probe corpus.**
Doubling on 3/2-expansions is a letter-to-letter carry machine
(digitwise `a ↦ 2a` composed with the digit-set conversion; the AFS
addition-transducer mechanism): with the residual invariant
`N′_k = 2N_k + c_k`, an input digit `a_k` emits `b_k = 2(a_k+c_k) mod 3`
with carry update `c_{k+1} = (2c_k + 2a_k − b_k)/3`, and the carry
closure from `c_0 = 0` is exactly `{0, 1, 2}`. Halving is the inverse
relation: from input `b_k`, emit `a_k = 2b_k − c_k mod 3` under the
same carry update, with the doubling remainder turned into a bounded
input/epsilon terminal gadget — five states in all (three carry
states, one auxiliary terminal, one accept). Exact replay: value-map
round trips on 1–40, exhaustive doubling-plus-inverse on 0–10000, and
the full probe corpus above (200 banded odd mantissas, 8–128 bits;
345 even orbit positions of seeds 27, 703, 26623) — on every input
the canonical output set is the singleton containing the canonical
expansion of the exact half
([evidence/util/halving_transducer.py](evidence/util/halving_transducer.py),
[evidence/util/transition_table.tsv](evidence/util/transition_table.tsv)).
This reconciles with the edit-global finding rather than contradicting
it: the relation is not suffix-local — its edits span the word — but
its STATE is bounded; edit-globality measures output differences,
not machine memory. The gate's open form is now the posed lemma pair:
(G1) prove the five-state relation computes ÷2 on all of `L_{3/2}`
(the probe corpus is green; the lemma is bounded), and (G2) the
bounded-offset right-sequentiality question for the inverse
(functional determinization along `N′ = 2N + c`). With (G1) the
shortcut dynamics is an ITERATED FINITE RATIONAL RELATION on the AFS
tape — the odd step appends the digit 1 (Cor. 3.2 above), the even
step is the five-state machine — and the kill re-poses as
carry-sustainability for one explicit finite machine along the H1
schedule, whose pd runs print `1^d` verbatim; the remaining gap is
(G3) a tail-coherent integrality theorem on a printed machine, priced
as new mathematics. The tape is the whole orbit history, so this
instrument consumes construction data (never a DIV*∩H1-only
universal inequality).

**The reopening condition now has a candidate lemma-level
realization.** The lead
[[spine_potential/L527_g1_tower_kill/leads/halving_realizer_correctness/_index|halving_realizer_correctness]]
records at tier-0 candidate rung that the filed five-state rational
relation, with both tapes externally restricted to canonical
`L_{3/2}`, has graph `{(⟨2n⟩, ⟨n⟩) : n ≥ 0}`. The carrier is the exact
invariant `N′_k = 2N_k + c_k`; its terminal telescope makes every
accepting split satisfy `[input] = 2[output]`, and trimmedness makes
the `L`-output split unique. (G2) is answered in its strong form: the
restricted halving function is right-sequential in the strict sense — a
total 9-state deterministic transduction with **no final-output
function** — and its output delay is 2, which is optimal. The length
offset equals `len ⟨c_m⟩ ∈ {1,2}` for `n > 0`, `c_m` the doubling
run's terminal carry, and that exact form is what licenses the delay
bound. Five and nine states are realization counts, not minimality
claims, and the machine does not recognize the non-context-free
canonical language. Independent exact evidence rebuilds the filed
table, exhausts integers through 250000 (three independent
implementations; per-driver exhaustive bounds 50000, 200000, 250000,
with structured samples to 1024 bits), replays the filed band/orbit
corpus, and carries fifteen named mutation controls. This promotes only the reopening
witness from probe to candidate-lemma level; the suffix-local wall and
all of its recorded fences remain unchanged.

**(G3) frontier.** With (G1)–(G2) available at candidate rung, the wall
branch re-poses as carry-sustainability on this one finite machine
along H1's TENDING-only printed `1^d` schedule. The `+1` sign-site is
that forced digit 1 written at the LSD end before the next halving
run; the proposed instrument must consume carry/terminal state against
realized-orbit integrality and must say explicitly what its
ghost-opaque view sees. The composite is confirmed faithful on the tape
alone: the odd step writes 1 at the LSD end (`[1·w] = 1/2 + r[w]`, the
recorded EVG25 Cor. 3.2 convention), the even step is the sequential
machine above, and with the schedule supplied the two generate the
shortcut orbit with no integer arithmetic in the loop. This fixes the
shape of the (G3) demand: the schedule must be **printed**, never read
off the tape. Reading it off the tape would mean deciding evenness of
`[w]` for `w ∈ L`, which is exactly an `L`-membership test on the
halved word — the non-positional input the terminal-form law requires
this instrument to declare, consumed at the accept/terminal condition
and not available to the finite machine (`L_{3/2}` is not
context-free). In H1's TENDING form the `1^d` schedule is printed, so
the carry-sustainability question is well posed as a schedule-driven
question; a pose that silently reads parity off the tape has smuggled
in an integrality decision, and that failure mode is now named. No
factor-language-only or H2-overlap conclusion is licensed by the
present lemma.

## The Z-number calibration and the push-out (carried walls and the residue)

Mahler's Z-number problem is the bridge's difficulty gauge, via the
printed carry dictionary (AFS §6: Mahler's Z-number expansion IS the
minimal word of the tree; the integer-part map is the `⌈3x/2⌉`
recursion): their kill needs ONE occurrence of the factor 11 per
minimal word and has stood open since 1968 — even the letter-occurrence
('4/3') question is open — while this shell's demand is
infinitely-often on a comparable carry word. The problems are
wall-complementary: their once-suffices demand would die on this
corpus's finite-window universality (L600, tier 0), and this shell's
tail demand has no analogue wall on their side; the transportable
content is the counting method (already fenced into the finitisation
lane) and the affine push-out computation. The lawful residue after
the walls take their cuts is the **state-conditioned push-out**: the
designed missing lemma "on any DIV*∧H1 word past the `Q > V` onset,
every window of length `f(V)` contains a lift bit `η = 1`" (`f`
explicit) — it escapes the descriptive wall (not a complexity demand)
and L600 (the conditioning is the unbounded tail quantifier), and it
is the Ψ-form's two clauses fused (every realizer `M ≥ 2^{N(V)}`;
`sup_V = ∞` from H1's TENDING form). It is a lawful rearrangement of
the target, not a reduction; its first probe is clearance-conditioned
lift-bit window statistics on the explicit cell words (extending the
door's unconditioned baseline).

## Ghost verdict and fences

- The tape reading is ghost-opaque: tree nodes are integers, and the
  tape accumulates the whole orbit history — exactly the input the
  L34 constant-itinerary ghost lacks. The normality/equidistribution
  web (Andrieu–Eliahou–Vivion Thm 1.7: minimal-word normality ⟺
  `⌈(3/2)·⌉`-orbit equidistribution mod `2^k`) lives on the ghost's
  own recursion — ghost-admitting supply, lawful only as calibration
  or wall, never a kill carrier.
- The tail-transfer dictionary (lift bits ⟺ an AFS-side tail property
  of the same integer data) is a two-completion digit dictionary —
  priced as the problem itself, never consumed as a lemma.
- H1 enters ONLY in the TENDING form. The even-density equivalence of
  Eliahou–Verger-Gaugry (Prop. 2.6: Collatz ⟺ every Collatz word has
  even-density → 1/2) is whole-conjecture currency and carries the
  H2-OVERLAP flag if ever read as a horn statement.
- No export into the Z-number problem; content flows inward only.

## Owner's grade (G1 front)

**ADOPTED — with the gate's probe verdict recorded.** The route stands
as the only coordinate system on record where scale is height, and its
fate rides entirely on the ÷2 tape lemma; on that gate the
suffix-local branch is refuted-as-probed — edits to the second tape
are global — so the dichotomy's wall branch is the live one, filed
with its reopening condition ("any transducer class realizing ÷2 on
`L_{3/2}`") and the lane import-structure-only as fenced. The Z-number
calibration and the state-conditioned push-out ride as the lawful
residue. The wall-branch resolution is adopted as a wall record,
consumed per its stated scope only: the verdict is sample refutation
on exact integers, never a proof-grade closure of the dichotomy, which
remains the gate's open form.
