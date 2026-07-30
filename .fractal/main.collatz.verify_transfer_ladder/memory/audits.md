---
name: audits
desc: The in-loop audit ledger — one verdict entry per iteration's central product.
tags: []
sources: []
created: 2026-07-30T20:01:17Z
updated: 2026-07-30T20:01:17Z
---

# audits

***

## claude-fable-5 — Thu Jul 30 20:01:17 UTC 2026 — 57.1

- **Central product:** the verdict-bearing verification report
  `REPORT.md` (node dir), Lots 1–2 of the transfer-ladder docket, each
  closed `refuted-as-stated`, with keeper harnesses
  `harness/exact_transfer_audit.py` and `harness/reproducibility_audit.py`
  and `RECORD.md` pointing at sections and legs.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason (what was re-run fresh in `tmp/audit/`, judged by printed
  output):**
  1. Fresh `git archive` extraction of both lots; keeper
     `exact_transfer_audit.py --max-n 6000` rerun printed the identical
     verdict-bearing lines: Lot 1 stall
     `r_75=r_76=50549900000907449615000653288161807513069645792263573402069269217279`,
     contracting period `(d,g)=(1,2)` fixed point `3/5`, band 5927,
     `j=81`, Lot 2 counts `2768`/`2995/5927`/bits `16326/16324/16298`.
  2. Frozen `mantissa_layer.py` rerun fresh: printed `16000` hops, `1088`
     words, `6487200` odd seeds vs pinned advertised `8,000`/`270`/`231,672`
     (read from pinned bytes directly); fresh `report.json` carries
     `"arithmetic": "exact int/Fraction, no floats"` beside float
     `336.5685729980469`.
  3. Frozen Lot 2 `main.py --max-n 6000` rerun fresh: `PASS` line printed;
     fresh `report.json` contains 0 hits for the ten lead tokens
     (`2995`, `16326`, `16324`, …) against the pinned "Every number the
     lead states is printed or written" sentence.
  4. `reproducibility_audit.py` rerun against MY fresh outputs: all three
     defects exhibited.
  5. Red-gate mutant (`red_fires += 0`, one-line diff verified against
     pinned bytes) rerun fresh: still `OVERALL PASS` — the ungated family
     exhibit is real.
  6. Injected-failure legs `band` and `affine` rerun fresh: both fail on
     their named exact inputs (`j=81`; `(9,4,5,3,8)` mutant RHS `35`) —
     the legs are not decoration.
  7. Live ledger read myself (`git show main.collatz:math/lemmas.md`):
     L579/L568/L573/L205 tier 0, L260 tier 2, L683/L325/L379 etc. tier 1,
     L527/L528/L529 open — matching both (e) sections; pinned pages carry
     the attacked sentences at the cited spots (Lot 1 strict-rise and
     cycle-closure sentences; L579(iv)–(vi) consumption; Lot 2 "now
     excluded" citing `band_to_digit_transfer`).
  - Contract check: header block, Independence (four isolation results as
    command output), per-lot (a)–(e) with 16 checklist items each,
    verdict words spelled in full, disjointness named (certified-log
    intervals / balanced product tree / Newton–Hensel terminal inversion /
    downward truncation vs the lots' forward routes), batch-internal
    dependency rule applied to Lot 2(e) as verify.md states it. RECORD.md
    stamps and pointers verified. No report-killer found: every claimed
    attack is exhibited and reproduces; no tautological leg found.
- **Fingerprint (audited-state token, computed after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
  claim-bearing corpus surface outside the node tree is untouched, as a
  verify steward's must be. Exact command run:

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder"
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## claude-fable-5 — Thu Jul 30 21:00:23 UTC 2026 — 57.2

- **Central product:** the Lot 3 (`band_to_digit_transfer`) section of the
  verdict-bearing report `REPORT.md` (node dir), lines 1432–2529, closed
  `refuted-as-stated`, with keeper `harness/band_digit_transfer_audit.py`
  and `RECORD.md`'s Iteration 57.2 block pointing at section and leg.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason (what was re-derived and re-run fresh in `tmp/audit/57.2/`,
  judged by printed output):**
  1. Fidelity of every attacked sentence checked against pinned bytes
     (`git show 363fde28…:<page>`): the boxed CAP law's "for every
     K ≥ 1 … never fires" is verbatim at page lines ~227–230; the
     θ-family is quantified "For 0 < θ < 1" with strict `δ_j ∈ (0,1)`
     and the Gelfond–Schneider clause assuming `x^θ` algebraic (lines
     ~269–296); the boundary sentence advertises "every K ≤ 25" while
     frozen `main.py` leg 11 loops `range(2, 24)` with predicate
     `2**Kk >= Phi2[pK]`; the fence page exhibits the periodic member
     `10(110)^m`.
  2. Witness arithmetic re-verified independently: CAP at
     `(γ,h,K)=(1/4,1,1)` — `Φ(2)^4 = 2^6 = 64 < 256 = 4^4`, hypotheses
     hold (`Φ(n)=2^(1+n/4) ≥ 2^(n/4)`, `p_w(K)=2^K`); middle-row —
     `F_θ(3) = (7μ−10+3(2−μ))/(μ−1) = 4` exact,
     `2^(7μ−10) = 3^7/2^10 = 2187/1024` equals the page's LHS at
     `(a,x)=(4,3)`; integer certificates `3^7>2^11`, `3^70<2^111`,
     `(11/10)^10<3`, `3^12>2^19`, `13·25>256` all re-checked; witness θ
     lies in the family's range (`J₀=2`, `θ<2λ−1`, `θ<θ*`).
  3. Keeper rerun fresh at its recorded command; output byte-identical
     to the recorded stdout (`cmp` → IDENTICAL); terminal line
     `BAND_DIGIT_TRANSFER_AUDIT PASS reproduced=firing+greedy+theta_1_4
     refuted=cap_every_K+middle_every_real_theta`; FAIL INPUTS line
     names each leg's failing input.
  4. Tautology probe: mutated copy (`p39 == 130`) in `tmp/audit/57.2/`
     exited 1 printing `FAIL count=1 ['greedy measured parity complexity
     p_w(39)=129']` — the legs bind; no pass-regardless leg found.
  5. Live-ledger (e) spot-checks match my own reads
     (`git show main.collatz:math/lemmas.md`): L260 tier 2, L268 tier 1,
     L527/L528/L529 open, L568 tier 0.
  - Contract check: (a)–(e) + Independence present; checklist items each
    carry a verdict; verdict word spelled in full; surviving core named;
    no self-promotion ("remains tier 0 here"). Execute record stamped
    57.2. No report-killer found: every claimed attack is exhibited with
    printed output and exact integers.
- **Fingerprint (audited-state token, computed after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
  claim-bearing corpus surface outside the node tree is untouched, as a
  verify steward's must be. Exact command run:

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder"
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
