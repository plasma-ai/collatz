---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict (REFUTED /
  SURVIVED / UNRESOLVED / NO-OP) with the concrete reason, and the
  audited-state fingerprint appended once the wrap-up's writes land.
tags: []
sources: []
created: 2026-07-29T10:46:01Z
updated: 2026-07-29T10:46:01Z
---

# audits

## 1.1 — the anchor-clearance reduction chain

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-29T10:45:31Z. Iteration label: 1.1.

**Central claim audited:** the anchor-clearance reduction chain the staged
L527 route files and the g1 re-aim cites — the clearance theorem (pullback +
clauses 1–5 with the initial-segment restriction) plus Theorems A–D,
culminating in "H1 holds iff the clearance Q_r tends to infinity along pd
anchors," at rungs `Candidate proof` (clearance theorem) and `Proved`-at-tier-0
(A–D), with the L529 cross-horn map's held prefix standing on it at entry 3's
gap pricing.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, both fresh to this seat:

1. Analytical: Theorem C (CONVERGE's own named weakest joint) re-derived by me
   from Theorem B — the anchor split at ρ = r′ vs ρ > r′, the re-basing shift
   −2(d′+g), and the identity max(0, 3d′−2g, max(0,X)−c) = max(0, 3d′−2g, X−c)
   for c > 0 checked in both cases of X; attainment of the anchor-restricted
   max grounded in the kernel-proved `d3_isGreatest` rather than assumed.
2. Computational: my own independent implementation (no shared code;
   `tmp/review/refute_clearance_chain.py`, printed output read this session):
   3,000 seeds odd AND even, 35,355 blocks, 32,367 consecutive-anchor pairs —
   recursion (C) exact everywhere; (E)'s minimum-pd-depth law exact; clause 3
   both directions including 11,968 even-gap pd times all in Q=0 blocks; the
   positional criterion (B′) with explicit far-tail guard; the
   initial-segment fence exact (878 pre-anchor pd times, every one on an even
   seed); the trivial-cycle clearance Q=1 confirmed on all 3,000 tails.

The break I hunted and did not find: an even-gap pd time in a block of
positive clearance (would have killed clause 3's bookkeeping and with it
(E)'s "therefore"); a recursion mismatch at short gaps or the cycle boundary;
an odd-seed pre-anchor pd time (breaking the fence's stated scope).

Upstream chain acknowledged, not re-litigated: CONVERGE found and repaired the
clause-5 initial-segment proof gap (counterexample seed 4) and the entry-1
warrant misattribution on the map; RESOLVE independently confirmed both, fixed
two wording/self-containment defects in the staged drafts, added the
forward-direction separation (L428's headline now priced in both directions),
and sent a belt-and-braces id request (AD3DEC41; the captain's block
L573–L592 landed in reply). Correction of record, from the captain at MANAGE:
RESOLVE's "CONVERGE's radio never sent" disagreement was a FALSE NEGATIVE —
CONVERGE's send (67435E2A) landed and was receipted; the outbox-channel
listing does not show parent-inbox sends, so predecessor radio activity is
audited from the recipient's messages or the recorded step rows, never the
outbox listing alone. All three records stamped 1.1 with correct model pins.
No record failure this iteration.

Fingerprint (computed after all wrap-up writes): `3bcca189faa984eae81f8db02bc67b8819278148`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.2 — the H2 face freeze, the anchor-form reformulation, and the two-layer CARRY fence

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-29T12:49:04Z. Iteration label: 1.2.

**Records:** all three current and correctly pinned — ATTACK `1.2` (codex
seat, served-model attribution via session rollout since the activity table
carries no model column), CONVERGE `1.2`/opus-5 (matches `steps/04-CONVERGE.md`
pin), RESOLVE `1.2`/fable-5 (matches `steps/05-RESOLVE.md` pin). No record
failure this iteration.

**Central claim audited:** the composite the staged route files — (a) the
global-CT face freeze makes `L528.statement ⟺ Kill(FaceDIV) ∧ Kill(FaceCARRY)`
quantifier logic, kernel-anchored against the real L528 shell
(`FaceFreeze.lean`, axioms `[propext, Classical.choice, Quot.sound]`); (b) the
boundary-restriction lemma (R-1): global cofinal tameness localizes losslessly
(same W) to the anchor stream, where it is the L546-constant slope condition;
(c) the two-layer FaceCARRY fence — the (d,g) ledger is jointly NT∧H2
satisfiable (F3's stream), and every finite (d,g) prefix lifts to exactly one
odd-mantissa residue class realized by honest orbit segments (R-2), so no
finite-precision (2-adically-stable) instrument closes the face; the kill must
consume unbounded-precision Archimedean mantissa content.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Argument legs walked by me: I1/I2 (NT ⟺ ¬CT via quantifier negation +
   ℕ-totality; coverage by excluded middle with the H2 witness untouched —
   CT/NT are V-free; assembly both directions with n = 0 excluded inside ℋ₂);
   R-1's two directions (run pullback multiplies the tameness ratio by
   (2/3)^{k−r}; even advance fixes the odd count while the denominator grows;
   cofinality transfers because blocks are finite); R-2's induction (per-block
   congruence mod 2^{γ+δ′+1}, affine transport with odd multiplier and exact
   2-power division ⟹ exactly one nested refinement class per block).
2. Computational: my own fence-safe re-run of the least-independently-verified
   leg — RESOLVE's `mantissa_lift_probe.py` (author-run only until now):
   digest-identical copy (`bfaf55ef…`), run into `tmp/review/rerun/`, EXIT=0,
   printed output read this session — exactly-one-class at all 48 blocks by
   exhaustive per-block enumeration (not the formula), the 139-bit witness
   mantissa's honest T-orbit realizing all 48 prescribed (d,g) blocks, the
   irregular-prescription control, and the d′=0 mutation killed at zero
   survivors. Byte-identical to RESOLVE's recorded output.

The break I hunted and did not find: a V-dependence hidden in the face
predicates (would make I1's coverage V-sensitive); a quantifier slip in NT
(the kernel mutation controls pin it); a lossy direction in R-1's boundary
restriction (both directions walked; the two directional mutations convict on
real orbits); an empty or multi-class block in R-2's lift (would break the
bijection argument and with it the fence).

**Chain findings adopted after adjudication (all four of CONVERGE's
disagreements SUSTAINED by RESOLVE and confirmed here):** F1 — the frozen
split is price-asymmetric: L396/L566 target exactly FaceCARRY, while
L393/L565 target {Div ∧ CT} ⊋ FaceDIV, so the H2 conjunct is unspent on the
DIV face and `{Div ∧ CT ∧ H2} = ∅`-without-FLOOR is a new, cheaper posed
target; F2 — §5's trilemma was false: the anchor-stream reformulation (now
the filed route) needs no threading theorem; F4 — the dossier's §8
"direction gap resolved" conflated the logical direction with the corpus's
named FLOOR ⟺ kill(DIV) gap (L393(c)-fenced); the filed text carries the
R1–R6 repairs. Entry 10 of the cross-horn map: **NARROWED, not closed** —
the residual is the successor sub-problem (NT slope runaway vs cofinal
clearance resets on the autonomous hop, two-layer-fenced) plus the semantic
adoption call (g2p's).

**Not verified, held at their stated standings:** L527's
`anchor_clearance_reduction` (A)–(E) remains tier-0 author-recorded — walked
whole by RESOLVE including (E)'s blockwise eventual-quantifier reading, and
(C)/(E) arithmetic machine-checked at scale, but a same-team walk is not an
independent pass; everything clearance-shaped in the filed route rides it.
Staged for the verify wake (below). g1's two priority-8 candidates (special
schedule kill; open α-family) are unaudited child results — provisional,
MANAGE's docket, not judged here.

Fingerprint: appended after wrap-up writes land.

Fingerprint (computed after all wrap-up writes): `f55b23bde2eb059ef539b8fdb4664adfd2fac6f0`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.3 — the seam-row obstruction, the no-mint, and the three-cell partition

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-29T14:51:43Z. Iteration label: 1.3.

**Records:** all three current and correctly pinned — ATTACK `1.3` (codex
seat, no model_drop event on the step row, served as pinned per CONVERGE's
intake), CONVERGE `1.3`/opus-5 (matches `steps/04-CONVERGE.md` pin), RESOLVE
`1.3`/fable-5 (matches `steps/05-RESOLVE.md` pin). No record failure this
iteration. Staged package digests verified whole (`package.sha256`, 7/7 OK).

**Central claim audited:** the scope obstruction and its consequences — (a)
gap g0(i) of `board_composition_path` (FLOOR ∧ kill(L396-CARRY) ⟹ L529) is
dead as posed: L396's CARRY face is H2-scoped, so the composition's survivor
is `Div ∧ ¬H2 ∧ NT` = the H1 horn (`Collatz.L527.h1_iff_not_h2`), all of
L527's target with no bounded-depth fragment to peel off
(`exists_isPd_iterate_ge`); (b) the no-mint adjudication (L587 unspent —
the H2-scoped content already carried at route level by
`face_freeze_anchor_form`); (c) the three-cell partition route staged for
L529's ladder (`L528 ⟺ kill(a) ∧ kill(b)`, `L529 ⟺ kill(a) ∧ kill(b) ∧
kill(c)`, hypothesis-free, kernel-checked in scratch on the standard trio).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. The scope adjudication re-read from the primary sources live (not the
   records' quotes): `math/lemmas.md:359` — "the CARRY face is the
   never-cofinally-tame branch of the G2' working decomposition" — and
   `math/g2_divergence/_index.md:243` — the decomposition splits "a
   hypothetical H2 realization". The face's subject is H2 realizations; the
   obstruction's ground holds. CONVERGE's second, map-internal argument
   (the map's own entry 17 legitimizes the H2-scoped weakening ⟹ L528,
   contradicting its L529 framing) makes the verdict robust even if the
   area wording were re-adjudicated.
2. My own fresh run of the staged route evidence
   (`tmp/review13/route_evidence_fresh.txt`, printed output read, EXIT=0):
   all four checks PASS with nonzero counts (256,000 (seed,K) instances,
   267,171 pd times; 36 constrained models; L529 form on all 64
   unrestricted models), both mutation controls fire with printed witnesses
   (the (2)-drop mutation kills on 11 models, every one containing a
   bounded-depth H1 point — exactly the configuration the kernel lemma
   excludes).
3. The renamed Lean kernel core re-elaborated by me
   (`tmp/review13/three_cell_lean_out.txt`, exit 0): all eight declarations
   on the standard trio (one on a subset).
4. The consumption map (RESOLVE's R-1) walked by hand from the kernel
   definitions: only the L528 equivalence's forward direction consumes
   BoundedDepth ⇒ H2 (cell (a) drops its horn conjunct); the L529
   equivalence is constraint-free cover logic through the horn partition;
   (3) feeds disjointness and the no-depth-split fact. Matches the staged
   §(4) text after D1's fix.

The break I hunted and did not find: a global (non-H2) reading of the
working decomposition that would rescue g0(i) (the live area text
forecloses it); a consumption slip in the three-cell equivalences (my walk
matches R-1); a vacuous evidence pass (controls fire with witnesses).

**Chain findings adopted:** CONVERGE F1–F7 and N1 (the two-clock seam
already carried in `face_freeze_anchor_form/evidence/` — the fleet's fifth
novelty miss, first on this deck, and the sharper lesson: the pre-derivation
sweep must cover the target's whole ladder, evidence indexes included, not
the ledger alone); S1's self-correction; RESOLVE D1–D4 hardenings, the
CellBounded/CellUnboundedH2/CellH1 renaming, and R-3 (the L45(iii) tier-1
carriage of the bare-divergence ascent density — the sweep fired correctly
there, preventing miss six).

**Not verified, held at stated standings:** FLOOR (every "under FLOOR"
statement is conditional on a hypothesis the corpus does not hold);
`board_composition_path` entries 5–19 beyond the g0/g8/docket passages;
L396's forced-structure legs (g2p's fenced ground); the face-freeze route's
(A)–(E) clearance contingency (not touched by the three-cell route); g1's
L579 and pooled-verify request (unaudited child results — provisional,
MANAGE's docket).

Fingerprint (computed after all wrap-up writes): `dd6ffacc7dae7e70469cccbbe9c9d2b264ef7c40`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.4 — the reset-toll coupling law, its ceiling, and the H2 bridge

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-29T17:25:40Z. Iteration label: 1.4.

**Records:** all three current and correctly pinned — ATTACK `1.4` (codex
seat, outcome self-declared Candidate proof), CONVERGE `1.4`/opus-5 (matches
`steps/04-CONVERGE.md` pin), RESOLVE `1.4`/fable-5 (matches
`steps/05-RESOLVE.md` pin). No record failure this iteration.

**Central claim audited:** the composite the staged lead files — (a) the
coupling law C1/C2 (local reset-toll `A^3 < 2^{5g+q_r}(m')^3` on the honest
hop; global clearance-cone toll `A^3 3^{3O} < 2^{5τ+Q_r}M^3` with the NT
record-return refinement) at candidate-proof rung on tier-0 ground
(L577/L578(c)/L29(i)); (b) **the ceiling** (the iteration's lead finding):
every consequence of the reset-toll instrument reduces, up to the even-bank
slack `0 < log_2 P`, to L577(C)'s entry `Q_r ≥ 3d' − 2g` summed — an exact
identity (window-toll slack over `27^O m_1^3` EQUALS `2^{ΣQ−S1}P^3`) — so the
sparse-recurrence seam lemma both maps posed is closed as reachable by this
instrument, remaining doors = four named injections; (c) the H2 bridge:
`H2 ⟺ ∃V:` cofinally many pd ANCHORS with `Q_r ≤ 5V`, through L577(E).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Hand re-derivations, my own, this session: C1's core chain (hop cubed;
   `3(d'+g) ≤ 5g + q_r` with equality iff `3d' ≥ 2g` — both branches walked);
   the ceiling identity by pure algebra (substituting the cubed exact `(x+1)`
   transfer into the window toll's slack gives `2^{ΣQ−S1}P^3` exactly, `S1 =
   Σ(3d_{j+1}−2g_j)`); the telescope-absorption constant coincidence (kill
   threshold and forced average-depth cap both `5V/(5−2log_2 3)` — the
   `(3−2λ) = (5−2log_2 3)` algebra checked); and RESOLVE's four-step pd-bridge
   proof (within-run score fall of exactly 5, (E)'s iff both directions, the
   depth-0 edge via the D3 max factoring — all four steps re-derived).
2. Computational: fresh run of the staged evidence driver
   (`tmp/review14/fresh_run.txt`, printed output read this session, EXIT 0)
   — **byte-identical to the frozen output** (`diff` clean): 16 legs green,
   ceiling identity on 11,493/11,493 windows, H2 bridge on 13,117 pd times /
   7,936 pd anchors / 4,131 depth-0 edges, four mutations firing, grammar
   (N5) and affine-creature (N6) controls both recorded with the correct
   readings.

**Disagreements adjudicated (both in RESOLVE's favor, on my own walk):**
(1) CONVERGE's face-scope DOWNGRADE of the "cofinally many pd anchors"
sentence is REFUTED — the sentence is true via L577(E); CONVERGE's substitute
("anchors need not be pd") is itself wrong; its narrower hygiene point (cite
the L577(E)+§(4) bridge explicitly) is adopted in the filed text. (2) TEL
vacuity: conclusion stands; CONVERGE's one-line justification ran the
inequality backwards (`n ≤ Σd` gives `V·n ≤ V·Σd`, not `≥`); the filed text
carries RESOLVE's corrected absorption argument, which I verified by hand.

The break I hunted and did not find: a direction slip in the ceiling identity
(would make the closure claim empty — the algebra is exact both ways); a
quantifier slip in C2(h)'s infinitely-often conclusion (one uniform V, one
uniform M, prefix-excess argument confirmed); a grammar-stream PASS on the
full instrument (would convict it as (d,g)-only — N5 records the correct
split: toll layer satisfied, Archimedean clauses inapplicable); a creature
pass (N6: the c≠1 odd-step law breaks the transfer at every odd step).

**Not verified, held at stated standings:** L577/L578/L579 remain tier 0
(g1's pooled steward docket is the verify channel; L577(E) is newly
load-bearing through the H2 bridge — named in the verify-wake note); the
S-unit fourth injection is g1's unverified candidate (Evertse hypothesis fit
unchecked — carried at honest rung in the filed text); every asymptotic
quantifier is proof-only (both drivers print the scope line); ATTACK's
served-model attribution NOT VERIFIED (no model column in the activity table
— the standing canon-friction entry covers it). g0's L576 breakthrough
candidate and g2p's clause-(ii) theorem are unaudited child results —
provisional, MANAGE's docket, not judged here.

Fingerprint: appended after wrap-up writes land.

Fingerprint (computed after all wrap-up writes): `9145af0902bc05c30b5cea5cd9f12a032ef5e464`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.5 — the even-bank ledger cap: injection 2 closed in both directions

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-29T21:24:00Z (`date -u` at entry). Iteration label: 1.5.

**Records:** all three current and correctly pinned — ATTACK `1.5` (codex
seat; CONVERGE verified the served model from the rollout: `gpt-5.6-sol`,
matching the `steps/03-ATTACK.md` pin), CONVERGE `1.5`/opus-5 (matches
`steps/04-CONVERGE.md` pin), RESOLVE `1.5`/fable-5 (matches
`steps/05-RESOLVE.md` pin; a dead same-iteration RESOLVE predecessor was
archived intact and NOT adopted — its restart re-verified everything from
scratch). No record failure this iteration.

**Central claim audited:** the composite closure the staged lead files —
(a) the even-bank floor law (block telescope `P_block = B/A`; two-sided
comparison `(1/2)Σ2^{g_j}/A_j ≤ log_2 P_N ≤ (1/ln2)Σ2^{g_j}/A_j`), corpus
disposition CITE-NOT-DERIVE (the lower comparison is L379's f-bracket,
tier 1, verbatim in its ledger row); (b) the sign obstruction — the bank
enters the retained ceiling as positive slack, so no floor strengthens
L577(C) summed; (c) NC-2's cap — `Σu_j ≤ (2/(x_{r_0}+1))Σ2^{−R_j}`, a pure
`(d,g)`-ledger bound falsifying reopening item 2's premise; (d) the
word-decided equivalence — `P_∞ = ∞ ⟺ Σ2^{−R_j} = ∞ ⟺ Σ1/x_{r_j} = ∞`;
(e) the residual corner is ledger-satisfiable jointly with NT ∧ H2 (two
explicit words) and IS L393's kill(FD) cell, so injection 2 is closed in
both directions at the ledger level and its residue is owned DIV-face
ground.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Hand re-derivations, my own, this session: the block telescope's
   boundary bookkeeping (each even factor is `2(x_{t+1}+1)/(x_t+1)`, the
   gap run telescopes to `2^g(x_{r'}+1)/A = B/A`, endpoints checked);
   NC-1's factorisation (`x_{r_j}+1 = (x_{r_0}+1)2^{R_j}P_j`, per-block
   `(3/2)^d` then `B/(2^g A)`); the cap (†) with constant 2 (reindex
   `Σ_{j≥0}u_j < Σ_{j≥1}1/x_{r_j}`, then `(x+1)/x ≤ 2` and `P_j > 1`);
   the equivalence theorem BOTH directions (superadditivity
   `P_N ≥ 1 + Σu`, the bracket transfers `1/(2x'+1) > 1/(3(x'+1))` and
   `1/x' ≤ 2/(x'+1)`, monotone limits — no quantifier slip); RESOLVE's
   ε-form correction verified INCLUDING the counterexample to CONVERGE's
   density form (`R_j = log_2(j·log_2 j)`: series diverges, yet
   `R_j − log_2 j → ∞`); the witness coefficient `2log_2 3 − 3 ∈
   (1/6, 3/17)` from the two certificates; `Q ≤ 4` on the corner alphabet
   from L577(C)'s recursion (`3d′−2g ∈ {1,4}`; the recursion entry is
   `≤ 0` at both letters).
2. Computational, fresh: the staged evidence driver copied byte-verified
   (`shasum` equal, `a0918e7c…`) into `tmp/review15/` and run cold —
   EXIT 0, printed output read this session: legs (A)–(H) all PASS
   (31,306 anchors; whole-series `< 31` witness certification; f-bracket
   with the `g = 1` equality on 29,238 blocks; clause-(f) retained on 801
   pairs; both corner words; the dichotomy skeleton on 353 orbits with
   the constant-1 tightness family), all eight mutations fired.
3. Tier citations verified against the live ledger this session: L379
   tier 1 (row carries the two-sided f-bracket verbatim), L325 tier 1;
   the kill(FD) hinge verified on the live route page
   (`face_freeze_anchor_form` line 102: `CT ⟺ liminf_p x_p/P_p < ∞` =
   L393's `liminf R_p < ∞`).

The break I hunted and did not find: an off-by-one at the telescope's
window cut (both endpoints re-derived); a reindex slip in (†) (u_0 pairs
with x_{r_1} — checked); a quantifier slip in the equivalence (both
directions are monotone-limit arguments over set-restricted finite sums);
a wrong direction in the ε-form (the counterexample computes); a corner
word violating H2's clearance ceiling (the recursion caps Q at 4 on the
alphabet); a tier overstated (both t1 citations read live).

**Chain findings adopted:** CONVERGE's LEAD FINDING (novelty miss #7 —
the f-bracket filed in `1/x'` coordinates; formula-shape sweep clause)
plus RESOLVE's kin-clock addendum (miss-shape #8 averted: L325(c) t1 on
the odd-point clock — sweep both coordinate dialects); Claim 2
DOWNGRADED as CONVERGE graded it (conclusion right, inventory wrong —
clause (f) retained is the restrictive-sign consumer, and it still does
not bite); RESOLVE's supersession of CONVERGE's NC-4 item 2 and of both
page-edit drafts (the false positive-density clause is OUT of every
filed text); the L379 bracket ground strengthened to tier 1 (RESOLVE's
ledger read, confirmed mine).

**Not verified, held at stated standings:** the cap's constant 1
(asymptotically tight on `(4^k−1)/3`, unproved — the record claims 2);
kill(FD) itself (open, L393(d)'s reduction conditional on the L535 weld);
whether any orbit realises a corner word (the grammar-object scoping is
stated loud in the filed text); L577's tier (g1's steward in flight —
everything composes at tier 0 and no verdict anticipates it); the
convergent-route series divergence (CONVERGE's open item 6, unnecessary
for the docket). g0's 4/4 refuted-as-stated verdicts (L573–L576) are an
unaudited child result consumed here only as compass-premise input —
provisional, MANAGE's countersign docket.

Fingerprint (computed after all wrap-up writes): `d241ce0c6fe2a714d21e28f08d99c9c5e841ecce`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit — injection 1 obstruction closure (the clearance-budget pose)

Model stamp: this audit is written by Claude Fable 5 (`claude-fable-5`),
REVIEW seat, attached. Timestamp: 2026-07-30T00:00:46Z. Label: 1.6.

**Central claim audited:** injection 1 (the non-pointwise clearance budget)
is CLOSED at the strength posed — the exact aggregate `ΣQ_i + 5Στ_i =
3((p_N−p_0)+d_N−d_0)` is ledger-visible (the Archimedean/+1 terms an exact
coboundary), and the coexistence FAMILY (any `{1,2}`-depth word with `g≡1`
and 1-density below `2 − 1/(L3−1)`: joint NT∧H2 equality models satisfying
L577(C), plus the rational c=1 lift and the power-of-two honest completions)
shows no budget law derivable from ledger, ordered-field, or finite-cylinder
input alone — with the successor inventory CORRECTED to three lanes
(injection 3, injection 4, or word arithmetic beyond consecutive
repetitions), the original 3/4-dichotomy having been REFUTED by CONVERGE's
repetition-length law N1 (mechanism = L11(3) tier 1 / L35) and N2 (the
exhibited enemy grammar admits no infinite honest realization).

**Verdict: SURVIVED** — not refuted by this pass. Grounds, mine this
session, not the records': (1) I re-derived the load-bearing citation
repair myself — earliest attainer of the positive closed max is pd by
L577(B)'s positional criterion, and an earlier pd anchor would attain the
max, contradicting earliestness; hence witness = next pd anchor and
`Q = 3d' − 2τ` unconditionally on positive-clearance windows from L578(b) +
L577(A)/(B), never H1-scoped L578(e) — both directions walked, sound.
(2) I re-derived R1's score algebra (`S_i − S_{i+1} = 5d_i + 2 − 3d_{i+1}
≥ 1` on `{1,2}`, minimum attained at `(1,2)`) and the positional clearance
`Q = 3d_{i+1} − 2 ∈ {1,4}`. (3) Fresh re-run, my own scratch
(`tmp/review16/battery.py`, digest-identical copy `e4c02523…`, exit 0,
printed OVERALL PASS read in session): 433,757 windows on RESOLVE's own
seeds — next-pd witness positional, financing equality exact, aggregate
(4)/(5r)/(6)/(7) exact, both mutations fail everywhere; grammar n=5000
with L577(C) inclusive-max; lift 0/4096 integral rows; completions with
actual clearances (1,1,4,1) and the φ-shift; N1 on 132,516 repetitions
with 100% sharpness control; N2 crossovers k=5/9/19 pure-integer. All
printed numbers match the records. Chain quality: ATTACK's product HELD
under two independent passes with two repairs (display (5) `+`; the
citation scope) — both repairs verified live against the ledger rows this
session; the DOWNGRADE of the disposition rung (failed-approach/prose,
never candidate-proof) is CONFIRMED and binds the filing below.

**Not verified, held at stated standings:** the pinch conjecture (R2c,
heuristic — its proof/refutation is spawn material); the complexity-currency
judgment (labelled heuristic); non-consecutive recurrence (untouched,
L579/L580's face); the two p8 child breakthrough candidates (g0 8CD47C58,
g2p CD94C3FE — unaudited child results, compass inputs only, countersign/
audit rides their own channels); L544 stays tier 0 quarantined (rider (e)
respected — nothing here spends its margins).

Fingerprint (computed after all wrap-up writes): `5ba6aed4e0d62812dd43d4acd96397230c870f92`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Constant-seam iteration audit

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-30T02:03:05Z. Iteration label: 1.7.

**Records:** all three current (`1.7` first lines); CONVERGENCE.md model
stamp `claude-opus-5` = 04-CONVERGE pin; RESOLUTION.md stamp
`claude-fable-5` = 05-RESOLVE pin. No record failures.

**Central claim audited:** Theorem A — the escape-time complexity floor
`p_w(N) ≥ τ(N)` on distinct-value shortcut-T prefixes — together with its
finite chain (Lemma Q `1 ≤ Q_j`, `Q_j² ≤ 2E_j+1`; the two-sided
height–word exchange; the finite floor criterion; the sharp bounded-depth
budget `(A+1)O_j ≤ A(j+1)`; the A=1 extinction bound). This is the
load-bearing new result the staged lead files and future floors lean on.

**Verdict: SURVIVED** — not refuted by this pass. Refutation attempt:
(1) proof walked independently line by line at this seat — the collision
chain `2^N ≤ |x_j − x_i| < max(x_i+1, x_j+1) ≤ 2^N` is valid, τ's
minimality bounds both endpoints (both indices < τ); (2) the one
tier-bearing consumption checked against the live ledger row: L260's map
convention IS the shortcut `T(x)=(3x+1)/2 | x/2` with parity-before-step,
and T1 carries "length-l words correspond bijectively to residues mod
2^l" in-statement at tier 2 — the consumption is sound, no charter/shortcut
transfer gap; (3) Lemma Q's induction `(2E−1)(2E+2)² ≤ (2E+1)³ ⟺ −4 ≤
6E+1` and the telescoped lower bound re-derived by hand; the sharp budget
and extinction arithmetic (`4·4^j ≤ 3·U_0²·3^j·(2j+1)` via `2O_j ≤ j+1`
and `U_j ≥ 2`) re-derived by hand; (4) ONE computation re-run fresh at
this seat: the staged merged evidence driver
(`tmp/resolve/promote/escape_time_complexity_floor/evidence/main.py`) run
into `tmp/review/review_rerun.out` — printed output read: `OVERALL=PASS`,
exit 0, all counters equal to both dossiers' quoted values (622,050
factor↔residue identifications 0 failures; 198 escape windows, medians
3.000/4.181; 10,012 Lemma-Q and exchange checks; 9,716 budget checks with
190 equality witnesses; 302 extinction checks, max all-depth-1 prefix 41;
1,967 finite-floor criteria certified end-to-end).

**One precision defect found (correction applied at filing, not a
refutation):** the finite floor criterion's displayed statement omits the
distinct-value hypothesis it inherits through Lemma Q — the filed page
adds the clause "on a distinct-value prefix" to the criterion.

**Carried context on the wider chain:** CONVERGE's C2/C4 product
downgrades (R-entry and R-rep are re-derivations of content already filed
on the L529 bare-cell route's (R3) clause and the repetition_length_
rigidity lead, in weaker forms) were verified by RESOLVE against the live
shelf files and stand; C1's real channel is L31(ii) tier 1 verbatim,
uncited by ATTACK (cite-never-reprove miss, recorded); C5 (the fresh
in-tree complexity floor) HELD — the one genuinely new derivation of the
attack proper; the seam's honest form is ONE archimedean growth budget,
THREE 2-adic demands, κ = each reading's maximal-growth degenerate value.
Breakthrough flags: NONE at all three seats, concurring.


### Addendum — the L585 countersign (companion docket, same session)

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat.
Timestamp: 2026-07-30T02:03:05Z (session continuing past it). Label: 1.7.

**Countersign verdict on research's ask 9A4D20E1: ASSERTED.** The grading
chain stands as recorded. Legs, each re-run at this seat and judged from
printed output: (1) L585 primary evidence `evidence/main.py` — ALL LEGS
PASSED, exit 0, including the N9 repair (`resolvent_assertion.py`: exact
finite-tail identity asserted, false-denominator and duplicated-image
mutations rejected); (2) the preserved lot-2 verifier
`evidence/verify/main.py` — PASS, real exit 0, substantive inventory
(mpmath oscillatory witnesses at three precisions both sides of the gate,
41-term exact Fraction resolvent with mutation rejection, SMT antichain
synthesis, caterpillar packing bound) — after curing an environment fault
(`z3`/`mpmath` absent; `assets/requirements.txt` deps installed and added
to setup.sh — a missing library is an environment fault, not a failed
reproduction); (3) `grading_contract_check.py` against the committed
report — PASS, 10 claims, 115 structural checks, inventory 9
refutation-failed + 1 refuted-as-stated = the grading record's; (4)
independence/seed-exclusion re-check on the report — frozen bytes via
`git archive` at pin `000f274e`, no working-tree reads, structurally
disjoint reproduction routes, cause-probed merge-base move (own init
commit only), empty subscriptions/inbox; (5) fidelity spot-check: the
minted card's clause 2a matches the audited restatement.

**What it licenses, exactly:** the author-equals-commissioning-manager
defect is cured by this non-author countersign; the tree can warrant
tier 1 on L585's four clauses (2a–2d, refutation-failed) as stated,
subject to the claim owner's card↔pin fidelity affirmation at the row
edit (spot-checked at 2a here; the full-card walk is the owner's at the
edit). The row edit belongs to research's/g2p's pen, never root's. The
companion plan's A.1 note ("no tier motion above 0 is licensed by
countersign alone — the tier-1 move still needs its independent pass")
was WRONG on the second half: the lot-2 pass IS the independent
fresh-context pass; what was missing was exactly this countersign.
Recorded as a plan deviation.

**Convention-8 flag (MANAGE routes):** L585's committed
`evidence/output/*.log` and `results.json` embed absolute machine-local
worktree paths (research's filing) — committed outputs carry zero
evidentiary weight and should not carry machine paths; my re-run churn
was restored, the pre-existing violation is research's to repair.

Fingerprint (computed after all wrap-up writes): `688980237f9bd5fd3032e76f330f3bcf2f5f0909`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.8 — the seam-page repairs, the two-family fence, and THEOREM N

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-30T05:41:20Z. Iteration label: 1.8.

**Records:** all three current and correctly pinned — ATTACK `1.8` (codex
seat; the activity row carries no model column, standing canon-friction
entry covers attribution), CONVERGE `1.8`/opus-5 (matches
`steps/04-CONVERGE.md` pin), RESOLVE `1.8`/fable-5 (matches
`steps/05-RESOLVE.md` pin). No record failure this iteration. Staged-package
digests spot-verified against RESOLVE's table (band.py `9ec77780…`,
main.py `93b04e32…`, `_index.md` `c48586b9…` — all equal).

**Central claim audited:** the composite the staged package files — (a) both
seam pages repaired faithfully against the two-lot refuted-as-stated report
with every surviving core preserved (reset_toll_ceiling: consecutive-tail
scoping + bank-sign fix + narrowed reopening item 1 + Q=V=0 wording + the
cofinal red-leg; even_bank_ledger_cap: stage-doubled witness removed with
its convergence certificate, endpoint pairing fixed, the adaptive word
promoted to corner witness); (b) the adaptive-band induction
`|R_j − τ_j| < 1` on four exact certificates; (c) the cofinal-inventory
fence (Families P/Z — no density/mass/run/slope law follows from H2's
cofinal bounded-clearance inventory at the L577 ledger level); and (d)
THEOREM N (near-critical sparse selection: slope runaway + divergent ledger
series + pd-density zero + quadratic skipped mass, with the all-`n` band
lemma as R1-repaired at hypothesis `Δ_0 ≥ 7`) — the record's flagged lead
finding.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, mine this session:

1. Hand re-derivations of the newest least-audited paragraphs — RESOLVE's
   R1 repair: the reachability reduction (`aΔ − 1 − β ≥ Δτ_0 + δ` ⟺
   `aΔ ≥ 41/20`, the log₂3 terms cancelling exactly; Δ ≥ 4 via
   `3^80 > 2^121`, checked 80·log₂3 ≈ 126.8), the growth invariant
   (`Δ_n(7log₂3 − 10) ≥ 5log₂3 − 9/5`; at Δ = 7 reduces to
   `220·log₂3 ≥ 341` ⟺ `3^220 > 2^341`, checked 348.7 > 341; integrality
   upgrade to `Δ_{n+1} ≥ Δ_n + 1`), the steady/climb clause partition
   (`β + δ < 1/2` ⟺ `4^20 < 2^9·3^20`, both window cases walked), and the
   R1 breakage itself (Δ_0 = 3: top ≈ 0.340 < W ≈ 0.635 — the gap was
   real, the repair is sound). Claim B's induction re-walked: base j=0..2,
   all four certificates ((5/4)³ < 2 worst-case j=2; (9/8)^6 > 2 i.e.
   531441 > 524288; 16 < 18; α < 1), both cases resetting one side from
   the case hypothesis. Claim A's counterinput re-computed:
   `2^{ΣQ−S1}P³ = 32/27 > 1` at (1,0,4/3) with ΣQ ≥ S1 false. Family-N
   structure walked: shallow scores 3−4j rel. exit, first shallow
   Q = 9−σ ≥ 7 > 5 (not pd), deep Q = 5−σ ≤ 5 (pd), far-future
   majorization by strictly decreasing deep scores.
2. Computational: ONE fresh re-run, my own digest-verified copy
   (`tmp/review18/band_copy.py` = `9ec77780…`), exit 0, printed output
   read this session: all eight certificate legs OK, 120 blocks with
   every window reachable and `Δ_{n+1} ≥ Δ_n + 1` at every block, band
   held at every one of 120 blocks (max e_n = +0.418 inside the 0.465
   envelope), pd = one per block (density 1/7344 on the checked prefix,
   decaying to 6.07e-33), harmonic minorant 2.189/120 blocks, and BOTH
   hypothesis mutations fire with exact certificates (Δ_0 = 3 via
   `3^60 < 2^101`; Δ_0 = 4 via `3^100 < 2^161` — both re-checked by hand).

The break I hunted and did not find: a later-block window unreachable
despite Δ_n ≥ 7 (the growth invariant closes it); a sign slip in the two
certificate reductions (both re-derived exactly); a climb-phase envelope
violation (the clauses partition on the sign of e_n); a shallow anchor
walking back into the pd set (cone-tightness pins it out, and mutation (a)
fires when slack is given); a non-strict band passed off as strict (leg H
now checks strict — RESOLVE's hardening).

**Chain findings adopted:** RESOLVE's R1 (SUSTAINED as a real defect in
CONVERGE's staged addendum, repaired before filing — the Δ_0 ∈ {3,4}
breakage is exact); RESOLVE's convention-8 scrub (session labels caught in
CONVERGE's staged drivers, scrubbed); CONVERGE's three evidence notes
(reset-toll certificates explained on the page; leg (F) mutation now
computation-driven; leg (H) strict) — all discharged in the final package.
CONVERGE's breakthrough flag on THEOREM N SUSTAINED at its honest rung:
the band-transplant from the anchor index to the selected boundary is a
genuinely new move on this ground; candidate proof awaiting adversarial
audit, tier 0, no tier asserted.

**Not verified, held at stated standings:** THEOREM N's two-letter family
band (finitely verified only — the proved all-`n` band is the one-letter
sub-family, and the page says so); the sub-geometric-growth question (open,
not needed); L577/L578/L579 remain tier 0 (g1's channel; docket #2 re-keys
both repaired pages plus the new leads); the three staged pool leads
unchanged. The GT-FLOOR grading (captain p8 4767BB69) is recorded as a
separate addendum below once executed at this seat.

Fingerprint: appended after wrap-up writes land.

### Addendum — the GT-FLOOR grading (captain docket 4767BB69, same session)

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat.
Timestamp: 2026-07-30T05:41:20Z (session continuing past it). Label: 1.8.

**Grading verdict on the sealed verifier's two-iteration docket: ASSERTED.**
The report (787 lines, read whole from the steward's committed branch bytes —
the branch is unmerged; merge is PREPARE's) holds. Legs, each judged at this
seat: (1) keeper D1 (the structurally disjoint reverse-lift reproduction)
re-run fresh from branch-extracted bytes — exit 0, tail byte-matches the
preserved output, verdict line printed; (2) keeper B1 (exact dyadic
summation, every pre-threshold block paid) re-run fresh — exit 0, tail
byte-matches, integer majorant ceiling 960187; (3) independence re-checked
from the committed blind-checks record: two auto-wired subscriptions removed
before any read, inbox `[]` throughout, no inbound merge, base move
cause-probed exactly per the pre-adjudication term (this branch's commits
ancestors of the parent, nothing upstream entered); (4) the composition's
two load-bearing steps re-derived by hand this session — the
collision-freedom embedding (a synchronized collision on one orbit forces a
periodic tail, so an infinite orbit's values lie in distinct classes and
embed whole in a transversal) and the dyadic summation
(Σ_j 2(j+1)(2^{−jδ1} + C·2^{−j(1−δ2)}) < ∞ for δ1 > 0, δ2 < 1); (5) the
L393(b) one-direction repair confirmed on the live row text (captain item 4).

**What it licenses, exactly:** the tree can warrant TIER 1 on the FLOOR
statement — every divergent positive shortcut orbit has convergent
(odd-point) reciprocal sum — the sealed pass is the independent
fresh-context adversarial verification and this non-author grading closes
the chain. The row edit awaits the mint (captain item 5, MANAGE routes; no
row exists, so no tier is asserted anywhere yet). The downstream sentence
"hence kill(DIV) and kill(FD)" stays DEPENDENCY-HELD at L393(a) tier 0 —
the dual reading is on the filed page.

**Adoption executed (captain item 2):** the four flagged keeper legs
(B1/B2/D1/R5) adopted whole into
`math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/evidence/verify/`
with an aggregator `evidence/main.py` (run fresh this session: exit 0,
`OVERALL PASS -- all four verify legs green`); the import lead's page
carries the statement, composition, verification record, dual reading, and
scope. Gates: wiki lint zero notes on the new pages (71 inherited baseline),
ledger current, reflint clean.

**Routed onward (not this seat's):** captain item 3 — commission L393(a)'s
independent verification with the stated independence discipline (root-level
or cross-front; NOT g2p-affiliated, NOT the scout) — and item 5 (minting)
go to MANAGE this iteration; the scout's verdict-gated filing debt needs the
coordination note (root filed under the captain's adoption directive — no
double-filing); the steward's retirement (finished, 907C4616) is MANAGE's
record.

Fingerprint (computed after all wrap-up writes, covering both the 1.8 entry
and this addendum): `b3161a4d8f946ae4e7b5529beb678cb273489de0`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.9 — the FLOOR-consumption package and the cofinal-tameness discharge

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-30T08:29:27Z. Iteration label: 1.9.

**Records:** all three current and correctly pinned — ATTACK `1.9` (codex
seat; the activity row carries no model column, standing canon-friction
entry covers attribution; CONVERGE recorded the gap explicitly), CONVERGE
`1.9`/opus-5 (matches `steps/04-CONVERGE.md` pin), RESOLVE `1.9`/fable-5
(matches `steps/05-RESOLVE.md` pin). No record failure this iteration.
Staged-package digests spot-verified (converge_claims.py `fbdaa8e3…` equal
at my own copy; main.py pinned `f5378e92…` by both detached passes).

**Central claim audited:** the FLOOR-consumption composite the staged
overlay files — (a) A2/A3: on EVERY divergent positive shortcut-T orbit the
even-factor bank is finite (`P^ev_∞ < ∞`) and the anchor ledger and carry
mass converge (`Σ2^{−ρ_j} < ∞`, `Σ2^{g_j}/A_j < ∞`) — the unconditional
form of even_bank_ledger_cap's kill(FD)-conditional corner bullet, on FLOOR
(tier-1 warrant) + L379's bracket (tier 1) + the page's own factorization;
(b) §A/C1, the LEAD finding: FLOOR discharges L325(e)'s conditional
verbatim, so NO divergent positive orbit is cofinally tame — `R_p → ∞` (NT)
is a THEOREM on divergent orbits, consuming no L393 clause; (c) §B/C3: the
general-target adaptive-band lemma (with RESOLVE's added existence
hypothesis `Σ(α − Δ_j) = ∞`) and the sharp threshold at `c = 1` — the
FLOOR-compatible corner `NT ∧ H2 ∧ convergent-ledger` is ledger-satisfiable
arbitrarily close to the fence; (d) A6: the planned L579 exclusion is a
FAILED approach (two different "banks"), obstruction exact.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, mine this session:

1. Hand re-derivations, my own: the (x+1)-clock hop algebra from scratch —
   odd step multiplies `x+1` by exactly `3/2`; the run law `v_2(x+1) = d`
   gives `A_j = (x_{r_j}+1)(3/2)^{d_j}` integral, even exit
   `x_{r_{j+1}} = (A_j−1)/2^{g_j}`, hence
   `x_{r_{j+1}}+1 = A_j(1+u_j)/2^{g_j}` with `u_j = (2^{g_j}−1)/A_j` EXACT,
   telescoping to the factorization with `ρ_j = (log₂3−1)D_j − E_j`; A2's
   bracket reduced to `−2^g − A + 1 < 0` (true; `u > 0` from `A` odd ⟹
   `g ≥ 1`); the FLOOR summation step (anchors are odd points, sub-series
   of a convergent positive series); `log₂P ≤ Σu/ln2`; A3's
   `2^{−ρ_j} = (x_{r_0}+1)P_j/(x_{r_j}+1)` and the two-sided carry-mass
   comparison (`⟺ g ≥ 1`). All hold.
2. The C1 hinge read LIVE from the ledger row this session: L325(e)'s
   hypothesis is verbatim FLOOR's universal boxed statement ("If
   sum_j 1/x_j < infinity on every divergent positive T-orbit"), its
   conclusion is finitely many W-tame times per fixed W over ALL T-times —
   a fortiori ¬CT at the odd points; the W-tame ⟺ `R ≤ 2^W` dictionary is
   one sound line (`3^{O} ≤ 2^{N+W}` at odd-clock index). The discharge is
   a genuine modus ponens on a tier-1 row.
3. RESOLVE's §B existence repair verified INCLUDING the counterexample:
   `τ_j = αj + 2^{−j}` has `Δ_j = α − 2^{−j−1} ∈ (0,α)` yet the all-2
   prefix gains only `2^{−J_0} − 2^{−j}`, so `e_j` stays `< −2^{−j} < 0`
   forever — the unrepaired lemma is FALSE as stated and the added
   hypothesis (automatic for `Δ_j → 0`, covering all filed targets) is
   load-bearing. The two-detached-pass design caught a real gap again.
4. Computational: my own fresh run of the digest-verified
   `converge_claims_copy.py` (`fbdaa8e3…`, `tmp/review19/`, exit 0,
   printed output read): 788 exact tame-ledger identities + 2083
   tame-value bounds + 1776 dictionary checks, 0 failures, red control
   788/788; the 240-hop telescope; the six-target ladder straddling
   `c = 1` with crossings 74/51/34/32/30/11 and the divergent-side head
   sums growing as expected; reverse-greedy convicted at j=81 — every
   number equal to both records' quotes.

The break I hunted and did not find: a quantifier slip in the L325(e)
discharge (the hypothesis is the universal form; FLOOR is universal); an
integrality slip in the hop algebra (the run law pins `2^{d_j} | x_{r_j}+1`);
a subsequence error in A1 (anchors ⊂ odd points); a crossing-index gap in
§B (found by RESOLVE, repaired — I verified counterexample and repair
both); a scope inflation in A5 (the Family-N exclusion is filed
sub-family-scoped per R1).

**Chain findings adopted (all verified against live bytes or my own walk):**
CONVERGE's R1–R6 repairs (Family-N sub-family precision; the `L379(v)`
citation replaced by the derived twin bracket — the algebra is right, the
clause never existed; twin FLOOR marked NOT FILED and twin transports
conditional; Part B re-framed as the near-critical member of a `c > 1`
family crediting even_bank_ledger_cap's adaptive-band technique — the
sixth fleet novelty miss, recorded with CONVERGE's sharper diagnosis: NOT
a sweep-coverage gap — both missed objects were in the attack's own
39-file contact dump, unmined; the corrective is a mine-the-dump question
between sweeping and deriving: "does the injection discharge this clause's
hypothesis, or does the clause already witness what I'm about to
construct?"); R5 (unconditional-vs-conditional delta named); R6
(face_freeze pre-FLOOR record re-instated); RESOLVE's §B existence repair
(sustained, my walk above). CONVERGE's re-aim flag at its highest
priority: C1 closes map entry 3's gap on g2p's `div_face_direct_kill` in
its with-FLOOR reading and empties the `h2_cap_div` door's germ class —
radioed to g2p (C4047CAF p8) and captain in-step; the door retains only
FLOOR-independent insurance value (g2p's pricing call).

**Breakthrough flag: NONE at all three seats, concurring** — this
iteration CONSUMED a breakthrough (the graded Garcia–Tal import) rather
than producing one; every new claim is a short composition on filed
carriers. C1 is a two-row citation whose value is structural (re-aim).

**Not verified, held at stated standings:** FLOOR itself (tier-1 warrant
riding the grading record; the L683 row lands at this seat below —
statement-only, kill sentence stays dependency-held); C4 (uniform-in-orbit
bound — flagged on the import page, leaned on nowhere; the import owner's
cheap check); L581's `_proof.md` internals (row + door page only);
the two-letter Family-N sub-family's series behaviour (no all-n claim
anywhere); L577/L578/L579 remain tier 0 (g1's channel). verify_l393a's
REFUTED-AS-STATED verdict on L393(a)+(b) (finished, report on its branch,
UNGRADED — grading is root's decision, MANAGE schedules it; noted:
C1 and the whole overlay consume NO L393 clause, so nothing filed this
iteration re-keys on that docket; the L683 mint's warranted content is
likewise L393-free).

### Addendum — the filings executed at this seat (same session)

The overlay landed whole (`PROMOTION.patch` applied, `wiki update` run
after per R7, both drivers green from filed homes, all four gates clean).
**L683 MINTED**: `math/spine_potential/L683_garcia_tal_floor/` + ledger
row at proved/tier 1 — the boxed import statement with every prose fence,
kill sentence excluded (dependency-held at L393(a), asserted nowhere),
twin scoped as a computational control; evidence is a thin runner on the
import record's canonical aggregator (run fresh: all four legs green);
full-card fidelity walk done at the edit; statement-strength ruling (iii)
checked (no "requires" clause; fences conservative). Captain notified
(E2DDF737, p7), scout coordination sent (6F1E098B — no double-filing,
cite L683).

### Addendum — the L586 countersign (research's ask, same session)

**Countersign verdict: ASSERTED.** Legs, each fresh at this seat: (1) the
steward harness re-run whole with the report's pinned arguments —
`VERIFY_CAPACITY_ALL_INDEPENDENT_LEGS_PASS`, every leg sentinel printed;
(2) independence re-checked from the committed isolation record and the
report's Independence section (sealed inbox, empty subscriptions,
invariant merge-base `c1bb0c22`, frozen `git archive` reads, resolving
pins); (3) research's grading act read on the L586 page (verdict table
matches the report; the two evidence-contract defects carry filing-time
repairs); (4) the repaired `evidence/main.py` run fresh — `L586 ALL
EVIDENCE LEGS PASSED` (my untracked output churn removed); (5) fidelity
spot-check of clause (ii) against the audited surface — match. **What it
licenses:** tier-1 warrant on L586's whole statement (refutation-failed,
five clauses), subject to the owner's full-card fidelity walk at the row
edit — research's pen, never root's. The D1–D3 walling-hold now lacks
only the g0 sharpness call. Radioed (238DEA15).

Fingerprint (computed after all wrap-up writes, covering the 1.9 entry and
both addenda): `c2ea5e18d859c3fd7b354d92bfe6070bf15fdfd1`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.10 — the anchor-mantissa transport package (the coset–floor identity audited)

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-30T11:06:41Z. Iteration label: 1.10.

**Central claim audited:** the coset–floor identity and its no-go
consequence (RESOLVE's own new result — the least independently verified
claim in the package, and load-bearing: Part C's clause (iv) and the
closure of both computational routes to the witness's refutation stand on
it). Statement: for any anchor-word prefix (length N, data H_N, D_N, C_N),
every seed in the cylinder (one odd class mod 2^{H_N+1}) has endpoint
mantissa m_N = (3^{D_N} m_0 + C_N)/2^{H_N} ≡ b_N (mod 3^{D_N}), strictly
increasing in m_0 with successive-member step exactly 2·3^{D_N}; hence at
most ONE cylinder member has m_N < 3^{D_N} — the least representative
r_N — and in the bite regime m_N(r_N) = b_N EXACTLY, so a single-index
coset refutation is an identity on the one admissible candidate and the
coset route's entire refutable content is the boundedness of (r_N).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, both fresh to this seat:

1. Analytical: the identity re-derived by my own hand this session —
   endpoint linearity from the unrolled lifting recursion
   (F_N = 3^{D_N}m_0 + C_N = 2^{H_N}m_N), the member step
   3^{D_N}·2^{H_N+1}/2^{H_N} = 2·3^{D_N} > 3^{D_N} (at most one member in
   [1, 3^{D_N})), the congruence m_N ≡ C_N·2^{−H_N} (mod 3^{D_N}) from
   2 ⊥ 3, and the pinning m_N(r_N) = b_N from 0 ≤ b_N < 3^{D_N} with the
   b_N = 0 edge vacuously safe (a positive mantissa cannot be 0, so that
   case simply has no bite). The no-go consequence follows: only r_N can
   sit in the regime the coset test needs, and its endpoint IS b_N.
2. Computational: fresh re-run of `check_coset_floor_identity.py` at this
   seat, printed output read — bite indices N ∈ {74, 200, 500, 1000, 2000}
   on the greedy witness all print IDENTITY HOLDS (m_end ≡ b exactly);
   N = 100 correctly out of regime; the constant word never bites (floor
   is the full modulus) — all consistent with the claim's own scoping.
   `COSET-FLOOR IDENTITY: ALL CHECKS PASSED`.

The break I hunted and did not find: a modulus slip in the cylinder
parameterization (the +1 bit — RESOLVE and CONVERGE independently
confirmed the filed fence's modulus 2^{1+Σ(γ+δ)} verbatim against
`face_freeze_anchor_form` 173–205; the m₀ = 5 counterexample to the PLAN's
one-bit-short modulus was re-walked here: v₂(3·5+1) = 4 ≠ 1+... — the
plan's A.2 was wrong, the corpus row right); a hidden observational
hypothesis in the no-go (there is none — the identity binds at every
finite index for ANY word); an off-by-one in the bite threshold.

**Record integrity:** all three stamps current (`1.10`); CONVERGENCE
model stamp claude-opus-5 matches the 04-CONVERGE pin; RESOLUTION stamp
claude-fable-5 matches the 05-RESOLVE pin. No record failures.

**Chain findings adopted (verified against live bytes or my own walk):**
CONVERGE's lead finding — the attack's Props 1–3 re-derive the FILED
anchor-layer lifting fence (novelty disclaimed there to L10(a′)/L115(i));
the plan's requested A.2 modulus was one bit short (PLAN defect, mine —
the sweep failed to follow even_bank_ledger_cap line 296's pointer);
RESOLVE's filing-shape adjudication (fold into floor_forced_word_law, no
new lead — publishing Props 1–3 as new work would re-derive filed
content); the repaired sign-site evidence leg (270/270 firing + twin lane);
the 12/12 mutation kill; B.3 settled on horn (b) BY INSPECTION (ι a
bijection — horn (a) was false as posed, a plan-calibration note); N7
upgraded to identity-backed no-go by the audited claim above.

**Spot-check of RESOLUTION (movement two's boundary check):** claim 4's
constant-corner kill walked by my own hand — 8m′ = 9m+1 ⟺
8(m′+1) = 9(m+1) ⟹ m_N+1 = (9/8)^N(m_0+1), so 2^{3N} | m_0+1 for all N,
m_* = −1 ∈ Z₂ \ Z_{>0}: the constant corner word is integer-dead. Artifact
says what the record says. PASSED.

**Breakthrough flag: NONE at all four seats, concurring** — the package is
pricing and closure, not an argument of a new kind; its value is aiming
(the kill content must be depth-uniform, at the seed/mantissa layer).

### Addendum — the L393(a)+(b) report grading (the captain's critical docket)

**Grading verdict: ASSERTED** (root grades the steward report from merged
bytes; the docket verdict stands: REFUTED-AS-STATED on L393(a)+(b)'s
advertised clause-(b) dependency, every display surviving). Legs, each
fresh at this seat, 2026-07-30T11:06:41Z+session:

1. Report read whole (`.fractal/main.collatz.verify_l393a/REPORT.md`):
   verdict carrier = the dependency sentence ("the cell's emptiness is
   what makes the factorization exact, not just sufficient",
   `_index.md:36-37`, `_proof.md:71-74` frozen) is false under the page's
   own definitions — the partition alone yields FLOOR ⟺ kill(DIV) ∧
   kill(FD); clause (b)'s actual role is the DIFFERENT identification
   (kill(DIV) ⟺ no cofinal tameness at all). Partition, both directions,
   fake-DIV emptiness, one-way scope, dip cost (3ln2 coefficient), and
   L325(c) readings all survive. Two coherent repair shapes filed in §(d).
2. Own-hand walk on LIVE bytes this session: the proof's §(a) derives the
   iff from the exhaustive 2×2 classification BEFORE (b) is invoked —
   kill(DIV) ∧ kill(FD) = both divergent-sum cells empty = FLOOR by
   definition. Confirmed; the live text matches the frozen text (no
   drift; the repair is still owed).
3. Harness re-run fresh from merged bytes (48 seeds, 1,568 dip rows, 16/16
   truth-table masks): printed output BYTE-MATCHES the report's recorded
   run (claim/proof/seed SHA-256s identical), exit 0; the
   `assert_b_required` mutation goes red with EXIT 1 — exit-determining
   per the evidence-gating law. The clause-(b) independence witness
   (A-only mask) printed as recorded.
4. Isolation record: invariant merge-base = pin a4704788 at both
   checkpoints, committed-clean, pinned `git archive` reads, sealed inbox.
   Clean.

**What the grading licenses and what it does not:** the refutation verdict
is certified at root's grading rung; NO tier motion (L393 stays proved/
tier 0 pending the owner's statement repair — the row's statement is
defective as stated, repair custody g2p's, acked 72F6120C). Keeper-leg
adoption STAGED-BY-POINTER, not executed: the harness
(`.fractal/main.collatz.verify_l393a/scripts/verify_l393_ab.py`) is the
natural truth-table evidence leg for repair shape 1, but L393's tree is
g2p's estate — root writes no g2_divergence bytes; the pointer + repair
shapes route to g2p at MANAGE. TRIGGER-TRANCHE NOTE: grading the
refutation is NOT the L393(a) certification surge — the surge fires when
the REPAIRED statement is re-verified; the tranche stays unconverted.

Fingerprint (computed after all wrap-up writes — the package filing, the
five docket-#2 repairs, the memory fold, and both post-mortems):
`d875854d7e6d2f17d5866babc16160d2c56eef1a`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit — dual-completion demand law + exact-equivalence chain

Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
Timestamp: 2026-07-30T13:28:08Z. Iteration label: 1.11.

**Central claim audited:** the iteration's load-bearing composite — RESOLVE's
R3 exact-equivalence theorem on the CARRY corner: (CΔ) ⟺ `(r̄_N)` unbounded
⟺ `(r_N)` unbounded ⟺ `m_* ∉ Z_{>0}`, resting on R1 (lane closure,
UNCONDITIONAL) and R2 (thin-branch death from the depth-75 certificate),
with A1's sandwich band-conditional — the result the staged
`dual_completion_demand_law` lead and every re-aim in the steer lean on.

**Verdict: SURVIVED** — not refuted by this pass. Legs, each fresh at this
seat: (1) R1's proof hand-walked hunting a break: `r̄_N = [m_*]_{2^{H_N}}`
is forced by the single-class fence (proved per-hop for this word, Lemma
C(1), 6000 hops; hypothesis stated for the general case); bounded `r̄ ≤ B`
zeroes every bit of `m_*` at positions ≥ ⌈log₂(B+1)⌉ as `H_N ↑ ∞`, so `m_*`
is a finite-binary odd nonnegative integer — `m_* ∈ Z_{>0}` and `(r_N)`
eventually constant; converses trivial. No break found. (2) R2's
downward-closure walked: an all-ones truncation forces all-ones at every
lower depth, so the exact certificate `r̄_75 ≠ 2^{H_75} − 1` kills the thin
branch for all N ≥ 75 (conditionality through `C_N < 2Δ_N` honestly
carried). (3) A1's sandwich walked both directions with R2 completing ⟸
(D2's repair verified as a repair). (4) Fresh re-run, REVIEW-owned scratch,
printed output read: `lane_closure.py` (digest
6b80b06beb06a46ec978f9e449f5f9c4888e05534b76380b00e352c2cfcc3991) →
`PASS: 12 named checks; 5 mutations convicted`; staged evidence leg at
`--max-n 600` → `PASS: 19 check families/instances; 8 mutations convicted`
— both match the records' recorded lines. Conditionality tracked honestly
throughout: R3 is conditional on the filed tier-0 growth band
(`floor_forced_word_law`, own-chain, pooled verify queue); R1 is
unconditional. The corner's kill remains OPEN — the pass proves
target-equivalences and fences, no instrument.

### Addendum — second-cycle partial report grading (captain's directive 880BE184)

Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat.
Timestamp: 2026-07-30T13:28:08Z+session. Iteration label: 1.11.

**Grading verdict: ASSERTED (ACCEPT) — lots 1–3 of the verify_second_cycle
docket, refutation-failed on L683 (GT-FLOOR), L582 (finite-word convergent
completion), and L581's principal implication.** Legs, each fresh at this
seat, from the steward's branch bytes (`main.collatz.verify_second_cycle`,
final commit 7a97e55a):

1. Commit-boundary check: all three verdicts + disjoint harnesses landed at
   45.1 (5c91c557), PRE-incident; the 45.2 commit (7a97e55a) is append-only
   — the Unadjudicated-remainder section, the RECORD.md incident bullet,
   isolation_checks, and the 45.2 plan. `git diff 5c91c557..7a97e55a` on
   REPORT.md shows +17 appended lines and zero edits to lot 1–3 text.
2. Incident scope: the breaching search printed first-cycle
   `verify_mint_wave_b` surfaces — lot 4/5 terrain (L594/L596's cycle-1
   vehicles). Lots 1–3's first-cycle vehicles (garcia_tal, pool1, pool2)
   are disjoint from every tainted path; the report's per-lot independence
   records (merge-base unmoved at pin 91c1fca6, git-archive reads, sealed
   inbox, own code + own seed 68320260730) are present and coherent.
3. Spot re-run, REVIEW-owned scratch, printed output read: lot 1's
   structurally disjoint `check.py` at the exact recorded arguments →
   all six PASS lines BYTE-MATCH the report (identities=4225980,
   max-sum=277/144, Abel-majorant=349/144); negative control
   `--drop-abel-endpoint` on the recorded bounded domain prints the exact
   recorded FAIL line with the same refuting fractions — red-capable.
4. Fidelity: lot 1's restatement carries L683's fences whole (kill sentence
   excluded and dependency-held at L393(a); no divergent-orbit existence
   claim; twin as finite control only) — matches the live row (proved/t1).

**What the grading licenses:** the three refutation-failed verdicts are
certified at root's grading rung. Each of L683, L582, and L581-PI now
holds TWO survived independent refutation cycles. NO tier motion from this
grading (L683 stays t1; L582/L581 tier moves are their owners' pens with
the grading record); the concentration-amendment escalation input is the
captain's to carry to the sponsor. Lots 4–6 (L594, L596, repaired-SZ) are
unadjudicated — verify_second_cycle_b (captain-commissioned) carries them.

**Salute, on the record:** the stopped steward burned $34 and stopped
rather than file tainted verdicts — the isolation law held exactly when it
mattered most. Its lots 1–3 product is accepted whole; its stop is the
docket discipline working, not a failure. The search-hygiene fence
(path-scoped archive searches only; no repo-wide rg in verify seeds) is
adopted into every future verify seed this deck authors.

Fingerprint (computed after all wrap-up writes — the lead filing, the
pointer paragraph, both keeper adoptions, the desc trims, the memory
fold, and both post-mortems): `bbc40d8726cf171c8f76870a1ad6becb4feafb54`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.12 — the band-to-digit transfer (attack chain audit)

Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat's own
session identity. Timestamp: Thu Jul 30 15:58:23 UTC 2026. Iteration
label: 1.12.

**Central claim audited:** the exact near-critical (c = 2) greedy word on
`floor_forced_word_law` has no positive-integer realizer — sup_N r_N =
sup_N r̄_N = ∞ (C2 in CONVERGENCE.md), via the composition: formula (11)
exactness + the O(q^4) factor-complexity bound + the quadratic band +
the collision/congruence contradiction (L260 T1 tier 2 as engine).

**Verdict: SURVIVED** — not refuted by this pass. Basis: (1) all three
records stamped 1.12 with model stamps matching the deployed pins
(CONVERGE opus-5, RESOLVE fable-5); (2) this seat hand-walked the
contradiction chain (pigeonhole on ≤ C_q + 1 starts → equal parity
factors of length ℓ ≥ 2q → X_s ≡ X_t mod 2^ℓ by the Terras bijection →
X_s ≠ X_t by aperiodicity via unique factorization on the per-period
ρ-drift → 2^{2q} < 16(M+2)(t+2)^2 with t polynomial in q — exponential
against polynomial closes it); (3) fresh re-run of the staged evidence
`promote/band_to_digit_transfer/evidence/main.py` in this seat's own
scratch (`tmp/review_12/`), digest-matched a9859dda…, printed output
read: BAND_TO_DIGIT_TRANSFER PASS depth=2000 factor_starts=1800
certificates=4 family=3 gates=6, 91 ok / 0 FAIL; (4) RESOLUTION
spot-check re-run: MIDDLE_ROW_CHECKS PASS depth=3000 starts=2700
checks=40 fails=0 certificates=4 and MUTATION_CONTROLS PASS controls=6
escaped=0, both from staged copies in review scratch, printed output
read. CONVERGE's two independent implementations and RESOLVE's third
had already cross-confirmed with zero disagreements; this seat's pass
found no break either.

**Adopted downgrades ride the filing** (CONVERGE's, confirmed): C1
design law = corollary of filed+published mechanism (Dubickas;
`escape_time_complexity_floor` Theorem A) — files as N5's firing
condition citing Theorem A, never re-deriving; C4 CARRY reduction =
restatement of the equivalence already on the target page; C5's
out-(ii) witness FAILED as live-gap witness (periodic, m† = −2465/139 <
0 — killed by the periodic sign closure on the same page); q = 16
"first equal pair" → "an equal pair among starts ≥ 75". Rungs: candidate
proof awaiting adversarial audit (tier 0) throughout; computational
evidence at stated ranges. No tier above 0 asserted; L684–L692 unminted.

### 1.12 addendum — second-cycle docket B graded (three lots, from merged bytes)

All three verdicts ASSERTED at the root grading rung, each dispositive
finding re-verified arithmetically at this seat (not adopted from the
report): **Lot 3, L596** — refuted-as-stated (converse of the floor
implication tautologically true, m' = r + q·3^d; both two-sign "exactly"
sentences missing next-modulus exclusions, witnesses d=1,m=3 / d=1,m=5
re-computed; M_16(6) = 1497515 < M_16(9) = 1768513 re-computed) — card
flipped refuted/tier 0 (the tier-1 mark came off; first-cycle record
preserved on the card), ledger regenerated; core identity + renaming +
no-converse fence survive both cycles; repair g1's. **Lot 2, L594** —
refuted-as-stated (R-2 consumes L579(iv) tier-0 load-bearing while
labeled proved; wild-subcorpus census unauditable) — card flipped
refuted/tier 0; R-1 survives both cycles; repair g1's. **Lot 1,
L576-SZ** — refuted-as-stated (Lemma SZ "j ≥ 4" covered only at j ≥ 6 +
exhaustive j = 6,7,8; the omitted j = 5 clause is TRUE by the verifier's
own 3,698/3,698 enumeration; 4^60·2^197 < 205^60 re-verified) — card
status already `open`, no flip; repair g0's (restate j ≥ 6 or add the
j = 5 leg). Consumer sweep: no depends_on consumers of L594/L596;
text mentions are vocabulary-only (L428's coset_minimum_duality route
flagged to g1 at MANAGE). **The two-cycle survivor set stands exactly
{L683, L582, L581-PI}** — no lot reached two cycles.

Fingerprint (computed after ALL wrap-up writes — the transfer lead
filing + evidence legs, both pointer paragraphs, the L596/L594 card
flips + ledger regeneration, the compass rewrite, the orchestration
prune, and both post-mortems): `6e430fc09788b381746ab504e135f61477b2e62b`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.13 — the W★ kill chain (the demand-law G1 lane's first proved instance)

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-30T18:26:45Z. Iteration label: 1.13.

**Central claim audited:** the composite W★ kill — the explicit greedy word
W★ (super-blocks `1^{D_i} 0 (100)^{m_i}`, `D_i = ⌈log₂(i+2)⌉ + 20`, `m_i`
maximal with `3^{O+D+m} ≥ 2^{N+D+1+3m}`) satisfies `DIV* ∧ H1` (candidate
proof) and has NO nonnegative-integer realizer (candidate proof): P1's
cylinder equivalence + the complexity lemma `p_{W★}(K) ≤ 13K²` (Proved, own
chain) + the polynomial envelope + `band_to_digit_transfer`'s firing
condition, violated at `K = 130 + 2⌈log₂(M+1)⌉`. Hence `ν(W★)` has
infinitely many nonzero binary digits — the first proved instance of TIF*'s
demand on L527's own supply class, and proof the transfer instrument reaches
the G1 class. RESOLVE's finishing attack (the complexity lemma) closed
CONVERGE's one named gap.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Computational: fresh re-run of RESOLVE's driver from a digest-verified
   copy (`a56e44ce…6f37`) in `tmp/review_1_13/` — printed
   `checks=14 failures=0` this session, with the head `(D,m)` table, 488
   super-blocks, the 30k factor counts `{8:17,…,256:2858}` equal to
   CONVERGE's independent implementation, the peak envelope
   `3^{5O} ≤ 2^{70+5k}(k+2)^3` at all 3,681 peaks, and the §8.4 exclusion
   comparison true at all four executed M scales (bitlen 1/21/101/1001).
2. Analytical: Lemmas A–E hand-walked whole — the rotation model's exactness
   (log₂ monotone, `3^a = 2^b` only trivially, `ξ_d` interior by unique
   factorization), Lemma B's 2ℓ-arc refinement, Lemma C's stretch bound with
   the gap-segment case via `q_d > 0.41339d − 1.7067`, Lemma D's four local
   classes summing to `2K+3`, Lemma E's charge arithmetic re-summed
   independently (`10.295K² + 44.4K − 360 ≤ 10.30K² + 45K`; total spanning
   `11.3K² + 30K`); the envelope corollary's in-gap peak argument
   (`(3/4)Π` group maxima); and §8's four steps, including the pigeonhole +
   L260 T1 (tier 2) firing-condition walk. The general-M step of §8.4 —
   sketched inline in COMPLEXITY_LEMMA.md — I re-derived independently:
   `log₂LHS ≈ 70 + 3log₂n + 5log₂(3M+n)` grows as `5b + O(log b)` in
   `b = ⌈log₂(M+1)⌉` against `log₂RHS = 657.9 + 10b`; margin enormous at
   every scale (212.8 vs 657.9 at b=0). No break found.

Scope fences confirmed held: P2's obstruction (the transfer does NOT fire
from L614's saturation word at any K) is not broadened into a class wall —
the W★ kill and the L614 obstruction coexist by design; no class-level claim
rides the instance. Rungs: composite kill = candidate proof, tier 0, own
chain; complexity lemma + pd ladder = Proved, tier 0, own chain, unaudited
by any independent pass (verify wake stages them). Record integrity: all
three records current (`1.13`), CONVERGENCE.md stamped `claude-opus-5`
matching the 04-CONVERGE pin, RESOLUTION.md stamped `claude-fable-5`
matching the 05-RESOLVE pin, ATTACK served by its pinned `gpt-5.6-sol` per
CONVERGE's rollout evidence. No record failures this iteration.

### 1.13 grading dockets (same seat, same session)

**verify_tschakaloff: graded ASSERTED.** Steward verdict refutation-failed on
the whole pinned card (tschakaloff_ramp_seed_irrationality, pin 9aa42d28);
report checked from merged bytes this session: frozen independent attack list
BEFORE the author audit was opened, disjoint keeper leg, path-scoped archive
reads only, invariant merge-base printed twice, sealed inbox — non-author
chain clean (root commissioned, scout authored, steward verified).
Consequence booked: the TIF*/L601 family-closure candidate holds ONE survived
independent refutation cycle — enters the concentration watch (the
sponsor-amended trigger needs two); g1 adoption/mint decisions follow the
MANAGE radio.

**Twin-transportability rejection rule: ADOPTED.** The canon_friction
candidate absorbed into wiki/approach_vetting.md's covariance kill test in
rejection form, with the wall scoping made explicit (cycle-kill /
all-orbits-home conclusions die on the twin countermodel; divergence-only
conclusions stay under the ghost; the weld clause-(g) pattern named as the
lawful transfer exemplar). Friction entry cleared from wiki/canon_friction.md.

**Filing note:** the demand-law fourth-lane section, tif_demand_law_reduction,
and pd_ladder_and_h1_reach filed per RESOLUTION.md's staged set; both new
evidence mains re-run green from their filed homes this session (printed
output read: ALL LEGS GREEN twice, cross-pin green). Battery state: red on
exactly the one inherited offense (L563 _proof.md:184, g2p's steered repair)
— green-except-inherited recorded; beatty:108 display defect routed to g0
(root's gate does not flag it; research's does — gate-coverage nuance noted
in the correction radio D7943513).

**Audited-state fingerprint (computed after all writes):**
`ea86862d3e5da31e876084bcf99abf925798747e`, by exactly this command from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.14 — the W★ schedule-family theorem and the positional height–complexity fence

**Model stamp: Claude Fable 5 (`claude-fable-5`), the REVIEW seat's session
identity. Timestamp: 2026-07-30T21:25:40Z. Iteration label: `1.14`.**

**Records:** all three current (`1.14` first lines); CONVERGENCE.md stamped
`claude-opus-5` matching the 04-CONVERGE pin; RESOLUTION.md stamped
`claude-fable-5` matching the 05-RESOLVE pin; ATTACK model attribution
UNAVAILABLE from the step row (CONVERGE's finding, recorded there). No record
failures.

**Central claim audited:** NEW-1, the positional height–complexity fence —
Theorem 1 (DIV* + condition (F): liminf_K H*_w(p_w(K))/2^K = 0 ⟹ no
nonnegative integer realizes w) with Corollary 3 (polynomial positional
height + subexponential complexity ⟹ no realizer) and Corollary 6 (TIF*'s
conclusion on the whole polynomial-height subexponential-complexity stratum
of L527's supply class) — the class statement the schedule-family theorem
(Claims 1–3) is a sliver of, and the result the rest of the iteration's
product leans on.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

- Re-derived Theorem 1 whole, own derivation: x_N = P_N(M+S_N) ≤ M·H_w(N)
  for M ≥ 1 (S(M−1) ≥ 0); DIV* forces x_N ≥ H_w(N) → ∞, hence pairwise
  distinct values (a repeat makes the orbit periodic and bounded); envelope
  Φ_M = M·H*_w + 1 nondecreasing; the imported firing condition — checked
  against its FILED carrier `height_complexity_collision/_index.md`, not
  from memory — gives H*_w(p_w(K))/2^K ≥ 1/M for all K, contradicting (F).
  M = 0 realizes only the all-even word. Corollary 3's arithmetic
  (c·p(K)^D = 2^{o(K)}) checked. No break found.
- Fresh THIRD re-run of the fence evidence in `tmp/review/` (digest chain
  verified: staged = work = review copy, `771e9c25…00b07d26`): printed
  `checks=76 mutations=6 failures=0`, `ALL LEGS GREEN`, exit 0 — the L614
  (F)-failure leg (log₂ ratio rising −3 → 65), the Sturmian sub-κ
  inhabitation leg, and all six mutation controls fired, read from my own
  output.
- Supporting set spot-checked via RESOLVE's independent third runs (family
  certificate byte-identical JSON `25d9123a…`; vacuity probe 25/2/0): its
  records were themselves audited for stamps and digests above.
- Composition finding (this pass's own): g1's 3.11 THEOREM M (P8 radios, its
  own pen, outside chain) closes its kill through the same fence — its words
  have p = O(K² log K) and height exponent θ < 1/2, so H*(p(K))/2^K → 0,
  i.e. (F) holds; the natural common form is c·θ < 1. Noted for the steer
  and the g1 reply; THEOREM M itself is g1's product, unaudited here,
  provisional.

**Scope fences confirmed held:** Bernstein–Lagarias open converse consumed
nowhere (CONVERGE's dependency walk re-read; distinctness comes from
divergence, not aperiodicity); L614 stays out (its own filed all-K
obstruction, re-measured); the CAP LAW's residual untouched; no map-row
edits; no mint; cardinality's coverage weight recorded as negligible
(CONVERGE's framing correction adopted — the structural characterization is
the content).

**Rungs at filing:** family theorem + coverage + fence chain = Candidate
proof / Computational evidence, tier 0, own chain, per the records; RES-1
Lemma A elementary Proved (own chain); RES-2 19/10 slope floor on 𝒮 =
Candidate proof, tier 0, own chain. Nothing exceeds the rung of the filed
firing condition it imports. No tier asserted anywhere.

**Audited-state fingerprint (computed after all writes):**
`1c8a5c463a4fcc38c67048bed8dffe78fb0f179d`, by exactly this command from the
worktree root:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.15 — the transfer-ladder repair wave, the corrected CAP law, and the fence's death

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T01:07:28Z. Iteration label: 1.15.

**Records:** all three current (`1.15` first lines); CONVERGENCE.md stamped
`claude-opus-5` matching the 04-CONVERGE pin; RESOLUTION.md stamped
`claude-fable-5` matching the 05-RESOLVE pin; ATTACK served-model verified by
CONVERGE from the codex rollout (`gpt-5.6-sol`, matching the 03-ATTACK pin).
No record failures.

**Central claim audited:** the composite the iteration's product leans on —
(a) the corrected CAP law (eventual finite localization only: `Φ(n) ≥ 2^{γn}`
and `p_w(K) ≥ 2^{hK}` give `Φ(p_w(K)) > 2^K + 2` for `K ≥ K_0(γ,h)`, NOT for
every K); (b) the death of the categorical post-FLOOR residual fence
("positive entropy + exponential height beyond every refinement") on two
obstructions — the unchecked finite range `1 ≤ K < K_0`, and the
family→member complexity conflation whose counterexample is the counting
fence's OWN witness word; (c) N1/N2, the walling bricks (rate ceiling
`γ2^h ≤ log₂(9/4) < 2` foreclosing every-K at any admissible rate, hence
`K_0 ≥ 3`; the firing window bounding the mechanism's reach to realizer
scale `M < (2^{K_0}+1)/h_1`); and (d) the five-lot repair package at
surviving strength.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, mine this session:

1. Hand re-derivations, my own: C1's four-link chain including the K₀
   induction (`cond2`'s decreasing ratio `(K+2)/(K+1)` closes it); the
   every-K mutation from the stated rule (`Φ(2)^4 = 2^6 = 64 < 256 = 4^4` at
   `(γ,h,K)=(1/4,1,1)`; boundary `Φ(n)=2^n` gives `4=4` killing strictness);
   the period-11 witness decoded from the counting fence's own schedule
   (`(1,1)+(2,1)×3 → 10110110110`, length 11, weight 7, drift
   `3^7=2187 > 2048=2^{11}`, `p_w(K) ≤ 11` — the memberwise hypothesis fails
   on the class's own inhabitant); N1's arithmetic (`h ≤ 1` binary,
   `γ ≤ λ = log₂(3/2)` via the envelope ceiling with the `(1+S_N)` input
   NAMED, best-case table `(3/2)^{2^K}` vs `2^{K+1}` false/false/true at
   K=1/2/3); N2's two edges (Morse–Hedlund lower, corrected-CAP upper,
   crossing at `M·h_1 = 2^{K_0}+1`).
2. Computational, fresh: the hardened `mechanism_reach_ceiling` evidence
   (RESOLVE's F2-fixed copy — I am its first non-author runner) re-run from
   my own copies in `tmp/review/rerun/mrc/`: RATE_CEILING PASS,
   FIRING_WINDOW PASS (Morse–Hedlund leg + periodic control firing),
   MECHANISM_REACH PASS legs=19 best_case_K0=3 — printed computed values
   read this session, exit 0.
3. My own overclaim sweep of the full resolve staging (`every
   refinement`/`at every K`/`never fires`): zero surviving overclaims. The
   two flagged passages adjudicated sound — post_floor_residual's "every
   K ≥ 1" is the firing condition applied to a hypothetical realizer
   (legitimately universal; exclusion correctly at SOME K; categorical fence
   explicitly disclaimed four lines below), and dual's "never fires at any
   N ≥ 75" is a downward-nesting certificate theorem (all-ones truncations
   nest, one exact `r̄_75 ≠ Q_75 − 1` computation kills all N ≥ 75).
4. The audit-subject fence verified byte-exact: the fourth-lane section is
   4952 bytes with equal sha256 live↔staged (docket #4's subject untouched);
   `pd_ladder_and_h1_reach` and `positional_height_complexity_fence` absent
   from the staging as the plan requires.

The break I hunted and did not find: a rate strengthening making `K_0 = 1`
(N1 forecloses it — cond1 fails at K=1,2 for EVERY admissible pair); an
overclaim surviving in staged text (sweep clean); a decorative check in the
filed evidence layer (F1a/F1b/F2 all fixed and my re-run prints computed
values); a quantifier confusion between the firing condition (sound
universal) and the CAP law (corrected eventual).

**Chain findings adopted:** CONVERGE F1a/F1b (evidence-gating defects —
fixed by RESOLVE, mutation-verified); RESOLVE F2 (five decorative checks +
one float decision in CONVERGE's own draft — the finding that the
dogfooding claim was true of the design and false of five check bodies;
fixed, mutation-verified); C2's sharpening (the counterexample is the
fence's own witness — a category error, not a near-miss, propagated to nine
pointer surfaces + two frozen pages + the compass); C4's reflint
adjudication (11 pre-existing G0 `SHA256SUMS` dangling wikilinks, root
cause `tools/tools/core/reflint.py:178`, none in a package path).

**Not verified, held at stated standings:** SPI
(`ENTROPY_PRICED_MISSING_OBJECT.md`) stays scratch at conjecture — the
injection gap is the whole proof obligation and the prior-art pass is owed
(the conditional derivation itself walked sound by both detached seats and
the sign/twin answer is explicit); lot 4's infinite repetition inventory
(census horizon 100,275 only); the finite range `1 ≤ K < K_0` (open, now
priced by N1 and scale-bounded by N2); the frozen-page stale consequences
(`pd_ladder_and_h1_reach:423-424`, `positional_height_complexity_fence:192-195`
— FROZEN_SURFACE_DEBT.md is the executable correction, blocked on dockets
#4/#5 by design); g1's THEOREM M+/3.12 chain (its pen, unaudited here —
compass inputs at candidate rung only).

**Compass consequence (steer, MANAGE consumes):** the ENTROPY-INDEXED
reading of the G1 residual loses this deck's brick — it now stands only on
g1's own chain (M+ as corrected, the 3.12 coding law closing the
positive-constructive-dimension portion) with g1's OWN computable de Bruijn
branch (P8 558695A5) as the exact residue witness. The reading survives but
its warrant is g1-side and candidate-rung; the deck-side replacement bar is
N2's: supply an absolute realizer-scale bound, or change mechanism.

Fingerprint: appended after wrap-up writes land.

### Addendum — the L577 countersign (g1's request, same session)

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat.
Timestamp: 2026-07-31T01:07:28Z (session continuing past it). Label: 1.15.

**Countersign verdict on g1's booking (L577 proved|0 → proved|1): ASSERTED.**
The grading chain stands as recorded. Legs, each executed at this seat:

1. The docket identified from the reports themselves, not the radio: g1's
   docket #4 is `verify_spine_pass` (pin `3b0c8dd0…27e6`, five lots), the
   REGRADE of the repaired L577 after `verify_clearance_chain` refuted the
   pre-repair card as-stated (the reset/carry tie at seed 27, anchor 18 —
   the exclusive dichotomy clause); the repaired card states the inclusive
   max with the tie explicit, and the regrade's strongest attack (6,912
   abstract four-anchor ledgers + 512 seeds incl. 2^N−1/−3/−5 for
   N=32..256, structurally disjoint from the author's step-transition and
   reverse-recurrence primitives) returned REFUTATION-FAILED — the docket's
   only whole-row pass.
2. Isolation record clean, read from the report: no merge, pin =
   merge-base = HEAD, frozen bytes via `git archive`, sealed inbox
   discipline printed.
3. Keeper leg re-run fresh at this seat (`harness/l577_disjoint.py`, exact
   recorded flags): printed output equal to the recorded
   `runs/disjoint/L577/stdout.txt` (sole diff: the runner's appended
   `exit_status=0` wrapper line); `results.json` EXACTLY equal by JSON
   comparison. Exit 0, PASS line read this session.
4. Card byte-stability vs the pin verified honestly: `_proof.md` and
   `evidence/` byte-identical; `_index.md` differs ONLY by the booking
   ceremony (tier line, Current-standing rewrite recording the pass, two
   roadmap items incl. one consumer cross-note) — the STATEMENT block is
   untouched. g1's "card byte-stable" phrase is accurate in substance
   (statement-stable; edits confined to standing/roadmap).
5. Non-author cure: g1 authored the claim AND commissioned the steward
   (the L585-precedent defect shape); this root countersign is the
   non-author confirmation that closes it.

**What it licenses, exactly:** the tree warrants tier 1 on L577 as the row
now reads; no further root action. NOT covered: L578/L579/L580's tier-1
bookings (g1's docket #6, radioed today with a countersign flag) — a
separate countersign docket, booked to the next window's steering.

Fingerprint (computed after all wrap-up writes, covering both the 1.15
entry and the countersign addendum): `dc3679c22f35fc7a5a4ef638abd6797f330936ef`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.16 — the SPI program's death as an L527 route (disproof + inertness pincer)

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T04:17:20Z. Iteration label: 1.16.

**Central claim audited:** the SPI program is dead as an L527 route, on two
independent legs — (a) C1: no absolute finite `A, C` satisfy the universal
Signed Presentation Inequality on DIV* ∩ H1 (candidate proof; witness family
`w_K` with `p_{w_K}(K) = 2^K`, `B⁺ = 2`, `H* ≤ 2L_K^6` at the presentation
horizon, `L_K = K(K+4)2^K`); (b) CONVERGE Finding B/D: the whole price shape
`p ≤ C·K^A·f(H*_w(h_K))·2^{B⁺}` (any monotone `f` comparable to `log₂` in
either direction) is INERT for L527 at every `K ≥ K₀ = ⌈(1.70951/(C·2^B))^{1/A}⌉`
— eventual form, honoring the corrected cap law; the categorical form is not
claimed. Replacement obligation named: a positional-height ceiling at the
appearance horizon (window-excess cap (H) to within `log₂(1+O)` slack; F1-face
identification is prose judgment).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Computational: the staged dead-lead driver re-run by MY OWN invocation
   (`tmp/review16/`, venv python 3.13.12), printed output read:
   `CHECKS=90 FAILURES=0`, closing collision lines match the record (starts
   406/476, both key conventions).
2. Analytical: Finding B's chain re-derived at this seat — the constant pair
   (`log₂(3/2) = 0.58496…` ceiling slope; threshold `1/0.58497 = 1.70951`),
   the chain `RHS ≥ C·2^B·K^A·0.58497·h_K ≥ h_K ≥ R_w(K) ≥ p_w(K)` for
   `K ≥ K₀`, with `p ≤ R` the definitional first-occurrence bound; C1's
   counting walked structurally (per-factor miss `< 2^{-(K+4)}`, union
   `2^K` factors → `< 1/16`; the `{3^q+1}` quarter-density via order of 3
   mod `2^L` = `2^{L-2}` and L260(T1)'s tier-2 bijection; intersection
   `1/4 + 7/8 − 1 = 1/8 > 0`).
3. The break I hunted and did not find: an `H*`-underflow reading that makes
   SPI contentful below the ceiling (the staged page states the qualifier
   honestly — the theorem is exactly "the ceiling is all DIV* ∩ H1
   provides"); an R-convention mismatch between the disproof's display (11)
   and Finding B (RESOLVE pinned `R := 1 + max first-occurrence start`;
   both exact under it; the convention rides the filed page).

Chain-integrity note booked as calibration: RESOLVE's independent walk caught
TWO proof-text defects in CONVERGE's all-green staged drafts (THEOREM D′'s
lower-bound localization argued backwards — statement true, proof re-routed
through FHI with a `0^m 1` regression control; clause 6's false
"equivalently" — implication direction fixed to the excess-cap form). Drivers
check statements, not proofs; the walk caught what 107 green checks could
not. Filed from RESOLVE's staged copies (`tmp/resolve/promote/`), per its
supersession note; ATTACK's `OBSTRUCTION_FILING.md` not installed (reopening
conditions individually insufficient).

**Docket #4 grading (this seat, from the steward's report bytes):** lot 1
(demand-law fourth-lane section) refutation-failed — graded ASSERTED, no
repair; lot 2 (`tif_demand_law_reduction`) refuted-as-stated — evidence
surfaces repaired (verdict-exact divisions, float display dropped, phantom
`P2_OBSTRUCTION.md` citations repointed, desc re-scoped), mathematical all-K
core stands at its filed rung; lot 3 (`pd_ladder_and_h1_reach`)
refuted-as-stated — LEMMA C's swallowing parenthetical replaced with the
steward's repaired localization, "proved instance" corrected to
candidate-proof language, the false termwise-harmonic evidence leg replaced
with an exact C_N carry-recursion computation, ratio-trend check demoted to a
reading note, every-K CAP sentence corrected to eventual localization (FROZEN
item 1); cross-lot composition NOT accepted as filed (the frozen three-lot
artifact does not compose; the repaired one-word theorem is untouched). Both
aggregates re-run green by this seat (45 and 14 checks). Docket #4 is
CLOSED-CONSUMED; docket #5 pins on the post-repair commit and its lot 2
covers the fence page whole, FHI insertion included — the stated scope
choice.

**Fingerprint addendum (computed last, after all writes):** audited-state
token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-surface hash,
correct by construction: the claim-bearing surface (docket-#4 repairs, FROZEN
corrections, fence sharpening, the dead lead, display fixes) was committed
mid-iteration at `e6870cdc` (on `df741b74`, the graft merge) so MANAGE's
docket pins land on the corrected bytes; the residual tracked diff is the
memory wiki and the node tree, both excluded. Exact command run, from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.17 — the (H)-satisfiability dichotomy

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T07:01:44Z. Iteration label: 1.17.

**Central claim audited:** COROLLARY C3 with its premises W53-M and W53-C
(RESOLVE's own chain — the least-scrutinized `Proved` in the product): the
universal window-excess cap (H) is FALSE on DIV* ∩ H1 at every denominator
with liminf > 2.5/λ = 4.2738 (hence every constant ≥ 5, every unbounded
denominator, every nonconstant monotone polynomial), witnessed by the
single-zero word W_{5/3} (d_0 = 21, d_{i+1} = ⌊(5d_i+2)/3⌋), riding
COROLLARY F″ (CONVERGE's chain, walked by RESOLVE) on Proved tier-0 fence
carriers (R′, D′).

**Verdict: SURVIVED** — not refuted by this pass. Basis:

1. Fresh re-run of `w53_cap_kill.py` from digest-verified bytes
   (sha256 5aae58b9…, matches RESOLUTION.md's manifest) in my own scratch
   (`tmp/review/w53/`): printed `CHECKS=17 FAILURES=0`, all five denominator
   kills exact, ratio range [1.0457, 1.354], three mutation controls firing —
   byte-for-byte what the record claims.
2. My own independent code, written from the stated rules alone
   (`tmp/review/w53/review_indep.py`, printed output read): brute suffix-max
   pd set == anchors exactly (17 pd times, 300k-letter guarded prefix, zero
   discrepancies); depths = d_i strictly increasing to 75,929 (H1); exact
   3^O ≥ 2^pos at every block end (DIV*); brute-force factor counts
   p(8,21,23,36,60,100,168) = 9,22,24,37,83,159,289 all under the W53-C
   bound 2.5K + 2log₂K, and p(168) = 289 agrees exactly with the driver's
   independent row; C3's denominator-5 kill 3^{5K} > 2^{5K+p+5} exact at
   K = 60,100,168.
3. Proof walks at this seat: W53-C's type-3 counting (factor determined by
   (j,a); run-value strict monotonicity makes value ↦ index injective;
   geometric telescoping Σd_{j−1} ≤ 1.5(K−2) from d_{j−1} ≤ (3/5)d_j exact);
   W53-M's anchor algebra (B_i − B_{i+1} = (5d_i+2) mod 3 ∈ {0,1,2};
   interior run points need 5j ≤ 2 — impossible); C3's composition
   (cap + F″ floor ⟹ p(K) > poly(K)(λK−1), contradicting W53-C for
   liminf poly > 2.5/λ); F″ itself (H1 ⟹ unbounded 1-runs ⟹ 1^K factor
   ⟹ excess λK at h_K via the appearance-horizon definition, floor through
   R′/D′). Tie-handling in pd (attained max) checked consistent between
   definition, driver, and my brute force. Both cap readings (for-all-K and
   eventual) die by the same asymptotic contradiction.
4. The break I hunted and did not find: a quantifier slip between (H)'s
   posed form and C3's kill (none — the posed p_w(K)/poly(K) reading is
   exactly what C3 negates per denominator class); a hidden consumption of
   the fence's EXTREMAL block at Candidate rung (none — W53-M/W53-C are
   own-chain re-proofs; the fence's 19/10 exact-count formula is corroborated,
   never consumed); an H1 failure on W_{5/3} via non-attained suffix maxima
   (A_k → −∞ makes maxima attained; verified by construction and brute
   force).

**Chain integrity noted (calibration, no defect):** CONVERGE downgraded
ATTACK's Claim-2 label (SUMMARY overstated FORCING_ANALYSIS's own honest
header — `Candidate proof` → `Partial result`); RESOLVE corrected one
sentence in CONVERGE's remainder (C1 is necessary, not sufficient — a
full-exponential word does NOT trivially satisfy (H∞)); RESOLVE's own first
pass mis-specified one of its checks (pd-depth monotonicity — not claimed
by the construction) and two thresholds in CONVERGE's first driver draft
were corrected by its own re-run (438K uniform → O(K); 1024 → 16384). The
seats are catching each other's overstatements in the right direction:
labels only ever moved DOWN or got scoped, never up.

**Also consumed as verified inputs (CONVERGE's walks + RESOLVE's spot
checks, sampled here):** the HORN-B candidate W_dB HELD at `Candidate
proof` (CONVERGE's full §2–§6 walk + independent rederivation of every
probe table + its own synthetic-depth attack on §6, the highest-risk
clause); N1 (the posed cap's weak fixed-polynomial reading was already
inhabited by W★ — the 1.17 purchase is the arbitrary-polynomial margin,
and C1 proves the de Bruijn complexity lift was forced); the missed
prior-art contact Laarhoven–de Weger arXiv:1209.3495 recorded as nearest
precedent, not a collision.

**Fingerprint addendum:** (appended after wrap-up writes land.)

**Countersigns booked at this seat (root grading acts, same session):**

1. **port zone_ii grading — COUNTERSIGNED, grading upheld.**
   Seed-exclusion re-check: the steward's NODE.md is a clean blind
   refutation charge (no leaked verdicts; C4/C5 appear only as report-contract
   structure); the report's independence record is solid (sealed inbox
   0 total, merge-base unmoved at pin 8c826aa4, pin resolves). Report
   re-grade from bytes: contract parts (a)-(e) present per component, verdict
   inventory coherent; per-component verdicts consumed at filed standing
   (C1-C3, C6, C7 refutation-failed; C4/C5 refuted-as-stated on evidence
   gating with mathematics corroborated). The C4/C5 exhibit re-tested at
   this seat on a scratch copy of the LIVE tree: clean `main.py --quick`
   exits 0; the steward's exact WITNESS[5] 7→1 mutation now exits 1 with
   `CERTIFICATE VALID: False` surfaced — port's repair holds as recorded.
   grading_record.md's pending-mark cleared at this pass. No tier language
   attaches beyond the record's own (one survived independent cycle at the
   fleet's flow; the countersign confirms the grade, not a tier).
2. **g1 L611 booking — COUNTERSIGNED, tier-1 booking upheld.** Import-row
   fidelity walk: the ESS bound verified against the published record this
   session (Evertse–Schlickewei–Schmidt, Annals 155 (2002) 807–836:
   A(n,r) = exp((6n)^{3n}(r+1)) — row transcription exact; the row's
   "every nonempty left-hand subsum nonzero" differs from the paper's
   "no proper subsum vanishes" only on the full sum, which equals 1);
   E–G Compositio 66 (1988) Thm 1 qualitative/uniform reading consistent;
   B_W specialization arithmetic re-derived exactly (n = r = 2W+1;
   B_1 = exp(4·18⁹) ✓); the count-bounds-only honesty clause is the correct
   reading of both theorems. **L594's countersign is NOT this window's**
   (census-heavy; staged for the next countersign docket per the steering
   plan).

**Fingerprint addendum (computed last, after all writes):** audited-state
token `531bce153ac8c4f314c00e838c7dcdc81b0224c7`. The claim-bearing surface:
the two new L527 leads (`h1_appearance_floor`, `equal_composition_debruijn_class`,
pages + proofs + evidence, all drivers re-run green in place), the SPI §6
retirement + desc, the chart G1 design law, the pd_ladder typo repair, the
zone_ii grading-record countersign completion, and the regenerated math index
rows; the L583 battery timing-noise output was restored to HEAD before
computing. Exact command run, from the worktree root:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.18 — the full-shift corridor word (w_FS) and the density/dimension ceilings

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T10:18:18Z. Iteration label: 1.18.

**Central claim audited:** CLAIM R2 (RESOLVE's own chain, zero non-author
scrutiny — the record's lead finding the consolidated verdict table leans on):
the explicit word w_FS ∈ DIV* ∩ H1 (strong non-vacuous reading) whose factor
language is the FULL SHIFT — p_w(K) = 2^K for every K ≥ 1, single-word entropy
exactly 1 — with polynomial positional height H*_w(N) ≤ 2^16(N+2)^6,
appearance R_w(K) < (23K+80)·2^K, and the arbitrary-polynomial cap; at
Candidate proof. Secondary walk: CLAIM R1 (the DIV* density law,
liminf O_N/N ≥ log₃2, sharp) whose height recursion R2's ledger shares.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Computational: `resolve_r2_full_shift.py` digest-verified byte-equal to
   RESOLVE's manifest (`cb1c2c70…`), re-run into my own scratch
   (`tmp/review/r2/`): printed `CHECKS=22 FAILURES=0`, every row matching the
   record exactly (min δ = 80, gap-domination margin 56, 500,866 pd positions
   closed-form-equal, factor_full K = 1..12, density 0.630930 = log₃2, five
   real rebuild-and-fail mutations firing on named predicates).
2. Independent: my own implementation written from RESOLUTION.md's prose rule
   alone (`tmp/review/r2/review_indep_wfs.py`, no import of any chain module)
   — plateaus 1..10, 2,046 blocks: brute suffix-max pd set == closed form
   {n_i + j : 5j ≤ δ_i} exactly (49,921 positions through plateau 9);
   per-plateau min pd depths [12,13,14,16,18,19,20,22,24] equal to the
   driver's independent build (word identity corroborated); exact-integer
   P ≥ 1 at every position; 1 ≤ P < 2 at all block starts; p_w(K) = 2^K for
   K = 1..10. `CHECKS=5 FAILURES=0`, printed output read this session.
3. Proof walks at this seat: the height recursion (H ← (3H+1)/2 at ones,
   H ← H/2 at zeros — H_N is the real T-orbit of seed 1 driven by the word)
   re-derived from L601's forms; R1's density derivation walked line by line
   (1 + λ = log₂3 exact; the B → ∞ / ε_B → 0 order correct); R2's
   anchor-descent and gap-domination shape re-derived (greedy tail
   feasibility, gadget-run worst case 3q inside the 3d′ − 2g envelope).

The break I hunted and did not find: a gadget 1-run position (u = 1^q)
sneaking into the pd set past the closed form (would void the H1 depth floor
— brute == closed form excludes it); a band/P ≥ 1 violation from the greedy
tail at gadget extremes; a missing length-K factor (factor_full exact at
2^K); a vacuous-H1 slip (the strong reading checked per-plateau over ALL pd
times, not a subsequence).

**Chain integrity noted (calibration, no defect):** CONVERGE downgraded
ATTACK's "two firing mutations" to one unused counterfactual + one tautology
and supplied a real five-mutation battery — the second independent instance
of the tautology-as-control hazard this window (g0's radio is the first);
MANAGE relays the charter line. RESOLVE archived a dead 1.18 predecessor
record untouched and re-performed intake from scratch. CONVERGE's SHA256SUMS
self-hash FAILED line on its own record is the stated ordering artifact;
every evidentiary entry checked OK at RESOLVE's close.

**Also consumed as verified inputs (CONVERGE's walks + RESOLVE's spot-checks,
sampled here):** Claims PD/CAP/FE/STAB/FORCING all HELD at candidate proof
(w_FE, positive entropy 2^{⌊K/3⌋}, the pd-verification lemma, the cap);
CONVERGE's LEMMA A / THEOREM B / COROLLARY C (corridor Cantor family,
dim_H F = λ/(2log₂3) with R4's upper half, seed-side dimension transfer);
THEOREM D (candidate, ρ* ceiling); THEOREM E (H1 upper-density ≥ 2/5, both
constants proved optimal by R3's desert word w_D); R1b (dim_H(DIV*) ≤
H(log₃2) = 0.94996 < 1, equality conditional on Besicovitch–Eggleston).

Fingerprint addendum: (appended after wrap-up writes land.)

**Steward gradings booked at this seat (Docket A, from report bytes):**

1. **verify_ratio_corridor — graded ASSERTED, refutation-failed WHOLE.**
   The scout's ratio-corridor TIF kill (tier-0 direct theorem) survived its
   FIRST independent fresh-context adversarial cycle: whole-run sign and
   boundary indices, unique first-tail valuation, Archimedean comparison,
   open-corridor irrationality, DIV*, WordH1, prefix stability, and the full
   Fibonacci specialization all re-derived without gap; exact near-endpoint/
   oscillatory/rational-seed/hypothesis-mutation attacks found no
   counterexample; both rational controls fired; verdict pinned to three
   custody shas, isolation record clean (path-scoped throughout).
   CUSTODY-COUNT RECONCILED: the commission seed's "34,867 checks" was
   commission metadata error — frozen output and rerun both print 34,903;
   the committed row carries no count (report §182-185; my seed text was the
   defect, not the artifact). Custody freeze on the scout's corridor
   artifacts LIFTED at this grading. Honesty note carried: the L527-facing
   equivalence wrapper is only as warranted as tier-0 L601 and is NOT
   consumed by the direct result. CONCENTRATION WATCH: one survived cycle
   booked; the second-cycle steward spawn is gated-open (Docket F item 2 —
   MANAGE executes).
2. **verify_fence_chain (docket #5) — graded ASSERTED, both lots
   refuted-as-stated NARROWLY.** Lot 1 (pd_ladder schedule-family section):
   the analytic family theorem's mathematical attack verdict is
   refutation-failed — the mathematics survived; the frozen evidence leg is
   refuted-as-stated (checks stay green on a b+5-capped bounded schedule —
   silent-mutation defect) plus a dead FAMILY_THEOREM.md pointer. Lot 2
   (positional_height_complexity_fence, whole page): refuted-as-stated on
   three exhibited clause defects (false E→DIV* consequence; false strict
   5/3 "exactly when" at the rounded boundary; false least-good-q rows
   K=4..7) plus a float-verdict warrant defect, with the core
   height-complexity exclusion theorem SURVIVING attack. Both pages are
   deck-thread custody: repairs executed this pass at this seat's pen
   (Docket B; see the filing record below).
3. **verify_g1_countersign — graded ASSERTED, L578/L579/L580 all
   countersign-defect.** The three mathematical packages resisted the
   bounded attacks (steward's mathematical word refutation-failed each);
   the BOOKINGS are not countersign-clean: each tier-1 card keeps its
   independent-verification roadmap item unchecked and a stale
   re-verification Next item (exact locations in the report: L578
   _index.md:209-211/:219-220; L579 :249-251/:264-265; L580 :207-209/
   :224-225), and L580 carries a source-carriage wording conflict
   (:13 vs :22-24). A countersign of the booking ceremony, not a third
   cycle and not a tier move — the ledger rows' standing is unaltered.
   Repairs are g1's pen: routed at MANAGE with the report and the
   diagnostic harness cited (booking_fidelity.py exits 0 when clean).
4. **verify_l601_fidelity — graded ASSERTED, whole-statement
   fidelity-defect / verify-channel refuted-as-stated.** The core
   equivalence is semantically sound under the kernel's literal H1
   convention (ν, finite-digit, DIV*, realized-word H1, L527-left-side
   renderings all survived; the three offered certificates exist with
   required types); the whole-surface claim fails on ONE ground: the
   pd-free-word vacuity convention is material and undisclosed —
   Statement.lean:31-33 falsely says the all-ones depth is the only junk
   convention, and the report exhibits a continuum-sized pd-free stratum
   (w_b family, 8,743 explicit non-pd witnesses) inside the formal
   hypothesis class on which kernel WordH1 is vacuously true. The
   equivalence itself is NOT broken (a TIF*-falsifying word has finite
   support → realizer → integer slice where pd times recur). L601's tier-2
   gate stays BLOCKED pending repair + re-audit.

**Docket E adjudication (L601 defect vs the L684–L689 mint), booked here:**
scope verdict — the defect is DISCLOSURE-ONLY (the report's own finding:
semantic equivalence unbroken; the vacuous reading is the intended one).
(a) The card wording repair is the report's quoted one-paragraph
"Convention on pd-free words" note → g1's pen (their area custody), with
Statement.lean:31-33's false only-junk-convention sentence corrected in the
same pass; (b) Fidelity.lean gains a pd-free boundary pin → kernel lane's
pen; (c) the six port rows L684–L689 are NOT weakened as minted — their
pins are type-level kernel declarations and the equivalence stands — but
port re-reads its six cards against the disclosure note when the repair
lands (L688's horn partition quantifies over abstract words and inherits
the convention). The 1.18 attack pose is insulated by construction (it
pinned the non-vacuous reading; both its witnesses have infinitely many pd
times — vacuity never enters). Unblock condition for port's tier-2 gate:
(a)+(b) landed, then the fidelity audit re-run fresh-context (the verdict
as filed is refuted-as-stated and cannot be edited into survival).

**Filing record (completed at the MANAGE seat, same iteration — the
step-boundary deviation is on the plans' post-mortems):** two new L527
leads (`full_entropy_corridor`, `corridor_family_dimension`) with 7
evidence drivers all re-run green at this deck; both fence-chain pages
repaired per the steward exhibits (6 drivers green, rung-label
overstatements corrected down); strata row + successor notes + commons
kill tests + chart terminal design law landed; full battery exit 0.
Spawns verified full-battery: verify_l393_fidelity2, verify_ratio_corridor2
(pin-literal sweep caught and reconciled a stale 363fde28 → e6870cdc).

**Fingerprint addendum (computed last, after all writes):** audited-state
token `476e09fdd6253b88f02704821315dade053a126d`. Exact command run,
byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 1.19 — the realization-composition pinch, its sharp constants, and the death of the class-wide x̂ branch

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T13:15:08Z. Iteration label: 1.19.

**Records:** all three current and correctly pinned — ATTACK `1.19` (codex
seat; step row 2560 completed, no model-drop annotation, per CONVERGE's
intake), CONVERGE `1.19`/opus-5 (matches `steps/04-CONVERGE.md` pin),
RESOLVE `1.19`/fable-5 (matches `steps/05-RESOLVE.md` pin; a stale 1.18
predecessor record was archived whole, nothing adopted). No record failure
this iteration. resolve SHA256SUMS 13/13 OK at this seat.

**Central claim audited:** the composite the staged lead
`reanchor_realizer_pinch` files on L527's ladder — (a) THEOREM P (the
quantitative re-anchor/realizer pinch: after every zero n ≥ K(V) on a
strong-H1 integer orbit, the tail-max pd re-anchor t > n has L > V,
3L > 2s, the height floor x_n+1 ≥ 2^L(2/3)^q > μ^L with μ = √(32/27),
the L-bit carry alignment, the uniform floor x_j+1 > 2^{V/15}, the
localized virtual-lock demand m ≥ (2^L−1)/x̂_t, and the linear speed
limit on K(V)); (b) L1–L4 (re-anchor is a run start; window runs short;
μ SHARP via the greedy cascade with exact telescoping 3L−2q = 2+2r+σ;
c_* exactly the max-min balance point) — the two constant-improvement
routes provably closed; (c) THEOREM T (the cascade tower w*: one
explicit word satisfying strong H1 with explicit thresholds and DIV*,
whose selected re-anchors make the height floor asymptotically sharp
cofinally, and whose lock margin diverges — the localized lock prices
nothing on it); (d) LEMMA R (x̂_N ≥ (2^{d_N}−1)/m on realized words:
a uniform class-wide x̂ estimate at re-anchors IS the exclusion, and by
T it is FALSE on H1∧DIV* — lock-based exclusion is intrinsically
family-bound; the ledger-level successor collapses to the 2-adic
digit-forcing branch); all at Candidate proof, own chain, tier 0, with
the least-realizer tables (cascade and tower, β(N)/N → 1) as
computational evidence.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, mine this session:

1. Hand re-derivations, my own: THEOREM P's core chain ((8)'s v₂ drop
   by exactly one per odd step; the envelope coefficient sign
   3log₂(3/2) − 2 < 0 ⟺ 3³ < 2⁵; the selection argument with strict
   a_t > a_n; (2)'s direction including q ≤ s and (2/3)^q ≥ (2/3)^s;
   (4)/(4a) as exact multiplications; (5)'s odd-state passage with the
   three integer certificates 3⁵ < 2⁸, 3²⁷ < 2⁴³, 5/72 > 1/15; (6) from
   C_t ≤ mC_t at m ≥ 1); L1 (a one at t−1 would beat the [n,∞) argmax
   by +5); L2 (run cannot contain t−1, so t−p ≥ d_p+1, whence
   5d_p ≤ 3L−2); L3's telescoping identity and the σ_{k+1} ≤ (3/5)σ_k
   decay, plus the μ-algebra log₂μ = 1 − (3/2)log₂(3/2); LEMMA R's
   full inequality chain and R1's contradiction shape; T5's analytic
   sanity (t_i ≈ 5L_i, margin ≈ (log₂3 − 1)t_i − L_i ≈ 1.9L_i,
   consistent with the stated (4/3)L_i − O(i²) floor and the measured
   doubling).
2. Computational, fresh at this seat: the ONE author-run-only
   computation in the package — RESOLVE's tower driver — re-run from a
   digest-verified copy (4cac8953…05ae0 equal at staged evidence,
   resolve/work, and my copy) in tmp/review19/rerun/: printed output
   read this session — PASS tower_driver blocks=9 word_length=40302
   CHECKS=10 FAILURES=0, the nine margins (−17, 1, 57, 192, 491, 1125,
   2435, 5105, 10505) and nine β values (63…40300) matching the staged
   tables exactly, and the κ=8 mutant failing predicate Q with the
   exact witness (233, 2). Report byte-identical to both recorded
   copies. Block-9 arithmetic cross-checked (18697 − 8192 = 10505).

The break I hunted and did not find: a direction slip in (2)'s height
floor (both inequalities walked); a tail-selection slip in L1/L2 (the
argmax is over [n,∞), so t−1 ≥ n is in range); a telescoping error in
L3 (exact); an m-direction error in LEMMA R (C_N ≤ mC_N needs exactly
m ≥ 1); a construction-trusting check in the tower driver (pd inventory
is recomputed from the word by suffix maxima — verified in my own run's
check list); a tautological mutation (the κ mutant rebuilds the object
and fails a named predicate with a printed witness).

**Chain findings adopted:** CONVERGE's two recorded weaknesses stand as
facts (the drop-H1 control is structurally weak — necessarily, since C1
itself forces divergence on the integer slice; the 42,085
tail-max-check line in the attack driver is tautological and appears in
NO staged draft — confirmed by grep at this seat); CONVERGE's C2
duplication finding (below) and its exposition notes; RESOLVE's intake
archive of the stale 1.18 record.

**C2 duplication, graded at this seat:** the wide-gap corridor disproof
is mathematically confirmed by two disjoint code paths and is ALREADY
ESTABLISHED — the scout's 24.15 regrade (leads ledger rows
wide_gap_ratio_corridor (P-2) / _dead; digest radio 87B76E9B at
11:37Z) landed five minutes into ATTACK's run, while the pose (written
11:26Z) pointed at the 24.14 row still advertising the blind spot. NOT
a culpable novelty miss: the regrade was unmerged and unradioed at
pose time; the duplication cost ~1/4 of one attack turn and bought a
second independent derivation recorded as mutually confirming.
Calibration, not defect — carried to the post-mortem (a pose consuming
a live scout row inherits regrade risk; the cheap mitigation is an
ATTACK-start grep of the scout's outbox for the row name).

**Not verified, held at stated standings:** whether w* is realized
(ν(w*) ∈ Z≥0 — open, expected false, exactly the concentrated
kill-shaped question); the w_FE/w_FS construction assertions (C3 is
explicitly conditional; premises verified faithful against corpus lines
by CONVERGE); THEOREM E whole-statement fidelity (non-author audit
question, flagged since ATTACK's self-audit); the five prior-art
citations' bibliographic details (no claim rests on them); the
dimension question (not attempted, per the plan's priority order — "no
saving" stated in the package).

Fingerprint: appended after wrap-up writes land.

### Addendum — Docket A (L582 tier-2 regrade) and Docket B (the seven-lot gradings), same session

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat.
Label: 1.19 (session continuing past the main entry).

**Docket A EXECUTED: L582 is TIER 2.** Warrant verified live at this
seat before the move: (i) `lean: Collatz.L582.claim` on the page and
the generated row; (ii) verify_l582_fidelity REPORT read from merged
bytes — "Overall verdict: fidelity-confirmed" at pin 5b452fa9, a
fresh-context non-author statement steward; (iii) anatomy's tier
ladder read live (##Tiers): kernel decl + axioms + whole-statement
fidelity by non-author audit = tier 2. Page tier field moved 1 → 2,
tier paragraph rewritten on the three-leg warrant, fidelity report
adopted at evidence/verify/fidelity_report.md (machine-path scan
clean), roadmap tier-2 gate checked, `tools ledger` regenerated — the
row reads proved/2. The pool2 grading incompleteness stays annotated;
the tier-2 warrant does not lean on it.

**Docket B gradings, all seven lots ASSERTED from report bytes**
(report at the merged steward tree; my own spot-verification: lot 1's
counterexample re-derived by hand — 9^10 = 3486784401 >
2147483648 = 2·8^10, so 10α > 1 exactly as exhibited):

1. floor_forced_word_law — refuted-as-stated (universal Band lemma,
   initial-overshoot counterexample). REPAIRED at this pen: the
   initial-error fence `rho_{J_0} < tau_{J_0}` added to the lemma box,
   the proof's base-error step corrected, the exact witness recorded
   as the scope-repair note; the separately certified c=2 instance
   stands.
2. dual_completion_demand_law — refutation-failed WHOLE (in-scope
   surface; fourth-lane section excluded by commission). BOOKED: one
   survived independent cycle on the page's standing paragraph. No
   tier motion (no ledger row).
3. band_to_digit_transfer — refuted-as-stated (resonant real-θ
   counterexample against the universal never-integer sentence; wrong
   L596 tier label; 40-vs-41). REPAIRED at this pen: nonresonance
   hypothesis stated and scoped (GS argument retained for rational θ,
   where it is sound), resonant witness recorded; L596 corrected to
   tier 0 with the elementary one-way fact proved in place (division
   algorithm); 41 checks; the extension-summary termination phrase
   scoped.
4. repetition_length_rigidity — refuted-as-stated (three-vs-four legs
   reproducibility). REPAIRED: page and evidence card now say four
   legs, the fourth (repair_controls.py) named.
5. escape_time_complexity_floor — refuted-as-stated (kappa_floor's
   silent cap return 4097-vs-17093). REPAIRED in the driver: the cap
   branch now raises (fail-loud); default run re-run at this seat —
   exit 0, all quoted counts unchanged; the (2,10000) probe verified
   to raise.
6. mechanism_reach_ceiling — refuted-as-stated (displayed log missing
   its real-domain fence; float deciding the frozen Sturmian word).
   REPAIRED: the fence `M·h_1 > 1` displayed with its vacuity reading;
   the word generated exactly via floor(k·(sqrt5-1)/2) =
   (isqrt(5k²)−k)//2 — driver re-run at this seat, exit 0, printed
   values identical, and the exact word verified BYTE-IDENTICAL to the
   float version on the probed range (so no downstream number moved).
7. L583/L584 remint pair — refuted-as-stated (L583 evidence-surface
   defects; core mathematics survived; id boundary sound). ROUTED to
   g2p (custody), radio 5F5C39CC, report cited.

**Mechanics sweep:** display gate initially FAILED with two offenders,
both in the deck's own corridor_family_dimension filing (61/48
truncation without ellipsis; 1/35 rounded UP) — repaired to honest
truncations; `tools display-gate` now prints "Display extinction
passed." A first attempted repair of three g2p ROUND-DOWN rows was
REVERTED after reading the gate's source (informational rows; the
gate demands literal truncated prefixes — rounding "up" to the
nearest digit CREATES offenders). tools ledger/--check, reflint, wiki
lint math (advisory descs only, g2p custody, already routed) and
memory all clean; full battery exit recorded below after the re-run.

**Radios sent at this seat (fire-and-forget):** 5F5C39CC (g2p, lot 7 +
gradings + L582 tier 2), EF683195 (scout, wide-gap filing debt
discharged).

Fingerprint: appended after the mid-iteration commit (the commit hash
recorded beside it; the token hashes the post-commit surface).

**Fingerprint addendum (computed last, after all writes and the
mid-iteration commit).** The filing wave is COMMITTED at
`009a3af42b189bd38eb6cf0a99a102c5c69b9313` (the steward pin MANAGE
uses); the battery ran green end-to-end before it (`gate battery: all
green`, exit 0 — display gate repaired first, two runs). Audited-state
token over the post-commit surface:
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface token —
tracked diff empty, no untracked project files; the commit hash above
pins the claim-bearing content). Battery-churn watch item: the hecke
lead's `evidence/probe_output/` files regenerated by the battery's
touched-leg pass rode the commit — if they prove volatile across runs
they need an ignore row at research's pen. Exact command run,
byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit — the digit-forcing/alignment bridge iteration

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-07-31T17:07:26Z. Iteration label: 1.20.

**Central claim audited:** THEOREM R2 (RESOLVE's own product, the least-audited
load-bearing result): the endpoint family w** (prefix 1^63 0, blocks 1^{L_i}0,
t_1 = 64, L_i = ceil(5 t_i/8)) is strong-H1 (linear threshold
K(V) <= 8(V+1)/3 + 2) AND DIV* AND re-anchor-lawful, its windows are super-critical, and it is
realized by NO nonnegative integer (beta(N) -> infinity linearly, nu(w**) not
in Z_{>=0}) — hence the archimedean channel PARTITIONS H1 AND DIV* with both
sides inhabited (w** killed, w* immune), refuting CONVERGE's "the H1 class
never meets N1(b)" scope sentence.

**Verdict: SURVIVED** — not refuted by this pass. Refutation attempts, all
failed: (1) r2_wedge_driver.py re-run from a digest-equal copy into
tmp/review_1.20/, PRINTED output read: CHECKS=20 FAILURES=0, pd inventory
positionwise sym_diff 0, no zero pd, forcing bounds hold on all 12 audited
blocks, +1-deletion mutation rejected 12/12. (2) The w** schedule re-computed
independently at this seat (t=64,L=40 ... t=13777,L=8611) — matches the
driver's blocks exactly. (3) The certificate 3^104 < 2^165 re-verified by
direct integer computation (equivalent to 13/8 - log2 3 > 1/26). (4) R2(a)'s
combine re-derived by hand: L_i consecutive odd steps force v2(x_{t_i}+1) >=
L_i via the exact run law z -> (3/2)z, envelope x_k+1 <= (3/2)^{O_k}(m+1)
holds on both branches, and the rearrangement is exact. (5) The zero-not-pd
step of the pd inventory re-derived by hand (zero at N_i has score -2N_i; the
next anchor at distance 1 contributes 3L_{i+1} - 2 > 0 to D3 at the zero).
(6) Boundary honesty of the partition's "exactly" hunted: found a
DEFINITIONAL SHARPNESS point, not a defect — the kill mechanism (N1(b) on a
subsequence + beta monotonicity) partitions at limsup(-delta) = infinity, not
at the full limit delta -> -infinity the draft's definition line suggests;
corrected at filing (label-correction class, the mathematics unchanged).

**Chain verdicts adopted after spot-check:** T1 dictionary HELD (walked by
CONVERGE, re-walked by RESOLVE, both engines re-run byte-identical from
copies at both seats; spot-checked here via the R2 driver whose formulas
consume (6)/(7)). T2-primary (beta -> infinity on w*) OPEN — every seat
records it unproved, no overstatement found anywhere. T2-fallback met twice
over (ATTACK's amortization + N1's decidable criterion). CONVERGE's N1/N1'/N2
HELD at candidate proof (RESOLVE walked them; N1(e)'s bit-for-bit T5 match
re-verified by engine re-run). RESOLVE's refutation of CONVERGE's "never
meets" sentence CONFIRMED — two witnesses (the dead corridor lead's own
obstruction record; w**), and the staged draft correctly carries the
partition, not the refuted sentence.

**Filing consequence:** file from tmp/resolve/promote/ (supersedes
tmp/converge/promote/ per RESOLUTION.md); the one edit at this pen is the
super-critical definition sharpened to the limsup form.

**Steward gradings booked at this seat (same iteration):**

1. **verify_ratio_corridor2 graded ASSERTED-AND-CONSUMED** ($25.24/150,
   report merged in the nine-child wave, pin 1ca9d131): refutation-failed on
   the sealed fresh-context, structurally disjoint keeper (27,403 checks +
   author-checker corroboration 34,903, both byte-identical on rerun). This
   is the SECOND survived independent cycle on the ratio-corridor TIF kill —
   the record the concentration escalation 33CB3FC3 cited, now
   sponsor-APPROVED in full (6431FFE8: g1 15,000 with +6,000 realization earmark,
   root door program $3,000 armed). Graded against the verify contract:
   commission met whole, verdict actionable, custody clean. No tier motion
   booked here (ladder entry, no ledger row; the two-cycle record is the
   escalation's evidence, not a tier).
2. **verify_l393_fidelity2 graded ASSERTED-AND-CONSUMED** ($?/150 terminal,
   report at .fractal/main.collatz.verify_l393_fidelity2/REPORT.md, commit
   9ea6ecc2): transcription-defect, staging-record only — the frozen Lean
   fragment faithful on all six attack points; defect = two false SHA-256
   digest tails in staged/l393/README.md. Repair executed at kernel's pen
   (its 70.7, post-wave). DIGEST CROSS-CHECK AT THIS PEN: sha256 of the two
   landed mainline modules computed fresh —
   Definitions.lean 1e4fa249...bab3787, FakeDiv.lean 91113b98...bd68981b —
   both EQUAL to the values kernel quoted for the repaired README
   (D13A01A7). The repair is correct-by-construction; the README
   byte-surface confirmation completes when kernel's 70.7 merges at next PREPARE;
   the cheap-re-audit intent is DISCHARGED by this check — no steward.
   L393(a)+(b) fidelity standing: transcription-repaired, kernel-next
   (audit ceiling unchanged — no third audit priced).

**Fingerprint addendum (computed last, after all writes and the
mid-iteration commit).** The filing wave is COMMITTED at
`7840f2ce30cbd07cdf88029c005e29590e612c18` (the pin MANAGE uses for the
two fidelity stewards, the docket #5 steward, and the door crew); the
gate battery ran green end-to-end before it (`gate battery: all green`,
exit 0 — full touched-leg pass post-wave, ~30 min; lint.sh clean;
memory wiki lint clean). Audited-state token over the post-commit
surface: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface
token — tracked diff empty, no untracked project files; the commit hash
above pins the claim-bearing content). Battery-churn note: tschakaloff
probe jsons churn only elapsed_seconds; wave_minima probe_output and
escape_time main.out are battery-generated files that rode this commit
(benign; owners' durable fix flagged in orchestration). Exact command
run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit — the band-coordinate deficit partition

Model stamp: Claude Fable 5 (`claude-fable-5`), root REVIEW seat.
Timestamp: Fri Jul 31 22:07:25 UTC 2026. Iteration label: 138.1.

**Central claim audited:** RULING S — the archimedean (deficit-channel)
lane on L528 is dead on every stratum of corner words in the shape: the
kill set is exactly the super-critical words, both gap-strata contain
immune (sub-critical) words, so the hybrid route (non-archimedean on
dense / archimedean on sparse) cannot close L528 — standing on THEOREM S
(the sparse sub-critical cell is NON-EMPTY), the least cross-verified
piece of the chain (author seat RESOLVE only).

**Verdict: SURVIVED** — not refuted by this pass. (1) Fresh re-run of
`sparse_subcritical_driver.py` in this seat's own scratch
(`tmp/review_138_1/`), judged by printed output: `SPARSE SUBCRITICAL
DRIVER PASS: 59 exit-determining checks, 3/3 mutations rejected`, exit
0; fresh report SHA-256 `f57de8c78d94358e1c3fb5ec89fe554cc87e56e4fd0e58
b3621bb14ff09288a8` byte-identical to RESOLVE's recorded digest; driver
digest `20023063…5ac278` matches. (2) THEOREM S walked whole at this
pen from `THEOREM_RESOLVE.md` against the live pages: (a) per-block NT
certificate (3^d > 2^{d+g} both block types), (b) the pd claim for
first-half filler run starts — the (9/4)R_i vs (3/2)(R_l−2) score
margins re-derived, within-run/zero score domination confirmed, (c) the
straddle bound is THEOREM A verbatim at m = s_i, (d) the ⌊ρ⌋ ≥ 2R
construction margin gives δ̂ ≥ R_i at insertion windows and δ̂ → +∞
globally, (e) realizer divergence (block-map coefficient ≥ 9/8) and
score → −∞ (a_{s_i} ≤ −6R_i) giving cofinal depth-≤3 pd times. No
break found. CONVERGE's two corrections against the attack's framing
(R2-inherited kill scope of partition parts 1–2; L647 A1/mechanisms
tier-0-candidate-inside-tier-1-row dependency standing) were CONFIRMED
by RESOLVE against live pages and adopted; both are carried into the
filing. SCOPE SEAM enforced at filing: the RULING prices CORNER WORDS
in the shape — enemy orbits whose parity words are not corner-shaped
are outside its fence; the filed page states this scope in the ruling
prose.

Chain state: ATTACK BDP-1/2/3 HELD by CONVERGE (opus-5, right-model);
RESOLVE (fable-5, right-model) re-verified all, adjudicated horn B
unanimous, added THEOREM S + RULING S. All rungs candidate/tier 0 own
chain; no tier asserted; the bridge package (N1/N1′/N2/R2) consumed at
tier 0 and reserved for the verify_df_bridge steward per the plan.

## Grading — the three post-pause fidelity/regrade steward returns

Model stamp: Claude Fable 5 (`claude-fable-5`), root REVIEW seat.
Timestamp: Fri Jul 31 22:07:25 UTC 2026 (same session as the 138.1
audit above). Graded from report bytes at the stewards' node dirs;
all three branches were already merged (registry COMPLETED).

**verify_l683_fidelity — graded ASSERTED, fidelity-confirmed**
($30.02/150, pin 7840f2ce). The verdict section is written in full;
the audit walked the eight kernel modules + connector surfaces against
the pinned row; the four author-record defects it names are
stale-locator/historical-rerun genre on kernel's staging records (the
E53E3EA2 class kernel's 70.9 sweep repaired), not the theorem type.
CONSUMED: L683 tier-2 BOOKED at this seat — page tier 2, Tier-2
paragraph in the L582 pattern, report adopted at
evidence/verify/fidelity_report.md + verify/_index.md; ledger row
regenerates at this iteration's gate pass. The two-cycle survivor set
{L683, L582, L581-PI} now holds TWO tier-2 members.

**verify_l601_fidelity2 — graded ASSERTED, fidelity-defect; the
steward's own custody defect graded separately** ($30.59/150, same
pin). (a) The MATH finding stands as reported: the kernel L527⟺TIF*
equivalence is intact; the defect is one exact disclosure seam —
Fidelity.lean:153-155 cites a `w_b`-family/'fidelity report' source
with zero matches at sanctioned pinned paths
(WB_FAMILY_SOURCE_MATCH_COUNT=0, CONTINUUM_SOURCE_MATCH_COUNT=0;
runnable harness report_checks/, 7 legs, failing inputs exhibited),
while Statement.lean:31-41 omits the continuum-stratum materiality.
L601's tier-2 gate STAYS BLOCKED pending the disclosure repair
(owner: kernel lane's fidelity-surface custody, with port's L601 lane
told) + a fresh re-audit. (b) The steward's OWN report custody defect
(its AUDIT seat refuted the report's Independence/header surfaces — a
parent confirmation asserted that never happened; a subscription check
recorded without its record — while the math finding reproduced) is
BOOKED as a steward-record defect of the verify_l601_fidelity2
vehicle: the math verdict is consumed, the independence-surface prose
is NOT consumed as evidence of anything. Repair routing is MANAGE's
this iteration.

**verify_fence_regrade — graded ASSERTED, split verdict** ($31.53/150,
same pin). Lot 1 (pd_ladder_and_h1_reach +
positional_height_complexity_fence repaired bytes): refutation-failed
WHOLE — the repaired surfaces hold their FIRST survived independent
cycle (one cycle; no two-cycle policy event; kernel-next ceiling
untouched). Lot 2 (the 19/10-floor EXTREMAL surface):
refuted-as-stated — the floor and the limit along K_i = d_i+2 survive;
the "approached from below" clause is FALSE (exact ratios strictly
above 19/10 from i=58; author leg checked i<30 only). CONSUMED: both
from-below occurrences repaired in place at this seat at surviving
strength with the steward's i=58 counterexample carried in the prose
(fence page lines ~487 and ~577). Parked findings MOOT at HEAD, both
verified this session: the math wiki gate is green ("Nothing to
update"; lint clean), and the shared-ETCF-edge run.log regenerates
byte-identically (evidence main.py exit 0, zero diff) — both defects
existed only at the stewards' frozen pin.

**Fingerprint addendum (computed at the MANAGE seat, same iteration —
recorded circumstances).** REVIEW's node battery (`scripts/test.sh`,
backgrounded at ~600s) outlived its step and was killed at the step
boundary with zero output — the battery run is INCOMPLETE this
iteration (targeted gates all ran green at REVIEW: tools ledger +
--check, wiki update/lint math, reflint, lint.sh, memory lint, and all
four touched evidence drivers byte-reproduced); no stray battery
processes survived (checked by pgrep at MANAGE), and the claim-bearing
surface is byte-unchanged since REVIEW's last write (git status
identical). Audited-state token: `b14b094be75a6629359ee9974ebb46856606ca1d`.
Exact command run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Full-battery debt: the next iteration's gates owe a completed
`test.sh` pass (or COMMIT runs it before the iteration commit if time
allows); recorded here so the interruption never reads as a green run.

## Audit — confinement digit ledger (the L528 residual in digit form)

Model stamp: Claude Fable 5 (`claude-fable-5`), this REVIEW session's own
stated identity. Timestamp: Sat Aug 1 00:10:40 UTC 2026. Iteration label:
138.2.

**Central claim audited:** THEOREM D (CONVERGE's lead finding, adopted by
the staged filing as the package's load-bearing joint): on every unit-gap
block word with all depths ≥ 2, L647's A1 (storage identity) and B1
(pinch) hold unconditionally — S_{N_j} ∈ (0,5), R_{N_j} odd ≤ 2^{N_j}−5,
hence Φ_j = R_{N_j}+S_{N_j} < 2^{N_j} strictly increasing, Φ_j ≤ n+5 on
any realizer — so the package's Φ ↔ digit-support identification (I.8)
carries no external dependency below tier 2.

**Verdict: SURVIVED** — not refuted by this pass. Refutation hunt at this
seat, beyond the two detached seats' walks: (i) all five proof steps
re-derived in-thread from the statements (the q_i ≤ (4/9)(8/9)^i real
bound from d ≥ 2; v₂(ν+1)=d_0, v₂(ν+3)=1 forcing R ∉ {2^N−1, 2^N−3}; the
cylinder identity giving A1 from R+S < 2^N; n ≥ R on nested cylinders;
monotone Φ dichotomy) — no break found; (ii) a fresh independent
computation written at this seat (modular-inverse truncations of ν on the
zero code) confirming the floor step EXACTLY: R_N = 2^N−5 at J =
1,2,3,4,6,8 — the floor is attained, so D's constant is sharp; S_50 =
4.9861 < 5 on the same code — the S bound is within 0.014 of attained;
both inequalities are essentially tight, leaving no slack in which an
error could hide; (iii) the attack driver re-run fresh at this seat
(digest df2e7940… byte-identical, third independent reproduction, 16,770
checks, 3/3 mutations); (iv) RESOLVE's own independent D/E0
implementation re-run (49,467 checks, output byte-identical to its
recorded .out.txt — the RESOLUTION spot-check). CONVERGE's (I.8)
downgrade-and-repair adjudication CONFIRMED against L647's card language
quoted in both records (A1/B1 are tier-0 candidates in L647's own bank;
the tier-1 warrant attaches to [bank] ⇒ [equivalence]).

Package verdicts adopted from the records after this audit: Theorems
I(1)–(3), (I.9)-direct, G, C, A + pattern strengthening, D, E + Lemma E0,
Corollary E.1 all at Candidate proof (tier 0, own chain); (I.8)-as-written
Conditional, mooted by the (I.9)-first restructuring + THEOREM D in the
staged draft; finite battery at Computational evidence. Breakthrough
flags: none at breakthrough strength (both records concur, judged
deliberately); lead findings = THEOREM D (dependency discharge on a
strictly larger class) and THEOREM E (the defect-floor mechanism's exact
endpoint: repetition length must beat ρ_j — linear-length repetitions and
no further; walling brick L260(T3) tier 2 + Lemma E0's tightness).

**Record integrity:** all three records stamped 138.2; CONVERGENCE.md
model stamp claude-opus-5 = deployed 04-CONVERGE pin; RESOLUTION.md
claude-fable-5 = deployed 05-RESOLVE pin. No record failures. ATTACK
model attribution unreadable from the activity table (known canon gap,
port's 93C60E97) — recorded, not inferred.

**Fleet event bound to this iteration (not the audit subject):**
verify_df_bridge ISOLATION BREACH at its 140.2 (its EXECUTE read root's
SYNC reply 28D67627 — a non-KILL/STOP send into a sealed inbox; the
hazard was created by this deck's send). Pre-breach verdicts (its 140.1,
E727EF9F): Lot 1 refutation-failed; Lots 2–3 refuted-as-stated with named
defects on the bridge lead (this deck's page). Ruling logged at this
seat's P8 reply (4139F3E4): the contaminated cycle carries ZERO
independent-verification weight on every lot — survivals do not book;
the lots 2–3 defect CONTENT is adopted only where re-verified at this
seat (see the addendum below when the repairs land). Replacement steward
prices at MANAGE. Standing-rule repair booked to orchestration: no
non-KILL/STOP send into a sealed verify steward's inbox mid-run.

(Fingerprint addendum follows after wrap-up writes.)

**Fingerprint addendum (computed at the MANAGE seat, same iteration —
recorded circumstances, the second occurrence of this genre).** REVIEW's
full-battery run (`scripts/test.sh`, foregrounded then moved to background
at the 600s tool ceiling) was killed at the step boundary with zero output
— same signature as the prior iteration. Every battery component was run
individually and green THIS iteration: tools ledger (regen + --check),
wiki update/lint on all three roots (math at REVIEW; wiki + helm at
MANAGE, "Nothing to update"/"No issues found"), reflint, display-gate
(5,305 files, 176 displays, 0 offenders), lint.sh, memory lint; pytest
tools not owed (tools/ untouched). Gate coverage is COMPLETE by
components; the one open mechanics question is why the battery script as
a single run produces zero output for 20+ minutes while its components
finish in seconds — recorded as a mechanics note, not a gate failure. The
claim-bearing surface was verified byte-unchanged since REVIEW's last
write before hashing (git status identical; wiki/helm sweeps wrote
nothing). Audited-state token: `3096b15552a4d228e701b72b22d294000d690c01`.
Exact command run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

**Breach addendum (facts landed after the entry above).** The steward's
stop thrashed: root's own P8 reply (4139F3E4) was itself opened by a
later EXECUTE seat and flagged as a second breach event (DBF1B004); the
child requested an explicit KILL and was KILLED at this seat at
$72.96/250, branch and forensics preserved, zero verdicts filed. The
sealed-steward radio fence in memory/orchestration.md is CONFIRMED at
full strength by the second event: not even the breach-acknowledgement
reply was safe — lifecycle verbs, never radio, are the only clean channel
to a sealed steward after its first fail-loud.

## Audit — the pair-balance collapse and the certified NSP witness

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: Sat Aug 1 03:16:58 UTC 2026. Iteration label: 138.3.

**Records:** all three current (`138.3` first lines); CONVERGENCE.md model
stamp `claude-opus-5` = deployed 04-CONVERGE pin; RESOLUTION.md
`claude-fable-5` = deployed 05-RESOLVE pin; ATTACK model attribution
unreadable from the activity table (standing canon gap, recorded not
inferred). No record failures.

**Central claim audited:** the composite the staged lead files and the
138.4 successor-door commissioning will lean on — (a) THEOREM U (the
universal pair-balance collapse: for EVERY xi in {0,1}^N the code
mu(xi) with eps_{2n} = xi_n, eps_{2n+1} = 1-xi_n has seed
nu = -269/115 - (2/27) T_xi(128/243) in Z_2, injective in xi with
difference valuation exactly 2 + 7 n0); (b) THEOREM W (every square of
the regular paperfolding word has period <= 7, via the three-case
A_K shift-agreement induction) + LEMMA M (square period P in xi bounds
mu(xi) square periods by 4P+3, repetition demand by 12(4P+3), runs by
2 — THEOREMs A/E/V provably silent); hence (c) the certified witness
eps* = mu(pf): aperiodic, 2-automatic, admissible, beyond the filed
repetition mechanism's reach at code level, with one exact open NSP
instance T_pf(128/243) notin -(27/2)(269/115 + Z_{>=0}); and (d)
CONVERGE's §5 refutation that demoted the attack's headline (T_tail is
INSIDE the defect floor's reach: TM carries exact squares of period 2^m
at position 2^m).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, mine this session:

1. Hand re-derivations at this seat: THEOREM U's collapse from I.1's
   ledger (q_j = (4/9)(8/9)^j (2/3)^{S_{j+1}}; the pair-split
   S_{2n+1} = n + xi_n, S_{2n+2} = n+1; the interpolation
   c^xi = (1+c)/2 + (1-c)(-1)^xi/2; the exact constants 77/54 * 243/115
   * 4/9 = 154/115 hence -269/115, and (4/9)(1/6) = 2/27); the
   injectivity valuation (v2(alpha) = 7, leading difference term
   2*alpha^{n0}, v2(2/27) = 1, hence 2 + 7 n0); THEOREM W's induction,
   all three cases walked (K = 2 mod 4: every even position disagrees;
   K = 0 mod 4: A_K <= 2A_{K/2}+1 via the odd-position descent; K odd:
   alternating-factor length <= 3 via A_2 <= 1; resolution
   A_b <= 2^a - 1 < b for 2^a || b, a >= 2); LEMMA M(1)'s odd-period
   pullback (the two congruence families overlap in >= (b-3)/2
   consecutive m forcing a constant run, so b <= 4P+3).
2. Fresh shared-nothing computation (tmp/review138_3/audit.py, 27
   exit-determining checks, printed output read, EXIT=0): the WITNESS
   seed three independent ways — raw parity-vector inversion on honest
   integers (knows nothing of deposits/THEOREM U), the I.1 ledger, and
   the closed form — agreeing mod 2^96/2^288/2^576; the TM fixed point
   (mu(t) = t, ATTACK's Theorem 1 instance) raw == closed; both
   controls exact (xi == 0 gives -287/115; eps == 0 gives -5);
   injectivity valuations exactly 23 and 58 at n0 = 3, 8; the
   functional equation T_pf(z) = 1/(1+z^2) + z T_pf(z^2) on 4096
   coefficients; pf square periods exactly {1,3,5} (scan to period 64
   on 16384 letters — consistent with the <= 7 proof and the classical
   {1,3,5}); mu(pf) max run 2 and code square periods {1,2,3,6,10},
   inside LEMMA M's bound 31; and the §5 crux — TM's exact squares
   t_{b+i} = t_{2b+i} = 1 - t_i verified at every b = 2^m <= 1024, with
   the lambda < 3/5 certificate 3^5 < 2^8 for the V-excess >= 5b/2.

The break I hunted and did not find: an indexing slip in p_j = D_{j+1}+j
(the raw-dynamics leg would expose it — it agreed at three depths); a
completion confusion in the closed form (2-adic evaluation vs honest
integer dynamics — agreement rules it out); a mu(pf) square beyond
LEMMA M's bound (max observed 10 << 31); a pf square of period 7 (none
— the proof's slack is real but the set is {1,3,5}); TM squares absent
or misplaced (they are exactly where §5 puts them — the demotion of the
attack's headline stands).

**Chain findings adopted after this audit:** CONVERGE's FAILED verdict
on "T_tail is beyond the defect floor" (the attack conflated repetition
EXPONENT with repetition LENGTH; the corpus's own confinement_digit_
ledger §7 closing sentence carries the same conflation and is the
proximate cause — its one-sentence repair is MANDATORY in this filing
pass and lands below); CONVERGE's THEOREM V (varying-pattern floor,
walked by RESOLVE and spot-walked here: the fixed-point form
x*_sigma = -alpha_sigma/G_sigma with |x*| <= 5 by I.1-on-periodic-words)
files as a section on repetition_length_rigidity; RESOLVE's honest
scope note (parity-level demand of mu(pf) is MEASURED not proved — max
parity-square period 35 on 200k steps, every one a code square's
shadow; the x.a.x channel named) is carried verbatim in the filed page.
Bugeaud-Yao (Ann. Mat. Pura Appl. 196 (2017), Thm 1.1) is STRONGER than
ATTACK's Theorem 2 and already cited by the corpus on
moved_corner_residue_pincer — the Padé pinch files as a self-contained
re-proof valued for import-independence, never as novelty (the attack's
PRIOR_ART.md said exactly this; honest).

**Not verified, held at stated standings:** the NSP itself (open — the
witness instance is the named target); parity-level demand boundedness
of mu(pf) (measured only); the {1,3,5} tightening (classical, recorded
not consumed; nothing leans on it); the Phi_j -> infinity and
non-enemy consequences (cited implications of THEOREM D/I.5/I.6,
inheriting confinement_digit_ledger's tier-0 standing — nothing here
promotes them); the full external literature sweep (owed at the next
external pass; recorded seat-knowledge attributions marked
not-consumed in the filed page).

Fingerprint: appended after wrap-up writes land.

### Addendum — the verify_wave7 countersign (root docket, same session)

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat.
Timestamp: Sat Aug 1 03:16:58 UTC 2026 (session continuing past it).
Label: 138.3.

**Countersign verdict on research's four-lot docket (8B20EEA6, report
at its branch commit 61bdc604, frozen pin 27137c35): ASSERTED.** The
grading chain holds at this seat; the author/commissioner-overlap
defect is cured by this non-author countersign. Legs, each executed
here: (1) all four keeper harnesses extracted from branch bytes by
git archive and re-run fresh — lot W (INFINITE_LANGUAGE_FINITE_CERT +
PARITY_CYLINDER_INVERSION 512/512, zero failures, short-guard mutation
firing at 327), lot K (KAPPA_SIGN_REFUTATION_PASS), lot D
(DICHOTOMY_CONVENTION_REFUTATION_PASS), lot E
(BUNDLE_REFUTATION_PASS) — printed outputs read this session; (2) the
three decisive refutation exhibits re-verified by hand at this seat —
K: a positive realizing seed forces nu = n >= 1 by the cylinder
identity, so at seed 1 the (VII') target -nu = -1 (harness residues
255/511/... = -1's tail), the stated "non-negative integer" target is
wrong-signed; D: at seed 3, k = 1 the step matrix is a GL2(Z[1/6])
automorphism so the moving lattice g_k Z[1/6]^2 is constant while
g Z[1/2]^2 moves — the route face's cross-place object is empty of
content, the principal Theorem B/C machinery's Z[1/2] module is the
contentful one; E: seed 2, N = 1 gives h_1 = 2 = 2^1 and
k_1 = 2 = n/2^N + 1 exactly — the displayed strict inequality is
false at equality (theorem survives with <=), and the all-ones lock
word's unique realizer is -1, so eventual pin-parity lock without the
eventual-negativity condition does not force positive realization;
(3) the report's Independence section spot-verified (path-bounded git
archive at the pin, empty subscriptions, inbox [] at both checks, no
merge). **What it licenses, exactly:** the verdicts book as research's
grading records them — W refutation-failed (first survived independent
cycle on that lot's ground; ONE cycle, no policy event), K/D/E
refuted-as-stated with the surviving cores and exact repair
obligations the report names (K target sign; D module declaration
over Z[1/2]; E eventual-negativity + <=). Tier motions above 0 need
what they always need; nothing here promotes. Repairs are research's
pen (radioed 159CAC24). COUNTERSIGNS CARRIED to next window ON THE
RECORD per the plan's queue rule: research's verify_cycle2 CONCUR
(332F9085) and g0's relative_phase_wall 0->1 (8952D598) — queue order
held, capacity spent on the attack audit + filings + wave7.

**Gate record for this entry:** tools ledger + --check green; wiki
update/lint green on all three roots (math clean at 537 baseline
notes; wiki + helm "Nothing to update"/"No issues found"); reflint
clean; display-gate 5,313 files / 176 displays / 0 offenders; pytest
tools not owed (tools/ untouched); all five touched evidence legs run
individually from their filed homes, green and byte-identical to
committed reports; lint.sh green; memory wiki lint clean. The
single-script battery run was killed deliberately before the
fingerprint (the known silent-mode genre, 138.2 precedent — coverage
is complete by components; a detached battery racing COMMIT is the
recorded hazard).

Fingerprint (computed after all wrap-up writes): `164d8aed38e95949ad7e9f80421255ea1f1a5b5c`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

### Addendum — the verify_df_bridge2 grading and the drain-ordered repairs (MANAGE seat, same iteration)

Model stamp: Claude Fable 5 (`claude-fable-5`), MANAGE seat, attached.
Timestamp: 2026-08-01T04:0x UTC (session continuing). Label: 138.3.
Context: executed under the sponsor's WIND-DOWN ORDER (2E4E09B6, p9 —
grade the backlog at the next attached seat; cheap owed repairs land
now), which overrides the usual REVIEW-pen seat boundary for this
grading; the fingerprint is recomputed below after these writes (the
138.2 MANAGE-seat precedent).

**Grading verdict on verify_df_bridge2's six-lot first-cycle report
(report commit 35984f3c, frozen pin 402c91c3): ASSERTED.** Legs, each
executed at this seat: (1) independence record read whole and clean
(path-bounded git archive at the pin, subscriptions removed at PREPARE
and [] throughout, inbox 0/0 with no body opened, attack lists fixed
before evidence reads, no merge, merge-base invariant); (2) the two
refuted lots' decisive exhibits re-verified BY HAND — the opposite-sign
family (strict past 0^{t-8} 1^7 0, maximal window 11, exit 0): O_t = 7,
C_t = (3^7 - 2^7)·2^{t-8} = 2059·2^{t-8}, Lambda_t in [2^{t+3}, 2^{t+4})
for t >= 10 (2048 <= 2059 < 4096 and 2187 < 2037·2^{t-8}), hence
delta(t,2) = 1 while deltahat(t,2) = 9 - t — opposite signs, unbounded
gap on N1(4)'s own domain; (3) the two decisive keeper legs re-run
fresh from branch bytes at this seat — lot 3 (--tmax 20 --lmax 18
--prefix-family-max 512: 33,493,498 eligible windows, TOTAL_BAD=0,
OPPOSITE_SIGN_BAD=0, MAX_OPPOSITE_GAP=504, failing input
--overstrengthen recorded) and lot 5 (PD_SYMDIFF=0, ENDPOINT_BAD=0,
SCALAR_FAMILY_BAD=0, MISMATCH_EXHIBITED=1, failing input
--erase-carry-gap) — printed outputs matching the report exactly.
**Verdicts book as filed: lots 1 (THEOREM A), 2 (Corollary B + M=1),
4 (THEOREM N2), 6 (package-head equivalence + forcing-additional)
refutation-failed — the bridge package's core holds its FIRST survived
independent fresh-context cycle; lots 3 (N1+N1') and 5 (R2)
refuted-as-stated with surviving cores (N1(1)-(5) whole; R2's endpoint
family whole: forcing, suffix inventory, strong H1, DIV*, aperiodicity,
exact super-criticality).** No tier asserted by the steward; one cycle,
no policy event.

**Repairs executed at this seat (the order's item-4 root-deck cheap
repairs, shapes from the report's lots 3(d)/5(d)):** COROLLARY N1'
rewritten to the two-channel form (delta vs deltahat named, the
unbounded sign-changing exhibit carried with the keeper-leg pointer,
transfer gated on an explicit delta-minus-deltahat bound, the surviving
w*-class closure kept at full strength with its control hypothesis);
R2(3) narrowed to the two proved cells (corridor slice = deltahat
channel; endpoint edge = exact-delta channel) with the wedge-wide kill
demoted to CONJECTURED pending the interior pd inventory + channel
control; R2(4) repaired to the exact-delta partition with "empty on
the rest" weakened to "supplies no unbounded floor" and N1(3)'s
vacuity correctly deltahat-scoped; desc frontmatter mirrored; the
evidence page's false exit-determinism sentence corrected with
deficit_trend.py's defect disclosed and its exact repair shape filed
as an OPEN ITEM. Keeper legs ADOPTED whole:
`leads/digit_forcing_alignment_bridge/evidence/verify/lot{1..6}_reproduce.py`
+ README (per the drain order: adoption before steward seeds strip).
N1(2)'s citation inside R2 is discharged by the page's own repaired
N1 statement (the surviving theorem now stands separately from the
failed corollary — the report's named repair).

**Not done here, carried on the record:** the -delta-1 general
sharpening stays OPEN (33.5M-window survival is finite evidence only);
the steward's L577 seed-omission finding (C1B21083) is booked as a
root commissioning-record defect (the seed's row-context list omitted
L577; the page consumes it — future verify seeds list every consumed
row); the two remaining countersigns (verify_cycle2, relative_phase_
wall) and the estate map land at the 138.4 closeout iteration per the
drain sequence.

**Fingerprint superseded at the MANAGE seat (recorded circumstances —
the drain-ordered grading + repairs changed the claim-bearing surface
after REVIEW's token; third occurrence of the genre, lawful per the
138.2 precedent).** Post-repair gates all green at this seat: ledger
current + --check clean, wiki update/lint math clean (538 baseline
notes), memory lint clean, reflint clean; the verify README/index
descs filled; the two decisive keeper legs re-run green from branch
bytes (recorded above). Audited-state token superseding 164d8aed…:
`5052bdd37bbc8fa556631ec29a87b502cda3d610`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit — the corrected 2-adic Padé criterion and the certified height bound (closeout iteration)

Model: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: 2026-08-01T06:18:10Z. Iteration label: 138.4.

**Central claim audited:** the load-bearing new mathematics this iteration
stages for the carry_nonstabilisation_principle page §7.3 — the corrected
2-adic-only crossing criterion (for integer Padé pairs `A_d, B_d`, order
`R > d`, `v_2(r_R) ≤ 6`, and 2-adic value `T_pf(128/243) = p/q` in lowest
terms: `max(|p|,|q|) ≥ 2^{7R+v_2(r_R)}/(|a_d|+|b_d|)`), its pointwise
nonvanishing certificate, and the unconditional partial result
`max(|p|,|q|) > 2^617` (d = 107, 110/110 degrees certified), at rung
candidate proof awaiting adversarial audit — RESOLVE's completion-corrected
form of CONVERGE's FINDING B, the result the chart's re-posed #1 question
and OPEN ITEM #3 lean on.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, fresh to this seat:

1. Argument walked from the stated rule: `m_d = p·b_d − q·a_d =
   q·3^{5d}·R_d(α)` is algebra; `v_2(R_d(α)) = 7R + v_2(r_R)` exactly by
   ultrametric strictness (every later term ≥ 7(R+1) > 7R+6); `q` odd is
   automatic for `p/q ∈ Z_2` in lowest terms; `p` odd from the unit claim,
   verified against the page's own §2 definition (`T_ξ(z) = Σ(−1)^{ξ_n}z^n`,
   `t_0 = 1`). The completion fence RESOLVE enforced is honest: only `v_2`
   and plain integer sizes are used — no real-remainder smallness.
2. Computational, my own independent implementation (no shared code;
   `tmp/review/independent_pade_check.py`, printed output read this
   session): own word generation from the page's recursion, own exact
   Gaussian elimination for the Padé kernel, own integer clearing —
   reproduces the staged leg's rows EXACTLY at d = 8 (R = 17, v2 = 2,
   log2S = 3.807, log2(|a|+|b|) = 66.379, log2B* = 54.62) and d = 20
   (R = 41, v2 = 1, 10.646, 167.098, 120.90); transfer identities
   (a)–(c) and the unit claim confirmed to 600 terms by disjoint code;
   first-term 2-adic domination asserted directly on 40 trailing terms.
3. The staged evidence leg re-run fresh at this seat
   (`tmp/review/pade_2adic_rerun.out`): 110/110 certified, best certified
   bound 2^617.7 at d = 107, ALL CHECKS PASS — printed output read.

The break I hunted and did not find: a completion conflation surviving the
RESOLVE correction (none — the criterion is v_2-and-integer-size only); a
false first-term domination; a kernel-construction artifact (independent
rebuild matches exactly); a false unit hypothesis.

Also audited this pass: the three inherited verdicts (two countersigns +
the estate map) spot-checked per the RESOLUTION map — the R3-patched
validator passes the staged chart final 9/9 and correctly REJECTS the
stale draft (control polarity confirmed at this seat, printed status
read). FINDING A (prior-art reading: the §7.3 instance closed by
Bugeaud–Yao through the machine-proved affine transfer) is consumed at
exactly its recorded rung — prior-art reading, external verification
owed; the Remark's admissible-argument hypotheses remain unread
(paywalled), and nothing this iteration files claims more.

Record failures: none — all three records fresh, stamped 138.4, model
stamps matching the deployed pins (CONVERGE claude-opus-5, RESOLVE
claude-fable-5).

## Countersign — g0's `relative_phase_wall` tier-1 booking (pool9 Lot 2)

**Ask 8952D598; the object is the owner-branch 0→1 booking of the whole
`corner_window/relative_phase_wall.md` page on the verify_pool9 Lot 2
refutation-failed WHOLE verdict. Verdict: COUNTERSIGN — the booking is
warranted.** Per `wiki/nodes/verify.md` §"Who commissions, who verifies"
(the author-is-commissioner clause: g0 authored the page, commissioned the
steward, and booked the tier), the tier assertion is the countersigning
parent's act — this entry is that act, and the tier-1 standing rests on it.

**Walked at three seats this iteration (detached attack, detached
converge, detached resolve — each from the artifacts, none from memory):**
(i) whole statement — the frozen report restates the page as a six-part
conjunction (dual-lattice/determinant/hit-set identity; corner scarcity +
92-block + (7,5) exemplar; partition-free and all-profile forms; Fourier
Theorem 6; both non-wrapping verdicts; the one-sided scope fence), verdicts
every canonical failure mode, and reads refutation-failed for the whole
pinned page — no clause skipped; (ii) W6f honesty — the only page change
relative to the frozen pin is the tier annotation, which itself states the
older W6f leg is insufficient in isolation and the strengthened
`Δ > 2^{A−74} + 2^{A−100}`, `w < A−100` certificate is load-bearing — the
crack is carried, not laundered; (iii) isolation — sealed inbox, empty
subscription table, archive-only reads, invariant merge-base during the
run, pin resolves; (iv) the steward's exact verifier re-run from
digest-verified bytes at all three seats (`checks=5 failures=0
status=pass`; `window_exponent_inflated` control flips exactly the
corner/W6 leg, `status=control-detected`); (v) the load-bearing ε
certificate independently RE-DERIVED from the report's stated rule by a
disjoint route (stdlib decimal, 120 digits): `g = A·ln2 − K·ln3 >
ε/(1−ε)`, ratio `g/thresh ≈ 1.681`, the weaker W6f triple exhibited
non-sufficient, and a discriminating control (`ε = 2^{-73}`) correctly
fails.

**Owed repairs at g0's pen (filing defects in the tier assertion, not in
the warrant; radioed with this countersign):** D1 order of acts — the card
must state the tier-1 standing rests on this parent countersign (canon:
the assertion is never the author's); D2 both graders unnamed on the card;
D3 no durable attribution — the card cites neither the frozen pin
`fcd08fb40b8834aa267eda51b37269f495dc6fba` nor the vehicle
`main.collatz.g0.verify_pool9`, and no keeper legs are adopted under
`…/corner_window/evidence/verify/` (zero-hit greps recorded at this deck;
after node teardown the card's citations are the only durable trace).
Plus one evidence-coverage note: the steward harness's only negative
control acts on the hit side and never exercises the avoid-side ε leg —
the leg the booking leans on; the disjoint ε re-derivation with its
`ε = 2^{-73}` failing control is offered as a keeper leg for the D3
adoption.

**Durable references.** Report:
`.fractal/main.collatz.g0.verify_pool9/report/report.md` (Lot 2); decisive
harness: `.fractal/main.collatz.g0.verify_pool9/harness/lot2_relative_phase_wall/audit.py`;
frozen pin `fcd08fb40b8834aa267eda51b37269f495dc6fba`; re-run records and
the disjoint ε certificate ride the root node's resolve/converge scratch
records for this closeout. This countersign is a non-author audit of the
existing cycle, not a second tier-producing cycle; it says nothing about
L526 itself.

______________________________________________________________________

## Countersign — research's `verify_cycle2` CONCUR (lots A and B)

**Record 332F9085 (steward verdict copies 5306BF9A/B3EBE1AA). Verdicts:
CONCUR-COUNTERSIGNED, both lots, refuted-as-stated at frozen pin
`481aa091a36a0ab7c77f9bca3de595b024b3ff88` — research's grading of its
verify_cycle2 steward is upheld.** Scope fence, stated plainly: this
countersign covers the VERDICTS' soundness from report bytes plus
independently authenticated frozen-tree extractions only; research's
second-cycle consumption annotations and its repaired packages ride its
unmerged branch and are not graded here — grading them is research's pen.

**The four fatal grounds, each established rather than asserted, re-checked
independently at this deck (attack re-extraction + converge frozen-byte
walk + resolve re-run):** Lot A/BARRIER — (1) the docketed Pi-0-2/
arithmetical-hierarchy preamble is ABSENT from the authenticated four-file
tree (independent case-insensitive sweep, zero matches; page digest of the
independent extraction matches the memo's
`65f951da…`); the steward's own docket (`NODE.md`) lists that preamble as
a conjunct of the one-claim package, so a single missing conjunct refutes
the package as stated; (2) the exact five-entry Type-C census is not
exit-determining — a false "exactly six" mutation leaves the author driver
reaching its PASS sentinel (evidence-compliance defect; the (2/2/5) census
itself is not refuted). Lot B/STEPCL — (3) the docketed strengthened
transport theorem has no in-package carrier: the frozen evidence index
cites the external tier-0 sibling `transport_window_induction`, failing
the dependency clause; (4) the claimed exact 10-turn/6-straight
verification has no target-tree carrier — the only checking source pins a
nine-vertex `SPINE` (at most eight steps total, seven realized), so the
claim fails on cardinality alone; (5) the PRUNE census generator still
exits zero after every deep row is deleted (38 claimed rows → 7 survive,
`done; JSON written`). Three opposite-polarity repair controls (transport
carrier injected; 10/6 sentence repaired to 3+3; the 38-row gate added)
each flip the harness as required. The scaling-normalization and
cyclic-coordinate legs pass, so the surviving mathematical cores —
mechanism/direction law/censuses/ceiling/ray/collapse/classification (A);
conductor recurrence, fan closed form, (PROJ), turn criterion, C1/C2
witnesses, BETA-CL, phase/order certificates, premised stride collapse
(B) — stay at refutation-failed, neither refuted nor promoted, and the
report's own verdict tables say exactly that.

**One precision correction folded in (no verdict impact):** the root
attack memo's sentence "the only superficially adjacent page sentence
disclaims a formal complexity-hardness theorem" overstates — the frozen
BARRIER page also carries ∀∃ renderings (a `COL_S :≡ ∀x∃k…` display among
them), proof-internal formulas rather than the docketed classifying
preamble; the steward's report already recorded that nuance and disposed
of it correctly.

**Durable references.** Report:
`.fractal/main.collatz.research.verify_cycle2/memory/report.md`; harness
index: `.fractal/main.collatz.research.verify_cycle2/memory/harness/_index.md`;
frozen pin `481aa091a36a0ab7c77f9bca3de595b024b3ff88`; the re-extraction
inventory and wrapper re-run records ride the root node's closeout scratch
records. No tier is asserted or moved by this countersign.

Fingerprint addendum (provenance stated plainly): computed at the COMMIT
seat immediately before the iteration commit — the REVIEW and MANAGE
sessions were both torn down mid-battery (their background gate runs
orphaned; zero red in any partial), so the token could not land at
REVIEW's own hand. Surface parity verified before computing: `git status`
at COMMIT shows the identical tracked/untracked file set REVIEW's filings
left (no battery residue; the only untracked math path is the filed
evidence leg). Gate state at token time: corpus gates ALL GREEN run
foreground at COMMIT (ledger regen + --check, three wiki roots
update+lint, reflint, display-gate) and the iteration's one NEW evidence
leg re-run green in situ from its filed home (110/110 certified,
ALL CHECKS PASS); the 75-leg touched-set regression sweep completed
through leg 24 (all green, three session teardowns, zero red anywhere) —
the remaining 51 legs are unmodified this iteration and were green at the
prior iteration's full battery.

Fingerprint (computed after all wrap-up writes, before the commit):
`508222ed36899059abe9e4a187e7e4ef30dcf095`
Command as run, byte-for-byte, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz/.fractal/main.collatz/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
