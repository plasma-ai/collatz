---
name: audits
desc: The audit ledger - one entry per iteration verdict on the central product.
tags: []
sources: []
created: 2026-07-31T10:00:08Z
updated: 2026-07-31T10:00:08Z
---

# audits

## Claude (Fable 5) — Fri Jul 31 10:00:08 UTC 2026 — 96.1

**Central product:** the verdict-bearing four-lot verification report
`memory/report_wave5.md` (KAPPA refuted-as-stated; WELDMIN
refutation-failed; FIFTH refutation-failed; DICHOTOMY refuted-as-stated),
with the preserved harness `memory/harness/` and the verdict radios
already sent to `main.collatz.research` and `main.collatz` (priority 6).

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts and fresh re-runs (audit scratch `tmp/audit/`):

- Contract: the report carries the exact sixteen mandated second-level
  headings in order; (a)–(e) present and labeled per lot; all sixteen
  checklist rows (eight canonical modes + eight named patterns) with
  explicit verdicts including not-applicable; the two pointed-elsewhere
  disciplines handled below the tables with findings filed where they
  bite; header block and independence section complete (four isolation
  facts from command output, subscription table empty, inbox-arrival
  UUIDs: none); verdict words spelled in full throughout; batch ordering
  stated; harness rerun command stated. No void condition found.
- Load-bearing evidence re-run fresh: the preserved aggregate harness
  (`run_all.py`, stated command, fresh `--results-dir tmp/audit/results`)
  printed `WAVE5_DISJOINT_HARNESS_PASS`, exit 0.
- The refuted-as-stated verdicts' decisive attacks reproduce from pinned
  bytes read directly via `git show 078a0492…:<path>` (independent of
  EXECUTE's extraction): (Lot A) `compression_and_carry.py` N5b predicate
  is the literal `True` — my own mutant asserting the false boundary
  `{7, 8}` printed PASS and `RESULT PASS`, `CHECKS=18 FAILURES=0`;
  N1c/N1d/N2g gate on `*_float` comparisons while the page claims,
  verbatim, "18 exit-determining checks, exact `Fraction`/integer
  arithmetic, floats confined to report strings" and "Every load-bearing
  comparison is exact". (Lot D) `receiver_dichotomy.md` asserts the
  erasure "for **every** admissible place set" and "same left coset iff
  `a_k = a_j`", contradicted at `S_3` by its own Theorem B(i) (I
  re-checked `g_1 = [[3/2,1/2],[0,1]] ∈ GL_2(Z[1/6])` by hand);
  `thick_phase_length.py`'s sole gate is `last < steps` — my own mutant
  with `pred = -10**100` still printed `RESULT THICK_PHASE_IS_O_LOG_N`,
  exit 0; and I re-derived the report's exact recurrence
  `(n+s_{k+1}) = (n+s_k)(1+1/(3x_k))` at odd steps from
  `x_k = (3^{a_k}n+ρ_k)/2^k`, confirming the O(log n) gloss needs
  uniform `A(n)` control that L683's pointwise row does not supply.
- Report-killer hunt: no claimed-but-unexhibited attack (both mutations
  re-run by me; the S_3 counterexample printed by the fresh harness run);
  no leg that passes regardless — I actively corrupted an artifact copy
  (renamed `N2(i-b)` in the lot-C evidence index) and `lot_c_disjoint.py`
  failed with AssertionError; lots A/D legs carry demonstrated mutations;
  lot B's leg asserts exact reconstructed constants (D, X̂, the modular
  power, the digit-recurrence state, T3 ratios, JSON semantics).
- (e): live parent ledger hash at audit time equals the report's snapshot
  (`c043e3278164b2deaee0271ccf42725418f1af5dc452ef94394430dc09c51000`);
  tier statements match my independent read (L261/L315 tier 2; L19, L31,
  L146, L577, L580, L582, L683 tier 1; L568/L600/L601 tier 0;
  L527/L528/L529 open). Dual readings filed where the seed flags them.

Observations, not defects (no verdict rides on either alone): (1) lot B's
`weld_text.count("from rung 5 on") == 1` assert cannot alone distinguish
mention from use — I confirmed at pin the sole occurrence is the quoted
refutation with the exact counterexample in place, and the leg's decisive
strength is its exact-value asserts; (2) lot D finding 2 (G1-D vacuity)
is an interpretive reading of "Thus G1-D is false…" under the
consequence-sentences rule — defensible, and the DICHOTOMY verdict stands
independently on findings 1 and 3, which are byte- and
computation-verified.

**Audited-state fingerprint** (run after all writes, corrections included;
command text exactly as executed):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave5/.fractal/main.collatz.research.verify_wave5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave5/.fractal/main.collatz.research.verify_wave5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
hash: the tracked project diff and untracked project files outside the
excluded memory/node trees are empty — this node wrote nothing on the
corpus surface).

***
