---
name: audits
desc: The attached audit seat's verdict ledger, one entry per iteration.
tags: []
sources: []
created: 2026-07-30T14:20:01Z
updated: 2026-07-30T14:20:01Z
---

# audits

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
