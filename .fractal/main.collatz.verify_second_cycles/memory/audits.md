---
name: audits
desc: |
  The node's audit ledger: one entry per iteration, appended by the
  attached AUDIT seat the moment its verdict is reached.
tags: []
sources: []
created: 2026-07-31T15:24:08Z
updated: 2026-07-31T15:24:08Z
---

# audits

## claude-fable-5 — 2026-07-31T15:24:08Z — 107.1

- **Central product:** `REPORT.md` Lot A (ALET) section — second-cycle
  verification of the pinned package at
  `math/spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/`
  (pin `009a3af42b189bd38eb6cf0a99a102c5c69b9313`), closing with the verdict
  **refuted-as-stated**, riding the exact counterexample `d=(1,2), g=(1), N=1`
  against LEMMA 2's mantissa consequence.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason, concretely:**
  1. Contract check clause by clause against `wiki/nodes/verify.md`: header
     block (vehicle, branch, pin, rooted paths) present; Independence carries
     the four isolation facts as command output plus the subscription
     forensics and empty-inbox listing; (a) restatement carries the
     quantifiers, rung labels, and fences; (b) all 8 canonical modes and all
     8 named patterns answered item by item, the two pointed-elsewhere
     disciplines addressed; (c) three weakest steps re-derived; (d) attack
     exhibited with preserved runnable legs, exact rerun commands, printed
     output, and failing inputs named; (e) evaluated against the live ledger
     via `git show main.collatz:math/lemmas.md`; verdict word spelled in
     full; Lot B honestly `PENDING`. No missing part; not void.
  2. The refuted sentence exists verbatim in the pinned `_index.md` (LEMMA 2:
     "— i.e. `a^a_N` is that seed's mantissa at the `N`-th anchor"), and the
     proof's silent step ("realizes the anchor word through stage N ... i.e.
     realizes the parity prefix") is exactly the transport the witness
     breaks.
  3. Hand re-derivation by this seat, independent of all legs: P=3, Q=8, C=1,
     rbar = [-3^{-1}]_8 = 5, a^a_1 = (15+1)/8 = 2 (even); canonical seed
     2·5-1 = 9, orbit [9,14,7,11,17,26], prefix 1011, v_2(x_2+1) = v_2(8) = 3
     ≠ declared depth 2, x_4 = 17 odd (not the block exit); same cylinder
     seed 25 = 2·13-1 realizes the exact word with depth 2 and odd mantissa
     5. The counterexample is arithmetically sound and in-scope (positive
     depths/gaps, N ≥ 1).
  4. Fresh re-runs in `tmp/audit/` by this seat, printed output read:
     `anchor_mantissa_counterexample.py` → 5 PASS rows +
     `LOT_A_REFUTATION_CERTIFICATE_PASS`, exit 0;
     `repro_disjoint.py --max-seed-bits 17` → identical counts to the report
     (131072/2359296/2228224; 54486/4974/12108/7134; terminal_even 22888,
     smallest (1,2),(1),1,5,2) + `LOT_A_SECOND_REPRO_PASS`, exit 0; both
     mutations fired nonzero with the named first witnesses;
     `mutation_teeth.py` fresh from a new pin extraction →
     `MUTATION_TEETH_PASS count=17`, exit 0.
  5. Report-killer hunt: the claimed attack IS exhibited (rerun above); the
     certificate leg is content-bearing, not tautological — it recomputes
     coordinates by modular inverse, walks the orbit under T, and exits 1 on
     the named failing inputs (e.g. if seed 9 actually had depth 2 at time
     2, or if a^a_1 were odd). `attack_list_prefreeze.md` SHA-256 matches
     the report (`52d184a3...c3be17`); `RECORD.md` points at the section and
     legs.
- **Notes (no label correction needed; tracked corpus surface untouched):**
  the mid-run priority-6 finding radio to `main.collatz` (UUID `D89F223B`)
  preceded this audit — sanctioned by verify.md's findings-route-by-radio
  rule, but the completion radio must still carry both lots' verdicts in its
  subject. Pre-existing corpus reflint/wiki-lint failures (dangling
  `main.out` link under L528's `escape_time_complexity_floor` evidence index,
  plus an unrelated missing index) are parked gate findings for COMMIT — HEAD
  is the pin and tracked status is empty, so none is this node's.
- **Audited-state fingerprint (recorded last, after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
  claim-bearing corpus surface outside the node tree and memory is untouched —
  no tracked diff, no untracked project files). Exact command run:

  ~~~
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycles/.fractal/main.collatz.verify_second_cycles" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycles/.fractal/main.collatz.verify_second_cycles/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_second_cycles/.fractal/main.collatz.verify_second_cycles/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ~~~
