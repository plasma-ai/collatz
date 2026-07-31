---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration — model stamp, timestamp,
  iteration label, central claim, verdict (REFUTED/SURVIVED/UNRESOLVED/NO-OP)
  with concrete reason, and the audited-state fingerprint appended after all
  writes.
tags: []
sources: []
created: 2026-07-30T20:59:42Z
updated: 2026-07-30T20:59:42Z
---

# audits

***

## 60.3

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own
identity states.

Timestamp: Fri Jul 31 03:20:49 UTC 2026

**Central claim:** A0 — the cubic factor-complexity ceiling for the
logarithmic greedy band (for every fixed `c > 0`, depth-word and
parity-word factor complexity `O_c(N^3)`, via the exact ceiling normal
form `s_{j+1} = ceil f(j)`, `f = (beta x + c log2(x+2))/lambda`), the
claim that closes lane A's single named owed proof leg and with it the
route's stated kill (mechanism item 5: no divergent positive T-orbit
realizes any member of the greedy band family) at candidate-proof rung
with green evidence — the docket-completing claim of the iteration.

**Verdict: SURVIVED** (not refuted by this pass; hygiene, not a tier).

Concrete reason: (a) argument walk — I walked the full proof
(`tmp/attack/lane_a_band/band_complexity_proof.md`) independently of
both detached walks: the greedy-to-ceiling normal form (base case
`J-1 < f(J) <= J` and the induction covering the equality case), the
`A_0 ≡ 0` device that folds integer-part changes into the `s = 0` case
of `A_t - A_s ∈ Z`, the strict monotonicity of each pair difference
(so each meets an integer at most once, `<= 1 + b·ln((C+t)/(C+s))`
crossings), the integral `∫_0^n ln((C+n)/(C+x))dx = n - C·ln(1+n/C)`
re-derived by hand giving `K_n = O_c(n^2)`, the cell/phase assembly
`(2K_n+1)(n+1)`, and the parity transfer via block lengths 2–3. No gap
found. The relaxation to all real starts and phases is a genuine upper
bound; no equidistribution input is smuggled. (b) independent
recomputation — I wrote a fresh generator + counter from rule (B) alone
(`tmp/review/review_audit_60_3.py`, no constant or routine from any
prior driver; exact integer brackets, no floats); printed output read
this pass: first crossing `J = 74` with both page certificates exact;
normal form `23926/23926` exact brackets; parity length `65078`;
`p_w(8,16,24,32) = 9, 26, 56, 91` — the page's pinned values from my
own code; `p_v/n^3` strictly decreasing at `n = 10..80`; the
anti-greedy mutation breaks the normal form at `j = 1`. `REVIEW AUDIT
60.3: ALL CHECKS PASS`. (c) the route's filed evidence leg run from my
own scratch copy printed `GREEN: band p[(8, 9), (16, 26), (24, 56),
(32, 91)] saturated at 65078 letters; rich p(36)=991; periodic p=11.`
exit 0 — my fourth-party green, agreeing with my independent generator.
(d) the composition read against the live page: the owed-leg paragraph
names exactly the `O(N^3)` ceiling A0 delivers; the weakest sufficient
hypothesis `p_w(N) 2^{-N/c} -> 0` holds with room; band words are
`{1,2}`-depth so the bounded-depth escape branch applies; the twin
breaks at the plus-lane value pin and the ghost is consumed via
distinct values, both already filed in the page's battery. Imported
legs (value pin, Theorem A on L260(T1)/L29(i), L577) keep their live
standing — not re-verified by any 60.3 seat; the filed kill inherits
exactly that standing (recorded in the open remainder).

Chain integrity this iteration: all three records stamped `60.3`;
CONVERGENCE's model stamp (claude-opus-5) matches the deployed
04-CONVERGE.md pin; RESOLUTION's (claude-fable-5) matches 05-RESOLVE.md;
ATTACK's codex seat corroborated by CONVERGE from the session rollout
inside the step window (12× `gpt-5.6-sol`, no other slug). No record
failures. RESOLUTION spot-checked before filing on it: its R1 finding
(the e2_res_schedule leg reads an untracked sibling and exits 1 from a
clean state after all mathematical checks pass) re-verified by my own
runs during the filing pass below; its G1 hand-walk numbers `(q, M, c,
R, n_min) = (9, 8, 5, 4, 3)` re-derived here — A1 `4·8 = 9·3 + 5`
exact, boundary fails (`R = 4 ≠ 8`), bare wrap fires with unrelated
`g = 1` (`|5/9 - 1| = 4/9 < 8/9`).

**Fingerprint (computed after all writes):** `a7404a202263aa3cc88f04e3730f61f4c3a6aedb`

Exact command run (from the worktree root):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 60.2

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own
identity states.

Timestamp: Fri Jul 31 00:11:51 UTC 2026

**Central claim:** the lever-(c) wall's theorem legs — E3's height ceiling
(`h_j = v_3(gamma_j - gamma*_{t_j}) <= D_j + O_alphabet(1)`, hence the
Bugeaud-hugging stratum is EMPTY on every non-near-critical alphabet,
including both route alphabets by exact integer comparison) — standing on
claim 1 (the constructed infinite bounded-dodging corner enemy, `Q_0=CA`,
`Q_1=CB`, `h_j <= 4`) and claim 3 (the middle-band witness): the basis on
which lever (c) files as WALLED-AS-FRAMED this iteration.

**Verdict: SURVIVED** (not refuted by this pass; hygiene, not a tier).

Concrete reason: (a) independent recomputation — I wrote a fresh checker
(`tmp/review/review_audit_60_2.py`, no constant or routine from any prior
driver) whose printed output read this pass is `REVIEW AUDIT: ALL CHECKS
PASS` (27 checks): E3 ceiling excess `<= 0` on five stress words including
the middle band and the TM separator member; the proof's carry bound
`Gamma_j <` pre-step ledger sum; the per-letter hugging exclusions
`3^{2900d} > 2^{2900(d+g)+d}` for A/B/C with `(53,31)` supercritical and
permitted (the criterion is non-vacuous); C4's constant attribution
(letter C fails `>= 136/875`, the middle-band word attains it —
`3^{6125} > 2^{9702}` exact); claim 1 exhaustive at my own scope (1,024
length-10 codes, 20,480 letter prefixes, max `h = 4`) with the TM member's
corner package; claim 2's carries `3500387/3092579` re-derived from the
deposit recursion with `v_2(a_i-1) = 4` (zero margin) and
`1594323^9 < 2^190` exact. (b) argument walk — E3's proof re-derived from
the stated rule: `v_3(Q_t) = 0` (`2^{d+g} - 3^d != 0 mod 3`), nonvanishing
of `Q_t c_j - P_t 2^{N_j}` from plus-lane sign separation
(`gamma_j > 0 > gamma*_t`, supercritical), `c_j < L 3^{D_j}` from the
convergent ledger, `2^{N_j} < 3^{D_j}` from `rho_j > 0`. Sound. One false
alarm was mine: my checker's first ledger-bound run failed on 4/5 words
because I summed post-step ledger terms where the proof's increments are
scaled by the pre-step term (`rho_0 = 0` contributing 1); corrected to the
proof's stated indexing, all pass — the proof was right, my check was
stricter than the claim.

Chain integrity this iteration: all three records stamped `60.2`;
CONVERGENCE's model stamp (claude-opus-5) matches the deployed
04-CONVERGE.md pin; RESOLUTION's (claude-fable-5) matches 05-RESOLVE.md;
ATTACK's codex seat corroborated by CONVERGE from `codex.err` timestamps
inside its window. No record failures. RESOLUTION spot-checked before
filing on it (its 39/39-pass leg's key facts re-derived above by my own
code: the macro carries, the zero-margin `v_2(a_i-1)=4` step it
mutation-confirmed, and C4's exact constants).

**Fingerprint (computed after all writes):** `775b7eb2eb39eee324757b3d88c137b486c002ff`

Exact command run (from the worktree root):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 60.1

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own
identity states.

Timestamp: Thu Jul 30 20:59:19 UTC 2026

**Central claim:** the A1 storage identity — for every anchor prefix,
`R_j M_j = q_j n_j + c_j` (equivalently `Φ_j = n_j + Γ_j`), with the wrap
boundary classified (no anchor word wraps; equality excluded by `3 ∤ c_j`)
— the member of the pooled-gate family that members 3, 5, 10 and the
anchor-coordinate equivalence (N5) all lean on, filed PROVED at
candidate-proof rung with the mandatory cylinder-bridge insertion.

**Verdict: SURVIVED** (not refuted by this pass; hygiene, not a tier).

Concrete reason: (a) independent recomputation — I wrote a fresh checker
(`tmp/review/independent_a1_check.py`) that finds `n_j` by simulating the
shortcut map on candidate seeds (lazy parity-match; no cylinder algebra) and
extracts `c_j` from the simulated terminal value via (MASTER) (never the
deposit recursion); printed output read this pass: `PASS:
A1/Phi/no-wrap/3-nmid-c and Gamma increment law exact on 154 words
(independent orbit-simulation path)`. (b) argument walk — the repaired proof
(with RESOLVE's mandatory insertion) is sound: k = (R_j M_j − c_j)/q_j is an
integer in the prefix class; the parity vector of the first N_j steps is
determined by the residue mod 2^{N_j} over all of Z, so k ≤ 0 would make its
true orbit equal the affine image R_j > 0 while staying nonpositive
(T preserves Z_{≤0}) — contradiction; 0 < k ≤ M_j pins k = n_j. Wrap
equality would force q_j | c_j, excluded by c_j ≡ −M_{j−1}2^{d_j} (mod 3)
from (A-rec). ATTACK's original one-line jump ("the affine word identity
sends k to R") is a real gap CONVERGE caught; the filing carries the
insertion, so the filed claim is the repaired one.

Chain integrity this iteration: all three records stamped `60.1`;
CONVERGENCE's model stamp (claude-opus-5) matches the deployed
04-CONVERGE.md pin; RESOLUTION's (claude-fable-5) matches 05-RESOLVE.md.
No record failures. RESOLUTION spot-checked before filing on it (member 1
walked at full depth + fresh computation above; R1's Φ strict-monotonicity
claim independently implied by my check's strict-positive Γ increments plus
ladder monotonicity, both exact on 154 words).

**Fingerprint (computed after all writes):** `ddc6d209df726dbe890339ad20a1273c29753da0`

Exact command run (from the worktree root):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
