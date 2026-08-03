---
name: audits
desc: |
  REVIEW's audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, the central claim of record, exactly one
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete
  reason, and the audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-30T21:16:45Z
updated: 2026-07-30T21:16:45Z
---

# audits

## 137.1

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T22:32:33Z (`date -u`).
- **Iteration:** 137.1.
- **Central claim:** the zero-read persistence composite (staged
  `tmp/resolve/promote/`, the load-bearing product the ladder will lean on):
  (1) the LOWEST-ENDPOINT NO-DIP LEMMA — for v ≥ 1, A ≥ 1, D odd,
  m = 2^A + R (0 < R < 2^A), h₀ = v₂(R): h₀ always satisfies the tape
  clause and is a read only if (2^{v+1}−1)D < 2^A; at v = 6 the hypothesis
  127D ≥ 2^A holds at every corpus spine rung except (84,53), where an
  exact height-84 witness reads at its own lowest set bit with carry 1 —
  near-criticality of the rung, not depth, is the failure mode; (2) the
  READ-FREE TAPE CRITERION — on the 12-bit-head family q ∈ [2^11, 2^12)
  with m = q·2^{A−11}, a set-bit gap ≤ 6 above the lowest bit makes the
  parameter read-free at EVERY rung with 127D ≥ 2^A; exactly 1968 of 2048
  qualify (read-freeness generic, not a boundary ray), the depth census's
  100→37→4→2 collapse is the principal-sheet filter (−98) not read
  extinction (+5), and the ambient zero-read counts are 1973/1969/1968/1968;
  and beside it (3) the salvaged Leg A — the finite-local mandatory-read
  supply lower bound is ZERO exactly (2048-thread family at
  (19,12)/(13,8)/(12,7): 100 admissible, 92 zero-read at designated states,
  83 at every actual-orbit visit, terminating all-plus/all-twin witnesses
  1090048 / 3·2^19), with the L582 (proved|2) nonlocality inference.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: own-code
  refutation attempt at this seat (`tmp/review137.1/audit_refute.py`,
  written from the staged pages' statements alone, bare python3, exact
  integers, printed output read this session — `REVIEW AUDIT PASS
  (36 checks, 0 failures)`): (1) the lemma checked EXHAUSTIVELY at the two
  FRESH rungs (16,10) (D=6487) and (18,11) (D=84997) no prior seat used —
  zero dips and zero reads at lowest endpoints over all 65,535 + 262,143
  states; (2) sharpness re-witnessed at the FRESH near-critical rung
  (233,147) (127D/2^A ≈ 0.922): my own x' = 2D−1 construction produces a
  height-233 state reading at h₀ = 6 with carry exactly 1, and the same
  construction is blocked at (100,63) where the hypothesis holds — the
  threshold, not coincidence; (3) the 1968 count re-derived from my own
  gap predicate, all 1968 verified read-free at both fresh rungs, the
  corner q = 2^11 handled by its stated trivial route; (4) Leg A
  re-derived whole with my own subgroup enumeration (orders 1705/87/902)
  and my own orbit walker: 100 admissible, 92 designated-zero, ambient
  1973, all-visits 83, witnesses 90/24 shortcut steps with zero visit
  reads, the N₋ = 2·m₁₉(3072) identity; (5) q ∈ {3072, 3584} read-free at
  all six enumerated rungs and the C5 ray mechanics (X̂ = 2^{A−1},
  B_{A−1} = D−1 even, block 96 at A) confirmed at the fresh rung (33,20).
  Proof hand-walks at this seat: §3.1 (the odd×odd parity argument, the
  j ≥ 2 forcing, the clip bound — sound, including the D | x' degenerate
  case) and §3.2's eligibility reduction (h₀ = A−11+v₂(q−2^11) = A−11+j₀
  for q > 2^11 — the staged corner fix F1 is exactly right). Chain records
  consistent: CONVERGE held C1–C7 with byte-identical re-runs + fully
  independent own-code (own Pollard rho/Miller–Rabin/Pohlig–Hellman) and
  contributed §3.1/§3.2 as its lead finding; RESOLVE triply verified,
  found five presentational defects (F1–F5, all fixed in staging, none
  mathematical), caught its own recount base-order bug via witness pins,
  and replaced two dead mutations. SURVIVED is hygiene, not a tier:
  everything files tier-0 author-recorded (candidate proofs + exact
  computation), the converse of the criterion is computational evidence
  on six rungs only, and both staged pages say so verbatim.
- **Fingerprint (computed after all writes):** `eb6a965b5692e7a9e76435318c7b74a95a0912a0`
  — exact command as run, from the worktree root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.8

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T16:45:39Z (`date -u`).
- **Iteration:** 61.8.
- **Central claim:** the endpoint-height estate (staged
  `tmp/resolve/promote/endpoint_height_reach/`, the composite the chain's
  weight sits on): reading a v-zero-run closer at inverse endpoint h forces
  tape bit h (endpoint forcing), so a height-ℓ word's readable catalog is one
  one-sided interval anchored at its own phase (the height collar, |Λ|=1);
  the readable catalog equals the v-bad states among B_v..B_ℓ of the word's
  own base's completion (catalog ⟺ state routes, with the h ≥ v clip), with
  nonemptiness decided by the ODD-restricted window minimum < D/2^v (the
  unrestricted minimum necessary only — even-dip and head-clip
  counterexamples pinned); window continuity of T (T(n) ≤ 2n, equality only
  n=1; even steps exact halvings) makes dyadic-scale visits MANDATORY for
  every divergent orbit at every rung at or above its minimum height; and at
  a height-A point the entire rung-(A,K) read set is determined by the rung
  residue alone (clean-window read ⟺ completion-dip; exhaustive census at
  (19,12): splits 124962/124982/249936/24408, reading points 7955 plus +
  6636 twin, multiplicity {1:14588, 2:3}) — closing hatch 4 at rung scale
  with zero selection freedom. Beside it the attack's six claims (local
  completion-reading relation; the four (19,12) Zone-II witnesses at score 0
  on seed N = 32984 + 2^732 + 2^926 + 2^1444; N terminating in 6646 T-steps
  — the honest boundary; the (8,5) collision decision; merge-13/split-7153
  sign-site; F7 integer-comparison control), all verified twice upstream.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: own-code
  refutation attempt at this seat (`tmp/review61.8/audit_refute.py` +
  `audit_refute2.py`, written from the staged drafts' statements alone, bare
  python3, exact integers, printed output read this session — part 2
  `REVIEW AUDIT2 PASS (0 failures)` after part 1's six flags were
  adjudicated): (1) the catalog ⟺ state identity checked EXHAUSTIVELY over
  every coset at the fresh rungs (13,8) (D=1631) and (12,7) (D=1909) no
  prior seat used — 0 bad cells; (2) the clean-window read ⟺ dip law checked
  exhaustively over all residues at both fresh rungs — 0 mismatches (6991 and
  3870 unit residues); (3) window continuity verified on five full
  trajectories including edge equality {1} on [1, 2·10⁵]; (4) the whole
  (19,12) witness row re-derived through my own reader: base/carry
  (2201, 1), read endpoints exactly {15,732,926,1444} with states
  {47,75,73,25}, 6646 T-steps at peak 1445 bits, ALL 1444 dyadic windows
  visited, the unique scale-19 visit at residue 164066 on the TWIN sheet
  reading the forced closer h=15, nine scale-27 visits with the first
  non-keyhole and exactly one keyhole visit reading, reach rows 1/3/13/14 at
  ℓ = 19/100/1444/1616, the forced closer read by all 73 carry classes;
  (5) my own EXHAUSTIVE census at (19,12) over all 2^19 residues reproduces
  every headline number exactly (splits, per-sheet reading counts,
  multiplicity). Adjudication of part 1's six flags: three were my
  harness's defects (realizability-vs-catalog quantification ×3; missing
  coset gate on the scale-27 row — coset-gated it reproduces RESOLVE's W5
  exactly). Three exposed REAL prose defects in the staged draft, zero
  mathematical impact: (a) the measured pair "(94, 2201) at l = 14" is
  wrong — the odd-restricted-over-[v,l] value is 2605 (2201 is the [0,l]
  value, inconsistent with the draft's own stated restriction; same wrong
  number in RESOLUTION.md's D-a sentence — record defect noted, record not
  edited); (b) clause 7's "{closers a height-l word can read}" and "the
  read set is nonempty exactly when" are quantification-ambiguous: under
  the hostile (realizability-per-base) reading the sentence is FALSE at
  rung scale — my exhaustive census finds 89/1392 gap bases at (13,8) and
  112/1804 at (12,7) where a v-bad catalog state is realized by NO residue
  of the base — while the battery pins the true catalog semantics; both
  repaired at this pen before filing (see wrap-up). Chain records
  consistent: ATTACK's six claims verified by CONVERGE (one DOWNGRADE of
  claim 2's collar argument to the disjointness form, correct) and
  re-verified by RESOLVE (which found and repaired the even-dip/head-clip
  boundary defects CONVERGE's un-firing mut3 had smoked); RESOLVE's D-a/D-b
  counterexamples confirmed by my own states. SURVIVED is hygiene, not a
  tier: everything files tier-0 author-recorded (candidate proofs + exact
  computation), conditionality and non-claims carried in-statement.
- **Fingerprint (computed after all writes):** `a7b774ae44f59a8b7c316cca58af92ca18f4f79b`
  — recomputed at MANAGE after operator-ordered post-REVIEW writes (fleet
  order F8F8FE96's fidelity gate forced four timelessness scrubs + one
  component-citation precision fix on L691/L692; operator order FC7BE808
  forced the renderings report/keeper-leg adoption into
  `keyhole_shell_rendering/evidence/verify/`, keeper legs re-run green in
  place); the REVIEW-close token was
  `ce2e452b18d8fc665669328397fa3dcfc3603ea9`, superseded by these forced
  writes — exact command as run, from the worktree root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.7

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T13:52:59Z (`date -u`).
- **Iteration:** 61.7.
- **Central claim:** the anchor-carriage settlement (staged
  `anchor_transport_inventory` card, the root the other products stand on):
  the posed four-field record (y, t, λ, σ) is NOT a well-defined transport —
  at the (8,5)→(19,12) transition the labels (q,β)=(1,0)/(1,3) collapse at
  the source (3³≡1 mod 13) to one record per sign, (8,0,0,+1)/(5,0,0,−1),
  all lifts 0 (surviving every budget B≥0), yet continue to distinct
  targets (2201,2203)/(4952,4950) at relative offsets 0 and 431 — while the
  three-field coordinate (y, r, λ) is an exact bijection
  {u : gcd(u,D)=1} ↔ (Z/D)^* × [0,D_p) × Z with t=v₂(u), σ=sign(u)
  recovered, making the carriage layer iff-shaped; collisions are decidable
  (2^t ≤ D_k·D_{k−1}/|w₁−w₂|) and the recorded ladder is decided (2
  obstructions at (8,5), zero at (19,12)…(84,53), where no two distinct
  licensed anchors are even congruent mod D_k); and beside it the
  S-dominance refutation (ADDENDUM): S_{i+1} ≥ 2^{A_i} fails on greedy
  L(6) at the consecutive pair (450229,284063)→(450248,284075), cofinally
  (window (H), Dirichlet only, CV1-clean), first four violations exactly
  {284075, 474612, 665149, 855686} for K ≤ 3·10⁶.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: own-code
  refutation attempt at this seat (`tmp/review61.7/audit_refute.py`, written
  from the staged cards' statements alone, bare python3, exact integers,
  printed output read this session — `AUDIT PASS (0 failures)`, 34 checks):
  (1) the collision witness recomputed from scratch (source fields
  (y,s,r,λ) for all four anchors, target sections via 13⁻¹ mod 7153, 2⁴³¹≡27
  with dlog uniqueness walked over the full 1705-orbit, sign-site both ways:
  2⁶≡−1 mod 13, 7152 ∉ ⟨2⟩ mod 7153); (2) the three-field bijection at the
  FRESH pair (27,17)→(46,29) no prior seat used for this test — 120,000
  exact round-trip cells + 192 anchor cells with t/σ recovery, zero
  mismatches; (3) the census re-derived from zone_ii_statement's own Q_k
  definition (my Q-sets match: {1,5}, {1,5,13,139}, minus-q=5 at (27,17)):
  label counts 10/48/68/174 reproduced, 4 congruent w-pairs and EXACTLY 2
  genuine obstructions at (8,5) exhaustive in t, all-distinct residues mod
  D_k at (19,12)/(27,17)/(46,29); (4) both first S-dominance violation
  pairs verified whole (band sandwich, 11 empty interiors each, divmod Q=6
  with S the remainder, S bits 450227/752222 below A_prev), the
  banded⇒K+1-not-banded lemma spot-confirmed, and the two adversarial
  probes — the AP's fifth member K=1046223 and screen-rejected K=1046211 —
  both FAIL window (H) exactly as the "first four, none other ≤ 3·10⁶"
  sentence requires (the fifth member misses by one bit: S bits 1658206 vs
  A−19 = 1658205); (5) both staged batteries re-run in place at this seat
  (ALL CHECKS PASS / DONE deep_violations / DONE s_dominance_screen_3e6,
  exit 0 each). Records consistent: ATTACK refuted both posed statements
  (each a licensed done-condition branch of the plan), CONVERGE held both
  and added N1–N5 with its own independent code paths, RESOLVE re-verified
  everything (six attack legs re-run, ten planted faults killed on the
  staged batteries, six wording/gating defects D1–D6 found and repaired in
  overlay — no mathematical claim fell), and RESOLVE's independent
  firstness screen matches CONVERGE's. SURVIVED is hygiene, not a tier:
  everything files tier-0 author-recorded (candidate proofs + exact
  computation), refutations carried as the products they are, and the
  cards' "what is not claimed" blocks say so verbatim.
- **Fingerprint (computed after all writes):** `7181b0c6e9a51e06cb26207ed7bed36a1dad246d`
  — exact command as run, from the worktree root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.5

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T07:52:33Z (`date -u`).
- **Iteration:** 61.5.
- **Central claim:** the sharp two-rung decoder (ATTACK claim 1, the root of
  the product's dependency tree — claims 2, 3, 5 and CONVERGE's N2 all stand
  on it): for every A ≥ 5, the joint keyhole reading
  (r_{4,3}(z), r_{A,1}(z)), with
  r_{A,K}(z) = ([|2^A−3^K|(z mod 2^A)]_{2^A}) mod |2^A−3^K|, partitions
  Z/2^A into singletons plus the single double fiber {0,1}; hence along any
  unbounded set of heights carrying (A,1) the keyhole reading decodes the
  full parity word of every seed z ∉ {0,1}, and the H1/DIV* renderings
  (claims 2–3), the finite-reading impossibility witnesses (claim 4), and
  the coordinate-only shell composition (claim 5, conditional) follow.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: (1) a fresh
  independent implementation at this seat, written from SUMMARY.md's
  statement alone (`tmp/review61.5/audit_decoder.py`, printed output read
  this session — all checks PASS): exhaustive two-rung partition at the
  FRESH height A=21 no prior seat exhausted (all 2,097,152 residues:
  singletons plus exactly {0,1}) and at A=5,6,7 with the same fresh code;
  (2) the proof's mechanism confirmed, not just its outcome: the
  (A,1)-collision set at A=21 is exactly {0, −3⁻¹, −2·3⁻¹} mod 2^21
  (criterion (C)), the candidates reduce mod 16 to exactly {0,5,10}, the
  (4,3) anchor numerators are exactly {0,7,14} against threshold 5, and the
  sole joint survivor is z=0; (3) the universal {0,1} collision verified at
  six rungs including (27,17) and (46,29) — the two spine rungs the attack's
  evidence omitted (C-1); (4) Steps 1–3 of DECODER_THEOREM.md plus the
  converse and the wrap-around pair hand-walked at this seat — sound.
  Chain records consistent: CONVERGE held claims 1–4, 6, 7 (one coverage
  sentence FAILED, C-1), downgraded claim 5 to conditional on the
  unverified integrality import (correct), and added N1/N2/N3; RESOLVE
  confirmed every
  verdict, repaired the C-1/claim-4 evidence defects in staging, and added
  18-mutation coverage. SURVIVED is hygiene, not a tier: everything files
  tier-0 author-recorded (candidate proofs awaiting adversarial audit), and
  the composition's conditionality rides inside its statement.
- **Fingerprint (computed after all writes):** `275c7df109449fbf6ace4cfafe1fdc9006e128b8`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-30T21:16:19Z
- **Iteration:** 61.1
- **Central claim:** the S2 Zone-II factor-two counting conjecture — the
  iteration's selected keyhole statement — is REFUTED on its own stated
  domain (fails at spine rungs k=5,6,7,8 while exact at the two enumerated
  rungs k=3,4), the S2′ repair and the whole f(P_k,v,W) counting-shape
  family are dead in the deep regime (M = W·N^II identically there), and
  with S1 (witness 25@261) and S3 (gap theorem: cyclic distance ≥ v+1
  unconditionally, attained) also dead, no statement of the three posed
  shapes survives on the pinned spine.
- **Verdict:** SURVIVED — not refuted by this pass. A fifth independent
  implementation (`tmp/review/review_probe_k5.py`, built from STATEMENT.md's
  text alone: own P₅ order proof with own factorization 2²·3²·821·1225303,
  own Q₅/ρ₅/mediant-translate reconstruction, value-space anchor-tube
  membership over 662 anchor values with |δ| ≤ 63) confirms the decisive
  k=5 cell: witness x=7 at v=37 is a genuine Zone-II v-bad chain head
  (zero anchor-tube hits on all three consecutive offsets), the S2 bound at
  (v,W)=(37,2) is exactly 1, and M ≥ 2 — printed output produced this
  session, all 19 checks PASS. One failing rung refutes the ∀-statement, so
  k=6..8 are confirmatory only. RESOLUTION.md spot-check: the completed
  base-rung census rows (73@779, 75@973, 25@261, 35@963, 1@370) pow-certify
  exactly (2^off ≡ 13·x mod 7153). The chain ATTACK→CONVERGE→RESOLVE made
  no false computational claim; the refutation record is the product, and
  the plan's done-condition explicitly admits this branch.
- **Fingerprint (computed after all writes):** `b1340e9dcc26f183a3addc5976267010eca56846`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.3

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T02:44:58Z
- **Iteration:** 61.3
- **Central claim:** ladder rigidity — the keyhole surface's whole reading
  (the residue family `(r_j)_j`, which the corrected information ledger
  proves is the exact information content of labels, dlog data, and all
  event streams) determines the 2-adic seed exactly up to an additive
  integer translation ranging over an explicit interval of at most
  `min_j ⌈2^{A_j}/D_j⌉` values — at most 7 on the pinned transport spine,
  at most 20 on the certified convergents from (8,5) up — with the fiber a
  run of consecutive integer translates, the deficit restored by the
  canonical lift index at ONE rung, and the single-rung deep-window defect
  exactly one carry bit (Proposition 4's criterion, 2020/7153 at (19,12)
  s=8). Beside it: the posed L1/L2/L3/L5 ledger readings refuted with exact
  witnesses, and RESOLVE's cylinder-inhabitation witness (an explicit
  computable TIF*-class word in every cylinder, diagonal exclusion) closing
  the plan's L4 clause at full finite granularity.
- **Verdict:** SURVIVED — not refuted by this pass. This seat's own checks:
  (1) a fresh independent implementation
  (`tmp/review/review_rigidity_audit.py`, no code from any seat, printed
  output read this session — ALL REVIEW AUDIT CHECKS PASS): exhaustive
  fiber structure over all 2^8 and all 2^19 seeds (108,157 fibers —
  consecutive runs, max 7, Lemma-1 predicted interval equals the actual
  fiber for EVERY fiber), the Corollary-3 pin (residue family + lift index
  at (8,5) is injective), Proposition 4's carry counts 4040/2020/1010 at
  (19,12) s=7/8/9 by my own criterion, (LC) margins on the deep ladder
  (25<2^5, 92<2^8, …), the 7 and 20 bounds, and a 60-sample big-integer
  deep-ladder probe (5,3)…(149,94) with break-one-step-outside; (2) Lemma
  1, Theorem 2, Corollary 3, and Proposition 4 hand-walked at this seat —
  sound, including the (⇐) direction and the A_J→∞ upgrade; (3) the
  witness construction's DIV* leg (zeros O(√N)), H1 leg (suffix-maximum pd
  at run starts, the 5d ≥ 3j+9−2z_j pinch, tail zeros never pd), and
  diagonal exclusion walked at this seat — sound. The chain's records are
  consistent: CONVERGE independently verified all 8 ATTACK claims (own
  implementations, own factorizations) and repaired the one proof gap
  (general-A no-go), RESOLVE re-ran everything digest-verified and
  spot-checked Claim 4 with its own route. Tier language: everything
  author-recorded tier 0; the refuted posed readings carry their exact
  witnesses on the staged page; no kill force, no TIF*/L527 progress
  claimed anywhere, and the staged pages say so verbatim.
- **Fingerprint (computed after all writes):** `d13919c7208eaef59ffcf95039c3d8352d9f6d9a`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.2

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-30T23:48:42Z
- **Iteration:** 61.2
- **Central claim:** the tape bridge is kernelized — the rigid triple at
  `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/` carries
  `Collatz.L601.claim : Collatz.L601.statement` with
  `statement := Collatz.L527.statement ↔ TIFStar`, sorry-free on the
  standard axiom trio, and the Lean statement is whole-statement faithful
  to the L601 card's prose (word-side positional DIV*/H1, ν as the card's
  prefix-residue limit in ℤ₂, honest `appr`-difference digit rendering, no
  word-class restriction) — plus CONVERGE's `Minimal.lean` extension
  stating the charter conjecture entirely on parity words
  (`collatzConjectureC_iff_tape_forms`, candidate-proof rung).
- **Verdict:** SURVIVED — not refuted by this pass. This seat's own checks:
  (1) fresh gate re-run in the converge scratch tree, printed output read —
  `Build completed successfully (2320 jobs)`; `lake exe audit --check` →
  `audited 3400 constants in 101 modules, 26 claims: AUDIT PASS` (axiom
  trio only, no sorry, manifest fresh); (2) an independent fidelity walk of
  `Statement.lean` (339 lines, read whole this session) against the L601
  card held in this thread since PLAN: `carry` is the card's recursion
  verbatim (the sign-site literal), `divScale` is the disclosed
  exact-algebra form with `divScale_eq_pValue_mul_one_add_sValue` proved
  in-file, `WordIsPd` is the exact subtraction-free rearrangement of
  L527's attained-max pd (`3d_{k+j} ≤ 3d_k + 2j`), `WordH1`'s quantifier
  prefix is character-identical to `PdDepthsTendToInfinity`, `nu` is
  pinned to the card's residues by `nuPrefix_eq_neg_carry` +
  `tendsto_nuPrefix` (summability proved — no junk `tsum`), the
  digit/vocabulary lemma `finiteBinarySupport_iff_exists_nat` is proved
  in-file, and `TIFStar` quantifies over every word with the one disclosed
  junk convention (⊤ run depth on infinite ones-tails) — no rendering
  gap found. The three records stand on stamps verified this session;
  RESOLVE's V1–V10 (digest integrity, tracked-endpoint reads, C5 depth
  spot-check, own probes) were read whole and are consistent with both
  checks above. Tier language: author-recorded kernel backing; NOT tier 1
  or 2 — the non-author whole-statement fidelity audit is requested, never
  assumed.
- **Fingerprint (computed after all writes):** `222cff187a7dea03e7de7fcf6646eef1c9fe7ce1`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.4

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T05:18:31Z (`date -u`).
- **Iteration:** 61.4.
- **Central claim:** the Question-3 sharp optimum (CONVERGE's lead finding,
  RESOLVE-verified, staged for the `keyhole_ladder_rigidity` lead): on the
  explicit admissible ladder L* = (3,1),(4,3),(5,1),(6,1),… (all rungs
  tight), the keyhole residue-family map ρ: ν ↦ (r_j(ν))_j has exactly one
  non-singleton fiber, the unavoidable pair {0,1}, hence is faithful on
  Z_{>=1}; the lead's recorded design ruling "residue family alone is
  ill-posed — by exactly three bits" is ladder-specific (true of the
  transport spine, false of L*/L**), and one ladder (L**) carries the
  optimum together with the whole pinned transport spine.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: (1) the proof
  was independently re-walked at this seat from the lead's own
  Setting/Lemma 1 (tight-rung translate criterion r(ν+1)=r(ν) ⟺
  X̂(ν) < 2^A − D, checked including the wraparound branch −S ≢ 0 mod D;
  the (A,1)-rung chain forcing −3ν = t ∈ {0,1,2} exactly in Z_2 with the
  cross-height congruence step 2^A ≥ 32 > 2; the (4,3) computations
  X̂(−1/3)=[55]_16=7 ≥ 5 and X̂(−2/3)=[110]_16=14 ≥ 5 re-derived by hand
  via 3·5 ≡ −1, 3·10 ≡ −2 mod 16; B1's universal {0,1} collision closing
  the converse) — no gap found; (2) a fresh refutation attempt at this
  seat, own code written from the lead's formulas only
  (`tmp/review61.4/refute_lstar.py`), at the fresh modulus 2^15 no prior
  seat used, printed: L* non-singleton fibers = exactly the one pair
  {0,1}, max fiber size 2,
  and the (4,3)-less ladder's non-singleton fibers exactly equal to the
  closed-form prediction {0,1},{−1/3,2/3},{−2/3,1/3} mod 2^15 — the
  refutation attempt FAILED on both prongs. Records: all three stamps
  current (61.4) with CONVERGE/RESOLVE model stamps matching their step
  pins; no record failures. SURVIVED is hygiene, not a tier: the result is
  tier-0 author-recorded (candidate proof awaiting adversarial audit) and
  files at exactly that rung.
- **Fingerprint (computed after all writes):** `8add28a9085f2207c4ad34981542e39367e2aa36`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 61.6

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-31T10:39:56Z (`date -u`).
- **Iteration:** 61.6.
- **Central claim:** the conditional bare-spine composition chain (staged
  under `tmp/resolve/promote/bare_spine_composition/`): (1) on any cofinal
  nondegenerate (LC) spine, the keyhole reading family determines the exact
  seed fiber by reading-only reconstruction (top-rung lifts filtered by
  reduction into the previous level; inverse limit = a run of ≤ min_j ℓ_j
  consecutive integer translates); (2) finite binary support is constant on
  every reading fiber, with EMPTY exceptional census (a straddling fiber
  would need −1 and 0 to share a reading, but r(0)=0 ≠ S=r(−1) at every
  admissible rung); (3) `CollatzConjectureC ⟺ G0_L ∧ G1_L ∧ G2P_L` on any
  such spine — no lift index, no tight-rung retreat — conditional
  in-statement on tier-0 rows (L601/L684–L689 fidelity, rigidity Lemma
  1/Theorem 2); (4) the hypothesis is dischargeable: L(6), an explicitly
  constructed cofinal all-scale-(LC) spine wholly inside the lossy band
  (Q≡6), proved by band selection + Dirichlet, so the composition on L(6)
  is conditional only on the tier-0 corpus rows.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: (1) own-code
  refutation attempt at this seat (`tmp/review61.6/audit_refute.py`,
  written from the stated formulas only, bare python3, exact integers) at
  FRESH parameters no prior seat used — band-vs-divmod identity on the
  fresh window K ∈ (2000,2600] (0 mismatches, 19 six-banded); L(6)
  regenerated from my own band test (recorded 12 rungs = exact prefix),
  Q≡6/nondegeneracy/(LC)/spread verified per pair in exact integers;
  separation r(0)=0 ≠ S=r(−1) at all 8 transport cells, every L(6) rung,
  and 300 fresh random admissible rungs; EXHAUSTIVE
  reconstruction-vs-direct-grouping at fresh height 20 on a fresh ladder
  (7,3),(12,7),(16,10),(20,12): 1,048,576 residues, 994,421 readings, 0
  mismatches, partition total exact; the −6/−5 witness words re-walked by
  my own orbit code (0100 1^∞ and (110)^∞ confirmed); R1's keeper decided
  by my own arithmetic at the (41,26)→(125,79) junction (c=80338388389 <
  S', keeper shares the depth-1 reading, top-rung lift count 7) — the
  printed output is `AUDIT PASS (0 failures)`, refutation FAILED on every
  prong; (2) the census argument and the partition/substitution logic
  re-derived at this seat (fiber members differ by ordinary integers ⇒
  integrality fiber-constant; straddle forces −1,0 into one fiber, killed
  by separation; the six substitution rows were read verbatim from the
  live ledger by RESOLVE this iteration and the G1_L mapping re-checked
  here against L687's no-DIV*-hypothesis clause). One audit-side
  correction to my own driver recorded: the recorded 12 L(6) rungs are a
  display PREFIX of the scan, not its entirety — my initial full-equality
  expectation was the defect, not the product. Records: all three stamps
  current (61.6); CONVERGE (claude-opus-5) and RESOLVE (claude-fable-5)
  model stamps match their deployed step pins; ATTACK's codex/gpt-5.6-sol
  pin corroborated by CONVERGE from the session rollout. SURVIVED is
  hygiene, not a tier: everything is tier-0 author-recorded candidate
  proof (conditional where stated) and files at exactly that rung; the
  chain's own fresh-context verification steward is a future spawn.
- **Fingerprint (computed after all writes):** `f1ba26a731441bcd26db5238ec24543c02f029b2`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-08-01T01:48:10Z (`date -u`).
- **Iteration:** 137.2.
- **Central claim:** the near-critical supply dichotomy product (staged
  `tmp/resolve/promote/`): (1) branch (R) decided — the universal boundary
  ray `m_A = 3·2^{A−1}` (seed `N_A = 3·2^A`) is principal-sheet admissible,
  has sole tape-eligible endpoint `A−1` with even head `D−1` (no dip, no
  read), visits the height-A window exactly once and reaches 1 in `A+5`
  steps, for EVERY `A ≥ 7` and EVERY odd `D ≥ 3` — so near-criticality plus
  principal-sheet local admissibility does not force a mandatory read, under
  both quantifiers, and the local supply law is false at near-critical rungs
  too, by an argument uniform in D; (2) the exact lowest-endpoint class
  theorem (read at h ⟺ h≥v, j even, 0<B<D/2^v; converse parametrisation;
  multiplicity c_h(B); sheet transfer; mass identity); (3) CONVERGE's lead
  finding — Theorems C and C′ closing zero_read_depth_persistence clause 2's
  explicitly-open gap-criterion converse (the two directions are the u=0 and
  u≥1 cases of one identity; top endpoint = one parity bit,
  `floor(Dg/2^w)` odd; the four-conductor pooling an artifact, capstone
  `D = 2^{w+1}−c`); (4) cofinal CV1-clean nonvacuity of near-critical rungs
  (convergents, K>254; the 15 coprime cells at K≤1000).
- **Verdict: SURVIVED** — not refuted by this pass. Reason: own-code
  refutation attempt at this seat (`tmp/review137.2/audit_refute.py`, written
  from the staged pages' statements alone, bare python3, exact integers,
  printed output read this session — `REVIEW AUDIT PASS (24 checks,
  0 failures)`): (1) the C1 biconditional (both display forms), Lemma K,
  Theorem G + eps bound, Corollary P, and Theorem T(a) checked at the FRESH
  sweep A=14, odd D ∈ [201,299] (819,150 states, every eligible endpoint) —
  zero mismatches; (2) the multiplicity formula c_h(B) exact against my own
  enumeration at (14,211)/(14,261), every (h,B) cell; (3) Theorems C and C′
  and the capstone checked at the FRESH width w=13 no prior seat used
  (3 conductors × 3 heights × 8192 q, plus every admissible capstone (c,g)
  cell) — zero mismatches; (4) the coprime near-critical enumeration K≤1000
  re-derived (exactly the staged fifteen cells); (5) the (84,53)/(233,147)
  big counts re-derived by my own J-block closed form (exact match incl.
  multiplicities and the h≥8/h≥7 vanishing); (6) the FRESH near-critical
  rung (401,253) (margin 322) evaluated as out-of-sample: witness x=2D−1
  reads at h=6 with carry head B=1 (read set {6,74,86,94,130,148,187,238}),
  the margin-law h-profile holds (h∈{6,7}, h≥8 zero, mult {2} — a FOURTH
  class structure, strengthening the not-cosmetic-repeats clause), and the
  boundary ray at (401,·) has zero reads under BOTH quantifiers with the
  single visit and the exact A+5=406 orbit; (7) the quantifier-splitting pin
  (B,j)=(648,1) at (84,53) re-derived whole (designated read-free; second
  actual visit reads at endpoint 75; orbit reaches 1 in 382 steps). Two
  defects found in MY OWN first-pass checks (operator-precedence bug
  computing [−Dρ]_L instead of [−x]_D; a wrong h=6-only extrapolation no
  staged page claims), both fixed at this seat — the staged product needed
  no repair. Chain records consistent: CONVERGE (claude-opus-5, matches pin)
  held C1–C4 + minted the converse closure; RESOLVE (claude-fable-5, matches
  pin) triple-verified all of it, found one display defect (193→192 round-up
  at (317,200), staged-not-applied) and staged the filing package. SURVIVED
  is hygiene, not a tier: everything is tier-0 author-recorded candidate
  proof / exact finite computation and files at exactly that rung; the
  chain's own fresh-context verification steward is MANAGE's conditional
  spawn this iteration.
- **Gate record (addendum):** targeted gates all green at this seat —
  `tools ledger --check` up to date, `tools reflint` clean,
  `wiki update`+`lint` ×3 clean (math: No issues, 541 notes), memory
  lint clean, `tools display-gate` PASSED (5349 files, 0 offending),
  and all three touched evidence dispatchers run green IN PLACE with
  printed verdicts read (near_critical_read_supply 5/5,
  zero_read_depth_persistence 7/7, endpoint_height_reach 6/6).
  **Battery debt recorded (parent 138.1 precedent):** the full
  `scripts/test.sh` pass was twice interrupted at step boundaries
  while grinding the campaign-wide touched-vs-main evidence-leg tail
  (surfaces other lanes filed, green at their own filing seats);
  partial log at `tmp/review137.2/gate_battery.log` — full pass owed
  next iteration.
- **Fingerprint (computed after all writes):**
  `0fd01753ea361cc59eb5ec50d68470c2b0e1dfb6` — exact command as run,
  from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 137.3

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-08-01T05:51:23Z (`date -u`).
- **Iteration:** 137.3.
- **Central claim:** the orbit-global gate sieve + supply-cap product
  (staged `tmp/resolve/promote/`): (1) Theorem U — the dyadic
  first-upcross IFF component (`2^A <= m < 3·2^{A-1}`, `m ≡ 2 (mod 3)`;
  count `ceil(2^{A-1}/3)`) satisfies R1–R3 with terminating witnesses
  `11·2^{A-3}`/`10·2^{A-3}`; (2) Theorem ZU — the component does NOT
  force R4: the witness family is v=6 read-free at every endpoint
  (h=A boundary included) for every odd conductor, the (84,53)
  four-cell pins resolve both sheets both ways, the (19,12) census
  gives all-endpoint read fraction 19/353; (3) Theorem G — the
  FLOOR/cofinal/persistent globalizations are equivalent to
  divergence/unboundedness/divergence, so R2 is circular for all three
  (the one import, L683, read live at proved | 2, one-directional);
  (4) the coherence ghost `3·2^{A-1}−1` is read-free for every odd
  conductor (bare all-rung coherence walled by theorem); (5) N2 — the
  two-block-collapse closed form for the lowest-endpoint read supply
  N_v(A,D); (6) N3 — the uniform supply cap: density
  < 2^{-13} + 2^{-7}/D + bitlen(M)/(2^{14}M), so near-criticality buys
  no read mass; (7) R4-U stands as the surviving falsifiable
  obligation with N5's quantified shape (adaptive hits into a
  < 2^{-13}-density target at heights past ~10^6). All tier-0
  author-recorded candidate proof / exact finite computation.
- **Verdict: SURVIVED.** Own-code refutation attempt at FRESH
  parameters (`tmp/review137.3/audit_check.py`, a FOURTH independent
  implementation written from the corpus pages, not the chain's code)
  failed on every prong — 75/75: (A) Theorem U's biconditional
  brute-forced against the map itself at fresh A=15,16, count formula
  exact; (B) ZU witness family read-free on the fresh grid A=46–52 ×
  odd D ≤ 1501 including the h=A boundary endpoint; (C) ghost
  read-free at fresh A=28; (D) N2 closed form == per-state brute force
  at 262 fresh cells (A=21,23; 260 near-critical); (E) N_6(19,7153)=0
  both ways — the (19,12) census provably contains ZERO
  lowest-endpoint reads, confirming the mandatory census-scope repair
  (R-1) and the read-kind split {lowest 0, interior 1587, top-A 655};
  (F) my closed form reproduces the corpus (84,53) clause-2 table
  exactly (947637980764525816356 / 315879326921508605452 / 0);
  (G) the N3 cap holds at 28 FRESH near-critical rungs with
  3000 < K ≤ 4200 (A up to 6641) — theorem bound AND the strict
  2^{-13} form at every one, max density ratio 0.9053·2^{-13} at
  (6324,3990) — extending the strict form's verified range beyond the
  chain's 67 rungs; (H) D_233 bit length = 226, confirming staged
  live-page repair R-4 ("227-bit" is wrong). Chain records consistent:
  ATTACK (codex/gpt-5.6-sol deployment pin; runtime attribution gap
  recorded) posed the sieve honestly with the R4 gap displayed;
  CONVERGE (claude-opus-5, matches pin) held C1–C6, found the one
  substantive prose defect (THEOREM.md §6's census-restriction
  sentence — false; repair staged) and minted N1–N5; RESOLVE
  (claude-fable-5, matches pin) triple-verified all of it
  shared-nothing (104 checks), swept nine display-gate round-ups out
  of the staged prose, and staged the filing package. SURVIVED is
  hygiene, not a tier: everything files tier-0 author-recorded.
- **Addendum (recorded at the 137.3 MANAGE seat after the REVIEW
  session ended at the step boundary):** the full `scripts/test.sh`
  battery pass (the 137.2 debt) was INTERRUPTED again at the session
  teardown — every completed leg green (ledger, wiki ×3, reflint,
  display-gate, evidence-leg sweep green through the L568/L583 legs at
  kill time), no completion marker; partial log at
  `tmp/review137.3/gate_battery.log` (2,000+ lines). Debt RE-BOOKED for
  next iteration (second consecutive interruption at a step boundary —
  next plan should run the battery EARLY in REVIEW, before the filing
  pass, or in a prior detached seat). Battery left zero residue: the
  working tree at fingerprint time is exactly the REVIEW filing
  surface. Targeted gates all green at the REVIEW seat itself (ledger
  --check, reflint, wiki update+lint math ×2 + memory, the 12-leg
  evidence dispatcher, both card dispatchers, lint.sh).
- **Fingerprint (computed after all claim-bearing writes; the MANAGE
  seat writes only registry/memory, both excluded):**
  `fd084490be40f6ab4ed5077f2d576fd41c70dc4f` — exact command as run,
  from the worktree root, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 156.1

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-08-01T09:16:57Z (`date -u`).
- **Iteration:** 156.1.
- **Central claim:** the three tier-0 L315 sufficiency families each hold as
  author-recorded candidate-proof EQUIVALENCES to CollatzConjectureC —
  K_cmd (coset_minimum_descent), K_A ∧ K_C (anchor_coordinate), K^s/K
  (integrality_floor, with ATTACK's new base-K reverse assembly) — one truth
  cell in three coordinates (K_C = K_0 verbatim; CONVERGE §A), each at the
  standing of its weakest cited row (L325/L647-MASTER tier 1 for K_A) — and
  the per-shell split of K_A (CONVERGE §B: Props 1–3, Cor 4, Thm 5:
  K_C ⟺ L526, K_A^{H1} ⟺ L527, K_A^{H2} ⟺ L528 at candidate standing,
  block profile = checkpoint-depth sequence) holds at the same standing.
- **Verdict: SURVIVED** — not refuted by this pass, with ONE staged-text
  sentence REFUTED and repaired at filing. Own-code refutation attempt
  (`tmp/review156.1/audit_check.py` + `audit_check.log`, an independent
  implementation written from the staged draft's stated rules and the kernel
  definitions, importing nothing from the chain's code): (1) Prop 1 at 8
  FRESH seeds (55, 97, 871, 6171, 77031, 837799, 1048575, 123456789 — none
  used by any chain driver), 112 comparisons, 0 mismatches; (2) Prop 2 — D3
  and IsPd from the kernel definition (own truncation proof) vs the block
  formula, 48 anchor comparisons, 0 mismatches, both truth values present
  (39 True / 9 False); (3) Prop 3's algebra and the (j,1) failure indices
  (j = 1, 5, 39, 167 at V = 0, 3, 23, 100) exact; (4) Thm 5's both
  directions walked at their stated labels (horn membership word-intrinsic
  via Prop 2, horns exact negations per the kernel statements, restriction
  of Lemmas F/B1/G legitimate as tail properties). **The break found:** the
  staged draft's Prop-3 "consequence 1" ("the cofinal H2_V class is a
  bounded-depth class — the H2/L528 horn") is FALSE as a class containment —
  counterexample constructed and machine-checked this seat: the word
  g_j = 1, d_j = 1 (j odd), d_j = 4^{j/2} (j even) is eligible (exact
  rational-exponent bound), satisfies H2_V cofinally at V = 1, and is
  H1-class (no pd position exists; witness margins grow without bound).
  NOT load-bearing: Thm 5 and Prop 3's identification never use it; the
  sentence is repaired at filing (REVIEW's pen), not inherited. Chain
  records consistent: ATTACK (codex seat; activity ledger records no model
  — absence noted by CONVERGE) posed three families honestly with the L25
  citation gap displayed; CONVERGE (claude-opus-5, matches pin) held A/B/C,
  confirmed the L25 gap, recorded the Terras-1976 published-frontier fact on
  K_cmd's engine, minted §B; RESOLVE (claude-fable-5, matches pin)
  reproduced everything byte-identically, planted 9 fail-closed mutations
  (all caught), and found the staged §B evidence driver FAIL-OPEN with a
  verified fail-closed repair staged. SURVIVED is hygiene, not a tier:
  everything files tier-0 author-recorded.
- **Addendum — fingerprint (computed after ALL writes: corpus filings, the
  anchor_horn_split mint, verify-leg adoptions, memory fold, plan
  post-mortem):** `c3ec43e61085171b9148981d3a9b873bfb6cf3f0` — exact command
  as run, from the worktree root, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 156.2 — intake grading audit (drain closeout)

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session's own system context.
- **Timestamp:** 2026-08-01T11:17:36Z (`date -u`).
- **Iteration:** 156.2.
- **Central claim:** the 156.2 intake-audit verdict bundle — centrally
  BRIDGE-C1 CORROBORATE (the scout's `bridge_nu_integrality` and the root's
  `confinement_digit_ledger` state ONE Φ-bounded ⟺ ν-integrality bridge:
  same word/carry/residue/seed/bank/anchor after an index shift, boundedness
  forms exact contrapositives on a strictly increasing Φ, THEOREM D a strict
  special case discharging A1+B1 on unit-gap depth ≥ 2) — plus the EP split
  verdict (clause-2 profile constants REFUTED with exact repair
  `C_1 = 1/B_0, C_2 = A_0/B_0`; clause-1 `V=0` witness `[(30,2),(1,1)]`
  STANDS under the governing cofinal H2_V reading, the real defect being the
  card's "maximum"→"minimum" junction formula), WTM math-chain SURVIVED with
  a source-package defect (8 of 9 listed artifacts absent + a committed
  session path, convention-8 violation), TRUNC-DJ and both 159.1 closeout
  blocks reproduced, and the A1-unconditional lead finding (a theorem,
  already tier-0 in the tree twice — pincer page + WTM AUDIT.md — with a
  strictness sharpening; not new, not a breakthrough).
- **Verdict: SURVIVED** — not refuted by this pass. Own fresh-parameter
  refutation attempt at this seat failed on every prong: own implementation
  of the full identity chain (B0 letter-vs-block carry, B1 brute-force
  cylinder scan vs residue formula, A1 with independent `rep` computation
  and range check, Φ computed three independent ways, direct orbit replay
  landing on `rep`, prefix monotonicity) on 819 fresh general-gap block
  families (depths {1,2,5} × gaps {1,3,5}, 1–3 blocks — a parameter set no
  prior seat used), 819/819 pass, zero failures
  (`tmp/review156.2/audit_identity_chain.py`, exit 0, printed counts read).
  The EP adjudication cell re-verified by hand at this seat (orbit
  29→44→22→11→17→26→13 realizes 100110; 29 ≡ −41·3⁻¹ mod 64; card bound
  157 > 2⁶ makes the card's own display impossible at the cell) and by the
  same driver; the governing H2_V text ("cofinally") read directly off
  L647's row at this seat; the A1 three-step proof walked at this seat with
  the degenerate all-even case confirmed as exactly the excluded one. The
  one inter-record disagreement (attack's EP clause-1 refutation vs
  converge's counter-refutation) is settled AGAINST the attack by three
  independent implementations plus this seat's own reading of the governing
  row text. **H2_V READING RULED at this pen (the grading record's explicit
  ruling): the cofinal (infinitely-often) reading per L647's row definition
  is the reading in force; the EP card's "maximum" formula is repaired to
  "minimum"; the attack's alternative repair ("class empty at V=0") is
  REJECTED as it would write a false sentence into the corpus.** SURVIVED
  is hygiene, not a tier: everything files tier-0/at-standing; nothing is
  promoted.
- **Addendum — fingerprint (computed after ALL 156.2 REVIEW writes:
  corpus filings and repairs, the A1 verify-leg landing, L694 trims,
  memory fold, plan post-mortem):** `aa64c44db52d6adfc2de54b3e97092e0193d1b84`
  — exact command as run, from the worktree root, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Timing disclosure, recorded honestly: the REVIEW session ended at its
  step boundary while the node battery ran in background (its task was
  torn down mid-sweep with no completion record — 52 legs green, front
  gates green, no failures, then killed); the token above was computed
  at the NEXT seat (MANAGE, same iteration) after verifying by
  `git status --porcelain` that the claim-bearing surface was
  byte-for-byte REVIEW's last state (the exact 17-file modified set +
  3 untracked additions of the filing pass; zero battery churn). No
  claim-bearing text moved between the REVIEW writes and this token.
