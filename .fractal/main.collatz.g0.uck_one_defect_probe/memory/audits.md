---
name: audits
desc: |
  REVIEW audit ledger: one entry per iteration — the central claim, the
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP), the concrete reason,
  and the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-30T04:28:24Z
updated: 2026-07-30T04:28:24Z
---

# audits

***

## 33.1

Model stamp: Claude Fable 5 (`claude-fable-5`) — this REVIEW session's own
session identity. Timestamp: 2026-07-30T04:27:45Z. Iteration label: `33.1`.

**Central claim audited.** The staged skeleton package of the
one_defect_uck_rung probe: (a) the `K <= 60`, `Delta > 0` one-defect census
(32,049,847 tuples / 349,923,254 configurations) has ZERO integral fixed
points of either sign and ZERO battery residuals, held-out `51..60` pass;
(b) S2 — the m-free size-step regime inequality at `D(C) > 0` — and S3 —
the negative-conductor m-bound at `D(C) < 0` — are proved (elementary) and
machine-sound with zero unsound certifications on the `K <= 40` census
(5,705,210 tuples); (c) the `K <= 60` exclusion itself is published ground
(`m <= K` forcing + Hercher's Theorem 23, read from source) and is fenced
off the mint list.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason (what this pass actually did).** I hunted the break in the least
independently verified staged piece, S3/R1 (RESOLVE's own lemma, seen by no
other seat): re-derived its proof myself from scratch (`Delta > 0` at
`j = m-1` IS the membership condition in `M`'s defining set; `D(C) < 0`
makes `q = 3^k/2^{k+h} > 1`, so membership fails for large `j` — finiteness
— and at `j = m-1 >= 1` forces `2^{k'+h'}/3^{k'} > 1`, i.e. `D(C') > 0`;
no gap found), then re-ran its exact check fresh from a digest-matched copy
(sha256 `86348807...0494`), printed here:
`PARTITION tuples=5705210 DC_positive=5379526 DC_negative=325684`,
`LEMMA m_bound_violations=0 DCprime_positivity_violations=0
tight_at_M=39048`, `RESULT SOUND` — identical to RESOLUTION.md's record.
Also re-ran the staged evidence probe `evidence/main.py` fresh (digest
`ee509c43...9382`): exit 0, all nine PASS lines, COUNTS line byte-identical
to both promote READMEs. This doubles as the mandatory RESOLUTION.md
spot-check (R1 is RESOLUTION's own verdicted claim; its computation re-run,
its argument walked). Beneath this sits the inherited chain, stamps and
digests verified: CONVERGE's independent implementation (K <= 22 full
re-scan, census recount 32,049,847/349,923,254 exact), bit-identical
re-runs of the attack's drivers, RESOLVE's independent algebra walk of
S1/S2 and the Hercher citation verified from the arXiv v3 text.

**Record intake.** All three records valid: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md each first-line `33.1`; CONVERGENCE.md model stamp
`claude-opus-5` == steps/04 pin; RESOLUTION.md model stamp
`claude-fable-5` == steps/05 pin. No record failures.

**Fingerprint addendum (33.1, computed after all REVIEW writes).**
Token: `46f545b05f35d66ef96720b19d4c2517ac8f7652`. Exact command run (from
the worktree root; `NODE_DIR` was set to
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.uck_one_defect_probe/.fractal/main.collatz.g0.uck_one_defect_probe`):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.uck_one_defect_probe/.fractal/main.collatz.g0.uck_one_defect_probe/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.uck_one_defect_probe/.fractal/main.collatz.g0.uck_one_defect_probe/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
