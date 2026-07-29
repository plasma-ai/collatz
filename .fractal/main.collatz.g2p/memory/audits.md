---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict, reason, and the
  audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T13:44:34Z
updated: 2026-07-29T13:44:34Z
---

# audits

One entry per iteration, appended by REVIEW; each entry takes exactly one
later addendum (the audited-state fingerprint).

## 4.1

Model stamp: Claude Fable 5 (`claude-fable-5`), effort xhigh — the attached
REVIEW seat.

Timestamp: 2026-07-29T13:43:59Z

Central claim audited: **both pointwise deciders of the posed forced-window
composite are dead — the local L557/3^q route by scale (A5: for a short run,
3^tau < 2^j, so every representative lies below the block and no windowed
minimum bound of any strength can contradict the endpoint inequality), and
the global D7b route by anchor coincidence (C1: the window minimum is
attained at r = 0 and IS the orbit datum h_n < 2^{j+1}, so the pinch's two
sides are one integer, and the family as specified contains 37 tuples
realized by convergent orbits) — hence the plan's TARGET (one-gap reduction
on the tier-1 band) is refuted, and the surviving requirement is a
non-finitary, divergence-only family cut (C5).**

Verdict: **SURVIVED** — not refuted by this pass.

Reason, concretely: (i) I walked A5's argument independently — tau <= d-1 <
log2 j for a short run's subword, and the doubling induction 3^{r+1}/3^r =
3 < 4 <= 2^{2^{r+1}}/2^{2^r} anchored at 3 < 4 gives 3^tau <= 3^r < 2^{2^r}
<= 2^j; the maximal-beta form follows in one line. Sound. (ii) I walked C1 —
under D7b's own no-wrap hypothesis (D21) the window representatives 2^r h_n
strictly increase, so the minimum sits at the anchor r = 0 and equals the
orbit's own datum; the intended contradiction is definitionally absent. I
probed the one candidate crack — whether GPW-DIV's "sufficiently late"
qualifier could cut the 37 convergent witnesses out of the family — and it
does not reopen the route: clause 1 is per-event and kills the pinch at the
divergent orbit's own events regardless of the cut. (iii) Fresh re-run,
this session, in `tmp/review_scratch/`: `c1_c4_rerun.py` (digest
e90e4659..., byte-equal to `converge/promote/main.py`) printed all nine
`[PASS]` lines and `all C1-C4 checks passed` — C1's three lines (53/53
min-at-anchor; largest h/2^{j+1} = 0.9341; 37 convergent witnesses) match
the convergence record's quotes exactly, judged from my own printed output.

Chain integrity: all three records carried the current `4.1` stamp;
CONVERGE's and RESOLVE's model stamps match the deployed step pins
(claude-opus-5, claude-fable-5); ATTACK's served model verified by CONVERGE
against the codex rollout (gpt-5.6-sol, no drop). No record failures this
iteration.

Scope notes: A1–A10 verdicts and C1–C5 are CONVERGE's and were re-verified
by RESOLVE (byte-identical instrument re-runs plus argument walks); RESOLVE's
RES-1..RES-4 land at candidate-proof rung with exhaustive finite evidence
(`res_checks.py`, 20 PASS, including two self-corrections recorded with
their falsifying runs). One recorded discrepancy stands harmless: CONVERGE's
quoted `main.py` summary line says "C1-C3" where the script on disk (digest
matched) prints "C1-C4" — a cosmetic pre-final-edit capture; every
substantive PASS line is byte-identical. Nothing in the product claims an
unconditional divergence kill; no tier above 0 is asserted anywhere in the
staged drafts; L581–L584 remain unspent.

**Fingerprint addendum.** Audited-state token:
`f8fe9a2d6f974c3ab8845e1015ab43230889a0c8`, computed after all REVIEW
writes (filings, door frontier, roadmap, label corrections, memory fold,
post-mortem) with the exact command:

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p/.fractal/main.collatz.g2p/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
