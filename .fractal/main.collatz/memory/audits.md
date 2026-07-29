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
