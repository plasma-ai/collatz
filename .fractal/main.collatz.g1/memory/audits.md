---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and
  the audited-state fingerprint appended after the wrap-up.
tags: []
sources: []
created: 2026-07-29T14:20:00Z
updated: 2026-07-29T14:20:00Z
---

# audits

## 3.1

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T14:21:38Z
- **Iteration:** 3.1
- **Record stamps:** all three records current (`3.1`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match the
  deployed step pins; ATTACK's served model verified by CONVERGE from the
  codex rollout (gpt-5.6-sol, matching its pin). No record failures.
- **Central claim audited:** R1, the bounded-recycling exclusion (proposed
  L579) — no divergent positive T-orbit has an infinite anchor tail with
  gaps ≤ G and mantissas ≤ M, for any G, M, fence-free; windowed form
  unconditional. Chosen because it is the iteration's lead finding and its
  least-passed claim: authored by RESOLVE itself, so unlike A2/N1 (two
  independent walks) it had zero non-author passes before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the full assembly from the draft independently —
  the LTE sparsity lemma (v_3 of the differenced THEOREM U instances;
  ord(2 mod 3^k) = 2·3^{k−1}), the depth pinch and its strict-increase
  induction (d' > L3·d − G − log2 M > d above D_0; upper leg needs
  2^g ≤ 3^d, granted by d_N > G), the pigeonhole on |S|²·G hop types with
  correct window bookkeeping (P+1 hops, mantissas m_N..m_{N+P+1}), solution
  distinctness from strict depth increase (no value-distinctness needed —
  the windowed form is genuinely hypothesis-free), the v_3(μ) degenerate
  branch carried by the 3^{v_3(μ)+1} factor with 3^{v_3(μ)} ≤ M, and the
  exponential-vs-linear collision 2·3^{d_N−1} ≤ M·(L3^{P+1}(d_N +
  2·log2(M+1)) + G) — every step holds; the +G is slack. Fresh re-run of
  the evidence from a digest-verified copy (sha256 434b7b79…aa0d):
  printed `ALL RESOLVE CHECKS PASS`, exit 0, results JSON byte-identical
  to RESOLVE's stored run; printed stretch/threshold numbers match the
  record (P = 25/50/588, d* ≤ 17/28/261, longest stretches 3/3/9).
- **One defect found (wording, fixed at filing):** R1(v)'s prose gloss
  "the bank along a gap-bounded stretch through depth d must exceed
  const·√(d/G)" is derivable only under the reading "a stretch of length
  > ⌈B/2⌉²·G whose FIRST depth is d" (via d*(G,B) ≈ 0.42(B/2)²G); as
  glossed it could be misread as a reached-depth bound, which would be
  √(log d), not √d. The filed statement pins the first-depth reading.
- **Upstream chain state:** CONVERGE held all 15 attack claims (one split:
  LITERATURE transcription NOT VERIFIED, scout-routed) and added W1/W2/W3
  walls + N1/N2/N3; RESOLVE spot-checked CONVERGE (digest-verified re-run,
  byte-identical output), full-depth-verified the ground its finish stands
  on (18 checks incl. the root-charged 2^N−3/2^N−5 skeletons), and found
  no disagreement with any inherited verdict. RESOLUTION.md spot-checked
  by me per movement two: its §4 A2/N1 verdict re-confirmed by my fresh
  re-run above (same probe carries those checks; S7 legs green in the
  printed output).

### Fingerprint addendum (3.1)

- **Audited-state token:** `a34b6c593c3d2c1616d043c98153389190a51d84`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 3.2

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T17:19:36Z
- **Iteration:** 3.2
- **Record stamps:** all three records current (`3.2`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match
  the deployed step pins (read live this session). ATTACK's step row
  carries no model column (CONVERGE's finding); codex agent family
  confirmed via codex.err timestamps inside the ATTACK window — recorded
  step-row gap, not a record failure. No record failures.
- **Central claim audited:** R2, the bounded-bank consecutive-pd-pair
  exclusion with its H1 corollary
  `max(log2 m_n, log2 m_{n+1}) ≥ φ(Q_n) → ∞` (candidate proof,
  Conditional on the archimedean three-log import for `u ≠ 1`). Chosen
  because it is the iteration's lead finding, the object the front's next
  moves lean on (import-row mint, door narrative, crew re-aims), and the
  least-passed load-bearing claim: authored by RESOLVE itself — zero
  non-author passes before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the full ten-step chain independently — R0's
  four-line witness argument (positional criterion both directions, the
  earliest-attainer contradiction, no anchor in `(r, e]`); the
  coefficient caps (my own arithmetic: `(5/3)(143.65δ + 90·log2 M + 170)
  = 239.42δ + 150·log2 M + 283.3 < 240δ + 150·log2 M + 284`); C1(i)'s
  identity from the pair ledger (`β − O^w·L3 = ε − ν`, `Λ = −ε·ln 2 ≠ 0`
  by `c' > 0` odd); the ε-bracket (`log2(1+y) ≤ y/ln 2`, `H ≤ E` from
  gap ≥ 1, `X > 2^{0.4t−1}` from tail-halving + L578(c),
  `1.4427·(3/5)·2 = 1.731 < 1.74`); the Matveev application's hypothesis
  discipline (`A_3 = max(ln max(a,b), 0.16)` majorizes both the height
  and `|ln α_3|`; `B = max(O^w, ν, 1)`; Λ ≠ 0 supplied by step 6); the
  `u = 1` slice on L328's measure with no import; the collision
  arithmetic (`0.4·(19/12) = 19/30`, certificate `2^19 < 3^12` checked:
  524288 < 531441); and the H1 corollary's TENDING consumption at
  L577(E) exactly, with the H2-overlap check (pairwise engine survives
  deleting H1 → shared-side credit; corollary degrades to
  infinitely-often at merely-unbounded Q). R1's numeric closure
  re-checked by hand: `2^39 = 549,755,813,888 > 41.2·9180² =
  3,472,022,880`, growth rates `2^{0.4} ≈ 1.31` vs `< 1.02` per unit t.
  Fresh re-run of the probe from a digest-verified copy (sha256
  893f175a…3a07): printed 12 PASS checks + 4 firing mutation controls,
  exit 0, work line matching the record (551,420 anchors, 76,196
  positive-clearance pd pairs, 29,662 R1-criterion windows at t ≥ 100,
  zero failures), JSON byte-identical to RESOLVE's stored run.
- **One defect found (precision, fixed at filing):** R2 step 10 defines
  `δ*(M)` as "the least δ ≥ 1 for which [the display]" and then infers
  impossibility "for δ_n ≥ δ*(M)" — the inference needs the display AT
  δ_n, which a least-crossing definition alone does not give. The repair
  is one remark: since `C_M > 10` always (Matveev's C is enormous), the
  RHS slope `≈ C_M/(δ·ln 2)` is already below the LHS slope `19/30` at
  the first crossing `δ* = Θ(C_M·ln C_M)` and decreasing, so the two
  sides cross once and the display holds for all `δ ≥ δ*`. The filed
  statement pins the definition as "the least δ beyond which the display
  holds for all larger δ" and carries the single-crossing remark.
- **Upstream chain state:** ATTACK's A1/A2/A3, B-b route-death, B-c/B-c2
  all HELD by two independent passes (CONVERGE V1–V9, RESOLVE W1–W2, zero
  disagreements); CONVERGE's own C1/C2/N1/N2 leg re-walked by RESOLVE at
  W2; A2b carries CONVERGE's added hypothesis (positive clearance at
  every intervening pd interval — 133,378 zero-clearance chains fail it,
  all 144,373 all-positive chains exact, reproduced by RESOLVE); A3-drop
  carries the significance downgrade (elementary Archimedean bound in
  ledger coordinates, never "a new mechanism"). Both must survive into
  the filings verbatim — checked below at the filing pass.

### Fingerprint addendum (3.2)

- **Audited-state token:** `1413b5cde273313d7bd49f310b8285555043a7b3`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
