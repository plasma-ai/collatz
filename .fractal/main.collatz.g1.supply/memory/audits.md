---
name: audits
desc: |
  The REVIEW seat's audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, the central claim audited, exactly one verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with a concrete reason, and the
  audited-state fingerprint addendum COMMIT re-checks.
created: 2026-07-30T06:36:06Z
updated: 2026-07-30T06:36:06Z
---

# audits

## 38.1

model: claude-fable-5 (REVIEW seat, this session's identity)
timestamp: 2026-07-30T06:35:40Z
label: 38.1

**Central claim audited:** the L610 package as staged — the two-sided pinch
(§2 Lemma: every bounded-bank hop has `d log3 < R_M(d)`), the displayed
ceiling `Ψ₀(M)` + the `9.4e13·λ_M` linear form, the orbit count
`⌈M/2⌉·Ψ₀(M)`, and the κ=1 single-sided source-bank floor — the result the
supply-channel lead and iteration 3's pose lean on.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (i) independent walk in this session of §0–§5 from the draft text
against L591/L328/L379/L29 as quoted — the display's sign and `f < 2` step,
the A.4 hypothesis-matching (coprime odd `a ≠ b`, height ≤ λ_M, coefficient
< B_M), the L328 face's 133/10 exponent, both carry-cap faces including
`m = 1 = 3^0` routed to C.3, the fixpoint lemma's side conditions
(`v ≥ log4 + 2·log v` at `v = 21`), the §5 case split, and the C→T transfer
lemma's induction — no break found; (ii) fresh re-run of the least-replicated
computation, `resolve_recheck.py` (digest `fad3d947…`, byte-identical in both
staged locations), from a review-owned copy: printed `36/36 certificates
hold`, `RESULT PASS`, exit 0, with both negative controls firing (the
plan-era `7.5e13` line refuted at M = 3; `γ = 5e11` fails the point step).
The probe's closed formula `⌊(2^H+5)/9⌋ + ⌊(2^H+4)/9⌋` re-derived
independently from the residue count. Records: ATTACK/CONVERGE/RESOLVE all
stamped 38.1, model stamps match the deployed pins (opus-5 at CONVERGE,
fable-5 at RESOLVE; codex serving-model verified by CONVERGE from the
session rollout).

**Fingerprint addendum (computed after all 38.1 writes):**
`af4a7c0093e9d2a1308381e1134554481e54c1ef`, from the worktree root via
exactly:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply`
in the recording session's environment.)

## 38.2

model: claude-fable-5 (REVIEW seat, this session's identity)
timestamp: 2026-07-30T08:50:35Z
label: 38.2

**Central claim audited:** the L612 five-step assembly — the fixed-group
ESS normalization of L580(b)'s endpoint-only bridge identity (rank-(2W+1)
group via the exponent table, two-direction nondegeneracy pullback,
term-ratio word injection, L29(i) visit-once) delivering the whole-orbit
census `⌈M/2⌉²·B_W` per span and the window-density/return-gap displays —
the row L613's rate law and part 3's composition will lean on.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (i) independent walk in this session, from the staged final bytes
against the L580/L379/L29 rows read live: every entry of exponent table
(3) re-derived from `A_i = Σ_{j<i}(d_{j+1}+g_j)`, `D_i = Σ_{j≥i} d_j`; all
four recovery ratios recomputed (incl. `A_{i+1}−A_i−g_i = d_{i+1}` and the
`D_W = 0` cancellation in `x_*/x_{W−1}^-`); both pullback directions of
the nondegeneracy transfer walked, including the complement-side case;
the block inequality `ℓ ≤ 1_{ℓ>0} + C(ℓ,2)` ⟺ `(ℓ−1)(ℓ−2) ≥ 0`, the
density modulus arithmetic (`K_ε = ⌈2/ε⌉` → `1/(K_ε+1) < ε/2`), the
return-gap quantile step, and the ESS parameter substitution `n = r =
2W+1` all checked by hand — no break found; the L611 transcription block
and the L613 clauses (a)–(f) walked the same way (Eulerian degrees `DB`,
`2D−1` odd-record step, `log₂B₁` arithmetic). (ii) Fresh re-run of the
central claim's falsifier sweep from a review-owned copy of the staged
bytes (`tmp/review/own/L612_evidence/`): printed `12/12 PASS`, exit 0,
ranks {W=1..4} full column rank, 8000-window real batteries, all four
negative controls fired, and the emitted `results.json` is identical as
parsed JSON to the staged canonical output. Records: ATTACK/CONVERGE/
RESOLVE all stamped 38.2; CONVERGE/RESOLVE model stamps match the
deployed step pins (opus-5, fable-5); ATTACK's exact served model is not
recoverable from the activity surface (CONVERGE's finding, adopted) —
operator-flagged, not a stamp failure under the step pin (`agent: codex`).

**Filing judgment recorded here:** the L613 mint (plan fence said "L611,
L612 only; L613–L617 reserved") is CONFIRMED by this seat — new
CONVERGE-pass work that did not exist at PLAN time, claim-complete,
verified independently by RESOLVE (own verifier, 6/6 PASS) and walked
here; id lawful inside the node's block; it records the census-route
no-go loudly, which the seed's Completion Requirements name a
deliverable. Deviation declared in FILING.md and carried to the outbox.

**Fingerprint addendum (computed after all 38.2 writes):**
`0639375ee0ef8e0ae825b1beda80d1615b2b3fc3`, from the worktree root via
exactly:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply`
in the recording session's environment.)

## 38.3

model: claude-fable-5 (REVIEW seat, this session's identity)
timestamp: 2026-07-30T11:04:09Z
label: 38.3

**Central claim audited:** the L614 package as staged at RESOLVE
(`tmp/resolve/promote/L614_supply_side_positional_saturation/`) — the
supply-side positional saturation word (clauses (a)–(e): every anchor pd
with `Q_i = 3d_{i+1} − 2` by two routes, H1 via L577(E)'s iff, DIV* via
block-boundary minima, bank rise at every hop for every mantissa via L600
LEMMA A's exact certificates, realizations above every floor via the
composed source class + L30(ii) + L600 THEOREM 2) and its two corollaries
(the display-currency supply-side no-go at L613(e)'s scope; the collapse of
L600's trichotomy to the seed-bitlength/integrality branch for bank-level
conclusions) — the result the door's injection (b) record and the lane's
routing will lean on.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (i) independent walk in this session, from the staged final bytes
against the rows read live: the score decrement `3d_{i+1} − 5d_i − 2 < 0`
re-derived for both rays (linear: `1 − 2d_i`; variant: `≤ (−d_i − 1)/2`);
`Q_i = 3d_{i+1} − 2` re-derived from L577(B)'s closed form (suffix max at
the first later anchor because scores strictly decrease, gap offset
`r_{i+1} − e_i = 1`) and matched against L578(b) at `(τ,O,E) = (1,0,1)`;
DIV* recomputed (`P` at block boundaries = `Π 3^{d_j}/2^{d_j+1}`, each
factor > 1 at `d ≥ 2`, factors → ∞, `S_N ≥ 0`); clause (d)'s thresholds
checked by hand (`2^{d+2} < 3^d` iff `d ≥ 4`; `3^4 = 81 > 64`); clause
(e)'s bridge recurrences (`A/D/C`), the terminal-oddness pinning, the
oddness of the class residue (`C_W` odd by induction), and the raw-prefix
identity `d_0 + A_W + 1 = Σ d_i + W + 1` all re-derived — no break found.
Verbatim row-quote checks: L600 LEMMA A (`2^{d'+g} < 3^d ⟹ m' > m`
unconditionally), L600 THEOREM 2 (`w_0 = 1` hypothesis satisfied), L600
COROLLARY's (i)/(ii)/(iii) menu with (iii) pre-killed through L326, and
L601's "the single non-positional input in the problem is integrality of
ν(w)" — all faithful on the cards as filed. Corollary 2's final clause is
L601's own filed dichotomy instantiated at bank level with the witness
closing the tail branch; Corollary 1 carries L613(e)'s scoping shape
("compositions consuming the ENUMERATED displays, never 'no argument can
ever'"). (ii) Fresh re-run of the staged evidence from a review-owned,
digest-verified copy (`81216bcb…`, byte-identical in converge/resolve/review
locations): printed five cases ALL TRUE (both rays, floors to `10^50`),
`all_certificates_hold=True`, all six negative controls fired
(`wrong_residue_breaks_word`, `shallow_ray_breaks_lemmaA`,
`increasing_score_ray_not_all_pd`, the L578(b) exact flip-point pair),
`RESULT PASS`, exit 0. Records: ATTACK/CONVERGE/RESOLVE all stamped 38.3;
CONVERGE/RESOLVE model stamps match the deployed step pins (opus-5,
fable-5); ATTACK's served model remains unrecoverable from the activity
surface (no model column — the standing operator-flagged note, adopted
again). The CONVERGE (D) downgrade (the ultrapower phrasing → Partial
result, superseded by the caveat-free restatement) is endorsed: the staged
statement carries no nonstandard step and is the statement the artifacts
support.

**Fingerprint addendum (computed after all 38.3 writes):**
`75422a8f88b0f69fb4ff75c3c1a412deedf89b77`, from the worktree root via
exactly:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply`
in the recording session's environment. The 38.3 filings — the L614
directory and the integrality_sole_address lead — are untracked at
recording time and inside the hashed surface; the plan file under the node
tree and the memory wiki are excluded by construction.)
