---
name: audits
desc: The attached audit seat's verdict ledger, one entry per iteration.
tags: []
sources: []
created: 2026-07-30T14:20:01Z
updated: 2026-07-30T14:20:01Z
---

# audits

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
