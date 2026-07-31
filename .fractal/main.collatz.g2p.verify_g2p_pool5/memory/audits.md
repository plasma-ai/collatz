---
name: audits
title: Audit ledger
desc: Per-iteration AUDIT verdicts on this node's central products.
tags: []
sources: []
created: 2026-07-30T23:09:20Z
updated: 2026-07-30T23:09:20Z
---

# Audit ledger

## claude-fable-5 — 2026-07-30T23:09:20Z — 71.1

- **Central product:** the verdict-bearing report at `report/report.md`
  (lots 1–2 of the six-lot docket filed; lots 3–6 explicitly not yet filed)
  plus the preserved harness under `harness/`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** the report meets the contract for the filed lots, checked clause
  by clause: header block echoes the frozen-artifact block; Independence
  carries the four isolation results, the subscription removal, and the empty
  inbox UUID log; Harness index gives exact rerun commands; lots 1–2 each
  carry (a)–(e) and exactly one full-word verdict (36 lot headings, 6 per
  lot, mechanical count). Load-bearing evidence re-run fresh in
  `tmp/audit/`: `lot1_digit_reverse.py --alphabet-max 3 --hops 4` printed
  78,732 exact-tail cuts / 98,415 telescope checks with both mutations firing
  on all cuts; `lot2_backward_weld.py --max-modulus 63 --digits 6` printed
  26,780 paths / 562,380 run windows with three mutation families firing and
  the signed counterexample line. The author green gate re-run fresh from the
  extracted pin printed all eight `ok` legs and `EVIDENCE PASS`. The lot 2
  `refuted-as-stated` verdict was verified against the pinned bytes by hand:
  section (B)'s written hypotheses (`P >= 3` odd, `gcd(C,P)=1`) admit
  `C = -2`, "canonical strip" has no defining lower bound anywhere on the
  page (sole occurrence line 124–125), and at `P=3, C=-2, i=0, ell=1` the
  zero-run biconditional and `s_i < P` hold while the claimed run-end
  `[C·2^{-1}]_3 = 2 ≠ -1 = s_1` — a real counterexample to the statement as
  written, with the intended `C=C_N>0` corner application correctly reported
  as surviving. Neither report-killer present: the claimed attack is
  exhibited and reproduces; every verifier leg names a failing input and its
  mutations fire. The merge-base movement (pin `8ee55f15…` →
  `1ae4838c…`) was re-probed independently: the new base is exactly this
  node's own seed-init commit, absorbed by the parent via outward merges
  (`2a9149ad`, then parent HEAD `2d1cc5fb`), no merge commits and no foreign
  commits on this branch, pin resolves, extracted lead page SHA-256 matches
  `git show` at the pin — the standing pre-adjudication term's sanctioned
  case, proceeded through correctly. (e) for L568 re-read at filing-time
  parent HEAD `2d1cc5fb`: proved, tier 0, no stale mark — the report's
  dual-classification is honest. EXECUTE record stamped `71.1`; no `math/`,
  `wiki/`, or `helm/` writes in the tracked state; subscriptions and inbox
  empty at audit time.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-surface token: every artifact lives under the excluded node tree
  and memory, so the claim-bearing corpus surface is untouched), produced by:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5`.

## claude-fable-5 — 2026-07-30T23:48:17Z — 71.2

- **Central product:** the verdict-bearing report at `report/report.md`
  (lots 3–4 of the six-lot docket newly filed; lots 5–6 explicitly not yet
  filed) plus the two new preserved harnesses under `harness/`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** the report meets the contract for the newly filed lots,
  checked clause by clause: six mandated headings per lot (36 lot headings
  total, mechanical count), all 16 checklist rows plus the two
  pointed-elsewhere disciplines matched against the canon in
  `wiki/nodes/verify.md` with not-applicable filed as verdicts, exactly one
  full-word verdict per filed lot (report lines 266/445/705/907; none in
  the lot 5–6 stubs), header/Independence/Harness-index sections current
  for the lots-1–4 filing state. Lots 1–2 text untouched (the report diff's
  only deletions in that range are `Not yet filed.` stubs). Load-bearing
  evidence re-run fresh in `tmp/audit/`: `lot3_interface_identity.py
  --hops 9` printed 1,024 words / 9,216 exact states / 8,192 nested
  residues, both mutations firing 9,216 times, and the exact ambiguity
  tuple `(1,1,3,1,3,8,5,2,1,2,4,-1)`; `lot4_parity_certificate.py
  --hops 10 --endpoint-lifts 4` printed 20,480 states / 40,960 positive
  odd endpoint lifts / 19,770 even-b certificates with mutations firing
  10,595 and 9,885 times and both failing inputs named; the author gate
  `main.py` from the pin extraction printed all eight `ok` legs and
  `EVIDENCE PASS`. The lot 3 `refuted-as-stated` verdict was verified
  against the pinned bytes by hand: the extracted lead page hashes to the
  record's SHA-256 `3b03d659…` (equal to `git show` at the pin), its only
  `L_N` introduction is the section (C) conditional
  `a_N >= P_N 2^{-L_N}` with no minimality or existential quantifier
  anywhere on the page (grep: no `minimal`/`least L`/`smallest L`), and
  the witness arithmetic is exact (r̄=5 since 3·5+1=16≡0 mod 8, a=2, both
  L=1 and L=4 admissible, F=2 vs −1 against floor log2(16/3)=2 — the
  frozen "up to one bit" fails; sequence-level, L′=L^min+H kills the
  reverse implication). The lot 4 `refutation-failed` weakest-steps
  algebra re-derived by hand (lift identity, b_N≡m_N mod P_N via
  invertibility of Q_N mod P_N, onset, contrapositive certificate,
  infinite sufficiency from S_N≤B and H_N→∞) — sound; witnesses checked
  (8·5=40=3·13+1, 40/3≥8 and <16; m_0=1 below onset with b=1 odd). Both
  harnesses are exact-arithmetic (integers + `Fraction`, no floats) and
  structurally disjoint (terminal-first enumeration, closed-telescope
  carries, bit-at-a-time residue lifting / repeated modular halving, no
  modular-inverse oracle, backward endpoint lifts with full prefix
  reconstruction). Neither report-killer present: the claimed attacks are
  exhibited and reproduce; every verifier leg names a failing input and
  its mutations fire. (e) legs verified at filing-time parent HEAD:
  L582 proved tier 1 no stale mark (re-read myself); L596/L557 cited only
  in section (E), outside every lot — observation, not a defect: the page
  cites L596 "(tier 1)" while the live ledger holds it at tier 0, but that
  citation lives in non-lot context and the report fences it correctly.
  EXECUTE record stamped `71.2`; no `math/`, `wiki/`, or `helm/` writes in
  the tracked state; subscriptions and inbox empty at audit time; no radio
  send in EXECUTE; the final six-lot summary correctly withheld until
  lot 6 files.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-surface token: every 71.2 artifact lives under the excluded
  node tree and memory, so the claim-bearing corpus surface is untouched),
  produced by:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5 &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## claude-fable-5 — 2026-07-31T00:27:43Z — 71.3

- **Central product:** the completed verdict-bearing report at
  `report/report.md` (lots 5–6 newly filed; all six lots now carry verdicts)
  plus the two new preserved harnesses `harness/lot5_record_audit.py` and
  `harness/lot6_mechanism_census.py`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** the report meets the contract for the newly filed lots, checked
  clause by clause: six mandated headings per lot (36 lot headings total,
  mechanical count), 16 checklist rows plus the two adjacent disciplines per
  lot, exactly one full-word verdict per lot (report lines
  300/479/739/941/1089/1253; line 955's `refutation-failed` is the pool3
  record's own verdict quoted inside lot 5's restatement — the lot's subject,
  not a second verdict), header/Independence/Harness-index sections updated
  to the all-six filing state, lots 1–4 text untouched. Load-bearing evidence
  re-run fresh in `tmp/audit/`: `lot5_record_audit.py --root .` printed all
  four PASS carriers, four firing mutations, and both record defects
  reproduced; `lot6_mechanism_census.py --root . --level 14` printed six
  identical class-first tables through level 14, three firing mutations, the
  M3 nonunit exact correction products, the M4 fixture reader `7 -> -7`, and
  the L204 frontmatter edge; the frozen L302 author gate from the pin
  extraction printed five `[ok]` rows and `ALL CHECKS PASS (5 checks)`; the
  contested pool3 census leg re-run from blob-matched bytes (all four pool3
  blobs equal `git rev-parse 50226448:<path>`) printed 15 cells, 342426
  memberships, and `13/512`. Every verdict-carrying fact was hand-verified
  against frozen bytes: (lot 5) `git ls-tree` at the docket pin prints
  nothing under `L571_affine_collapse_repair/evidence/verify/` while
  `wiki/nodes/verify.md` (lines 86/135/230/237) mandates keeper-leg
  graduation there at adoption; pool3 REPORT.md line 155 contrasts the
  author route as predicts/constructs-classes against leg 1's
  decide-membership-from-predicates, yet the author's own
  `five_family_census_ok` at the pin decides membership from the original
  predicates over an ascending complete period (`for x in range(period)`) —
  the adopted card's umbrella "structurally disjoint three-leg harness" is
  overstated as to leg 1, with legs 2–3 correctly reported as remaining
  disjoint; (lot 6) the frozen `_proof.md` M3 line reads
  `E[log2(Syr(n)/n)] = log2 q - E[a] = L_q - 2` with no
  `log2(1 + c/(qn))` term or limit argument anywhere in M3; the sigma leg's
  own stated obligation ("exactly that its declared inputs are
  twin-identical -- and each is") is refuted at the joint level by the
  exhibited fixture (magnitudes (8,1), offsets (1,2) mod 3, joint reader
  flips 7 to −7 under negation while every declared marginal is preserved);
  the frozen frontmatter carries `- L204` in `depends_on` while the card
  prose itself calls that edge "decorative" and `wiki/anatomy.md` states
  "Decorative lineage or context recorded in `depends_on` is a defect"; the
  (e) dual reading is filed. Live ledger quotes verified at parent HEAD
  `2d1cc5fb`: L167 proved tier 1; L204/L249/L560 refuted tier 0; L571 proved
  tier 1; L302 proved (stale) tier 0. Neither report-killer present: every
  claimed attack is exhibited and reproduced fresh; every leg names failing
  inputs and its mutations fire. Verdict semantics honest: lot 5 binds to
  the adoption record only and moves no tier; lot 6 is filed as the
  commissioner's stale-marker input. EXECUTE record stamped `71.3`;
  `git status` lists only node-tree writes (report, two harnesses, README,
  state.md, plan) — no `math/`, `wiki/`, or `helm/` path; subscriptions and
  inbox empty at audit time; no radio send in EXECUTE; the priority-6
  six-lot summary correctly deferred to COMMIT with lot 6 named first.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-surface token: every 71.3 artifact lives under the excluded
  node tree and memory, so the claim-bearing corpus surface is untouched),
  produced by:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5 &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
