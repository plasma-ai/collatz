---
name: audits
desc: The in-loop audit ledger — one verdict entry per iteration's central product.
tags: []
sources: []
created: 2026-07-30T19:59:05Z
updated: 2026-07-30T19:59:05Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-30T19:59:05Z — 58.1

**Central product:** the lot-1 verdict-bearing report section
`## Lot 1 — band_escape_entropy_pinch` in
`.fractal/main.collatz.verify_pinch_bridge/REPORT.md` (verdict
`refuted-as-stated`), with keeper harness
`harness/lot1/verify_lot1.py` + `README.md` and pointer `RECORD.md`.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-run or
re-derived fresh in `tmp/audit/`:

- Contract completeness re-checked clause by clause against
  `wiki/nodes/verify.md`: header block (vehicle/branch/pin/rooted paths);
  (a) restatement faithful — I re-read the pinned card's definition
  (`_index.md:54`, band-lock is `∃J ∀j≥J`, prefix unrestricted), both
  candidate assertions, and the "Nothing here closes L528" fence; (b) 16/16
  checklist items with not-applicable filed; (c) three weakest steps
  re-derived; (d) attack exhibited; (e) live-ledger table; CV1 flag loud and
  unadjudicated; Independence carries the four PREPARE results as command
  output; verdict word spelled in full.
- The attacked sentences exist at the cited pinned lines: `O_c(N)` ramp
  inventory at `_index.md:123`, "equals the (ℓ+1)-word rotation language" at
  `_index.md:166`, "Four exact-arithmetic legs" at `_index.md:23`. The card's
  own `O_c` notation (also `O_c(1)`, `B_c`) makes the c-only constant reading
  the stated one; the class quantifies over unrestricted finite prefixes, so
  the de Bruijn family sits inside it — the refutation attacks the card as
  stated, not a strawman.
- Exact rerun of the keeper at its recorded command reproduced every
  verdict-bearing integer: (4096, 4107, 924, 30), recovery tail 7234..16107,
  terminal band 1, parser max 4 with witness (6, 101011, 1201012), constants
  inner floors 320851848794035 / 3116703250296463; exit 0
  (`tmp/audit/disjoint_rerun.txt`).
- All four failing inputs re-fired fresh, each exit 1 with the quoted witness
  (`tmp/audit/mut{1,2,3,4}.txt`) — no decorative leg.
- The one symbolic link in the harness (distinct T-factor count = comb(m,K)
  via unique decodability, not extracted) I closed computationally:
  `tmp/audit/audit_coding_link.py` extracted 924 distinct length-30 coded
  factors from the coded ramp itself, all present, = binomial —
  `AUDIT_CODING_LINK PASS`.
- Integer clearings in `exact_c2_band`/`recover_to_c2_band` re-derived by
  hand: `ρ_j < 2log₂(j+2) ⟺ 3^D < 2^{D+j}(j+2)²`, band = two-sided factor-2
  sandwich — exact; terminal band recomputed from scratch. Harness imports
  only argparse/json/Fraction/math.comb — no floats.
- Frozen evidence-descriptor finding confirmed from pinned bytes:
  `evidence/main.py` docstring says "each exact-integer/Fraction" while
  `greedy_polynomial_complexity_check.py` uses `Decimal.ln()` at
  verdict-bearing sites (lines 74-86) and cites a nonexistent `AUDIT.md`.
- Live ledger re-read at `main.collatz` = `77fe4b83…` (unmoved since filing):
  L260 t2, L261 t2, L29 t1, L683 t1, L34 t1, L325 t1, L379 t1, L528 open, no
  stale marks — matches the report's (e) table.
- Matveev spot-check from the preserved extraction: Corollary 2.3's form
  (Ω = A₁···A_n, B by (1.3), ln|Λ| > −C₁(n)D²Ω ln(eD) ln(eB)) matches the
  report's quotation; the text-layer `Λ = 0` is a pdftotext artifact for
  `Λ ≠ 0`; rendered pages preserved. The verdict does not ride on this leg.

Minor caveats, none refutation-grade: the primary rerun command's venv lives
under git-excluded `tmp/` (the README's durable `python3` stdlib command
covers keeper runnability); `harness/lot1/__pycache__/` is git-ignored, no
commit pollution.

**Fingerprint** (command text as run, from repo root):

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_pinch_bridge/.fractal/main.collatz.verify_pinch_bridge; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$NODE_DIR/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
whole product lives under the excluded node tree and no tracked corpus file
changed — the corpus surface this iteration is empty by design, per the
verify profile).
