---
name: audits
desc: |
  The attached-audit ledger: one entry per iteration verdict on the
  detached EXECUTE seat's central product, with correction extensions
  and the audited-state fingerprint.
created: 2026-07-31T01:50:52Z
updated: 2026-07-31T01:50:52Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T01:50:04Z — 77.1

**Central product:** the lot 1 (L619 second cycle) verdict-bearing section of
`report/report.md` plus the preserved harness (`harness/extract.sh`,
`harness/lot1_l619/`).

**Verdict: REFUTED** — narrowly, on two overstated harness-coverage labels in
the report; the lot 1 verdict itself and every load-bearing leg survived
re-execution and are untouched.

1. Report §Lot 1 (b), closing commentary: "the minted budget and mod-4
   clauses have discriminating legs and independent controls." Overstated for
   the mod-4 clause: its discriminating leg is the AUTHOR's row (f) (the
   `(3x+1) % 4 == 0` conjunct fails on any non-1-mod-4 residue class),
   exercised via the rerun, plus the verifier's prose re-derivation in (c)(3).
   No independent verifier leg and none of the seven planted controls targets
   the mod-4 clause. "Independent controls" is unsupported as applied to it.
2. Report §Lot 1 Harness and legs: "five independent attack-leg rows."
   Overcount: `scope_inventory` is a fence-documentation row (it checks fixed
   constants against the stated bound 2 <= k <= 122; its only failing input is
   its own mutated probe k=123), not an attack on the claim. Four rows are
   attack legs. The harness's own summary string `5/5 independent attack legs
   passed` (audit.py) shares the overcount — harness text is work, not label,
   so its repair is named for the next PLAN, not edited here.

**What survived my re-execution (all fresh, from
`tmp/audit/lot1_run_audit.out` and `tmp/audit/lot1_controls_audit.out`):**

- The load-bearing witness reproduced by my own read of the committed bytes at
  the pin: frozen `evidence/main.py:147` sets `last_odd` to the maximum odd
  index below k, then searches for an odd index strictly after it — identically
  empty; the advertised landing-time row cannot fail. Fresh probe: 0 firings
  among 393,233 exhaustive word-prefix inputs through length 14.
- Adjudicating run exit 0 with every report count matched exactly: author
  16/16 with byte-identical regenerated `result.json`; 1,386 fibres / 42,987
  orderings / 1,386 unique odds-first minima; 400 fresh exponent pairs; 70,777
  rotations including the nonminimum even element 2; 189 near-boundary pairs +
  4,096 fresh prefix states.
- Controls run exit 0, 7/7 fired, including author K+1 -> 14/16 and the
  D-for-D+1 witness `(b,f)=(4732072587778593411131,46)` as reported.
- Extraction integrity: `tmp/frozen/.../evidence/main.py` SHA-256 equals the
  `git show` bytes at pin `95fc8d11`; `.frozen-pin` correct.
- (e) re-checked live at parent tip `019f0313` (= the report's filing tip,
  unmoved): L2 proved/tier 2; L230, L370, L371 proved/tier 1; zero `stale`
  tokens on those four rows; L588 open, consumed only in fenced Part II —
  matching the frozen card's `depends_on` exactly.
- Restatement fidelity (a) checked against the frozen card: the element-form
  clause 1 matches the card's "moreover, none is an ELEMENT" strengthening;
  clause 2 and the fences match; the card's evidence page consumes all 16
  driver rows ("exits 0 iff all 16 pass"), so the vacuous row sits on the
  pinned surface — the narrow refuted-as-stated verdict word is correctly
  applied and does not overclaim.

**Repair shapes for the next PLAN (work, not labels — not edited here):**
harness `audit.py` summary string overcounts attack legs (5/5 -> 4 attack +
1 fence-documentation row); optionally add an independent mod-4 leg or planted
control if lot-1 harness completeness is wanted before the pooled report
files.

**Correction extension (2026-07-31T01:52Z):** both overstated labels are
corrected in `report/report.md` — §Lot 1 (b)'s coverage sentence now states
the budget clause's independent legs/controls and the mod-4 clause's actual
coverage (author row (f) via rerun + re-derivation (c)(3), no independent
verifier leg or control); §Harness and legs now counts four attack-leg rows
plus the `scope_inventory` fence-documentation row and names the harness
summary line's overcount. The lot 1 verdict line (`refuted-as-stated`, the
evidence-gating witness) stands as filed. No other surface touched.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the tracked project diff and untracked project files
outside memory and the node tree are both empty: the corpus surface is
untouched, as the verify fence requires). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool7/.fractal/main.collatz.g0.verify_corner_pool7`.
