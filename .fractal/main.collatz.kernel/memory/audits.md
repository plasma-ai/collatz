---
name: audits
desc: |
  The node's audit ledger: one entry per iteration from the REVIEW
  seat -- model stamp, timestamp, iteration label, the central claim
  audited, exactly one verdict (REFUTED / SURVIVED / UNRESOLVED /
  NO-OP) with its concrete reason, and the audited-state fingerprint
  appended as the entry's one addendum.
tags: []
sources: []
created: 2026-07-30T23:54:35Z
updated: 2026-07-30T23:54:35Z
---

# audits

## 70.9

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T18:53:04Z

- **Iteration:** 70.9

- **Central claim:** the staged fidelity-audit entry surface at HEAD
  `72a4d537` is NOT audit-clean — it carries exactly five
  temporal-custody defects (D1: stale evidence-driver hash at
  `staged/l619_dossier/l619_preflight.md:249`; D2: the mutable global
  `lean/Manifest.json` pinned as an immutable checksum at
  `staged/l683_triple/LANDED_DIGESTS.sha256:9`; F3: the `### Missing`
  section at `l619_preflight.md:107–110` false at HEAD for
  `Collatz.L619`; F4: `statement_correspondence.md:19` anchoring
  "L683's row" to `math/lemmas.md:466`, which is L647's; F5:
  `staged/l581_pi/README.md:67–80` landing preconditions and expected
  audit counts consumed by the landing) — the digest/reference/battery
  sweep is otherwise green (47 occurrences / 45 distinct, 45 PASS,
  0 UNRESOLVED; 78 durable paths present; 304 positive Lean names
  resolve; six battery legs green on clean detached HEAD), and the
  RESOLVE-adopted repair docket returns the surface to a clean 46/44
  sweep.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a
  tier.

- **Reason:** the claim was attacked at its filing consequence — this
  seat is about to apply the adopted repairs, so a false "defect" would
  corrupt the audit surface the root's stewards read. One computation
  re-run freshly by this seat (RESOLVE's digest-proven instrument copy,
  printed output read, `tmp/review/review_sweep_rows.tsv`): 47
  occurrences / 45 distinct / 45 PASS / 2 FAIL / 0 UNRESOLVED, with
  byte-identical expected–actual pairs on both FAILs — the third
  independent reproduction (ATTACK's `sweep.py`, CONVERGE's
  `cv_digests.py`, this run). F3 and F4 re-derived by this seat's own
  `git show` probes: HEAD manifest has 29 claims including `L619`
  (L230/L370/L371 absent, so the section's other conjuncts hold), and
  `math/lemmas.md` line 466 is L647's row while 467 is L683's. D1/D2
  provenance (authentic historical blobs, not transcriptions) was
  re-derived independently by both CONVERGE and RESOLVE from git
  history; the repaired-overlay sweep returned 46/44/0 FAIL in three
  independent reconstructions. Reading-level rulings sustained against
  ATTACK's phrasing stand: C3's "full node battery" overstated coverage
  (clean-checkout `test.sh` base-ref fallback vacuates the
  touched-evidence legs — `fatal: Not a valid object name main` in both
  battery logs), and C2's green is positive-existence only, blind by
  construction to F3/F4/F5's sub-classes.

- **Tier language:** no tier asserted or earned; the iteration produces
  no mathematical claim (lens declared inapplicable by the
  management/integration clause, per plan). All rungs are
  `Computational evidence`, Tier-0 author/verifier records.

- **Addendum (recorded by the 70.9 MANAGE seat, Claude Fable 5,
  2026-07-31T19:04Z): the fingerprint was never computed.** The REVIEW
  session ended while its in-tree gate battery ran in the background;
  harness teardown killed the battery after evidence leg 16 of ~57
  (all 16 green, clean cut — leg 16's `ALL CHECKS PASSED` is the log's
  last line, no partial writes: `math/` status byte-identical before
  and after; unconditional legs — ledger, wiki ×3, ledger --check,
  reflint, display-gate — all green in-tree; log
  `tmp/review/test_sh_70_9.log`). Per the ledger's own law a death
  mid-wrap-up leaves the verdict on record and the finish gate reads
  this entry as stale — correct and harmless: the node does not finish
  this iteration (Phase-2 is commissioned on this lane). No token is
  recorded; the next REVIEW computes its own. Operational learning for
  the next PLAN: never background the battery across a REVIEW turn
  boundary — run it to completion inside the seat before yielding.

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T16:34:27Z

- **Iteration:** 70.8

- **Central claim:** the adjudicated repaired byte-set (the rigid L619
  stage-2 triple `Statement.lean`/`Proof.lean`/`Fidelity.lean` at
  digests `67070632…`/`14534c48…`/`40365b75…`, staged at
  `tmp/resolve/promote/` and byte-identical to CONVERGE's staging) is a
  kernel-checked, statement-faithful rendering of the filed L619 row
  (`math/lemmas.md` row 461, read live): `Collatz.L619.statement` is
  the four named parts carrying every asserted relation of the row —
  including the chain-middle inequality `E < (D+1)/t₀` that CONVERGE
  found missing from ATTACK's byte-set and repaired —
  `Collatz.L619.claim` proves it from the landed stage-1 core alone,
  and the package gates clean (claims 29, L619 entry exactly
  `{statement, claim}` on the trio, `depends: []`), ready to land under
  grant `51FAA0B7` application #3.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  clean-clone gate `verify_l619_stage2_01.log` on its own byte-set;
  CONVERGE's independent re-gate plus its repaired-set gate
  `regate_repaired2.log` with five must-fail controls at fresh sites, a
  genuinely reshaped whole-row transcription `conv_row461`, and an
  independent numeric re-derivation of every row constant/congruence;
  RESOLVE's own third full gate `regate_70_8_resolve.log`, exit 0, with
  the chain-middle must-fail control — and all seats' emitted manifests
  byte-identical, sha `6ee7e0bf…`). This pass attacked the remaining
  failure mode — statement drift — by hand-transcribing at this seat,
  from row 461 read live (never from module text), seven statements
  with vocabulary unfolded to primitives (`collatzT`,
  `Function.iterate`, `%`, `Finset.range` sums, the row's literal
  constants with explicit casts), discharged through explicit term-mode
  projections of `claim` — never `simp`/`simpa`, so success is
  definitional unification against the packet: the WHOLE four-relation
  clause-(i) chain under the row's full hypothesis set (including the
  repaired middle relation), the class exclusion with the predicate in
  the row's own `>` direction and prefix-sharing unfolded to parity
  primitives, the closure specialization in both displayed denominator
  forms, the telescope fully unfolded, clause (ii)'s residue conjunct
  projected alone, `statement = partA ∧ partB ∧ partC ∧ partD` by
  kernel `rfl`, and `claim : statement`. All elaborate in RESOLVE's
  verified gate clone (`tmp/review/ReviewProbe708.lean`, built via
  `lake build`, exit 0, output read:
  `tmp/review/review_probe_output.log`). The map convention was checked
  by fresh `#eval` at a start no prior seat used (printed
  `[9, 14, 7, 11, 17, 26, 13, 20, 10, 5]`, matching the values this
  seat precomputed from the row's T), and the claim's printed axiom
  closure is exactly `[propext, Classical.choice, Quot.sound]`. My own
  negative control at a site no prior seat perturbed — the row's
  k-floor `2 ≤ k` weakened to `1 ≤ k` — fails elaboration with the
  printed mismatch showing the true `2 ≤ k`
  (`tmp/review/review_negative_output.log`, exit 1) — the probe
  discriminates. Custody at this seat: the staged trio is
  `cmp`-identical between CONVERGE's and RESOLVE's `promote/` trees and
  to the gate clone's installed copies (3/3), digests match RESOLVE's
  adjudication table exactly, and the tracked tree carries only the
  PREPARE-owned plan file — all three detached write fences held; the
  probe files were removed from the clone after the runs (sources +
  build artifacts), restoring it to the state its log describes.
  Definitional hunt found no break: the repair's added conjunct is
  exactly the row's chain-middle relation with its discharger
  (`corner_envelope_lt_cap`) already in the tracked stage-1 core inside
  the very proof the packet runs; the equality fence stays strict-only
  (tested by CONVERGE's `ConvNegEqualityFence`); hypothesis honesty
  holds in my own transcriptions (the row's full set bound, including
  the three hypotheses the core does not consume). Two non-routine
  CONVERGE findings carried, neither a defect in the product: the
  manifest statement fingerprint is blind to part-body edits (12/29
  claims, two tier-2; triple-confirmed; radioed to root `236D3B62` —
  shared machinery, not this lane's pen), and the Tier-0
  minimality-free mod-4 residue `conv_corner_window_three_mod_four`
  (kernel-checked, novelty unassessed, offered to the owning front, not
  landed).

- **Tier language:** kernel triple to be landed this seat under grant
  `51FAA0B7` (application #3) — "kernel triple landed", never "tier 2"
  (the root-commissioned non-author fidelity audit is the other half
  and has not run); the L619 row's tier cell untouched by this lane. No
  breakthrough claim (concurring with CONVERGE and RESOLVE: a
  kernel-packaging instrument over the 70.7-landed stage-1 core; no new
  mathematics). ATTACK's model attribution carried as CONVERGE recorded
  it: pin `gpt-5.6-sol`; served model not evidenced by the activity
  record.

- **Fingerprint (addendum, computed after all writes):** _pending — added
  after the wrap-up below._

## 70.7

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T14:29:56Z

- **Iteration:** 70.7

- **Central claim:** the ten-module L619 stage-1 kernel core (ATTACK's
  seven at `tmp/attack/candidate/…/L619_CornerPrefixBudgetExclusion/` —
  Constants/CornerFloorCertificate/PrefixState/BudgetIdentity/TailSwap/
  TailMinimum/Cap — plus CONVERGE's three at `tmp/converge/promote/` —
  MinimalityResidue/ThresholdIrrational/RowStatement) is a
  kernel-checked, statement-faithful rendering of the filed L619 row
  (`math/lemmas.md` row 461, read live): the corner-floor certificate
  (CERT-POS/HI/LO, the strict sandwich `t₀ < T < t₀+1`, the literal
  `⌊T⌋ = t₀`, the mod-3/mod-8 residues), the state/sum binding, the
  Y-telescope and closure identity, the tail swap/minimum, the k ≤ 122
  cap with the strict class exclusion (element form, closure-only), and
  clause (ii)'s mod-4 minimality residue — all sorry-free on the
  standard trio, zero claim surface (28 claims unchanged), ready to
  land as plain declarations.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  purged-clone gate `purged_gate_03.log`, 4456/135/28 AUDIT PASS;
  CONVERGE's own-driver ten-module gate `cvg_gate_ten_final.log`,
  4496/138/28 with a 122-declaration universal axiom sweep, plus seven
  proved negative controls, an independent 200-digit `decimal` floor
  decision, a nine-identity independent semantic model, and a live read
  of the four consumed Mathlib lemmas confirming the remainder majorant
  matches `atanhError` exactly; RESOLVE's independent landing-shape gate
  `rsv_gate_ten.log` with digest-pinned sources reproducing 8793 jobs /
  4496/138/28 / 122 swept, a full-depth ten-module source walk, and the
  eleven-probe re-run in its own tree). This pass attacked the remaining
  failure mode — statement drift — by hand-transcribing at this seat,
  from row 461 (never from candidate module text), eight statements with
  all vocabulary unfolded to primitives (`Collatz.collatzT`, iterate,
  `%`, `Finset.range` sums, the row's literal constants with explicit
  casts): the state/sum binding, the telescope `2^k(x_k+1)/3^f =
  x+1+B_k`, the closure identity `B_A = (x+1)Δ/3^K`, the strict sandwich
  both sides, the literal floor, the cap `B_k < (D+1)/t₀` under
  closure + window ceiling + k ≤ 122, the shared-prefix class exclusion
  with the row's own full hypothesis set, and clause (ii) — all eight
  elaborate against the candidate declarations in RESOLVE's verified
  gate clone (`tmp/review/ReviewProbe707.lean`, run at this seat, exit
  0, output read: `tmp/review/review_probe_output.log`). The map
  convention was checked by fresh `#eval` against the row's T (printed
  `[7, 11, 17, 26, 13, 20, 10, 5, 8, 4]`, matching the values this seat
  precomputed from the row). All probed closures print exactly
  `[propext, Classical.choice, Quot.sound]`, with the clause-(ii) chain
  on the smaller `[propext, Quot.sound]` (choice-free, reproducing
  CONVERGE's datum). My own negative control at a site no prior seat
  used — the telescope's `+1` dropped, the sign-site itself — fails
  elaboration with the printed mismatch showing the true
  `↑x + 1 + prefixBudget x k` (`tmp/review/review_negative_output.log`,
  exit 1) — the probe discriminates and the +1 is load-bearing. Custody
  at this seat: all ten gate-tree modules `cmp`-identical to their
  staged sources (7 attack + 3 CONVERGE, 10/10 OK); the tracked tree
  carries no L619 module and `git status` shows only the PREPARE-owned
  plan file — all three detached write fences held. Definitional hunt
  found no break: the ℚ-representation of Δ is bridged to the filed
  natural by `cornerDelta_eq_natCast` (the twice-reproduced kernel
  recursion obstruction makes it forced, not cosmetic); the three
  recorded variances (tail-minimum proved by structural induction with
  the row's swap mechanism rendered as standalone declarations; the
  cap's minimal-hypothesis strengthening with row-verbatim wrappers
  binding the unconsumed hypotheses; the demo's remainder tighter by
  (2n+1) than Mathlib's so demo widths are not the kernel
  certificate's) are variances honestly disclosed, not drift. One
  defect this iteration, in a staged DOC only (CONVERGE's README quoting
  superseded gate10 numbers 4495/121 against the gate10b citation);
  RESOLVE's corrected copy (`ffce094d…`) is the filing input — no
  `.lean` defect anywhere.

- **Tier language:** kernel content verified in staged scratch, to be
  filed this seat as plain declarations (zero claim surface — claims 28
  unchanged, machine-confirmed on all three chains + my probe run); no
  tier asserted from this seat; the L619 row's tier cell untouched;
  never "kernel triple" (that is stage 2's rigid Statement/Proof/
  Fidelity surface + pin under grant application #3), never "tier 2".
  No breakthrough claim (concurring with CONVERGE §5 and RESOLVE §9:
  nothing here bears on the conjecture — L619 excludes prefix classes
  at one cell in one window). CONVERGE's lead finding — the corner-floor
  certificate as a reusable, cell-agnostic kernel instrument
  (linear-forms-in-logarithms → `norm_num`-checkable rational brackets,
  never materializing `2^A`/`3^K`) — is endorsed at its recorded
  strength: the instrument is candidate-proof-grade kernel content; its
  reusability is a judgement about future work, routed to the Phase-2
  pricing radio, not a proved claim.

- **Fingerprint (addendum, computed after all writes):**
  `751c2fe6d437837fcfc2d437e192811b431743cf`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Addendum note, honestly attributed: the REVIEW session was torn down
  while the touched evidence legs ran detached in its background, and
  the MANAGE session was torn down the same way inside its own fresh
  re-run; the COMMIT seat (same model, `claude-fable-5`) verified the
  claim surface unchanged since the audit (git status: exactly the
  audited filing set, no partial writes from the killed legs), recorded
  the battery remainder in the plan's MANAGE+COMMIT record (8/44 legs
  re-verified PASS twice, zero failures observed; both runs died inside
  the long L583 leg; display-gate red on the two upstream displays,
  root repairing at its pen per `15D52BBA`), and computed this token
  after those records settled. No claim-bearing text moved after the
  audit.

## 70.6

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T11:16:07Z

- **Iteration:** 70.6

- **Central claim:** the candidate L683 kernel triple (eight modules at
  `candidate/Collatz/SpinePotential/L683_GarciaTalFloor/`, RESOLVE's
  comment-fixed byte-set recommended and probed here) is a
  kernel-checked, statement-faithful rendering of the filed L683 row
  (`math/lemmas.md` row 466, GT-FLOOR): `Collatz.L683.statement` /
  `Collatz.L683.claim` build sorry-free on the standard trio with
  `depends: []` (Seam B), the statement IS the filed sentence, the
  integration seam over the 70.5 connector is pure
  deletion+import+rename, and the package is ready to land under grant
  `51FAA0B7`.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** four independent gate chains already stood (ATTACK's
  verification_run3 purged-clone gate at HEAD `830b9788`; CONVERGE's
  own re-gate from byte-proven copies + its blind transcription with
  `rfl` statement identity + three negative controls at its own sites +
  full-depth walk of O3dFundamental/CensusAssembly/CensusCore-Chernoff;
  RESOLVE's landing gate #1 (canonical bytes) and gate #2 (fixed
  bytes) with byte-identical emitted manifests across all three gate
  runs (`9d97bf40…`), comment-only-edit proof 8/8, 120-declaration
  axiom sweep all within the trio, and full-depth walk of
  Dyadic/QualitativeTarget/Statement/Proof/Fidelity — the walk union
  covers every landing line). This pass attacked the remaining failure
  mode — statement drift — by hand-transcribing at this seat, from the
  live row read at PLAN (never from candidate module text), the whole
  filed sentence with all vocabulary unfolded to primitives
  (`Collatz.collatzT`, iterate, `Tendsto atTop atTop`, the odd-time
  subtype, real inverses): the claim inhabits the transcription AND
  `Collatz.L683.statement` equals the transcription by kernel `rfl`
  (`tmp/review/ReviewProbe706.lean`, run in RESOLVE's gate-2 clone,
  exit 0, output read: `tmp/review/review_probe_output.log`). The map
  convention was checked by fresh `#eval` against the row's T
  (printed `[0, 2, 1, 5, 2, 8, 3, 11, 4, 14]`, matching the values
  this seat precomputed from the row), and the claim's printed axiom
  closure is exactly `[propext, Classical.choice, Quot.sound]`. My own
  negative control at a seventh, previously unused site (quantifier
  guard `1 ≤ n` perturbed to `2 ≤ n`) fails elaboration with the
  printed mismatch showing the true statement
  (`tmp/review/review_negative_output.log`, exit 1) — the probe
  discriminates. Custody at this seat: the eight fixed-set candidate
  modules are `cmp`-identical to the gate-2 clone's installed copies
  (8/8); the tracked tree carries no L683 module and `git status`
  shows only the PREPARE-owned plan file — all three detached write
  fences held. Definitional hunt found no break: the odd-point
  rendering rides the odd-time subtype with the REINDEX pin
  (`summable_oddTimes_iff_oddPointValues`, the landed 70.5 connector)
  tying it to the filed odd-point-value series — honest, disclosed in
  the correspondence note; the row's fence sentences are scope
  disclosures, correctly NOT conjuncts; CONVERGE's downgrade of the
  "independent routes" sub-claim (the dyadic route imports and calls
  the same census core) is confirmed and its wording repair is
  comment-only, machine-proven elaboration-invisible (byte-identical
  emitted manifests). Known quantitative caveat carried, not a defect:
  the census constant is ~8.2e8 with bite threshold j ≈ 8209 — the
  row's claim is qualitative convergence, unaffected; consumers
  wanting explicit bounds get ~963,229 via the dyadic packaging's
  floorBound (RESOLVE's amended Draft 4).

- **Tier language:** kernel triple to be landed this seat under grant
  `51FAA0B7` (application #2) — "kernel triple landed", never
  "tier 2" (the root-commissioned non-author fidelity audit is the
  other half and has not run); the L683 row's tier cell untouched by
  this lane. No breakthrough claim (concurring with CONVERGE §5 and
  RESOLVE §9: a careful kernel formalization of an imported published
  composition — Garcia–Tal 1999 — with two modest local novelties; the
  hypothesis has no known witness; nothing bears on the conjecture).
  The "first formalization of Garcia–Tal" note stays NOT VERIFIED — no
  priority claim rides any filing or radio. ATTACK's model attribution
  stays a recorded gap (no sanctioned source exposes it); its product
  is booked under no model name.

- **Fingerprint (addendum, computed after all writes):**
  `c8a4a6977d73e7b65ddb97211ea906cf3568eba9`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Addendum note, honestly attributed: the REVIEW session was torn down
  while `scripts/test.sh` ran detached in its background, before the
  battery closed and before this token could be computed. The MANAGE
  seat (same model, `claude-fable-5`) re-ran the battery to completion
  — `gate battery: all green`, exit 0, all 33 touched evidence legs
  PASS — verified the claim surface unchanged since the audit except
  the battery's own deterministic evidence-output re-runs (L583
  `results.json` + two L527 lead probe outputs, timing fields only,
  every check `ok: true`), and computed this token after those writes
  settled. No claim-bearing text moved after the audit.

## 70.5

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T08:52:17Z

- **Iteration:** 70.5

- **Central claim:** the staged five-module package at
  `tmp/resolve/promote/odd_point_connector/` (ATTACK's
  OddPointExtraction connector + CONVERGE's OddPointFullOrbit,
  OrbitDivergence, L581OrbitInstance, L393ActualOrbits; 78 public
  declarations) is a kernel-checked, statement-faithful concrete-orbit
  connector: it renders the Syracuse odd-point extraction of actual
  positive shortcut orbits, discharges the L393 fragment's disclosed
  prose identifications (`L393Divergent` = divergent orbit, both
  directions; the ι-indexed family instantiated on actual orbits),
  instantiates L393(b)'s fakeDIV emptiness and quantified dip cost and
  the L581-PI core's three orbit premises on actual divergent orbits,
  proves the filed L683 row's second conjunct equivalent to its first,
  and builds sorry-free on the standard trio with zero claim surface
  (claims stay 27).

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  driver + purged-clone gate; CONVERGE's own re-gate script,
  transcription probe, four negative controls, 304-start independent
  Python re-derivation, and two kernel-decided concrete certificates at
  starts ATTACK never used; RESOLVE's line-by-line source walk of all
  1021 lines, fresh-clone landing gate at the exact final paths with
  non-circular staleness control, 6/6 positive probes, 14/14 negative
  controls, and the complete 78-declaration axiom sweep). This pass
  attacked the remaining failure mode — statement drift — by
  hand-transcribing at this seat, from the live ledger rows
  (`math/lemmas.md` rows 320/358/466) and the Core map definitions
  (never from candidate module text), five statements with all
  connector vocabulary unfolded to `collatzT`/`syracuse`/`oddPart`/
  `padicValNat`: the L393(b) quantified dip cost with the literal
  `3 * Real.log 2` constant on the actual orbit's Syracuse odd points,
  the fakeDIV emptiness on the same, the L683 odd-point/full-orbit
  summability equivalence, the L325(a) unbounded⟺divergent word
  bridge, and the disclosure-(ii) biconditional (orbit divergence IS
  odd-point divergence). All five elaborate in RESOLVE's verified
  landing clone (`tmp/review/ReviewProbe.lean`, output
  `tmp/review/review_probe_output.log`, this seat's own run), and all
  six probed faces print axiom closure exactly
  `[propext, Classical.choice, Quot.sound]`. My own negative control
  (dip-cost constant perturbed to `2 * Real.log 2`, a design distinct
  from the attack's, CONVERGE's, and RESOLVE's controls) fails
  elaboration with the printed mismatch showing the true
  `3 * Real.log 2` — the probe discriminates
  (`tmp/review/review_negative_output.log`, exit 1). Custody: the five
  staged module files are `cmp`-identical to the landing clone's
  installed copies; the package's `SHA256SUMS` checks 35/35 OK; the
  tracked tree carries none of the five modules and `git status` shows
  only the two entries present at PLAN (all three detached write
  fences held). Definitional hunt at this seat found no break: the
  redundant `_hDivergent` binder on the concrete dip-cost face is
  weaker-than-provable presentational uniformity, honestly disclosed
  and adjudicated KEEP by RESOLVE; the `decide +kernel` usage is the
  documented kernel evaluator, not `native_decide` (forbidden-surface
  scans empty on all five sources); the two sub-trio axiom closures
  are subsets, which the audit accepts.

- **Tier language:** kernel content verified in staged scratch, to be
  filed this seat as plain declarations (zero claim surface — claims
  27 unchanged, machine-confirmed on all three chains + my probe run);
  no tier asserted from this seat; the L393/L581/L683/L325 rows' tier
  cells untouched; never "kernel triple", never "tier 2". CONVERGE's
  four supplementary modules carry Tier-0 author-recorded language
  with RESOLVE's non-author source walk recorded beside them — still
  Tier 0; the walk is a rung note, not a tier. No breakthrough claim
  (concurring with CONVERGE §10 and RESOLVE §9: connector/interface
  class, elementary orbit arithmetic and reindexing; nothing proves
  divergence, bounds reciprocal mass, or moves FLOOR; no priority-≥8
  radio owed).

- **Fingerprint (addendum, computed after all writes):**
  `96dd6b3b731b87b9dd88c958110981f28302483f`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 70.4

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T06:29:02Z

- **Iteration:** 70.4

- **Central claim:** the staged L326 GLOBAL CAP discharge package at
  `tmp/resolve/promote/l326_cap/` (GlobalCapDischarge + GlobalCapSharp +
  SharpHeadroom, nine load-bearing declarations) is a kernel-checked,
  statement-faithful discharge of the filed `L581GlobalCap` hypothesis
  from `hpos + hT` alone — no `hinf`, no premise beyond the plan §3
  set — making the L581 PI core a kernel theorem under exactly its four
  filed premises, with the sharp variant (40/27) and the certified
  headroom (40/27 < (10/9)e^{1/3}) sound beside it, all sorry-free on
  the standard trio with zero claim surface.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  driver run1; CONVERGE's fresh-clone re-gate + extremal/counter-probes
  + non-vacuity control; RESOLVE's own re-gate in the exact landing
  shape — all three modules installed, 115 modules / 3840 constants /
  27 claims AUDIT PASS — plus hand pins and a line-by-line source
  walk). This pass attacked the remaining failure mode — statement
  drift — by hand-transcribing at this seat, from the live card prose
  and resident vocabulary (never from the candidate theorem text), six
  statements: the filed GLOBAL CAP display ninth-power-cleared on the
  orbit product under the injectivity guard (proved by the discharge
  theorem THROUGH the `L581GlobalCap` defeq unfold), the sharp 40/27
  form, the via-sharp recovery of the same filed statement, the PI core
  under exactly the four filed premises with the card's three escapes
  as conclusion, the headroom inequality, and the strict constant
  ordering (4/3)⁹ < (40/27)⁹ < (1552/1000)⁹ — all elaborate in
  RESOLVE's verified clone (`tmp/review/ReviewProbe.lean`, output
  `tmp/review/review_probe_output.log`, exit 0, this seat's own run),
  and all nine new declarations print axiom closure exactly
  `[propext, Classical.choice, Quot.sound]`. My own negative control
  (linear term perturbed to `3k−1`, a design distinct from the
  attack's and RESOLVE's controls) fails elaboration with the printed
  mismatch showing the true `3k−2` — the probe discriminates
  (`tmp/review/review_negative_output.log`, exit 1). Custody: the
  probed clone's three new modules are `cmp`-identical to the staged
  `promote/l326_cap/` bytes AND its three resident modules
  `cmp`-identical to tracked HEAD; the package's own `SHA256SUMS`
  checks clean. Definitional hunt at this seat found no break: the
  polynomial identity is kernel-checked by `ring` (the coefficient
  vector cannot be silently wrong); the telescoping step's arithmetic
  ((3n−2)·M/(M−3) ≤ 3n+1 ⟺ M ≥ 3n+1) is exactly the resident counting
  floor with no slack; the 3∣x₀ branch's (10/9)(4/3) = 40/27 is an
  equality; the injectivity guard lives inside the filed definition
  (fidelity, not a smuggled premise); the guard's emptiness on
  convergent orbits matches L326's filed scope ("pairwise distinct
  values (e.g. any divergent orbit)").

- **Tier language:** kernel content verified in scratch, to be filed
  this seat as plain declarations (zero claim surface — claims 27
  unchanged, machine-confirmed on all three chains + my probe clone);
  no tier asserted from this seat; the L326 and L581 rows' tier cells
  untouched; never "kernel triple", never "tier 2". The sharp-constant
  finding (40/27, true constant exactly 4/3 by bounded extremal
  search) is Tier-0 author-recorded language for the owning front —
  NOT a breakthrough (concurring with CONVERGE and RESOLVE: a constant
  sharpened on a filed sub-lemma by a route in hand; no priority-≥8
  radio owed).

- **Fingerprint (addendum, computed after all writes):**
  `71a073ce495dd0a249c72d98dce4f74adf019d97`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 70.3

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T04:43:21Z

- **Iteration:** 70.3

- **Central claim:** the staged L393(a)+(b) kernel fragment at
  `tmp/resolve/promote/l393/` (Definitions + recommended Factorization
  with `l393_cells_pairwise_disjoint` + FakeDiv, 17 load-bearing
  declarations) is a kernel-checked, statement-faithful hypothesis-form
  rendering of the filed L393 clauses (a) and (b) (`math/lemmas.md:358`
  and the claim page, read live) — complete on both sentences of (b),
  sorry-free on the standard trio, zero claim surface, one-direction
  fence intact, repaired clause-(b) attribution syntactically enforced.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  driver run2; CONVERGE's purged-clone re-gate + fidelity probe;
  RESOLVE's third purged-clone reproduction with `RESULT.txt`
  byte-identical, plus its own build+audit of the amended module). This
  pass attacked the remaining failure mode — statement drift — by
  hand-transcribing the filed sentences from the row at this seat with
  every definition written out inline (never copied from module text)
  and elaborating them against the staged declarations in RESOLVE's
  verified clone: `tmp/review/ReviewProbe.lean`, output
  `tmp/review/review_probe_output.log`, exit 0 — all five transcriptions
  (the (a) factorization with NO fake-DIV premise in its type, the
  first-axis disjointness, the (b) fake-DIV emptiness on the filed
  Syracuse recurrence, the dip cost with the literal constant
  `3 * Real.log 2` and `(d − W − log₂ x₀)` form on `j < p`, and the
  whole-tame-side identification) unify definitionally, and all five
  print axiom closure exactly `[propext, Classical.choice, Quot.sound]`.
  Custody: the probed clone modules are `cmp`-equal to the staged
  `promote/l393/` bytes; `shasum -c SHA256SUMS` all OK. Definitional
  hunt at this seat found no break: `Real.log` is natural log so the
  constant IS 3 ln 2; `l393Log2 = log/log 2`; mass direction `≥`;
  `L393CofinallyTame` bridged to the filed `liminf R_p < ∞` by the
  proved dichotomy; the `_syracuse` forms consume only positivity + the
  exact filed recurrence (v arbitrary — safe-direction weakening); no
  declaration anywhere concludes tameness from summability. The one
  external identification (`L393Divergent` = odd points → ∞, licensed
  by tier-1 L325(a) as prose) is disclosed in the correspondence note
  and README — a fidelity-audit item, not drift found here.

- **Tier language:** kernel content verified in scratch and filed this
  seat as plain declarations (no claim surface — claim count 27
  unchanged, machine-confirmed thrice + my probe run); no tier asserted
  from this seat; the L393 row stays tier 0; never "kernel triple",
  never "tier 2". CONVERGE §5's L683 target weakening
  (`GT6Census`/`GT6DyadicEventual`) carries as proved-statement
  reduction bookkeeping at author rung — hypotheses remain hypotheses;
  nothing proves L683 or GT(6).

- **Fingerprint (addendum, computed after all writes):**
  `7b9c1120f263b3ff4878188d7bf69915d654b1a9`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 70.2

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-31T02:22:18Z

- **Iteration:** 70.2

- **Central claim:** the named theorem
  `Collatz.l581_pi_supercritical_count_escape` is a kernel-checked,
  statement-faithful hypothesis-form rendering of the filed L581 PI
  core (the CLAIM sentence of
  `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`,
  statement lines 24–33) — complete, sorry-free on the standard trio,
  zero claim surface added — with the divergence input exposed exactly
  once as `L581RatioEscape`, the L325(c) bridge proved inline, and the
  staged modules (Content + Clause326iii + GlobalCap) gate-clean and
  ready to land.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent gate chains already stood (ATTACK's
  driver; CONVERGE's purged-clone rebuild with non-circular `--check`
  against the preserved manifest, byte-proven sources, an independent
  Python re-derivation of the card's quantities matched against `#eval`,
  and two discriminating negative controls; RESOLVE's re-gate of both
  the clone and the attack workspace plus a third card reading). This
  pass attacked the remaining failure mode — statement drift — by
  hand-transcribing the expected theorem type from the card at this
  seat and elaborating it against the named theorem in the verified
  clone (`tmp/review/ReviewProbe.lean`, output
  `tmp/review/review_probe_output.log`, exit 0): the transcription
  unifies, and all nine load-bearing declarations (the PI theorem, the
  two bridge lemmas, the four Clause326iii/GlobalCap conditionals, the
  mod-3 lemma, the packing floor) print axiom closure exactly
  `[propext, Classical.choice, Quot.sound]`. Definitional hunt at this
  seat found no break: strict `<` in the ν/S inventory, the `/3`, T_W's
  `1 ≤ N` and `≤`, Ψ's `∪{0}`, parity-before-step at `r+j`, conclusions
  at `W+1`, H326 guarded by odd-point injectivity (L326's own
  hypothesis), B-over-ℕ sufficient for the limsup=∞ renderings, and
  the cofinality rendering equivalent to infinitude over ℕ. The
  weakenings in the exposed hypotheses run in the safe direction only
  (filed L326(iii) ⇒ rendered clause ⇒ H326, the first implication by
  the card's own certified `1552/1000` bracket and a dropped conjunct,
  the second kernel-checked as `l581_ratioEscape_of_clause326iii`).

- **Tier language:** kernel content verified in scratch and filed this
  seat as plain declarations (no claim surface — claim count 25
  unchanged, machine-confirmed); `Conditional` in the ladder's sense as
  a formal statement; `Candidate proof` as a claim about the filed PI
  core pending the root-commissioned fidelity audit; no tier asserted
  from this seat, never "kernel triple", never "tier 2".

- **Fingerprint (addendum, computed after all writes):**
  `c377e6902dcdc84a43ad572de28b55f5b0b191e0`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 70.1

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-30T23:54:10Z

- **Iteration:** 70.1

- **Central claim:** the exact four-clause L582 kernel lift is complete
  and gate-clean in both scratch variants (plain/filed and staged
  triple), and the Lean statement is faithful to the filed prose at
  `math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`
  — no clause rendered weaker, stronger, or other than filed.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three prior gate chains were already independent (ATTACK's
  own, CONVERGE's and RESOLVE's purged-clone rebuilds from byte-proven
  sources); this pass attacked the one failure mode a build cannot catch
  — statement drift — by re-deriving the correspondence from
  `Statement.lean` read fresh against the page prose, clause by clause:
  (i) verbatim (`Int.gcd (wordC 3 u) 3 = 1` under `1 ≤ wordK u`); (ii)
  generalized to all `O ≥ 1`, stronger never weaker, both equalities
  separate conjuncts; (iii) "arbitrarily large" as `∀ B ∃ E ≥ B`, both
  fences hypotheses under a universal `∀ u ∀ E`, endpoint and
  reaches-one literal; (iv) "nonzero" as `1 ≤ wordK u` (the strong
  reading), the tail as exact orbit values (`2^(E−s)` on the zero run,
  the `1,2` terminal cycle), both D3 and pd preservation, and the
  literal `3 − 2(E+2t−j) < 0`. The two standing fidelity notes
  (exactness-implicit in "is a positive integer"; the clause-(ii)
  proof-route substitution, disclosed) are notes, not drift. One fresh
  computation run by this seat (its own probe, not ATTACK's, in
  RESOLVE's built clone; printed output read): the surface's
  definitional shape kernel-accepted by `rfl`, `claim : statement`
  typechecks, axiom closure exactly `[propext, Classical.choice,
  Quot.sound]` — `tmp/review/review_probe_output.log`, exit 0.

- **Tier language:** kernel content verified in scratch; triple staged
  pending the cross-pen `lean:` pin; no tier asserted from this seat.

- **Fingerprint (addendum, computed after all writes):**
  `9e2aae37975583c3ac0d9c1da1ea65480e6beafa`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 139.1 — L325 stage-1 kernel core (clauses a, b, c, e)

- **Model stamp:** Claude Fable 5, model id `claude-fable-5` (this
  session's own stated identity).

- **Timestamp:** 2026-07-31T23:05:55Z

- **Iteration:** 139.1

- **Central claim audited:** the seven staged modules at
  `tmp/resolve/promote/l325_core/` (byte-sealed, 19-file
  `DIGESTS.sha256` re-verified 19/19 OK by this seat) are a sorry-free,
  standard-trio-only, zero-claim-surface, statement-faithful stage-1
  kernel rendering of the filed L325 row — clauses (a), (b), (c), and
  (e), i.e. the row's COMPLETE clause set.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three independent clean-clone gates upstream (ATTACK's
  run3, CONVERGE's seven-module §10.1, RESOLVE's own-driver Phase A —
  all printing AUDIT PASS 4674/149/29 with claims byte-unchanged at 29)
  attacked the build; the fidelity half was attacked by CONVERGE's
  blind-transcription probe + full source walk + exact-rational numeric
  legs and RESOLVE's independent full walk + byte-identical numeric
  re-runs; nine controls (eight refutation-class + the sign-site
  elaboration mutation) pin the load-bearing sites. This seat attacked
  the one remaining failure mode — statement drift missed by both
  walks — with its OWN hand-transcription of the row read live from the
  claim page: fresh coordinate definitions closing `rfl` against the
  staged ones; clauses (a), (b) (congruence, at-most-first in two-index
  form, window), (c) (both log constants, the (5/6)t estimate on
  [0,1/3], y_p = x_0·P_p, the telescope, the five-way chain with my own
  renderings of (1)–(5), the dyadic bracket strict-left/≤-right), and
  (e) (TClockTame ⟺ the filed 3^{O_N} ≤ 2^{N+W} by `Iff.rfl`, the
  filed-shape implication with the UNIVERSAL floor hypothesis and base
  time s₀, the contrapositive with both conjuncts) — ALL elaborated in
  RESOLVE's verified clone, exit 0, no error lines
  (`tmp/review/review_probe_139_1.log`, printed output read; then
  re-gated under `lake build Collatz.ReviewProbe139A` per the 70.2 gate
  rule — `autoImplicit = false` applied — Build completed successfully,
  all eight axiom lines byte-identical). One fresh
  computation run by this seat: that probe elaboration, including NC9 —
  my new refutation-class control at the previously unprobed
  empty-product base P_0 = 1 (the anchor of the telescope): the
  off-by-one mutation `P_0 = 1 + 1/(3x_0)` yields False for every
  positive start from the staged definition + resident positivity; the
  control file BUILDS. `#print axioms` on the seven load-bearing staged
  declarations + NC9: exactly `[propext, Classical.choice, Quot.sound]`,
  all eight lines read directly. Known scope facts carried, not
  defects: (2)/(3) rendered as bounded partials with the
  Tendsto-bridges kernel-certified; the ℝ-valued dyadic tsum bracket
  carries condition (1); occupancy is total with `Nat.card` junk off
  `hinj` (NC5 witnesses load-bearingness); clause-(b) lemmas carry no
  positivity hypothesis (disclosed strengthening).

- **Tier language:** kernel content verified in scratch at
  `Candidate proof` rung; stage-1 plain declarations, zero claim
  surface — less than a triple by design; no tier asserted from this
  seat; statement fidelity awaits the root-commissioned non-author
  audit at stage 2.

- **Fingerprint (addendum, computed after all writes):**
  `766ece8b73c500bafeb4652ea8e89094497c4596`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Custody note: REVIEW's session ended before this addendum could land
  (its foreground battery was still running at teardown); the MANAGE
  seat relaunched the battery detached, held open to completion
  (`gate battery: all green`, exit 0, log
  `tmp/review/battery_139_1.log`), restored three battery-run-noise
  `math/` output files to HEAD bytes and removed one stray untracked
  output (outside-fence side-effects, zero evidentiary weight), and
  computed this token after those acts — the claim-bearing surface at
  hashing time is exactly REVIEW's filed surface: `lean/Manifest.json`
  (modified) + the untracked
  `lean/Collatz/G2Divergence/L325_DivcloseEquivalencePackage/` (the
  `.fractal` tree, memory included, is excluded by the command).

## 139.3

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-08-01T04:21:25Z

- **Iteration:** 139.3

- **Central claim:** the digest-pinned promote byte-set (the L325 rigid
  triple `Statement.lean`/`Proof.lean`/`Fidelity.lean` at
  `2ddd11c9…`/`21d2b9fc…`/`182ccea3…`, staged at `tmp/attack/promote/`
  and byte-identical in work/, promote/, and both verification clones)
  is a kernel-checked, statement-faithful rigid rendering of the filed
  L325 row read live (the claim page statement block — the row's
  COMPLETE clause set (a), (b), (c), (e), no clause (d)):
  `Collatz.L325.statement = partA ∧ partB ∧ partC ∧ partE`,
  `Collatz.L325.claim : statement` proved from the landed stage-1 core
  alone, gating green as a landing (claims 29→30 with L325 the only
  delta, `depends: []`, exactly the standard trio, deterministic double
  emit, `statement.sha256Unfolded` reproducible), ready to land under
  the LAST `51FAA0B7` grant application per E7EC705B.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a
  tier.

- **Reason:** three independent clean-clone gates already stood
  (ATTACK's `verification_run2/`, CONVERGE's `gate/run1`, RESOLVE's own
  `tmp/resolve/gate/run1` — all agreeing on every printed number
  against the same HEAD `4c78d68b` and the same pinned bytes, fingerprint
  `e11ae3f2…` byte-equal across all three); the fidelity half was
  attacked by CONVERGE's own blind transcription with every short name
  chased to its resident definition, seven negative controls total
  (ATTACK's three reproduced from byte-proven probes + CONVERGE's four
  at fresh sites) plus a positive control and a `simpa`-launder test,
  and independent exact-rational re-derivation of every filed
  constant/identity (RESOLVE re-ran it byte-proven: `ALL LEGS AGREE
  WITH THE FILED STATEMENT`). This seat attacked the one remaining
  failure mode — statement drift shared by all upstream walks — with
  its OWN hand-transcription of the row read live from the claim page:
  sixteen probes (the kernel-`rfl` four-part decomposition;
  `claim : statement`; clauses (a) both sentences with `Tendsto` and
  the positive-period primitive form written out; (b) residue/
  first-only/window with odd points and valuation unfolded to
  `syracuse`/`oddPart`/`padicValNat`; (c) both log bounds with the
  literal `3` and `18/5` and `P_p` as the filed product, identities I1
  (with `R_p`, `e_p`, `x_0` fully unfolded) and I2, the four adjacent
  iffs with (1)/(4)/(5) as `Summable` primitives, the dyadic bracket
  strict-left `2^{j+1}`/`≤`-right; (e) finiteness and tame-value
  package and contrapositive with `TClockTame` unfolded to
  `3^{Σ parity} ≤ 2^{N+W}` on `collatzT^[i] · % 2` primitives and
  `P_∞` as the tail `iSup`) — ALL discharged through explicit
  term-mode projections of `Collatz.L325.claim`, never `simp`;
  elaborated in RESOLVE's verified gate clone under `lake build`, exit
  0 (`tmp/review/review_probe_139_3.log`, printed output read). Fresh
  computation run by this seat: that build, including two fresh
  map-convention `#eval`s at start 123 (no prior seat used it) printing
  exactly the hand-precomputed shortcut orbit
  `[123, 185, 278, 139, 209, 314, 157, 236, 118, 59, 89, 134]` and
  Syracuse odd points `[123, 185, 139, 209, 157, 59, 89, 67, 101, 19]`;
  `#print axioms Collatz.L325.claim` printed exactly
  `[propext, Classical.choice, Quot.sound]`, read directly. My own
  negative control at a site no prior seat perturbed — the clause-(e)
  tame-value positivity CONCLUSION floor `1 ≤ collatzT^[k] n` mutated
  to `2 ≤` — fails elaboration with the printed mismatch showing the
  true `1 ≤` shape (`tmp/review/review_negative_139_3.log`, exit 1) —
  the probe discriminates. Custody at this seat: the gate clone's
  installed triple `shasum`-identical to the promote set (3/3, run by
  this seat); probe files removed from the clone after the runs;
  tracked tree carries only the pre-existing five entries. Known scope
  facts carried, not defects: the three CONVERGE §5a
  disclosure-completeness notes (the conditional dyadic bracket is the ONLY
  faithful ℝ rendering — the unconditional strict form is unavailable;
  clause (e) binds the TAIL's `P_∞`, safe direction; the filed `x_{s₀}`
  read as the T-clock value, the reading the clause's own framing
  dictates), the `simpa`-not-`rfl` strength of the whole-row
  transcription pin (measured non-laundering), and the vacuity profile
  (partC/partE conditional on objects equivalent to a divergent orbit —
  faithful to the filed row's own conditional character). Two minor
  staged defects (the patch's carry/carrier word slip; the
  `Fidelity.lean` "Non-vacuity" heading, retitle variant
  manifest-neutrality PROVEN by RESOLVE) — both repairs staged, applied
  at this seat's filing below.

- **Tier language:** kernel triple verified in staged scratch, to be
  landed this seat under the LAST `51FAA0B7` application (grant
  E7EC705B: tier cell untouched at `1`; same-iteration g2p courtesy
  radio; battery green before COMMIT) — "kernel triple landed + pin
  applied", never "tier 2" (the root-commissioned non-author fidelity
  audit is the other half and has not run). No breakthrough claim
  (concurring with CONVERGE §9 and RESOLVE §12: a kernel-packaging
  instrument over the lane's own 139.1-landed stage-1 core; no new
  mathematics). ATTACK's served model recorded as fact per CONVERGE §0:
  codex `gpt-5.6-sol`, no pinned model to violate.

- **Fingerprint (addendum, computed after all writes):**
  `12d6ffb837669cf56373150e0ea7c79ee8784457`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Custody note, honestly attributed: REVIEW's session ended at harness
  teardown while its nohup-detached battery ran (the log-from-the-start
  rule held; every filing, verdict, fold, radio, and the post-mortem
  had already landed on disk). The battery survived that teardown
  (orphaned to PPID 1, observed running at MANAGE) and was killed at a
  LATER session boundary at a leg boundary — span 1 green through the
  unconditional gates + 36 evidence legs (`tmp/review/battery_139_3.log`,
  2,332 lines, zero failures under `set -euo pipefail`). The MANAGE
  seat (same model, `claude-fable-5`) resumed with a checkpointed
  driver over exactly the 39 remaining touched-evidence legs, held the
  seat open to completion — `resume battery: all green`, exit 0, zero
  error signatures (`tmp/review/battery_139_3_resume.log` +
  `_resume_done.txt`, 39/39) — re-confirmed the unconditional gates
  fresh in-seat (audit `4763 constants … 30 claims: AUDIT PASS`,
  `tools ledger --check`, `tools reflint`, wiki lint ×3 all clean),
  re-verified the landed byte digests against the pinned table (4/4),
  applied the side-effect convention (three tracked run-noise outputs
  restored to HEAD bytes; one stray untracked output deleted), and
  computed this token after those acts — the claim-bearing surface at
  hashing time is exactly REVIEW's filed surface: `lean/Manifest.json`
  plus the L325 claim-page pin, regenerated `math/lemmas.md`, and
  `wiki/lean_authoring.md` (tracked diff) and the three untracked L325
  triple modules (the `.fractal` tree, memory included, is excluded by
  the command). The operator declined the proposed tmp clone sweep
  mid-MANAGE; no tmp deletion ran beyond the convention's stray-output
  removal, and tmp/ is outside the hashed surface regardless.

## 139.2

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-08-01T02:17:50Z

- **Iteration:** 139.2

- **Central claim:** the staged five-file byte-set at
  `tmp/attack/promote/` (FILESET.sha256-verified) is a faithful,
  kernel-green closure of both posed legs — the `lean/Audit/` rider
  adds `statement.sha256Unfolded` strictly additively (29 claims, all
  legacy fields byte-equal, deterministic at `81436356…63723`, the
  named-parts blind spot demonstrably closed on two independent
  mutations), and the L601 `VacuityFamily.lean` proves the four
  materiality pins (injective from Cantor space, pd-free at EVERY
  position, literal-H1 vacuous, DIV*) with the two disclosure surfaces
  telling one source-located, materiality-inclusive story whose
  declaration-bearing bytes are unchanged from steward pin `7840f2ce`.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a
  tier.

- **Reason:** attacked at the filing consequence (this seat is about to
  apply the byte-set to the tracked tree). One computation re-run
  freshly by this seat — its OWN independent simulation
  (`tmp/review/review_139_2_audit.py`, written at this seat, not
  adapted from any driver; arithmetic run-depth over the zero-site
  list): pd refuted at all p<3000 on 4 parameter streams, the
  Lean-witness margin minimum reproduces at exactly 259, zero residues
  mod 17 ⊆ {0,1}, the 15/17 density floor holds to N=3000, exact-Q
  pValue growth confirmed, 512 parameter prefixes give 512 distinct
  zero-site tuples, and BOTH negative controls fire (linearly spaced
  zeros leave pd standing; a third zero-residue breaks the floor).
  Printed log: `tmp/review/review_139_2_audit.log`, RESULT=PASS. The
  staged pin-theorem types were read directly from the staged bytes
  and say exactly what all three records claim. Upstream chain intact:
  ATTACK (codex per step pin) five claims, CONVERGE (opus-5, stamp =
  pin) HELD all five with an independent L244 full-rebuild regression
  + the residual bare-namespace blind-spot finding (24/29 exposure,
  `Computational evidence`), RESOLVE (fable-5, stamp = pin) adjudicated
  both done-conditions MET with its own re-runs. No defect found by
  any seat, including this one.
