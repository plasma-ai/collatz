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
