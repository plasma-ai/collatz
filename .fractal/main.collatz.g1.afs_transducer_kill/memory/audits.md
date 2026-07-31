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

## Entry: transducer carry sustainability (109.2)

Model stamp: Claude (Fable 5) — `claude-fable-5`, this session's stated
identity. Timestamp: 2026-07-31T19:15:29Z. Label: `109.2`.

**Central claim audited:** the staged candidate package on the lead
`transducer_carry_sustainability` — the exact growth/deficit restatement of
L527 on the halving machine (D1–D3), the sound freed-carry top-window NFA
with the k=4 `11`-ban and the k=3..8 refinement chain (D4–D6), the exact
length-class/offset laws (N1/N2), the exact height-indexed relation (N3),
the pinned mean and mean-band wall (N4), the Sturmian rotation
identification (N5/N7), the `11`-exception set (N6), and the
bounded-discrepancy ceiling (N8).

**Verdict: REFUTED (statement strength, two named claims; core package not
refuted and filed at corrected statements).** The concrete defect, found at
this seat by counterexample: **the terminal cycle `1 ↔ 2` refutes N4 and N6
as staged.** (i) N4 stated "every orbit with `E → ∞` even passes has
`A_N → log_r 2`"; the orbit tail `… 2 → 1 → 2 → 1 …` has every even-pass
offset 1, so `A_N → 1 ≠ log_r 2` — under the conjecture this kills the
statement on EVERY positive orbit. The proof's step `x_t = x_0 (3/2)^O
2^{−E}` drops the map's `+1` (the very sign-site the lens prices): the
exact identity carries the factor `Π(1 + 1/(3 x_j))` over odd steps, whose
log-sum is unbounded on orbits visiting small values infinitely often and
is `o(E)` exactly when `x_t → ∞` (odd runs grow geometrically, so each
run's correction is `O(1/x_run_start)` and per-run starts dominate). N4 is
TRUE restricted to divergent orbits — all its consequence (the mean-band
wall) needs. (ii) N6's orbit-form statement ("consecutive even-pass
offsets 1,1 only at `4 → 2 → 1`") is refuted across the cycle's odd step
(source `x = 2` twice: offsets 1,1 at heights < 4, where the window
argument cannot bind); the proof proves the consecutive-halvings form,
where the exception set `{4}` is correct, and the cross-odd binding holds
at output height ≥ 4 (D5's original qualifier, which N6 wrongly claimed to
remove). Echoes of both defects sat in `_index.md` (desc + two statement
sentences), D6's realized-band sentence, and the route (G3) extension
draft; ALL corrected at this seat before filing — divergence and height
qualifiers restored, the cycle counterexample recorded in the derivation
as the fence witness.

**Not refuted by this pass (hygiene, not a tier):** everything else.
Refutation attempts at this seat: (i) fresh full re-run of the staged
`evidence/main.py` in scratch (`tmp/review/evidence_rerun/`, printed
output read): STATUS=PASS, Q1–Q6 PASS (1,225,991 growth steps; 3,193,745
realized window transitions; 1305 k=8 simple cycles), all four mutations
flip their named predicates, and the regenerated `window_automata.json`
digest reproduces `f9fc20d92306655b60a5c0b56fd7044ec63ed9a95e426149a8db27b7904d9d16`
byte-exactly; (ii) independent hand re-derivations at this seat, all
agreeing: N1's class recursion (checked at n = 4,5,6,7,8 against computed
canonical words), N2's threshold test (x = 2,4,6,8), N6's inequality
`(27/8) n + 19/8 < 4n ⟺ n ≥ 4`, D1/D2/D3's telescope-bounds-substitution
chain, W_4 = {1012, 0212, 2212} = ⟨5⟩,⟨6⟩,⟨7⟩, and the Sturmian coherence
of the forbidden set (slope α ≈ 0.2905 forces gaps ∈ {2,3}, isolated
3-gaps, ≤ 2 consecutive 2-gaps — exactly `{11,121,2222,2221222,
1221221221}`). The chain beneath: ATTACK (candidate proofs + exact NFA
compute) → CONVERGE (8 claims adjudicated, 7 HELD + 1 partial DOWNGRADE;
independent V1–V8 audit; N1–N5 new results) → RESOLVE (fourth
implementation S1–S6 ALL_PASS; corrected N3 k=6,7 forbidden lists with
CONVERGE's own raw log as corroboration; R1 k=9..14 probe; merged
final-form drafts) — stamps and model pins verified at this seat
(CONVERGE `claude-opus-5` = pin; RESOLVE `claude-fable-5` = pin; ATTACK
model-attribution gap carried as recorded). No breakthrough flag: the
Sturmian-limit identification (R1/N7) is the lead finding and is
computational evidence at exact computed caps; program infrastructure,
not a surviving kill candidate.

Fingerprint addendum: audited-state token
`f48d87f8fc6825b4cc791dd5e5a86f5c611f7e1d`, computed after all filings,
statement corrections, memory fold, and post-mortem landed. Battery state
at token time, stated exactly: the tracked-writing phases (ledger, wiki
update/lint ×3 roots, ledger --check, reflint, display-gate) completed
green at the battery's start; the battery's final phase (touched
evidence-leg FULL replay across estates — the touched set spanned foreign
estates because the wiki regeneration refreshed their pages) had run 37
legs, every completed one green in the log
(`tmp/review/test_battery.log`), and was TERMINATED at this seat before
the step boundary (background processes die there regardless; killing it
attached prevents a detached writer racing COMMIT), leaving the remaining
leg replays unexecuted — a named debt, discharged automatically at the
node-finish gate, which runs this same battery in full. Legs write only
gitignored `output/` homes, so the hashed claim-bearing surface is
quiescent (one foreign-estate write-home defect, L393
`wave_minima_probe_output/`, was deleted from the tree and flagged to the
parent before the token; tracked surface re-verified unchanged after the
termination). This node's own new leg was fresh-run green at this seat in
scratch with the artifact digest byte-reproduced (see verdict body).
Exact command text as run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.afs_transducer_kill/.fractal/main.collatz.g1.afs_transducer_kill/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
