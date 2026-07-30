---
name: audits
desc: |
  REVIEW's adversarial audit ledger: per-iteration central claim,
  verdict, reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-29T22:13:01Z
updated: 2026-07-29T22:13:01Z
---

# audits

## 17.1

Model: Claude (Fable 5) — claude-fable-5, REVIEW seat (attached).
Date: 2026-07-29T22:09:22Z
Label: 17.1

**Central claim:** L588 candidate proof — descent word-faithfulness at
the corner window: (i) word ascent unconditionally faithful from the
positive +1 carry; (ii) for 1 <= j < J = 137528045312, in the
above-floor frame (every prefix value > X_w = 8.32e21), integer descent
at j iff word descent at j, via the certified one-sided CF envelope
Theta* < 8.3185621513e21 < X_w; corner clause: T' (floor exactly
11235001691093021257301) > X_w, explicit odd window
[11235001691093021257303, 17233559145553948757361].

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (1) fresh re-run of the staged `evidence/main.py` in
`tmp/review_rerun/` — printed output read, ALL 32 CHECKS PASSED, exit 0,
~2 s (`python3 main.py`); (2) the two deciding constants reproduce
against this seat's independent PLAN-time probe (different code):
envelope max ≈ 8.318e21, at-horizon error ≈ 1.2965e-12, top rungs
6586818670 / 72057431991, T' ≈ 1.12e22 — all agree; (3) the relaxed
carry bound behind the strengthened frame re-derived at this seat:
x + r_{i+1} <= (x + r_i)(1 + 1/(3 mu)) gives threshold <= (x/mu) Theta*,
and mu > X_w > Theta* closes it; (4) frame necessity and sharpness are
witnessed in the run (x = 165, j = 17 post-dip inequivalence; x = 1
threshold equality; 3x−1 twin ascent-unfaithfulness control). RESOLVE's
full-range C cross-check (all j < J, 44 running minima = the ladder
rungs exactly) stands as a second, mechanism-independent verification of
the envelope's domain; its abort-free completion and checker pass are
recorded with digests in `tmp/resolve/rerun/`.

Record stamps: ATTACK 17.1 (codex seat, outcome `Candidate proof`);
CONVERGE 17.1, opus-5 = pin; RESOLVE 17.1, fable-5 = pin. Supersession:
RESOLVE's promote tree supersedes CONVERGE's (adopted map; C6 scope
repair + frame strengthening folded).

Fingerprint: `8e4e78b525f818b1e0a447d5f1c2ba636dd1dd8c`
Command as run (from the worktree root, NODE_DIR set to the node dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 17.2

Model: Claude (Fable 5) — claude-fable-5, REVIEW seat (attached).
Date: 2026-07-30T00:02:46Z
Label: 17.2

**Central claim:** the clause (iv) package plus the reconciled bar-fit
adjudication. (a) Frame-free sub-horizon theorem: for every odd x in
the corner window [11235001691093021257303, 17233559145553948757361]
and every 1 <= j <= 122, x_j < x iff 2^{c_j} > 3^j, with NO prefix
condition — certified by the realisable-word envelope
RHO(j,c,X*) < W_lo (2^c − 3^j) over all admissible c, first failure
exactly (123, 195); with the exact method ceiling (every cap-derived
envelope fails at (123,195): the extremal cap-feasible carry
3^122(1+2^73) − 2^195 already meets the floor) and the modulus
isolation fact past 122 (class modulus 2^{c_j+1} >= 2^196 vs window
width < 2^73). (b) Adjudication DEFECT + NAMED PARTIAL: the r1 bar's
8.32e21 parenthesis is satisfiable only in the mu >= x frame (unframed
it implies the bar's own open main sentence); the census consumer
reads the predicate only at cycle minima (tier-2 L2 ground), where the
frame is free; clause (iv) is the bar's own named sub-horizon partial
credit. (c) Gate report: three red gates / four red lines, one line
this node's own (card:194 display `\ldots`), two parent-owned
display sites red even post-merge.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (1) fresh independent re-implementation of the envelope from
its stated rules (this seat's own code, `tmp/review_rerun/
audit_clause_iv.py`, printed output read): sweep j = 1..122 all
admissible c PASS, first failure exactly (123, 195); worst bounds
match the record at j = 41 (9.701582e8, c=65), 100 (9.196278e17,
c=159), 121 (9.577272e21, c=192), 122 (5.698384e21, c=194);
cap-ceiling extremal carry >= floor requirement at ratio 8.009228;
200 window samples at j <= 25 give zero disagreements; control x = 165
fires exactly at (17, 167, 27). Exit 0, "AUDIT ALL CHECKS PASSED".
(2) The proof's two caps re-derived at this seat: chain cap
c_i <= c−(j−i); realisability induction rho_i <= x(4^i − 3^i) hence
2^{c_i} <= 4^i x, consuming only x_i >= 1 — genuinely frame-free; the
strict envelope inequality excludes the x_j = x boundary. (3) The
three-seat chain is stamp-clean (ATTACK 17.2 codex per pin+preflight;
CONVERGE 17.2 opus-5 = pin; RESOLVE 17.2 fable-5 = pin) and internally
adversarial: CONVERGE refuted the plan's gate premise (display-gate is
a third red gate) and superseded ATTACK's claim 5; RESOLVE superseded
CONVERGE's "127" ceiling gloss with the exact 123 theorem and caught
promote-02's "(3)"→"(4)" cite defect — all three supersessions carry
artifacts this seat spot-checked. Record stamps: ATTACK 17.2 (codex,
outcome `Candidate proof`); CONVERGE 17.2, opus-5 = pin; RESOLVE 17.2,
fable-5 = pin. Supersessions adopted: RESOLVE's package over
converge/promote-02 and -05; clause (v) (graded frame) DEFERRED to
scratch, endorsed by both seats.

Fingerprint: `f0791df5b8bd63ae9670cc77f835aaf24c5defe5`
Command as run (from the worktree root, NODE_DIR set to the node dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 17.3

Model stamp: Claude (Fable 5) — claude-fable-5, REVIEW seat (attached).
Timestamp: 2026-07-30T00:55:43Z. Iteration label: 17.3.

Central claim audited: the L588 finish is lawful — the filed dossier's
evidence runs green on the live post-merge tree, every literal of the
held completion radio matches fresh output, the five repo gates are
green, and the 335-file parent merge introduced no drift into the
dossier, its ledger row, the full_window door, or the census route.

Verdict: **SURVIVED** (not refuted by this pass — hygiene, not a tier).

Reason: this seat re-ran the one deciding computation freshly
(`python3 math/g0_cycles/L588_corner_window_word_faithfulness/evidence/main.py
--output <REVIEW scratch>`): exit 0, printed output read in full —
`ALL 40 CHECKS PASSED`, worst envelope `8.318562151294E+21` on
`[72057431991, 137528045312)` with certified margin
`1.437848706244E+18`, `floor(T') = 11235001691093021257301`, explicit
odd window `[11235001691093021257303, 17233559145553948757361]`,
frame-free sub-horizon green through `j <= 122` with worst
`9.577271780450E+21` at `(121,192)` and first failure `(123,195)` —
byte-identical to ATTACK's capture and matching every radio literal.
The three-seat chain is stamp-clean (ATTACK 17.3 codex SUMMARY;
CONVERGE 17.3 opus-5 = pin; RESOLVE 17.3 fable-5 = pin) and each seat
re-verified the five audit rows with its own runs (RESOLVE
byte-identical on rows 1–3; CONVERGE re-derived every headline constant
from a different log series — artanh series vs Mercator — plus the
44-stretch ladder tiling walk and a 10^6 exhaustive Diophantine
confirmation, all agreeing). Author-chain note, no tier implied: the
constants re-derivation (CONVERGE section A/B, staged as
promote/audit_note.md) confirms arithmetic and structure within the
author chain only; the independent adversarial audit remains L588's
open Roadmap act. Scope honesty re-confirmed independently (CONVERGE
section C): delivered = framed full-horizon + unconditional ascent +
frame-free sub-horizon `1 <= j <= 122` — the bar's named partial
credit; open remainder `123 <= j < J` frame-free stated identically on
card, proof, ledger row, and held radio.

Wrap-up facts of record: full battery run and read this pass —
`bash <node>/scripts/test.sh` → exit 0, 42 evidence legs,
`gate battery: all green`, the L588 leg printing `ALL 40 CHECKS
PASSED` inside it; five repo gates re-run green post-battery; the
battery-deleted mag2 page restored from HEAD (`wiki update` minted a
blank index, not a restoration — plan miss recorded); the L573 leg's
untracked 33.8 MB bulk `classes.tsv` deleted (lawful-untracked per the
evidence law; dirt source noted for the parent). Memory pruned to
terminal state; nothing promotes to a tracked corpus path (no new
claim minted; L588 already filed) — CONVERGE's author-chain
re-derivation note folded here, not into the corpus.

Fingerprint: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-blob hash: the claim-bearing surface is clean — no tracked
project diff outside the excluded memory/node trees, no untracked
project files). Command as run (from the worktree root, NODE_DIR set
to the node dir):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.r1_word_faithfulness/.fractal/main.collatz.g0.r1_word_faithfulness/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
