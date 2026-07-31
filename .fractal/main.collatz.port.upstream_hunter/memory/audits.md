---
name: audits
desc: REVIEW's audit ledger — one entry per iteration; central claim, verdict, reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-31T21:58:30Z
updated: 2026-07-31T21:58:30Z
---

# audits

## 127.1

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Fri Jul 31 21:58:30 UTC 2026.

**Central claim:** the integrated integrality-floor lead (staged at
`NODE/tmp/attack/integrated/integrality_floor_sufficiency/`) carries a
certificate-carried conditional chain K^s ⇒ K ⇒ Collatz at the
candidate-proof rung — CERT-A (K0 ⇒ kill L526, riding L260 tier 2),
CERT-B (K1 ⇒ kill L527 ∧ kill L528, self-contained cylinder lemmas),
CERT-C (K^s ⇒ K, forward rotation identity), pillar conclusion through
L315 tier 2 — with green unified evidence (five blocks, 13 planted
mutations all dying) and honest floor language (15/37 recorded as an
attained upper bound only, 2/5 the staged floor).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete: (a) I re-derived the rotation identity (12) by hand in
both letter cases (1100→1001: 2·11 = 3·5+7; 0011→0110: 20 = 2·10) and
walked CERT-A/B/C's every step against the live ledger rows (L260, L315
re-read this step, both proved tier 2); (b) I hand-walked the 001101
residue cycle (18→9→23→16→24→12→18, spread 15, KH1 margin 1, KH1♯ margin
0) confirming the 15/37 upper-bound datum; (c) my own independent script
(`NODE/tmp/review/my_independent_check.py`, written from the page's
definitions, no inherited code) passed on all words p ≤ 14: rotation
identity everywhere, Δ|c_w exactly on trivial words, KH1 with min margin
1 at (4,2,7,0011), twin cycles' zero residues with carries 1/5/2363 and
realizers reproduced — exit 0, printed output read; (d) fresh re-run of
the byte-identical unified battery in my scratch
(`NODE/tmp/review/rerun/`, digests ce304bca…cafc49 / 8bfd69f3…c29b9f
matching the integrated originals): exit 0, PASS on all five blocks and
all 13 mutation deaths, printed output read in full.

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.1` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin. RESOLUTION.md's verdict:
FILE (spot-checked — see V1/V7 there; my audit concurs). CONVERGE Claim
10 DOWNGRADED (delta-record completeness) — confirmed by RESOLVE V7.3,
missing fourth patch staged at `NODE/tmp/resolve/repairs/`; not a filing
gate. §8b (k2_stratum) DEFERRED to next iteration per RESOLUTION.md.

**Addendum — audited-state fingerprint.** Token `78211a05490027bc9a449e5f44773398e5b9ac2c`,
computed after the filing, label corrections (none needed), memory fold,
and post-mortem were on disk. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the generated-view normalization of the filed pages
(path-style H1s, generator link rows, `updated:` stamps) is part of the
hashed surface and matches the corpus convention verified against three
neighboring leads; the node gate battery (`scripts/test.sh`) re-runs
evidence legs whose outputs are deterministic and byte-stable, so its
completion does not move this token.
