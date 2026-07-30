---
name: audits
desc: The in-loop audit ledger — one verdict entry per iteration's central product.
tags: []
sources: []
created: 2026-07-30T19:59:05Z
updated: 2026-07-30T19:59:05Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-30T20:46:18Z — 58.2

**Central product:** the lot-2 verdict-bearing report section
`## Lot 2 — tape_anchor_bridge_package` in
`.fractal/main.collatz.verify_pinch_bridge/REPORT.md` (verdict
`refuted-as-stated`), with keeper harness
`harness/lot2/verify_lot2.py` + `README.md`, the updated `RECORD.md`
lot-2 block, and the REPORT header-block extension.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-run or
re-derived fresh in `tmp/audit/58.2/`:

- Contract completeness re-checked clause by clause against the live
  `wiki/nodes/verify.md` (parent bytes at `77fe4b83…`): (a) restatement
  faithful — the stated recurrence
  (`H_N = Σ_{j<N}(g_j+d_{j+1})`, `D_N = Σ_{j<N}d_j`,
  `C_{j+1} = 3^{d_j}C_j + 2^{H_j}(2^{g_j}−1)`) reproduces the pinned card's
  own hand witness (`m†_1 = 1/5` at `(1,2,1)`), and the strongest two-prime
  reading of the unqualified "the rungs nest" is declared in (a), with the
  card's own "rungs are L568's −b/D objects" line supporting that reading;
  (b) all 8 canonical modes + all 8 named patterns + the two
  pointed-elsewhere disciplines, N/A filed as verdicts; (c) three contacts
  re-derived — I re-checked the algebra by hand: equation (1)
  `2^{g_j+d_{j+1}}m_{j+1} = 3^{d_j}m_j + (2^{g_j}−1)` exact, the unit
  arguments, the dyadic-nesting telescope, the return biconditional
  (`m†_N ≠ 0` from `C_N > 0`), the constant word `8m′ = 9m+1 ⇒ (m,ν)=(−1,−5)`,
  and the twin cycle `5→7→10→5` under `(3x−1)/2`; (d) exhibited; (e) live
  table matches my own audit-time ledger read; CV1 filed as "none found"
  with surfaces named; Independence carries the four 58.2 PREPARE results;
  verdict word spelled in full.
- The verdict-bearing counterexample re-verified with MY OWN code written at
  this seat (`tmp/audit/58.2/independent_counterexample_check.py.out`):
  prefix `d=(1,2,1), g=(1,1)` gives rungs
  `(H,D,C,m†,r,b) = (3,1,1,1/5,5,2)` and `(5,3,17,17/5,29,25)`; dyadic
  `29 mod 8 = 5` nests, ternary `25 mod 3 = 1 ≠ 2` fails; both pointwise
  congruences hold at both rungs — `AUDIT_INDEPENDENT_CHECK PASS`.
- Fresh keeper rerun at the recorded command reproduced the report's quoted
  output verbatim, exit 0 (`tmp/audit/58.2/keeper_default.txt`); both
  mutations re-fired fresh, each exit 3 with its named input
  (`keeper_mut_bridge.txt`, `keeper_mut_denom.txt`). The nesting leg is a
  real assertion both ways: `verify_lot2.py:188` raises if dyadic nesting
  fails and `:190` raises if the ternary counterexample vanished — no
  decorative leg. No floats/Decimal in the keeper.
- Author evidence re-run fresh from the frozen extraction
  (`tmp/audit/58.2/author_main_fresh.txt`): exit 0, output matches the
  report's quoted block integer for integer (340/64/680, 0/340/0).
- Ground 2 verified at the pin: card lines 98–104 assert unconditional
  "direct purchase"/"reduces", while frozen L568 lines 31–45 declare the
  reduction CONDITIONAL on an inventory theorem explicitly "NOT asserted"
  to exist (and lines 95–112 mark the unconditional form refuted-as-stated
  on L568's own page).
- Ground 3 verified against the charter's letter, read from parent bytes:
  "a tier-0 load-bearing citation fails the claim's audit outright"; the
  pinned card itself names the tier-0 demand-law consumption
  "the load-bearing consumption", and my audit-time ledger read confirms
  L601/L577/L568 tier 0 and both leads tier 0, unchanged at `77fe4b83…`.
- Count identities re-derived: `Σ_{n=1..4}4^n = 340`, `680 = 2·340`,
  `Σ_{N=1..5}3^{2N+1} = 199287 = 66429·3`.
- Diff hygiene: REPORT hunks touch only the header block plus a pure append
  after lot 1's end; lot 1's section and `harness/lot1/` untouched;
  RECORD.md lot-2 block complete with the "remains" line removed.

Minor caveats, none refutation-grade: the Independence block's command
forms (`git rev-parse -q --verify MERGE_HEAD`; the `PIN_RESOLVES yes`
gloss) are a cleaned transcription of the PREPARE checks rather than the
literal command lines in `memory/isolation.md` — the four substantive
results are identical; the keeper's ~5 s runtime is fine.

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
