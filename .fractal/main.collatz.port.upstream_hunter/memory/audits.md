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

## 127.2

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity. Timestamp: Sat Aug 1 00:15:02 UTC 2026.

**Central claim:** the merged staged estate at
`NODE/tmp/resolve/merged/anchor_coordinate_sufficiency/` carries the
family-2 candidate K_anchor = K_A ∧ K_C with a certificate chain at the
candidate-proof rung — CERT-D (K_A ⇒ kill L527 ∧ kill L528 via Lemmas
F/B1 riding L325/L683/L647-MASTER tier 1), CERT-E (K_C ⇒ kill L526
riding L260 tier 2), pillar conclusion through L315 tier 2 — UPGRADED to
an author-recorded equivalence by §10 (Lemmas G/H/I: bounded anchor
forces a positive divergent realizer; K_C ⟺ L526; L527 ∧ L528 exhaust
divergence), with green merged evidence (10 checks, 23 planted mutations
fail-closed); beside it the k2_stratum graft estate (pure insertion,
18-mutation battery) closing the standing thread.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Reasons, concrete: (a) I hand-walked the load-bearing steps from the
page text alone: the exact one-step identities (F4) and their telescoped
(F2); B1's no-wrap window (2^{N_j} > (n+1)P_∞ forces 0 < x_{r_j} <
3^{D_j}, so the anchor IS the least representative) and the exact
display Φ_j = (n+1)P_j − R_j^{-1}; Lemma G's split (10.1)/(10.2), the
class-coincidence seed argument, the nonpositive-invariance floor
ν_j ≥ 1 with Γ_1 ≥ 1/3, the increment identity (10.4), and the
pigeonhole on nested cylinders; CERT-E and Lemma H's converse — all
reproduce. (b) I verified Lemma I symbol-by-symbol against the LIVE
L527/L528 rows (read this step): the forbidden properties are exact
quantifier negations (¬P = Q), so P ∨ Q is a tautology; both rows'
"no divergent positive T-orbit has…" shape licenses CERT-D's vacuous
kill; L529's row fixes divergence as T^k → ∞ exactly as R6 cites.
(c) Fresh byte-copy re-run of the merged battery in my scratch
(`NODE/tmp/review/rerun/`, main.py digest 65890984…f527 matching the
filing manifest): printed output read — 10 PASS check lines, 23
`PASS mutation … died` lines, `PASS mutation_audit`, results.json
BYTE-IDENTICAL to the staged output. (d) Merge provenance audited:
diff of the merged page vs ATTACK's staged page is exactly the declared
repair set (R1/R2/R3/R6 + frontmatter/status reconciliation) plus the
§10 append — RESOLVE's "pure additions" phrasing is loose (4 lines
replaced) but every replacement is declared; no silent alteration.
(e) RESOLUTION spot-check: k2 graft placement re-diffed against the
CURRENT pen — pure insertion (0 deleted lines; hunks 603a/604a), and
evidence/_index.md changes exactly the two declared lines (p≤22→p≤24,
thirteen→eighteen).

Record stamps established before belief: SUMMARY.md / CONVERGENCE.md /
RESOLUTION.md all carry `127.2` line 1; CONVERGE model stamp
`claude-opus-5` matches the 04-CONVERGE pin; RESOLVE model stamp
`claude-fable-5` matches the 05-RESOLVE pin. RESOLUTION verdicts: FILE
on both legs; my audit concurs. The iteration's lead finding (CONVERGE's
equivalence, RESOLVE-verified with seam R6 closed) carries at exactly
its recorded value: a sharpening of the lane's own tier-1 machinery
(L647 mechanism (a) credited as prior art on the page), not a new-kind
result. Plan-level correction confirmed: the 127.2 plan's bar-4
weakening-loop line is refuted — §10 proves no strict weakening in that
shape retains sufficiency.

**Addendum — audited-state fingerprint.** Token `b3262d42a04b9bd2d63f778900d402e6f925a9f3`,
computed after both filings (manifest hash-verified pre- and post-copy),
the generated-view regeneration (`tools ledger` no-op; `wiki update
--path math` added the new lead's index link row and normalized the new
page's `updated:` stamp and evidence link-row desc — verified pure
generated-view normalization by diff against the merged source), the
in-place green proofs (anchor: 10 checks + 23 mutations PASS,
results.json byte-identical; k2: 5 checks + 18 mutations PASS, exit 0,
results.json byte-identical to filed output), gates (ledger --check,
reflint, wiki lint math/memory all exit 0), the memory fold, and the
post-mortem were on disk. Exact command run, from the worktree root
(`cd "$(git rev-parse --show-toplevel)"`), with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.upstream_hunter/.fractal/main.collatz.port.upstream_hunter/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the full node gate battery (77 touched legs vs the
main merge-base) was launched this step and STOPPED at 25/77 legs with
zero failures (only expected `[ok ] control` probe deaths) to avoid a
detached writer racing COMMIT's staging; both legs THIS iteration filed
were instead re-run to green in place directly (the claim-bearing
checks). Evidence outputs are deterministic and byte-stable, so the
partial battery moved no tracked file — `git status` re-verified stable
at exactly the filing surface before the token was computed.
