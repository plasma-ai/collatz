---
name: audits
desc: The attached audit seat's verdict ledger — one entry per iteration, verdict and fingerprint.
tags: []
sources: []
created: 2026-07-30T03:59:42Z
updated: 2026-07-30T03:59:42Z
---

# audits

## claude-fable-5 — 2026-07-30T03:59:42Z — 36.1

- **Central product:** the L591 adjudication in `memory/report.md` — verdict
  `refuted-as-stated` on the fixed-type c=0 infinite-affine-family consequence
  sentence — with the preserved harness under `harness/` and two findings
  radios (`E3FF87BC` refuting, `0B812D1B` ancillary depends_on omission).
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  1. The attacked sentence exists verbatim in the pinned bytes (my own
     `git show` extraction, `tmp/audit/L591_index.pinned.md` lines 315–319,
     degenerate-case ledger item 5), inside interface C3 whose wording fixes
     positive integers `(mu, mu', c)`. The exhibited attack is arithmetically
     airtight: two solutions of `2^a mu = 3^b mu'` force
     `2^(a-a') = 3^(b-b')`, and unique factorization (equivalently 2-adic and
     3-adic valuations, which pin `a` and `b` outright) forces at most one
     exponent pair — so "an infinite affine family can occur" is false as
     stated. The pinned checklist's "Consequence sentences are claim
     surfaces" pattern makes that sentence an independently refutable
     surface; the report's (d) preempts the only charitable alternative
     reading (varying `(mu, mu')` changes the object the sentence fixes).
  2. Report contract held clause by clause against the pinned
     `wiki/nodes/verify.md`: all mandated second-level headings present in
     order; L591 (a)–(e) complete; all 16 checklist items (8 canonical modes
     + 8 named patterns) carried verbatim with per-item verdicts; verdict
     word spelled in full; no tier asserted anywhere (grep clean); header
     block and independence section carry the four isolation facts from
     command output, the sealed-inbox UUID `89CBF5E6`, and the empty
     subscription check; pending rows explicitly PENDING, batch ordering
     stated — nothing silently dropped.
  3. Load-bearing evidence re-run fresh in `tmp/audit/` by this seat, judged
     on output printed now: `harness/l591_source_constants.py` green exit 0
     (margin interval `[0.001387711331890, 0.001387711331891)` brackets the
     card's ~0.0014 annotation); `--mutate height_factor2` exit 1 failing
     first at `N=50, k=1, m=2^50-1`; `--mutate yu_uniform` exit 1 with
     exactly `B3_is_only_the_n_le_7_branch` red;
     `harness/l591_interface_stress.py` green exit 0 covering the standing
     boundary family `2^N-1, 2^N-3, 2^N-5` at N=50/100/500; `--mutate
     fake_cap10` exit 1 failing first at `N=50, k=5, m=2^50-5, O=3654389,
     v2=27`. Author evidence re-run from MY OWN fresh `git archive`
     extraction (not EXECUTE's): all PASS lines, near-convergents
     `12/19, 53/84`, `v2 max 12 at (b,m)=(18,249)`, exit 0.
  4. Both report-killers hunted and absent: the claimed attack is exhibited
     (not asserted), and no leg passes regardless — every leg has a named,
     demonstrated failing input (the three red runs above, re-produced by
     this seat).
  5. Radios verified on the wire via `fractal radio sent`: UUIDs `E3FF87BC`
     and `0B812D1B`, priority 7, recipient `main.collatz.g1`, bodies
     consistent with the report; the refuting radio correctly states no
     L577(C)/(D) tripwire.
  6. Float-leak scan of both legs clean (no floating-point in decisive
     comparisons; README states the exact-arithmetic discipline and the
     structural disjointness: inverse certified-exp bisection vs the
     author's forward atanh series; target-first 2-adic lifting vs forward
     rectangular enumeration).
- No tracked-file label correction needed: the refuted text lives in the
  judged frozen artifact (another branch's committed bytes), not in this
  node's tracked surfaces; the node's own pages state the verdict honestly.
- Fingerprint: appended below after all writes.

### Fingerprint

- Command run verbatim (with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a`):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  the tracked project diff outside memory and the node tree is empty and no
  untracked project file exists outside them — the corpus surface is
  untouched, exactly as the verify profile requires).

## claude-fable-5 — 2026-07-30T05:05:37Z — 36.2

- **Central product:** the L592 and L593 adjudications in `memory/report.md`
  — both verdicts `refuted-as-stated`, filed with complete (a)–(e) sections
  — plus the preserved harness legs (`harness/l592_bridge_height.py`,
  `l592_author_cap_probe.py`, `l593_financing.py`,
  `l593_author_blindspot.py`), their logs, and six radios (`0723B614`,
  `29EAE1CE`, `33D192FD`, `0A975550`, `EB053B8F`, precision correction
  `F37170CD`).
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts by this seat, never the record's self-assessment:
  1. Every attacked surface exists verbatim in MY OWN fresh `git archive`
     extraction at the pin (`tmp/audit/36.2_audit_seat/`, sha256-matched
     against EXECUTE's copies): the L592 `_proof.md` note "the evidence
     prints `K_M(200 C_M) = 3`" (lines 119–120) beside the definition
     `C_M = C_A log3 log2 max(log M, 0.16)` (line 94) and (3.2); the frozen
     `H0_M(Q, cm, cap=400)` looping `range(1, cap+1)` and returning `best`
     with no exhaustion raise (evidence lines 190–202) against the
     checklist's verbatim "never return the cap artifact as if certified";
     `C_M_lower()` as a strict lower surrogate (lines 76–82); the L593
     evidence card's "for every tested anchor the first later pd anchor is
     the first future maximizer and the first-attainer..." (lines 31–32)
     against `probe_cluster.py`'s `if Q[i] > 0:` guard on `first_arg`
     (line 75) and the `Q[i] > 0`-guarded A1 comparison (line 98).
  2. The L592 verdict's central arithmetic re-derived independently of both
     the author and EXECUTE routes: exact `Fraction`-interval bounds give
     `2^49 < 200·C_3 + 1 < 2^50`, so
     `K_3(200 C_3) = floor((75 − log2(t))/9)` with the value in
     `(25/9, 26/9)`, i.e. exactly 2, never 3; the surrogate satisfies
     `200·C_M_lower() + 1 < 2^48`, explaining the printed 3. The author's
     `height_recursion_law/main.py`, re-run fresh from MY extraction,
     prints `K_M(200C_M)=3` and exits 0 — the quoted-but-false surface is
     real. Since `_proof.md` is part of the commissioned subject and
     `K_M(200 C_M)` is strictly decreasing in `C_M` (so ≤ 2 for every
     admitted `M ≥ 3`), the sentence has no true reading as a value claim.
  3. Load-bearing legs re-run fresh with direct exit-code capture, judged
     on output printed now: `l592_bridge_height.py` green exit 0 (nine
     standing-boundary inputs, collision certificates); mutations
     `repair_km_note`, `repair_h0_cap`, `drop_carry`,
     `threshold_denominator` all exit 1 at named first failures;
     `l592_author_cap_probe.py` against MY extraction exit 1
     (`reported_H0=400` vs certified `K_M(T(401,Q)) ≥ 401`);
     `l593_financing.py` green exit 0 (26,775 zero-clearance roles, 825
     ties, 133,610 ledgers, 144 boundary hops), mutations
     `drop_boundary_carry` (first hop from `2^50−1`, actual carry 7),
     `drop_clip`, `exclusive_tie` (seed 27, ρ=18) all exit 1;
     `l593_author_blindspot.py` against MY extraction exit 1 with the full
     seed-259 witness (Q=0, immediate score −7, true first attainer index
     2 at time 7 score −5, frozen `first_arg=None`, `failures=[]`). An
     early apparent exit-0 on two mutations was this seat's own pipeline
     artifact (`$?` after `| tail`), corrected by direct capture — not a
     product defect.
  4. Report contract held clause by clause against the pinned
     `wiki/nodes/verify.md`: all 33 mandated second-level headings in
     order; 16 checklist items (8 canonical modes + 8 named patterns)
     carried verbatim per filed claim with per-item verdicts; verdict
     words spelled in full; zero `tier` mentions in the report (grep
     clean); exactly 12 PENDING lines confined to L598/L597; batch
     ordering updated to name L591→L592→L593 adjudicated in order; the
     Independence section carries the four filing-time isolation facts,
     the empty subscription check, and the single sealed UUID `89CBF5E6`.
  5. The (e) filings verified against MY OWN live read
     (`git show main.collatz.g1:math/lemmas.md`, parent HEAD
     `5089909031`): L577–L580 and L591 `proved` tier 0, L428/L527 open,
     L29/L305/L328/L379/L381 tier 1 — matching the report; the contract's
     letter "a tier-0 load-bearing citation fails the claim's audit
     outright" read verbatim at the pin; L580's material use verified in
     the pinned statement (display (1.1) named "L580's iterated bridge
     identity") against `depends_on: [L591, L328, L379, L577, L578, L579,
     L381]` — L580 absent, as the finding says; L577's load-bearing use in
     L593 verified (11 statement citations). The batch-internal L591 rule
     is filed under both readings (rule-as-written fail; localized
     C1-survived), matching the plan's PLAN-time ruling.
  6. Both report-killers hunted and absent: every claimed attack is
     exhibited and was reproduced by this seat; every leg has a named,
     demonstrated failing input (the reds above). Radios verified on the
     wire via `fractal radio sent`: all six UUIDs at priority 7 to
     `main.collatz.g1`, subjects consistent with the filed findings; the
     L577(C)/(D) tripwire correctly not triggered (the repaired L577(C)
     max was confirmed, not contradicted).
- No tracked-file label correction needed: the refuted text lives in the
  judged frozen artifact (another branch's committed bytes), not in this
  node's tracked surfaces; the node's own pages state both verdicts with
  the surviving cores precisely delimited.
- Fingerprint: appended below after all writes.

### Fingerprint (36.2)

- Command run verbatim (with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a`):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  the tracked project diff outside memory and the node tree is empty and no
  untracked project file exists outside them — the corpus surface is
  untouched, exactly as the verify profile requires).

## claude-fable-5 — 2026-07-30T06:09:20Z — 36.3

- **Central product:** the L598 and L597 adjudications in `memory/report.md`
  — both verdicts `refuted-as-stated`, filed with complete (a)–(e) sections
  — plus the docket-closing `## Batch ordering`, refreshed Header and
  Independence, the preserved harness legs (`harness/l598_bank_trio.py`,
  `l598_author_cap_probe.py`, `l598_author_coverage_probe.py`,
  `l597_flat_family.py`), their logs, three finding radios (`BBCA1BCF`,
  `D6690BD0`, `BA2EF324`), the notation correction (`27CE944A`), and the
  report-ready radio (`320B4020`) carrying all five full-word verdicts.
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts by this seat, never the record's self-assessment:
  1. Every attacked surface exists verbatim in MY OWN fresh `git archive`
     extraction at the pin (`tmp/audit/pin363/`): L597's `WHAT IT WALLS`
     paragraph carries the literal universal quantifiers the report attacks
     ("no counting or equidistribution argument over finitely many adaptive
     cosets can force the novelty factor above 1 … the dead class is any
     exit-price bar derived from the joint satisfaction of finitely many
     adaptive congruences"), with novelty defined as `(2^g−1)/gcd(m,m')`;
     L598's card names NBT-Q a CANDIDATE PROOF inside the statement, carries
     the census sentences, and declares `depends_on: [L328, L379, L29,
     L577]` with the proof consuming L577(A)(D).
  2. The decisive L597 attack is exhibited and arithmetically airtight — I
     re-derived it by hand and by machine. For `m = 24t+7` with
     `9t+3 ≡ 2^(D−1) (mod 2^D)`: `3m−1 = 4(18t+5)` forces gap exactly 2;
     `v2((18t+5)+1) = 1+v2(9t+3) = D` forces landing depth exactly `D`;
     `m'·2^(D+2) = 4(18t+6) = 72t+24 = 3m+3` is THEOREM U's hop form at
     `d=1, g=2`; `gcd(m,m') | 3` with `m ≡ 1 (mod 3)` forces novelty exactly
     3; `m' < m` gives full displayed payment 3 at unbounded reset `3D−4`.
     At `D=2` the tuple is `(t,m,m') = (3,79,15)` — checked by hand. One
     fixed source coset plus one finite adaptive landing coset per `D`
     therefore forces novelty above 1, falsifying the wall sentence on its
     literal quantifiers; the report's (d) preempts the narrower charitable
     reading and the pinned door record (line ~442) confirms the
     local-witness/derivation distinction the wall sentence overreaches.
  3. Load-bearing evidence re-run fresh in `tmp/audit/` by this seat, judged
     on output printed now: `l597_flat_family.py` green exit 0 (500
     saturated rows, gap counts 167/166/167, reset 5..2500; 499 coset rows
     all novelty 3, first row `(D,t,m,mp)=(2,3,79,15)` payment 3; 9 boundary
     hops); `--mutate deny_coset_force` exit 1 failing at `fixed_coset D=2,
     (t,m,mp)=(3,79,15)`; `--mutate drop_carry` exit 1 at `boundary N=50,
     offset=1, actual_carry=7`. `l598_bank_trio.py` green exit 0 (exhaustive
     landing cap d'≤632, exactly the three stated frozen solutions, E
     iterates 103/127/444/6627434399, 98/99 crossover certificate, 5050
     block ledgers, 72 boundary hops); `--mutate wrong_e4` exit 1 at D=444;
     `--mutate weaken_ceiling` exit 1 on the sharp ledger
     `[6627434399,444,127,103,99]` N=4>3; `--mutate drop_carry` exit 1 at
     N=50, offset=1, hop=0. Both author-code probes re-run fresh against my
     own extraction: cap probe exit 1 (12,750 exhausted streams at cap 100
     while the pinned control prints GREEN, exit 0, totals 890745/12958/
     14/293); coverage probe exit 1 (mutated `E(444)=6627434400` in a temp
     copy — the pinned control prints the false iterate with
     `failure_count=0`, GREEN). Every number matches the report.
  4. The (e) filings are grounded in the contract's own words, checked at
     the pinned `wiki/nodes/verify.md`: "a tier-0 load-bearing citation
     fails the claim's audit outright." My own live-ledger reads
     (`git show main.collatz.g1:math/lemmas.md`): L577 tier 0 (consumed by
     L598's statement and proof) and L428 `open` (declared on L597's card as
     consumed cofactor-law machinery) — the report files the dual reading
     for L428 exactly as the contract prescribes. L328/L379/L29 stand at
     tier ≥ 1 live. The NBT-F constant bookkeeping closes exactly: L328's
     measure `1/(360·q^{14.3})` at `(p,q)=(A,d)` gives
     `1/(360·d^{13.3}) < 3·2^{−d'}`, i.e. `2^{d'} < 1080·d^{13.3}`, whose
     tenth power is the displayed crash bound — the report's (c)1
     re-derivation is sound.
  5. Report contract held clause by clause against the pinned
     `wiki/nodes/verify.md`: 33/33 mandated second-level headings in exact
     order; 16/16 checklist items per claim with per-item verdicts; three
     weakest steps re-derived per claim; strongest attacks exhibited, not
     asserted; `## Batch ordering` states the internal-citation outcome
     under L591's verdict; verdict words spelled in full everywhere
     (12 occurrences, no abbreviation); no tier asserted anywhere (the one
     grep hit is the substring "de-pending" inside "depending", a false
     positive); Header and Independence carry the four isolation facts from
     command output, the empty subscription table, and the single sealed
     arrival `89CBF5E6`.
  6. Both report-killers hunted and absent: every claimed attack is
     exhibited and reproduced by this seat, and no leg passes regardless —
     each has a named failing input demonstrated red in my own re-runs
     (five disjoint-leg mutations plus two author-code probes).
  7. Radios verified on the wire via `fractal radio sent`: `BBCA1BCF`,
     `D6690BD0`, `BA2EF324`, `27CE944A`, and report-ready `320B4020` whose
     subject carries all five verdicts in binding order, each
     `refuted-as-stated`; the L577(C)/(D) tripwire correctly did not fire —
     no finding forces a repair to L577's max entries or hop form.
- No tracked-file label correction needed: the refuted text lives in the
  judged frozen artifact (another branch's committed bytes), not in this
  node's tracked surfaces; the node's own pages state the verdicts honestly.
- Fingerprint: appended below after all writes.

### Fingerprint (36.3)

- Command run verbatim (with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a`):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_a/.fractal/main.collatz.g1.verify_mint_wave_a/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  the tracked project diff outside memory and the node tree is empty and no
  untracked project file exists outside them — the corpus surface is
  untouched, exactly as the verify profile requires; the report and harness
  live under the node's own tree, outside this hash, per the profile).
