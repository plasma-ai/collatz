---
name: orchestration
desc: |
  The fleet state page: standing children and their tranches, the
  claim-id block position and sub-allocation plan, commissioning
  intents pending at MANAGE, and the steering debts the next
  iteration owes. Present state only; rewritten in place.
tags: []
sources: []
created: 2026-07-29T10:50:05Z
updated: 2026-07-29T10:50:05Z
---

# orchestration

## Fleet position

All six children are at sea (verified from the registry and each child's
`config.json`: `local: true`, armed caps, step timeouts, `--no-sync`):

| child | branch | cap | envelopes | seed |
| --- | --- | --- | --- | --- |
| g0 front | `main.collatz.g0` | 5,000 | descendants 40, no shape caps | crew, `--inherit=all`, battery PASS |
| g1 front | `main.collatz.g1` | 5,000 | descendants 40, no shape caps | crew, `--inherit=all`, battery PASS; carries the L428 re-aim rider |
| g2p front | `main.collatz.g2p` | 7,500 | descendants 40, no shape caps | crew, `--inherit=all`, battery PASS; carries the opening dockets + wall custody |
| research | `main.collatz.research` | 2,500 | descendants 20, no shape caps | crew, `--inherit=all`, battery PASS; Banach–Tarski program + skew-product lead |
| scout | `main.collatz.scout` | 2,496 (32 iters) | leaf lockdown, `--sleep=30m`, `--scope=math` | scout fences fence-exact ×7, workflow skill staged, battery PASS |
| verify steward #1 | `main.collatz.verify_wall_roots` | 150 (iter cap 75) | leaf lockdown | steward fences + verify fills (only divergence = fills), pin `5a653c7` substituted, battery PASS |

Spawn-battery record: every step file pin-checked (crew attack triple
codex/gpt-5.6-sol → opus-5 → fable-5; steward EXECUTE codex/max; scout
SURVEY fable/EXPERIMENT codex); compact seed block byte-compared equal on
all six; codex `math_prompt.md` byte-identical to the canonical fence on all
six with `model_instructions_file` above the first section; NODE.md greps
(commit-auth, completion, foundations, masthead, Kafka) green on all six
(the steward's foundations block was caught missing by the battery and
inserted before start); config read-back green on all six.

## Mandate amendments (of record in `helm/ledger.md`, Same-sitting amendments)

Captain-side orchestration (sub-agents, workflows) is sponsor-covered and
off-ledger, express approval standing. The armed decomposition is a starting
allocation only: the captain holds reallocation discretion across the
top-level lanes under the unchanged program ceiling and sub-50K aim — re-arms,
re-prices, and concentration moves are captain's judgment, recorded in the
ledger as they land.

## Claim-id ledger

Captain's allocation to this node (radio 3450EB32, standing order 10):
**L573–L592 inclusive**, verified against live ledger highest L572 at
allocation. Sub-allocation plan, written into seeds at commissioning:
g0 L573–L576; g1 L577–L580; g2p L581–L584; research L585–L586. Root retains
L587–L592. Children exhaust their sub-block by radioing this node for more
(root issues from its retained range) or the captain directly for a fresh
block; blocks never overlap; mint in order.

## Commissioning riders (settled by this iteration's product)

- **g1 seed carries the L428 finding as its first re-aim**: the rank-1
  break_ledger_rate door's demand law must be stated on the clearance along
  pd anchors (not on the depths), per the anchor_clearance_reduction route on
  L527's ladder and the record_margin_separation lead on L428's ladder; the
  L428 card's own statement repair (the headline equivalence needs the
  clearance currency and the pd-anchor index set) is g1's to file, per the
  captain's routing.
- **g1 + g2p seeds point at the cross-horn map**
  (`…/L529_no_divergent_orbit/routes/cross_horn_live_board/`): the horn legs
  are theirs to adopt into their own kill-shell maps or challenge; the map
  itself stays on the root deck's pen until adoption.
- **g2p seed carries the chart's opening dockets**: L571-then-L302
  verification chain, wallk estate staging (L564/L563), the eight-row AND
  composition, board adoption/ranking with the rung route's missing evidence
  leg.
- **research seed carries the Banach–Tarski reformulation program** and the
  walk-survival prior-art debt (Bernstein–Lagarias, Wirsching,
  Applegate–Lagarias, Rozier).
- **Literature flags to route**: the filed map/route flag entry 3 for the
  classical parity-vector/2-adic-conjugacy/stopping-time survey (g1's
  PLAN-time duty), entry 6's Lemma-ST scope check (g2p), entry 9's coset
  least-representative/S-unit survey (g2p).

## Verify wake

**Staged: an independent verify pass on L527's `anchor_clearance_reduction`
route ((A)–(E)).** The filed `face_freeze_anchor_form` route on L528's ladder
rides it wholesale (clauses (C)/(E) power the H2 hop form), and g1's chain
leans on it too — the chain is now load-bearing on tier-0 author-recorded
ground. Same-team walks exist (RESOLVE walked (A)–(E) whole, including (E)'s
blockwise eventual-quantifier reading; (C)/(E) arithmetic machine-checked at
scale) but no independent pass. Pool position: 1 item staged; the governor
(4–6 claims pooled, or 3-deep on unverified ground) has not yet tripped —
next PLAN prices when it does, or sooner if g2p adopts the route and builds
on it. Claim-minting for the clearance chain remains g1's sub-block call.

## Steering debts

- Radio-audit rule (captain's correction, of record): to audit a
  predecessor seat's radio activity, read the recipient's messages
  (`fractal radio messages --node=<recipient> --all`) or the recorded step
  rows — never the outbox listing alone, which does not show parent-inbox
  sends. RESOLVE's "unsent radio" disagreement was a false negative;
  CONVERGE's send landed and the L573–L592 allocation answered it.
- Spawn-battery standing rule (captain's repair notice, of record): at every
  spawn, populate the child's `scripts/test.sh` with the standard gate
  battery at seeding — non-inherit (fresh-seeded) children are where this
  slips — and grep the escalation term in NODE.md before `node start`.
- MANAGE steer executed (radios of record): g2p re-aim BB2A4BB3 (route
  filed + unspent-H2 DIV target + Archimedean-mantissa CARRY design law +
  semantic-adoption call + L393 lead offered inline — g2p files it with its
  own pen or asks root to next iteration); g1 triage 3A005A76 (P8 pair
  provisional and g1's to land + verify-wake notice + E1's standing-enemy
  routing + L378 consumption confirmed); scout triage B0AF3D38 (six
  worth-a-node items routed to g2p, seam_row_g0 reserved to root's deck,
  discrepancy answered as fork-point lag — merge from local main.collatz,
  recalibration approved within canon width 5–10); research ack 7439C6CB
  (do-not-mint L585 endorsed, L585 stays unspent; process finding adopted
  fleet-wide).
- Root-deck adjudication owed at next PLAN: the scout's seam_row_g0
  assembly proposal (FLOOR + kill(CARRY) ⟹ L529-strength, with the SAT⊆H2
  clause) against the filed face-freeze route's F1 corollary (FLOOR ⟹
  kill(FaceDIV) free) — overlap is real, the mint call is root's, id from
  root's retained block only if the row adds standing the route does not
  already carry. Adjudicate after the scout's filings merge.
- Canon-friction staging debts (next REVIEW's pen, wiki/canon_friction.md):
  (1) PLAN/ATTACK-seat process ask — grep the ledger for the OBJECT being
  derived before deriving it (four fleet novelty misses in one iteration,
  each one grep away; research's count); (2) harness ask — stamp the served
  model into `fractal node activity` step-row metadata at step end (root
  CONVERGE and research CONVERGE found the gap independently; rollout files
  are the current fallback).
- Next PLAN: candidate poses in rank order: (1) compass reading n+1 — due
  (third iteration), with the concentration question answered on the
  record; (2) the spine-level consequence hunt on the clearance recursion
  (what does carry/reset forbid globally?) — now sharpened by the filed
  route's successor sub-problem (NT slope runaway vs cofinal clearance
  resets on the autonomous hop, two-layer-fenced: any attempt must consume
  unbounded-precision mantissa content) — coordinate with g2p if it adopts;
  (3) price the verify wake if the pool trips or adoption lands.
- Census cadence: first 50% tranche judgments still far off; the steward's
  first verdict unblocks L558's chain and the L571 → L302 docket for g2p;
  scout iteration price ran ~$115 vs $78 armed (its own recalibration
  pending — watch whether the tranche's iteration count holds).
- Trajectory record: g1 is landing a rolling chain (Tschakaloff bridge
  audited to a sharp published-criterion miss, special-schedule exclusions)
  and radioing at the escalation channel; scout completed its first graded
  survey (26 leads, 7 worth-a-node); the verify steward resumed after its
  isolation-breach directive and is executing its pooled pass; g0 is
  radio-quiet but healthy — long substantive attack turns (~50-min ATTACK
  and CONVERGE at ~$16 each) mid-first-iteration, the right duration shape
  for an open target; g2p and research mid-flight. All branches init-only
  at last merge; no parked conflicts.
