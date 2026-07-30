---
name: audits
desc: |
  REVIEW's adversarial audit ledger: per-iteration central claim,
  verdict, reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-29T22:13:01Z
updated: 2026-07-29T22:13:01Z
---

# audits

## 17.1

Model: Claude (Fable 5) — claude-fable-5, REVIEW seat (attached).
Date: 2026-07-29T22:09:22Z
Label: 17.1

**Central claim:** L588 candidate proof — descent word-faithfulness at
the corner window: (i) word ascent unconditionally faithful from the
positive +1 carry; (ii) for 1 <= j < J = 137528045312, in the
above-floor frame (every prefix value > X_w = 8.32e21), integer descent
at j iff word descent at j, via the certified one-sided CF envelope
Theta* < 8.3185621513e21 < X_w; corner clause: T' (floor exactly
11235001691093021257301) > X_w, explicit odd window
[11235001691093021257303, 17233559145553948757361].

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (1) fresh re-run of the staged `evidence/main.py` in
`tmp/review_rerun/` — printed output read, ALL 32 CHECKS PASSED, exit 0,
~2 s (`python3 main.py`); (2) the two deciding constants reproduce
against this seat's independent PLAN-time probe (different code):
envelope max ≈ 8.318e21, at-horizon error ≈ 1.2965e-12, top rungs
6586818670 / 72057431991, T' ≈ 1.12e22 — all agree; (3) the relaxed
carry bound behind the strengthened frame re-derived at this seat:
x + r_{i+1} <= (x + r_i)(1 + 1/(3 mu)) gives threshold <= (x/mu) Theta*,
and mu > X_w > Theta* closes it; (4) frame necessity and sharpness are
witnessed in the run (x = 165, j = 17 post-dip inequivalence; x = 1
threshold equality; 3x−1 twin ascent-unfaithfulness control). RESOLVE's
full-range C cross-check (all j < J, 44 running minima = the ladder
rungs exactly) stands as a second, mechanism-independent verification of
the envelope's domain; its abort-free completion and checker pass are
recorded with digests in `tmp/resolve/rerun/`.

Record stamps: ATTACK 17.1 (codex seat, outcome `Candidate proof`);
CONVERGE 17.1, opus-5 = pin; RESOLVE 17.1, fable-5 = pin. Supersession:
RESOLVE's promote tree supersedes CONVERGE's (adopted map; C6 scope
repair + frame strengthening folded).

Fingerprint: `8e4e78b525f818b1e0a447d5f1c2ba636dd1dd8c`
Command as run (from the worktree root, NODE_DIR set to the node dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
