---
name: spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting
desc: |
  The finitisation step of the SUST instrument named exactly and its
  positional face closed: (S) ⟺ (S_tail) ∧ RDX (candidate proof), and
  word-level RDX is FALSE by the burst–cooldown witness w* — an explicit
  parity word with DIV*, every anchor pd, dips Q ≤ 2 infinitely often,
  unbounded high-clearance episodes, and every positional corpus law
  satisfied, its finite prefixes realized by genuine integer orbits.
  Consequence: a finitisation proof must consume ν(w)-integrality on the
  DIV* ∧ ¬H1(episode-unbounded) word class; RDX-TIF is a second
  Bernstein–Lagarias slice, disjoint from TIF*'s.
tags: []
sources: []
status: open
created: 2026-07-30T09:20:00Z
updated: 2026-07-30T08:21:36Z
---

# spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting/evidence/_index|evidence/]]: The independent burst–cooldown witness probe: wstar_probe.py rebuilds
the three-cycle w* prefix from its schedule in exact integers, checks
strict anchor-score descent, the R-A ledgers, the dip/episode clearance
pattern, realizes the 1782-bit cylinder lift and follows its true orbit
to termination verifying every designed anchor's global pd status and
clearance class, and fires the two structural mutation controls
(cooldown gap 29 -> 27; delete-cooldown). main.py runs breadth mode and
exits 0 iff every decisive check is green.

***

**Status: open (tier 0, author-recorded throughout). Everything here is
lead material at candidate-proof or executed-machine-face rung, exactly as
marked; nothing is a claim of record. Vocabulary: the SUST instrument of
the [[spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap/_index|sustainability_finitisation_gap]]
lead, L577's anchor-clearance coordinates, and L601's tape dictionary.**

## The splitting: (S) ⟺ (S_tail) ∧ RDX (candidate proof)

Define, per orbit:

> **(RDX)** For every divergent positive T-orbit on which infinitely many
> pd anchors have `Q ≤ V₁` for some `V₁` (i.e. `¬H1`, by L577(E)), there
> exists `V ≥ V₁` such that the maximal runs of consecutive pd anchors
> with `Q > V` are eventually of bounded length.

Then `(S) ⟺ (S_tail) ∧ RDX`, and with the SUST page's candidate
`(S_tail) ⟺ L527`, **the finitisation step is exactly RDX** and
`(S) ⟺ L527 ∧ RDX`. Proof sketch: forward, shift the divergent `¬H1`
orbit to an odd seed `n < 2^B`, take `V` from (S) joined with `V₁`; past
the DIV\* onset every late `Q > V` run is `(B,V)`-sustainable, so bounded
by `SUST_pd(B,V)`. Reverse, fix `B`; bounded seeds are eventually periodic
with all `Q ≤ 3A_n`; divergent seeds are `¬H1` (H1 is excluded by
`(S_tail) ⟺ L527`), RDX bounds their late runs, and the finitely many
early runs and seeds are maximized after fixing `B`. The quantifier walk
survives an adversarial pass with no sequence-level cofinal-to-syndetic
inference anywhere; the walk consumes the SUST page's candidate
`(S_tail) ⟺ L527` bridge and does not promote it.

Consequences: (1) RDX is `¬H1`-class content — the do-not-weaken wall's
filing discipline binds: any RDX fragment is finitisation/H2-side
material, never L527 progress. (2) The tower's demand machinery (the
`φ(Q) → ∞` bar, the two-thirds-rate deep hits) is unavailable on RDX's
class by hypothesis — the dips reset the demand side infinitely often.
(3) (S)'s excess over L527 is a second, disjoint, integrality-hard kill
with less leverage than L527's own horn.

## The burst–cooldown witness w*: word-level RDX is FALSE

Parameters: entry depth 20; cooldown gap 29; burst schedule `L_j → ∞`
(executed `L_j = j + 3`). Cycle `j`: a burst of anchors with depths
`d_0 = 20`, `d_{i+1} = ⌈d_i·log₂3⌉` at gap 1 (blocks `[1^{d_i} 0]`),
`i = 0..L_j`, then one cooldown block `[1 0^{29}]`. Exact anchor
arithmetic, uniform in the schedule (candidate proofs; certificate
`5 − 3·log₂3 > 1/5` from `3^5 < 2^8`): anchor scores strictly decrease
along the whole word, so every anchor is pd (L577(A)) and the clearance
attains at the immediate next anchor; episode interiors carry
`Q_i = 3d_{i+1} − 2` (≥ 94, growing geometrically), burst tops `Q = 1`
and cooldown anchors `Q = 2` are the dips. For every `V ≥ 2`: dips
infinitely often (`¬H1`), maximal `Q > V` episodes of unbounded
pd-length, and DIV\* holds (per-cycle gauge gain ≥ 149 bits against
in-cycle drawdown ≤ 35). The cooldown gap is one unit above the exact pd
boundary: at gap 27 the handoff score rises by `+1` and the cooldown
anchor loses pd — the structural mutation control.

Machine face, executed twice independently: the survey construction and
the detached probe (`evidence/wstar_probe.py`, breadth = 3 cycles / 1,782
letters / 21 anchors; deep = 6 cycles / 8,909 letters / 51 anchors).
Strict descent, exact R-A ledgers (coefficient-`5 → 4` mutation fires on
every cycle), and the cylinder lifts realized as genuine positive
integers whose TRUE orbits (terminating in 14,374 and 75,697 shortcut
steps) keep every designed anchor globally pd, every dip, and every
episode anchor — the rare-dip shape carried by the full Q-recursion,
clock, financing bookkeeping, and bank signs, not by an abstract
sequence. The 20,000-letter cylinder residue has ones-density 0.5035 and
longest zero-run 12 (finite evidence only). Schedule scope of record:
entry depth 20 with gap 29 is schedule-uniform as proved; deeper entry
depths need matched cooldown gaps (exact floors: gap 73 at depth 50, 148
at depth 100 — a mis-matched grid loses strict descent at the
cooldown-to-entry hop).

**What w* proves, exactly:** there is an explicit parity word with (i)
DIV\*; (ii) every anchor pd; (iii) pd-anchor dips `Q ≤ 2` infinitely
often; (iv) for every `V ≥ 2`, unbounded `Q > V` pd-episodes (H2-filed:
a per-window size statement about a `¬H1` object); (v) every positional
corpus law holding verbatim; (vi) every finite prefix realized by a
positive integer orbit. **Not asserted:** integral realizability of the
infinite word — `ν(w*) ∈ Z_{>0}` would be a divergent `¬H1` integer
orbit, which nothing here bears on.

## The upgraded seam ruling (the wall this witness builds)

The SUST page's finitisation-seam ruling ("any proof must consume
pd-anchor structure, never sequence combinatorics") is upgraded:
pd-anchor structure is **necessary but not sufficient**. Scope stated
carefully (the wording that is warranted): any **universal implication
from the enumerated word-level laws that w\* satisfies** — the
Q-recursion, the record ledger and R-A, the financing caps, the record
skeleton, bank signs, any monotone positional functional or prepayment
inequality, with or without the seed's bit-count as cardinality — cannot
derive RDX, because w\* satisfies the hypotheses and breaks the
conclusion. (Not covered by the wall: functionals of the complete
infinite word — tape-finiteness itself is such a tail functional; the
wall constrains law-consuming derivations, not arbitrary functionals.)
Composed with L600's COROLLARY, the surviving inputs are the infinite
tail itself, the seed's bitlength consumed structurally through `ν(w)`,
or the pre-killed archimedean class. **The bar shape: a finitisation
proof must distinguish two words sharing every enumerated positional
invariant, which only `ν(w)`'s digit tail does — it must consume
integrality on the DIV\* ∧ ¬H1(episode-unbounded) word class.**

Convergent evidence from the abstract side, independently machine-checked:
the L577(C) recursion with free legal inputs `(d, g)` realizes the SUST
page's dual witness exactly (4,201 indices, zero mismatches, the
reset-coefficient mutation firing), so the lawful-source boundary sits at the
financing coupling, not at the recursion; while the carry-free model
`k ↦ 3^k u` on Z₂-units is odometer-rigid — deep-hit sets are exact
arithmetic progressions of difference `2^{d−2}` and the analogous
horizon is bounded by 2 outright. The genuine orbit sits exactly between
the two model walls, and the cylinder carry
`C_{N+1} = 3^{ω_N}C_N + ω_N·2^N` is the one term separating them — the
sign-site of this whole lead.

## The profile geometry that survives (true fragments, not finitisers)

Exact dip–episode bookkeeping from the record ledger and the depth-supply
cap (candidate proofs; verified exactly on w\*'s bracketed episodes and on
a census of 613K+ low-bracketed episode ledgers over exhaustive odd seeds
`< 2^18` plus 10,000 64-bit terminating seeds, zero failures — shape data
only, all analysed orbits terminate): a deep episode entry is forced far
from a dip (entry gap `≥ d₀ + (3d₁ − V)/2`); after a dip the clearance
rebuilds at most 2 per elapsed clock step (`Q_i ≤ V + 2(e_i − e₀)` — the
cap's currency is clock); R-A prices the episode's clock and depth mass;
the next dip arrives depth-bounded-close to the episode's last anchor.
All four laws coexist with unbounded episodes — they convert demand into
clock and depth, both supplied free by a divergent tail. The refill
inversion, the burn-guard of record for financing-flavored attacks: the
burst-top dip is the **refill** site (the crash moves the `3^d`-mass into
the mantissa, bank rising by `≈ log₂3·d` bits — Mersenne carry strictly
positive per L599(d)) while episodes burn at most ~2 bits per hop; a
financing story must charge the dips, and the dips are where the orbit
gets paid.

Ghost discipline: eventually periodic words realized by positive integers
force cycles, and RDX-enemy words are provably non-e.p. (e.p. words have
eventually periodic, hence bounded, Q-streams); moreover `1^∞` — whose
2-adic seed is `ν(1^∞) = −1`, the ghost fixed point — lies in the
shift-orbit closure of every H1 enemy word (unbounded 1-runs), so enemy
closures are never minimal and every uniform-recurrence-from-minimality
import is structurally unavailable. The input the genuine map has and the
ghost lacks is integrality with a non-eventually-periodic word.

## Reformulation entry: RDX-TIF (the second Bernstein–Lagarias slice)

> **(RDX-TIF)** For every parity word `w` with DIV\*(w), infinitely many
> pd-anchor dips `Q ≤ V₁`, and `Q > V` pd-episodes of unbounded length
> for every `V ≥ V₁`: the 2-adic seed `ν(w)` has infinitely many nonzero
> binary digits.

Implication directions: RDX-TIF ⟺ RDX (both directions checked through
the L601 dictionary: a finite-one-bit 2-adic integer with DIV\* is
exactly a positive-integer RDX counterexample and conversely); with
`(S_tail) ⟺ L527`: `TIF* ∧ RDX-TIF ⟺ (S)`. By the `ν = Φ` identification
on L601's card, RDX-TIF is a second slice of the open half of the
Bernstein–Lagarias Periodicity Conjecture, disjoint from TIF\*'s slice
(TIF\* lives on DIV\* ∧ H1 words; RDX-TIF on DIV\* ∧ ¬H1 words) — and its
word class is provably nonempty (w\*), unlike anything exhibited for
TIF\*'s. Bridge obligation, priced: consuming the BL open half imports a
full open problem; the floor instance — the first mandatory consequence
of any finitisation proof — is the non-integrality of the one explicit
2-adic limit `ν(w*) = −lim C_N 3^{−O_N}`, a single deterministic,
self-similar, non-automatic word (fixed-`L` periodic-burst variants are
e.p. with rational `ν` and bounded episodes — no enemy); Mahler-method /
functional-equation genres are the nearest foreign contact, named as
speculative.

## What would sharpen this

An adversarial fresh-context walk of the two candidate proofs (the
splitting; the schedule-uniform anchor arithmetic — a page of elementary
integer inequalities each); the ν-digit census extended past 20,000
letters; and any progress on the floor instance `ν(w*) ∉ Z_{>0}` — which
would close the finitisation for the witness family and calibrate the
integrality methods TIF\* itself needs.

## Consumed rows and fences

Tier 0, author-recorded. Consumes L577 (tier 0: clauses A/B/C/E/F), L578
(tier 0: the `Q ≤ 5d` cap and financing scope notes), L599 (tier 0: the
record skeleton and the Mersenne carry sign-site), L600 (tier 0: LEMMA A
bank direction; COROLLARY input classes; THEOREM 2 for the finite-window
face), L601 (tier 0: the tape dictionary, DIV\* positionality, `ν = Φ`),
and the SUST lead's R-A law and sandwich as candidate proofs (open, tier
0 — cited, never promoted). (S) is a sufficient condition for L527,
strictly stronger unless finitised — never a reduction. L527's horn is
the TENDING form; every per-window statement here is H2-flagged. This
lead BOUNDS NOTHING about integer orbits: it walls a mechanism class and
names the surviving carrier; the witness is a word whose integral
realizability is not asserted.

## Owner's grade (the front that owns this ladder)

**ADOPTED — rank 1 of the finitisation-gap intake.** The burst–cooldown
witness `w*` is a genuine refutation product: word-level RDX is FALSE,
so the finitisation step cannot be closed positionally — any proof must
consume `ν(w)`-integrality on the `DIV* ∧ ¬H1(episode-unbounded)` word
class. This repriced the tape-path map's GAP t2 (the repricing note
rides the map). Dependency exposure, named: this lead consumes L599,
L600, and L601 fragments whose cards' pooled docket pass returned
refuted-as-stated on card-surface/dependency defects with exactly the
consumed fragments (L599's plus-lane, L600's LEMMA A, L601's core
ν/TIF* proposition) reported SURVIVING the pass's independent routes —
the fragment-level survival must be confirmed against the docket
reports when the cards repair, and the lead's grade is conditional on
that confirmation in precisely this sense.
