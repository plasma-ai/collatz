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

Nothing staged for the tier channel yet. The anchor-clearance chain
(clearance theorem + Theorems A–E) is three-passes-surviving but same-node
throughout — tier 0, ladder-resident, no claim minted. It becomes a
claim-minting candidate (g1's sub-block) the moment g1's chain goes
load-bearing on it; the pooled verify docket prices then, per the verify-wake
governor (4–6 claims or 3-deep on unverified ground).

## Steering debts

- Radio-audit rule (captain's correction, of record): to audit a
  predecessor seat's radio activity, read the recipient's messages
  (`fractal radio messages --node=<recipient> --all`) or the recorded step
  rows — never the outbox listing alone, which does not show parent-inbox
  sends. RESOLVE's "unsent radio" disagreement was a false negative;
  CONVERGE's send landed and the L573–L592 allocation answered it.
- Next PLAN: the standing-thread default is the spine — candidate poses in
  rank order: (1) the entry-10 face theorem's statement work (freeze the two
  face predicates — the widest G2′ seam, spine-altitude statement design;
  coordinate with g2p to avoid double-spend now that it stands); (2) push
  the clearance recursion for a structural consequence at the spine level
  (what does carry/reset forbid globally?); (3) compass reading n+1 falls
  due at iteration 3 or the first re-arm.
- Census cadence: all six fresh — first 50% tranche judgments are far off;
  watch the scout's first survey (a fan-out returning in milliseconds with
  zero agents is an args failure) and the steward's first verdict (unblocks
  L558's chain and the L571 → L302 docket for g2p).
