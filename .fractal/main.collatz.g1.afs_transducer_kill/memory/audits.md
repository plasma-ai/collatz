---
name: audits
desc: |
  The node's REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and the
  audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-31T16:54:21Z
updated: 2026-07-31T16:54:21Z
---

# audits

## Entry: halving realizer correctness (109.1)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T16:53:01Z. Label: `109.1`.

**Central claim audited:** the candidate theorem package on the staged lead
`halving_realizer_correctness` — the raw five-state inverse relation, with
both tapes externally restricted to canonical `L_{3/2}`, has graph exactly
`{(⟨2n⟩, ⟨n⟩) : n ≥ 0}` (Lemma B), and the restricted halving function is
strictly right-sequential: a total 9-state deterministic transduction, no
final-output function, output delay exactly 2 and optimal (C3/C4).

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Refutation attempts at this seat: (i) re-derived by hand the inversion
congruence `2b − c ≡ a (mod 3)` (B1), the accepting-split telescope
`[in] = 2[out]` (B2), the uniqueness argument's all-zero-extension step (B3),
the terminal-carry analysis `c_m ∈ {1,2}` via `N_{m−1} = 1 ⟹ N′_{m−1} ≥ 2`
(A3), the terminal traces `1 —2/0→ 0`, `2 —1/0→ 1 —2/0→ 0` (11), and the C1
witnesses `⟨4⟩ = (2,1,2)`, `⟨8⟩ = (1,1,0,1,2)` — every one agrees with the
staged derivation; (ii) fresh full re-run of the staged `evidence/main.py`
at this seat (out-dir `tmp/review/main_out`, printed output read):
STATUS=PASS, P0–P7 all PASS with the recorded counts reproduced exactly
(68159 raw acceptances, gap counts {1: 15374, 2: 34626}, 639-byte 26-row
table, 345 orbit positions), all four mutation legs exit 1 naming their
intended predicate with computed details. The chain beneath the verdict:
ATTACK (candidate proof) → CONVERGE (all four claims HELD; strengthened to
strict sequentiality; independent 200000-exhaustive checker, 8 mutation
legs) → RESOLVE (full-depth re-walk; third independent implementation,
250000-exhaustive; byte-pinned re-runs) — stamps and model pins all verified
at this seat. Rung filed: tier-0 candidate proof awaiting independent
adversarial audit; no tier asserted beyond it; no breakthrough flag (concur
with both detached seats: program-opening rung, zero Collatz-facing content
by construction).

Fingerprint addendum: audited-state token
`5ee2fd82a38540eab9af28777d11e5fd2b6c740b`, computed after all filings,
label corrections, memory fold, and post-mortem landed (gate battery green,
tree quiescent). Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
