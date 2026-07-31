---
name: audits
desc: |
  REVIEW's audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, the central claim of record, exactly one
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete
  reason, and the audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-30T21:16:45Z
updated: 2026-07-30T21:16:45Z
---

# audits

## 61.1

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-30T21:16:19Z
- **Iteration:** 61.1
- **Central claim:** the S2 Zone-II factor-two counting conjecture — the
  iteration's selected keyhole statement — is REFUTED on its own stated
  domain (fails at spine rungs k=5,6,7,8 while exact at the two enumerated
  rungs k=3,4), the S2′ repair and the whole f(P_k,v,W) counting-shape
  family are dead in the deep regime (M = W·N^II identically there), and
  with S1 (witness 25@261) and S3 (gap theorem: cyclic distance ≥ v+1
  unconditionally, attained) also dead, no statement of the three posed
  shapes survives on the pinned spine.
- **Verdict:** SURVIVED — not refuted by this pass. A fifth independent
  implementation (`tmp/review/review_probe_k5.py`, built from STATEMENT.md's
  text alone: own P₅ order proof with own factorization 2²·3²·821·1225303,
  own Q₅/ρ₅/mediant-translate reconstruction, value-space anchor-tube
  membership over 662 anchor values with |δ| ≤ 63) confirms the decisive
  k=5 cell: witness x=7 at v=37 is a genuine Zone-II v-bad chain head
  (zero anchor-tube hits on all three consecutive offsets), the S2 bound at
  (v,W)=(37,2) is exactly 1, and M ≥ 2 — printed output produced this
  session, all 19 checks PASS. One failing rung refutes the ∀-statement, so
  k=6..8 are confirmatory only. RESOLUTION.md spot-check: the completed
  base-rung census rows (73@779, 75@973, 25@261, 35@963, 1@370) pow-certify
  exactly (2^off ≡ 13·x mod 7153). The chain ATTACK→CONVERGE→RESOLVE made
  no false computational claim; the refutation record is the product, and
  the plan's done-condition explicitly admits this branch.
- **Fingerprint (computed after all writes):** `b1340e9dcc26f183a3addc5976267010eca56846`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.2

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-30T23:48:42Z
- **Iteration:** 61.2
- **Central claim:** the tape bridge is kernelized — the rigid triple at
  `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/` carries
  `Collatz.L601.claim : Collatz.L601.statement` with
  `statement := Collatz.L527.statement ↔ TIFStar`, sorry-free on the
  standard axiom trio, and the Lean statement is whole-statement faithful
  to the L601 card's prose (word-side positional DIV*/H1, ν as the card's
  prefix-residue limit in ℤ₂, honest `appr`-difference digit rendering, no
  word-class restriction) — plus CONVERGE's `Minimal.lean` extension
  stating the charter conjecture entirely on parity words
  (`collatzConjectureC_iff_tape_forms`, candidate-proof rung).
- **Verdict:** SURVIVED — not refuted by this pass. This seat's own checks:
  (1) fresh gate re-run in the converge scratch tree, printed output read —
  `Build completed successfully (2320 jobs)`; `lake exe audit --check` →
  `audited 3400 constants in 101 modules, 26 claims: AUDIT PASS` (axiom
  trio only, no sorry, manifest fresh); (2) an independent fidelity walk of
  `Statement.lean` (339 lines, read whole this session) against the L601
  card held in this thread since PLAN: `carry` is the card's recursion
  verbatim (the sign-site literal), `divScale` is the disclosed
  exact-algebra form with `divScale_eq_pValue_mul_one_add_sValue` proved
  in-file, `WordIsPd` is the exact subtraction-free rearrangement of
  L527's attained-max pd (`3d_{k+j} ≤ 3d_k + 2j`), `WordH1`'s quantifier
  prefix is character-identical to `PdDepthsTendToInfinity`, `nu` is
  pinned to the card's residues by `nuPrefix_eq_neg_carry` +
  `tendsto_nuPrefix` (summability proved — no junk `tsum`), the
  digit/vocabulary lemma `finiteBinarySupport_iff_exists_nat` is proved
  in-file, and `TIFStar` quantifies over every word with the one disclosed
  junk convention (⊤ run depth on infinite ones-tails) — no rendering
  gap found. The three records stand on stamps verified this session;
  RESOLVE's V1–V10 (digest integrity, tracked-endpoint reads, C5 depth
  spot-check, own probes) were read whole and are consistent with both
  checks above. Tier language: author-recorded kernel backing; NOT tier 1
  or 2 — the non-author whole-statement fidelity audit is requested, never
  assumed.
- **Fingerprint (computed after all writes):** `222cff187a7dea03e7de7fcf6646eef1c9fe7ce1`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
