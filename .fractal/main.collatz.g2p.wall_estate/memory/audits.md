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

## 21.2 — 2026-07-30T01:57:04Z — claude-fable-5 (attached REVIEW seat)

- Model stamp: claude-fable-5 (Fable 5), attached REVIEW seat.
- Iteration label: `21.2`.
- Record stamps: all three current and right-model — `tmp/attack/SUMMARY.md`
  first line `21.2`; `tmp/converge/CONVERGENCE.md` `21.2` + `claude-opus-5`
  (matches the `steps/04-CONVERGE.md` pin); `tmp/resolve/RESOLUTION.md`
  `21.2` + `claude-fable-5` (matches the `steps/05-RESOLVE.md` pin). Full
  audit subject stands; no record failures.
- **Central claim audited**: the in-window family lemma (RESOLVE's R-C.2 +
  the closed firing lemma) — for every `t == 0 (mod 4)` the head
  `(3^(t+3)+5)/16` carries an in-window `l = 2` margin event at epoch
  `t + 2` (event state `3*2^t - 1`, margin `-1`, compared window exactly
  `t + 3`), the three events of record being the members `t = 4, 8, 12` —
  the result the staged door edit's "avoidance-as-stated is unprovable"
  paragraph leans on, and the least independently-verified load-bearing
  piece (RESOLVE's own product).
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each my own:
  - Integrality re-derived: `3^(t+3) mod 16` cycles `(3, 9, 11, 1)` with
    period 4, so `16 | 3^(t+3) + 5` iff `t == 0 (mod 4)`. Members
    hand-computed: `t = 4 -> 2192/16 = 137`, `t = 8 -> 177152/16 = 11072`,
    `t = 12 -> 14348912/16 = 896807` — exactly the three events of record.
  - Spine arithmetic re-derived: `3 z_k + 1 = 2 z_{k+1}` on
    `z_k = 3^(k+1) 2^(t-k) - 1` (gap 0 through the segment); gate valuation
    `V = v2(3^(t+1) - 1) = 1` iff `t` even (LTE, `v2(3^n - 1) = 2 + v2(n)`
    for even `n`); `z_t == 4 (mod 9)` hence steer 1 = `V` (gate legality);
    `g_t = v2(3 z_t + 1) - 1 = v2(t+2)`, so `g_t = 1` iff `t == 0 (mod 4)`.
  - Firing lemma walked: companion `y_0 = 16 h_t = 3^(t+3) + 5 == 5 (mod 9)`
    steers 2 -> `y_1 = 8*3^(t+2) + 13`; `13 == 4` steers 1 ->
    `y_2 = 32*3^(t+1) + 17`; `17 == 8` steers 0 -> `y_3 = 2^6 3^t + 11`;
    induction preserves `y_j = 2^(c_j) 3^(t+3-j) + r_j` with the `r`-orbit
    steering `t`-independently while the 3-part is `>= 9`; contraction
    `q_{j+1} < q_j/3` from `q_3 = 11/64 < 1` keeps `r_j < 2^(c_j)`, so
    `bitlen(y_{t+2}) = c_{t+2} + 2` and `m(y_{t+2}) = r_{t+2} > 0` (shallow)
    against the base's `m = -1` (deep) — the mismatch fires. First-ness at
    `t + 2`: T2+T3 (drift threshold, verified by CONVERGE and RESOLVE, its
    staged check re-run green by RESOLVE from a digest-verified copy)
    preclude any mismatch at epochs with `zeta_j < 1`, and `zeta_j < 1` for
    all `j <= t+1` is machine-asserted per member (S1).
  - Window arithmetic re-derived: base word `(0,1,1,0^(t-1))` gives
    `S_j = 2`, `beta_j = t+2`, so `j + S_j = t + 4 = beta_j + 2` — the
    `l = 2` bound `beta_j + 2l - 2` with equality (last compared row) and
    the `l = 1` bound `beta_j` failed by 2 (the same state's `l = 1`
    mismatch is out-of-window; R-C.1 consistent).
  - Fresh re-runs, my own invocations from `tmp/review/` on digest-matched
    copies, printed output read: `family_firing.py --t-max 400` ->
    `FAMILY FIRING LEMMA CHECK PASSED: 100 members`, EXIT=0;
    `spine_inventory.py` at audit scale (`--t-max 120 ...`) -> S1-S6 all
    printed, EXIT=0, and my own interrogation of the produced
    `spine_audit.review.json`: 1,394 events, exactly 30 in-window, the
    in-window (head, epoch) set EQUAL to the family set `t <= 120`, zero
    in-window `l = 1`, zero in-window `m != -1`, `both_l_heads_in_window`
    empty.
  - Break hunt at the weak joints: the even-variant caveat (gate and `g_t`
    contributions sit at word indices `<= j-2`, untouched by the
    `r <= g_{j-1}` variant shift) and the first-mismatch chain (above) both
    hold; the only defect found is a LABEL inconsistency — the door-edit
    addendum's §4 still calls the family firing "a conjecture" beyond the
    verified range, written before RESOLVE's late "firing lemma, closed"
    upgrade; corrected at filing (the lemma text, not the math, was stale).
- Rung honesty confirmed: the lemma is staged at `Candidate proof`
  (awaiting adversarial audit), tier 0, chain-verified only — my audit is
  the same thread, so the root-radio criterion (survival beyond the
  authoring chain) is NOT met; mint-grade radios to the parent only
  (RESOLVE already sent 509F6475). No tier asserted anywhere.
- Consequence adopted for the filing: the door page's floor-guarded
  archimedean-avoidance arm is refuted as stated (family members above
  `2^60` at every scale, first at `t = 40`, 65 bits — visible in my re-run's
  printed S6 line); the door stays OPEN with the obligation sharpened to
  the blocking form (in-window `l = 1`, `|m| >= 5` emptiness). CONVERGE's
  C2 reading correction (the `l = 1` zero through 22 bits is a
  window-truncation artifact, not structural protection) files with it.
- Fingerprint: see addendum below (computed after all writes).

### Addendum — audited-state fingerprint (after all writes)

Token: `b2a35fde0674eb12276a0fae776cebdf692a1680`, produced by exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.wall_estate/.fractal/main.collatz.g2p.wall_estate/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The token hashes the tracked project diff (the door page, the doors-index
link-row reconciliation, and the wiki tool's deletion of L587's
`evidence/mag2_census/output/_index.md` — the upstream-purge
reconciliation named in radio 805BAAFB) plus untracked project files
outside the excluded memory wiki and node tree. Computed after the door
filing, the mint staging, the memory fold, the post-mortem, the gate
sweep (test.sh red ONLY on the inherited L587 cover-probe break, radioed
805BAAFB; all legs this iteration touched are green), and the label
corrections — the last write of this REVIEW.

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
