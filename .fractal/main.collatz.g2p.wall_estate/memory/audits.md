---
name: audits
desc: |
  The node's audit ledger: one entry per iteration from the attached
  REVIEW seat, each with model stamp, timestamp, iteration label, central
  claim, verdict, and the audited-state fingerprint.
created: 2026-07-29T23:44:56Z
updated: 2026-07-29T23:44:56Z
---

# audits

## 21.1 — 2026-07-29T23:39:34Z — claude-fable-5 (attached REVIEW seat)

- Model stamp: claude-fable-5 (Fable 5), attached REVIEW seat.
- Iteration label: `21.1`.
- Record stamps: all three current and right-model — `tmp/attack/SUMMARY.md`
  first line `21.1`; `tmp/converge/CONVERGENCE.md` `21.1` + `claude-opus-5`
  (matches the `steps/04-CONVERGE.md` pin); `tmp/resolve/RESOLUTION.md`
  `21.1` + `claude-fable-5` (matches the `steps/05-RESOLVE.md` pin). Full
  audit subject stands; no record failures.
- **Central claim audited**: Theorem R1 + Corollary R1-width (RESOLVE's
  unconditional window envelope — `|d_j|/y_j <= R_j = 4^l((3/2)^j - 1) /
  (4^l x_0 - ((3/2)^j - 1))`, hence any margin event forces
  `|mu(x_j) - 3/2| < 6 x_0^(-log_3 2)` — the result that reduces the
  margin_events door to the single archimedean avoidance obligation).
  Chosen because it is the load-bearing result the door filing, the parent
  mint radio, and iteration 2's pose all lean on, and the least
  independently-verified piece (RESOLVE's own product).
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each my own:
  - Proof re-derived by hand in this session from the stated rules, not
    from the record: ledger identity (3) (`d_{i+1} = (2^(ã_i+1) d_i +
    2^(e_{i+1}) - 1)/3` under `e_{i+1} = e_i + ã_i - a_i`) checked by direct
    substitution; the telescope (T) checked by induction (multiplier shift
    `Sã_j -> Sã_{j+1}`, new term `3^j(2^(e_{j+1})-1)`); both weight-bound
    cases (`e >= 1` via `e_{i+1} = e_0 + Sã_{i+1} - S_{i+1}` and `S >= 0`;
    `e <= 0` via `|2^e - 1| < 1`); the geometric sum `sum 3^i 2^-(i+1) =
    (3/2)^j - 1`; the companion state floor (same telescope, `-1` term);
    and the division step including the `1/(1-R_j)` ratio form. Sound.
  - R1-width numerics checked at the boundary case `l = 2, x_0 = 2^20`:
    `2R/(1-R) ≈ 8.8e-4 < 9.5e-4 = 6 x_0^(-log_3 2)`, and asymptotically
    `2 * 4^(2g) ≈ 5.57 < 6` — the stated constant holds.
  - Fresh re-run, my own invocation, printed output read
    (`tmp/review/resolve_checks_review.json`):
    `cd tmp/resolve && gtimeout 600s ../attack_venv/bin/python
    resolve_checks.py --output ../review/resolve_checks_review.json` →
    `ALL RESOLVE CHECKS PASS`, EXIT=0: R1 on 21,963 (head, l) pairs with
    the two recorded exhibits (137@6, 11072@10) recovered as the ONLY
    first-divergence events, all inside the R1 width; the three engineered
    cap-refutation heads (E = 19/22/36 > 11); the exact event-center
    identity on both exhibits; part-A stand-on checks (steer table,
    identity (3), B2, stage facts) green.

  - The R2 identity re-derived (one-line substitution
    `3^j x_j = 2^(S_j+j) x_0 - c_j`) and the head-137 center hand-checked:
    `|2^8·137 - 35801| = 729 = 3^6`.
  - Repair-draft spot-check beyond CONVERGE's walk: the refuted float
    clause is absent from both L195 draft files (grep exit 1); the
    disclosure/fence sentences present; frontmatter cores
    (status/tier/depends_on/created) byte-unchanged on both rows; L200
    draft carries the guaranteed-population fencing throughout.

- The RESOLUTION.md spot-check (movement two's boundary rule): the re-run
  above IS its one-verdict check — the record's numbers (21,963 pairs, max
  rho·x0 = 76541.5, saturation at the r=25 engineered head, two events
  only) match my freshly produced output exactly.
- Breakthrough-flag adjudication: RESOLVE's flag on R1+R3 is honest at its
  rung — a sharp unconditional arithmetic envelope where a statistical cap
  was conjectured, with the cap refuted. It is chain-verified only
  (author-side); it files nowhere, radios to the PARENT as mint-grade
  candidate per the mission fence. Root-radio criterion (survives beyond
  the authoring chain) is NOT met — my audit is the same thread, not a
  fresh-context verification. No tier asserted anywhere (all tier 0).
- Fingerprint: see addendum below.

### Addendum — audited-state fingerprint (after all writes)

Token: `f07d36073ceb689d9767e820515916d91278d728`, produced by exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The token hashes the tracked project diff (the five filed corpus files and
the three regenerated views) plus untracked project files outside the
excluded memory wiki and node tree. Computed after the filings, the label
corrections, the memory fold, and the plan post-mortem — the last write of
this REVIEW.
