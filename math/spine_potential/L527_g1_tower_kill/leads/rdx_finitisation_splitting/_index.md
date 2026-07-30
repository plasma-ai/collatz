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
  Bernstein–Lagarias slice, disjoint from TIF*'s. The steering lemma
  (frontier-digit identity + two-gap freedom) prescribes one realizer
  digit per cycle inside the class: explicit enemy words with
  non-integer, even 2-adically irrational, realizers at candidate level,
  and the S3 decision-robustness bar — any RDX proof must consume the
  rigid stretches uniformly.
tags: []
sources: []
status: open
created: 2026-07-30T09:20:00Z
updated: 2026-07-30T13:27:35Z
---

# spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/rdx_finitisation_splitting/evidence/_index|evidence/]]: The independent burst–cooldown witness probe: wstar_probe.py rebuilds
the three-cycle w* prefix from its schedule in exact integers, checks
strict anchor-score descent, the R-A ledgers, the dip/episode clearance
pattern, realizes the 1782-bit cylinder lift and follows its true orbit
to termination verifying every designed anchor's global pd status and
clearance class, and fires the two structural mutation controls
(cooldown gap 29 -> 27; delete-cooldown). steering_probe.py checks the
frontier-digit identity against the independent cylinder residue,
builds the 9-cycle steered word with alternating digit prescriptions
(all verified off the residue, both gap branches exercised), and fires
the gap-27 mutation. main.py runs both and exits 0 iff every decisive
check is green.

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

Consistency with the
[[spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap/_index|SUST page]]
as printed, checked clause by clause: its strength sandwich
`L529 ⟹ (S) ⟹ (S_tail) ⟺ L527` leaves `(S_tail) ⟹ (S)` open, and the
splitting refines that exact gap as RDX; its finitisation-seam ruling
requires consuming pd-anchor STRUCTURAL laws (the Q-recursion, R-A,
financing), which remain available on the `¬H1` class, while what this
page removes is only the H1-CONDITIONAL demand consequences — structural
≠ conditional, both statements stand, no contradiction.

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
integrality on the DIV\* ∧ ¬H1(episode-unbounded) word class.** The
steering lemma below sharpens the bar once more (the S3
decision-robustness corollary): the integrality consumed must be
**robust to one freely chosen digit per cycle** — a proof cannot lean on
special digit structure of any particular member's realizer, because the
class realizes a full binary tree of digit choices; it must consume the
rigid stretches between decisions, uniformly in the decisions.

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

## The steering lemma: integrality consumed on the enemy class

Everything in this section is DIV\* ∧ ¬H1 class material —
finitisation-side, never L527 progress (H2 flag). Sign-blind flag
carried honestly: the construction transports verbatim to 3x−1; this is
lawful because the deliverable is non-integrality of DESIGNED words —
true in both signs — never a no-divergence conclusion.

**The frontier-digit identity (candidate one-line lemma from L600's
inverse cylinder).** With `y_0 = 0`, `y_{N+1} = T(y_N + η_N·3^{O_N})`
(`y_N = T^N(R_N)`), the `N`-th binary digit of the realizer obeys

    η_N = ω_N XOR parity(y_N),

an exact word↔digit bridge in orbit currency. It DERIVES the ghost
(`1^∞` gives all-ones digits, `ν = −1`) and the rational anchor
(`(10)^∞ → ν = 1`); the digits of `ν(w)` are the letters XOR the parity
trace of an infinite-state process (no finite-state collapse —
L114-adjacent). The `+1` enters exactly here: the odd branch's `+1` in
the `y`-update is what makes `parity(y_N)` a nontrivial,
history-dependent bit — the carry-free odometer mirror has nothing to
steer. Machine face: zero mismatches against the independent
cylinder/modular-inverse residue on 50 random 120-letter words, plus
both anchors (`evidence/steering_probe.py`).

**Two-gap freedom (sub-lemma, candidate).** In the burst–cooldown
schedule the cooldown gap may be chosen per cycle in `{29, 30}`: the
cooldown-to-entry hop descends iff `g ≥ 28` (exact arithmetic; the
recorded gap-27 mutation control sits one below), within-burst descent
rides the certificate `3^5 < 2^8` as on w\*, and every class property
(DIV\*, all anchors pd, dips infinitely often, unbounded episodes,
every positional law) holds for EVERY gap assignment in `{29,30}^N`.

**Steering lemma (candidate).** At the decision position of each cycle
(the letter after the 29 common cooldown zeros) both letters are
lawful, and choosing `ω := (desired digit) XOR parity(y)` PRESCRIBES
the realizer's binary digit there — one free digit per cycle, inside
the exact enemy class. Consequences:

> **(S1)** Alternating prescriptions give explicit enemy-class words
> whose realizers have infinitely many ones AND zeros — not integers of
> either sign: the first proved (T1)/(T2) RDX-TIF instances, at
> candidate level.
>
> **(S2)** Diagonalizing against an enumeration of all
> (period, preperiod) pairs — at cycle `i` prescribe
> `η_{N_i} := 1 − η_{N_i − p_i}` when readable — violates every
> eventual-periodicity hypothesis: the realizer is 2-adically
> IRRATIONAL (T3), at the same cost as (T1) on the steered subfamily.
>
> **(S3) The Cantor-tree corollary (the decision-robustness bar).** The
> class realizes a full binary tree of digit choices, so its realizer
> set contains a Cantor set. Any proof of RDX must therefore consume
> the RIGID stretches uniformly in the decisions — digit structure of
> individual realizers is freely destructible.

Machine face, exit-determining (`evidence/steering_probe.py`, run by
`main.py`): the 9-cycle steered build (37,336 letters, 91 anchors) with
alternating prescriptions — 9/9 prescribed digits verified
INDEPENDENTLY off the cylinder residue (not the recursion that chose
them), both gap branches exercised, strict anchor-score descent
throughout (all pd), 18 dips `Q ≤ 2`, maximal `Q > 2` episode lengths
`4..12` growing with the schedule, DIV\* gauge floors at the decisions
growing `149 → 21,277` bits, the whole prefix realized by a genuine
positive integer, and the gap-27 mutation breaking descent. Shape-data
fence: the probe verifies finite prefixes; class membership of the
infinite steered words is the candidate proof's.

**What the lemma does NOT do, said loudly.** It does not decide the
rigid w\* (all letters pinned; the hard cell below stands). It does not
prove or approach RDX — RDX quantifies over words we do NOT design; the
lemma CALIBRATES it: no instance is hard, the quantifier is (all the
difficulty is uniformity over the rigid complement of a steerable
tree). It is not a reduction of (S); per the SUST page's discipline it
is strength calibration. Dedupe note of record: this is NOT L600's
THEOREM 1 (which realizes arbitrary words after tape exhaustion — a
different object with a different quantifier).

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
full open problem.

**The floor instance, graded (a pair, replacing the bare instance).**
The first mandatory consequence of any finitisation proof splits into:

- **The proved rung**: (S2) steered irrationality — explicit
  enemy-class words with 2-adically irrational realizers, at candidate
  level (the steering section above). This is the class's first proved
  non-integrality content.
- **The hard cell, restated**: exhibit ANY rigid, decision-free
  enemy-class word with provably non-integer realizer — e.g. the
  original `ν(w*) = −lim C_N·3^{−O_N}` (fixed-`L` periodic-burst
  variants are e.p. with rational `ν` and bounded episodes — no enemy).

The rigid instance is reclassified as **Erdős-digit genre** — priced
at-or-beyond the current frontier on three independent grounds: (i) the
anchor-block series has approximation quality `1/log₂3 < 1`, below the
Liouville threshold (the cut_criterion_wall identity in 2-adic
clothes; the density of w\*'s ones tends to 1 along bursts); (ii) the
schedule's carry orbit lives in the powers-of-(3/2) Mahler Z-number
neighborhood (open since 1968) — pre-priced beyond reach; (iii) the
digits are coin-like in every measured sense (ones-density 0.4989 at
N = 60,000 by two independent algorithms; 2-adic span at the N/2
random ceiling at every checkpoint N = 200..12800 by Gauss lattice
reduction, with e.p. controls recovered exactly). The circularity wall
behind (iii), recorded once: digit-side tools (Mahler classical/p-adic,
Adamczewski–Bugeaud automaticity, automatic/substitutive/Sturmian,
FCSR) require low-complexity digits; word-side tools (Loxton–van der
Poorten/q-difference — fenced — Rowland–Yassawi, DML/SML local pieces)
require periodic or linear exponent ladders (the schedule is
geometric-irrational and non-e.p.); and the one exact bridge between
the sides (the frontier identity) is an infinite-state carry process
whose digit behavior on non-e.p. words IS the open half of Periodicity.
Any future proposal on the hard cell names its NEW quantitative input.

## What would sharpen this

An adversarial fresh-context walk of the candidate proofs (the
splitting; the schedule-uniform anchor arithmetic; the frontier-digit
identity; two-gap freedom; S1/S2 — each a page or less of elementary
integer arithmetic, no imports); the ν-digit census extended past
20,000 letters; and any progress on the hard cell (a rigid,
decision-free enemy word with provably non-integer realizer) — which
would close the finitisation for a witness family and calibrate the
integrality methods TIF\* itself needs, against the recorded
circularity wall.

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
