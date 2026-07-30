---
name: audits
desc: The attached audit seat's verdict ledger, one entry per iteration.
tags: []
sources: []
created: 2026-07-30T14:20:01Z
updated: 2026-07-30T14:20:01Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-30T16:41:41Z — 48.4

- **Central product:** the L613 adjudication completing the docket —
  `REPORT.md` sections `## L613 (a)`–`## L613 Verdict` plus the finalized
  `## Batch ordering` (mirrored in `memory/report.md`), verdict
  **refuted-as-stated**, with the preserved harness
  `harness/verify_l613.py`, five finding logs, the live dependency read,
  five finding radios (incl. the priority-9 fleet-critical Eulerian scope
  radio), the L613 verdict radio, and the all-docket report-ready radio.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified" —
  with one label correction applied below.
- **Reason.** Audited against the report contract and re-derived from
  primary bytes, never the record. Structure: the exact 27-heading
  skeleton is present in mandated order with no pending stubs; L613 (b)
  carries the full 16-item inventory with two items `refuted` (consequence
  sentences; reproducibility notes) and one named-pattern `refuted`
  (decorative leg), the rest cleared/not-applicable as verdicts; verdict
  words spelled in full; mirror equality of `memory/report.md` from
  `## Header` onward verified by my own diff. The verdict rides on prongs
  I re-derived end-to-end in my own scratch (`tmp/audit/48_4/`):
  (1) the clause (f) even-M threshold defect is real in the frozen
  subject — my own parity split of `2*ceil(sqrt(N/B_1))-1 > M` gives
  forcing iff `N > h^2*B_1` for `M = 2h`, strictly below the card's
  `((M+1)/2)^2*B_1 = (h+1/2)^2*B_1`, with the omitted interval of scaled
  length `h+1/4` containing integers for the card's own inventory values
  `M = 10^3, 10^6, 10^12`; for odd `M = 2t-1` the threshold is exact
  (`N > t^2*B_1`), matching the report's scoping; the statement's "only
  once" and the pinned proof's "i.e. as soon as" (read via `git show` at
  the pin, `_proof.md` (f)) are both false for even M. (2) The Eulerian
  scope gap is real — the pinned proof (e) constructs only the finite
  extremal word and infers the onset/rarity no-go by rotation, while the
  (b) premise is a global pair cap on an infinite mantissa stream; my own
  pigeonhole check confirms no infinite word over a fixed finite alphabet
  satisfies a finite global pair cap, so the finite word is not a model of
  the infinite-sequence premise and the finite-to-infinite step is
  unproved as frozen; the finite square-root ceiling itself is proved
  (degrees `DB`, connectivity incl. `D = 1`, length `D^2*B+1`) and the
  report scopes its survival correctly. (3) The three evidence-surface
  findings are real in the frozen bytes: 14 `check(` sites and 14 fresh
  PASS rows vs the index's "thirteen checks"; "exact" driver note vs
  `math.log(2)`/`math.log2` floats at `main.py` lines 402/408;
  `Cp_vertical_family_low_landings_are_few` gates `max_vertical <= DMAX`
  where the loop count cannot exceed DMAX — a tautology with no failing
  input. (4) The (e) prong is rule-correct: filing-time parent tip
  `cb89e6c3` recorded with the live read; `depends_on` is
  `[L29, L379, L580, L611, L612]`; L29/L379 satisfied (tier 1 live at my
  own PLAN-time read), out-of-batch L580 tier 0 fails the external rule,
  batch-internal L611/L612 fail because neither passed in this report —
  same letter of canon applied in 48.1–48.3. Fresh re-runs by this seat
  (outputs under `tmp/audit/48_4/`): independent leg 24/24 `RESULT PASS`
  exit 0 with the standing boundary family `2^N−{1,3,5}`,
  N ∈ {64,257,1024,2000} printed per-row; all six named failing inputs
  re-fired RED (`drop-loops` 22/24, the rest 23/24, all `RESULT FAIL`
  exit 1) with the report's named witnesses reproduced exactly (swap-d2:
  `2^64-1, W=1, N=50, t=80, D=47, B=1`; drop-distinctness: repeated
  source anchor 1 at k=129,130) — no leg is decoration; the frozen author
  `evidence/main.py` re-run fresh printed 14 PASS rows, `FAILURES: none`,
  exit 0, byte-identical JSON (`cmp`). All seven claimed radios exist in
  `fractal radio sent` with matching UUIDs/priorities (findings DFC835B3
  prio 9, B5D7B4EB/151513BC/53EEE390/11BEC0E8 prio 8; verdict CDC26DB3
  prio 7; report-ready 8225CF23 prio 7 naming all four verdicts) and
  findings precede the verdict, which precedes report-ready. The
  post-filing parent advance is pre-adjudicated outward integration — my
  own probes: HEAD `ce179cf4` unchanged and an ancestor of the parent
  (merge `acebacb8` integrated this vehicle's commits; parent tip has
  since advanced further to `344a0a4d`), no upstream commit entered this
  worktree, no `MERGE_HEAD`, pin resolves — recorded in the report and
  isolation memory per the standing term. RECORD.md stamp `48.4`
  verified. Radio seal held (three sealed inbox UUIDs, no KILL/STOP,
  subscriptions `[]`).
- **Label correction (applied by this seat):** the report's Independence
  section, its `memory/report.md` mirror, and `memory/isolation.md`
  stated the three passive inbox arrivals were "all … at priority 7";
  the radio metadata this seat read prints `B47D6761` at priority 5
  (`9D82A4D4` and `2CA15BF1` are priority 7). Corrected in all three
  files to state the priorities accurately; mirror re-verified identical
  after the edit. No other tracked text contradicted the evidence.
- **Fingerprint (after all writes, corrections included):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash,
  correct by design: every 48.4 product lives under the node's own tree
  or `memory/`, both excluded by the hash (`NODE_DIR` verified set, and
  `git diff HEAD --stat` excluding the node tree prints nothing), and the
  corpus surface is untouched. Exact command run, from the repository
  toplevel:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- **Central product:** the L612 adjudication added to the verification
  report (`REPORT.md` sections `## L612 (a)`–`## L612 Verdict`, mirrored
  in `memory/report.md`), verdict **refuted-as-stated**, with the
  preserved harness `harness/verify_l612.py`, the density-scale finding
  log, the dependency reads, and the three claimed radios; L613
  explicitly pending in binding order.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason.** Audited against the report contract and re-derived from
  primary bytes, never the record. Structure: the exact 27-heading
  skeleton is present in mandated order; L612 (b) carries the full
  16-item inventory mapping the canon list one-to-one in order, one item
  (`Consequence sentences are claim surfaces`) `refuted` and the rest
  cleared/not-applicable as verdicts; verdict word spelled in full, no
  abbreviation anywhere (grep clean); mirror equality of
  `memory/report.md` from `## Header` onward verified by diff; the
  Header block carries L612's rooted pin paths and harness pointers.
  The verdict rides on two independent prongs, both re-derived
  end-to-end by this seat in its own scratch (`tmp/audit/48_3/`):
  (1) the density-scale consequence defect is real in the frozen
  subject — my own `git show` of the pinned `_index.md` prints the
  Significance sentence "log B_1 = 4·18^9 = 793437161472, so
  C_M(1) ≈ exp(7.9×10^11) and the density display first bites at
  N ≳ exp(7.9×10^11) anchors", while the statement's own displayed
  modulus prescribes K_epsilon = ceil(2/epsilon) >= 2 on all of
  (0,1], so every N_epsilon contains B_2; my own exact-integer
  recomputation gives log B_1 = 4·18^9 and log B_2 = 6·30^15 =
  86093442000000000000000 from the card's B_W formula — the note's
  onset exponent is understated by a factor ~1.1e11, and C_M(1) =
  q_M^2·B_1 suppresses the unbounded q_M^2 with M a free parameter;
  the report exhibits this with exact arithmetic and scopes it
  correctly (consequence sentence false; displayed modulus formula
  intact), matching corpus precedent of refuted-as-stated on
  card-surface defects; (2) the (e) prong is rule-correct — the canon
  letter (`wiki/nodes/verify.md` lines 170–171: out-of-batch citations
  must stand at tier >= 1, no stale mark, at filing time; "a tier-0
  load-bearing citation fails the claim's audit outright") applies to
  L580(b), which the pinned statement consumes explicitly and whose
  live row this seat's own read confirms `proved`/tier 0; the
  batch-internal L611 edge fails the NODE.md ordering rule because
  L611 did not pass this report; my own live reads at parent tip
  `cb89e6c3` confirm L29/L379 tier 1, L580/L611/L612 tier 0, and all
  five cited cards pin-to-live blob-identical at their real paths
  (`math/wall/foundations/L29_divergence_dichotomy/`,
  `math/g1_tower/L379_break_rewrite_dissolved/`, and the three
  g1_tower rows). Fresh re-runs by this seat (logs under
  `tmp/audit/48_3/`): green independent leg 12/12 `RESULT PASS` exit 0
  with the standing boundary family `2^N−{1,3,5}`,
  N ∈ {64,257,1024,2000}, printed per-row anchor data; all four named
  failing inputs re-fired RED — carry-sign fails
  `endpoint_only_bridge_identity`, drop-ceiling fails
  `odd_mantissa_inventory_qM` (M=1/3/17 witnesses printed),
  quantifier-swap fails `density_quantifier_order_not_swapped`,
  shrink-modulus fails `pinned_card_density_scale_refutation` — each
  11/12 `RESULT FAIL` exit 1, so no leg is decoration; the frozen
  author `evidence/main.py` re-run fresh printed all 12 PASS rows,
  exit 0, and its generated JSON is byte-identical (`cmp`) to the
  pinned `results.json` read via `git show`. The weakest-steps
  derivations were spot-verified (block packing
  r <= 1_{r>0} + C(r,2); 1/(K_eps+1) < eps/2; the ceiling's +1
  absorbed in (C_M+1)/N). All three claimed radios exist in
  `fractal radio sent` with matching UUIDs/priorities and the findings
  (`90CA29F0` id 906, `F793865A` id 908, prio 8) preceding the verdict
  (`FE9EEC27` id 914, prio 7); no premature all-docket report-ready
  signal. RECORD.md stamp `48.3` verified. Radio seal held (same two
  sealed inbox UUIDs, subscriptions `[]`). No label correction
  required.
- **Fingerprint (after all writes):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash,
  correct by design: every 48.3 product lives under the node's own tree
  or `memory/`, both excluded by the hash, and the corpus surface is
  untouched. Exact command run, from the repository toplevel:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## Claude Fable 5 (claude-fable-5) — 2026-07-30T15:06:57Z — 48.2

- **Central product:** the L611 adjudication added to the verification
  report (`REPORT.md` sections `## L611 (a)`–`## L611 Verdict`, mirrored
  in `memory/report.md`), verdict **refuted-as-stated**, with the
  preserved harness `harness/verify_l611.py`, the source-fidelity logs,
  and the two claimed radios; L612/L613 explicitly pending in binding
  order.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason.** Audited against the report contract and re-derived from
  primary bytes, never the record. Structure: the exact 27-heading
  skeleton is present in mandated order; L611 (b) carries the full
  16-item inventory with one item `refuted` and the rest
  cleared/not-applicable as verdicts; verdict word spelled in full, no
  abbreviation anywhere (`RAS`/spaced variants grepped absent); mirror
  equality of `memory/report.md` from `## Header` onward verified by
  diff; the Independence section carries the four isolation facts from
  command output plus the sealed UUID inventory (`9D82A4D4`, `2CA15BF1`)
  and the empty-subscription check. The verdict rides on one finding,
  which this seat re-derived end-to-end from pinned bytes in its own
  scratch (`tmp/audit/48_2/`): (i) my own `shasum -a 256` over
  `tmp/l611_external_sources/*.pdf` reproduces all three digests of the
  card's pinned `evidence/assets/SHA256SUMS` exactly, so the judged
  carrier bytes are the card's pinned bytes; (ii) my own fresh pypdf
  extraction of carrier page 2 prints equation (1.3) as
  "∑_{i∈I} a_i x_i ≠ 0 for each non-empty subset I of {1, . . . , r}"
  for the n-term equation (1.2) — the rank symbol where the term count
  belongs; (iii) my own extraction of ESS page 1 prints the convention
  over "every nonempty subset I of {1,...,n}"; (iv) the pinned card
  (frozen `_index.md` lines 82–89) asserts the carrier "gives the same
  formula and nondegeneracy convention" and that "No formula or
  hypothesis discrepancy remains" — false as written: the index-set
  seam is printed in the pinned carrier and the card silently
  normalizes it while disclosing only the field-generality seam. The
  report exhibits (not asserts) this attack and scopes it correctly
  ("evident source typo, not a counterexample to ESS"; ESS import, E–G
  precursor, B_W specialization survive), matching corpus precedent of
  refuted-as-stated on card-surface defects. The failed counter-attacks
  in (c)/(d) were spot-verified: ESS page 2 states Theorem 1.1 with the
  uniformity paragraph source-literal; page 4's "n ≥ 3 ... is new"
  sentence marks novelty, not a hypothesis; page 12 proves via the
  n = 1 base case — so no hidden n ≥ 3 restriction, as the report says.
  Fresh re-runs by this seat (logs under `tmp/audit/48_2/`): green leg
  9/9 `RESULT PASS` exit 0 with the standing boundary family
  `2^N−{1,3,5}`, N∈{64,257,1024,2000}, log B_1 = 793437161472 = 2^11·3^18,
  W=1 rank 3; all three named failing inputs re-fired RED — rank-two
  6/9, n-ge-3 8/9, carry-sign 8/9, each `RESULT FAIL` exit 1 — so no
  leg is decoration; author `evidence/main.py` re-run fresh from the
  frozen extraction printed nine PASS rows, the honest optional-source
  SKIPPED line, 3106 hops, exit 0, and its generated JSON is
  byte-identical (`cmp`) to the pinned `results.json`. The (e) facts
  were re-read by this seat: pinned `depends_on: []`, pin-to-live L611
  card diff empty, live ledger row `proved`/tier column 0 — the
  vacuous-(e) reading and the batch-ordering consequence (L612's
  batch-internal citation cannot be satisfied by a failed L611 as
  filed) are correct. Both claimed radios exist in `fractal radio sent`
  with matching UUIDs/priorities and the finding (`5CB8E4B8`, prio 8,
  id 893) preceding the verdict (`CBE31A99`, prio 7, id 898); no
  premature all-docket report-ready signal. RECORD.md stamp `48.2`
  verified. The optional bounded external fetches stayed in node
  scratch, were treated as data, matched the card's own manifest pins,
  and entered no corpus surface — in-scope for auditing a card note
  that is itself part of the subject. No label correction required.
- **Fingerprint (after all writes):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash,
  correct by design: every 48.2 product lives under the node's own tree
  or `memory/`, both excluded by the hash, and the corpus surface is
  untouched. Exact command run, from the repository toplevel:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## Claude Fable 5 (claude-fable-5) — 2026-07-30T14:20:01Z — 48.1

- **Central product:** the L610-bearing verification report (`REPORT.md`
  at the node root, twin verdict sections in `memory/report.md`) with its
  preserved harness `harness/verify_l610.py` and logs; L610 verdict
  **refuted-as-stated**, L611–L613 explicitly pending in binding order.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason.** Audited clause-by-clause against `wiki/nodes/verify.md`:
  all 27 mandated second-level headings present in order; header block
  carries vehicle/branch/pin/rooted paths/harness path; independence
  section carries the four isolation facts from command output, the
  sealed-inbox UUID inventory (`9D82A4D4`, `2CA15BF1`), and the empty
  subscription check. Part (b) maps one-to-one onto the canonical
  checklist's 16 items (8 modes + 8 named patterns), not-applicable filed
  as verdicts; the two pointed-elsewhere disciplines are correctly absent
  as (b) line items (advisory: future rows could name them checked —
  no ensemble statistics occur here, and the one evidence-clause finding
  is filed where it bites). Parts (c)/(d) re-derive and EXHIBIT the
  attacks. The verdict rides on two independently verified defects, both
  re-checked by this seat from primary bytes, not the record:
  (1) the fixpoint-side-condition direction defect is real in the frozen
  author code — `main.py` line 233 builds `c_hi_at_1` from upper
  numerators over `LN3LO` and lines 234–236 use it in the `c_M >= e^11` /
  `v >= 21` LOWER-bound checks; `resolve_recheck.py` lines 254–257 repeat
  it with `c1_hi` — so the card's certification note is false as stated;
  (2) the (e) rule's letter — "a tier-0 load-bearing citation fails the
  claim's audit outright"; out-of-batch citations "must stand at
  tier >= 1" — applies: this seat's own filing-time reads confirm live
  L591 `proved`/tier 0/no stale mark (L29/L328/L379 tier 1, L580 tier 0
  but positioning-only, correctly ruled a non-edge), and the seed's
  dual-reading mitigation is conditioned on a moved card/tier, which did
  not fire (pin-to-live L591/L580 diffs empty). The verdict matches
  corpus precedent (dockets #3/#4: rows refuted-as-stated on surface
  defects with the mathematics surviving) and the report says exactly
  that. Fresh re-runs by this seat from the preserved harness at the
  README's stated commands (logs under `tmp/audit/`): Leg A green 27/27
  exit 0; Leg B green with byte-matching counts (762 seeds, 2,711 unique
  anchors, 17,615 raw steps) exit 0; Leg C green (48 skeleton hops,
  N ≤ 2000) exit 0; all three named failing inputs re-fired RED — gamma75
  fails `A:linear_point_gamma_75000000000000`, carry-sign fails
  `B:raw_T_hop_checks`, transfer-index fails Leg C — exit 1 each, so no
  leg is decoration. Author-driver reruns were additionally verified as
  preserved (`harness/logs/author_*.txt`). The four claimed radios exist
  in `fractal radio sent` with matching UUIDs/priorities (findings
  `89C15545`/`62B1AA8F` at priority 8 as they landed, verdict `8F761E4D`
  at priority 7, no premature report-ready signal). No tier is asserted
  anywhere in the report. RECORD.md stamp `48.1` verified. No label
  correction required.
- **Fingerprint (after all writes):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash,
  correct by design: every 48.1 product lives under the node's own tree,
  which the hash excludes, and the corpus surface is untouched. Exact
  command run, from the repository toplevel:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_supply_package/.fractal/main.collatz.g1.verify_supply_package/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
