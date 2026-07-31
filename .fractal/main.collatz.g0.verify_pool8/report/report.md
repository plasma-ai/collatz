# Pool 8 independent verification report

**Vehicle:** `main.collatz.g0.verify_pool8`  
**Branch:** `main.collatz.g0.verify_pool8`  
**Frozen branch:** `main.collatz.g0`  
**Frozen commit:** `5204a79cc259b282121763f233f2bc7486dde708`

The artifact was read only through `git archive` extraction. For lot 1 the
rooted paths read were:

- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/_index.md`;
- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence/_index.md`;
- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence/main.py`;
- `math/g0_cycles/L119_hercher_ladder_stall/_index.md`; and
- `math/lemmas.md`.

The sanctioned live dependency check additionally read
`math/g0_cycles/L2_cycle_equation_admissibility/_index.md` and
`math/g0_cycles/L3_cycle_product_identity/_index.md` from
`main.collatz.g0` with `git show`; neither was used as a replacement for a
frozen lot artifact.

For lot 2 the rooted frozen paths read were:

- the complete tree
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/`, including the
  claim card, proof, author evidence and outputs, and adopted keeper tree;
- `.fractal/main.collatz.g0.verify_pool6/report.md`, lines 50–388 (the actual
  pool6 lot-1 license and verdict), plus its lot-1 harness inventory;
- `math/g0_cycles/L576_uniform_area2_exclusion/_index.md` and
  `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report.md` as
  related frozen context; and
- `math/lemmas.md`.

The plan inventory called L587’s adopted
`evidence/verify/report.md` the pool6 report. Its bytes instead identify the
older pool-2 vehicle and pin. The actual pool6 report above was therefore
extracted from the same frozen commit; no plan, memory, or live sibling
material was substituted.

For lot 3 the rooted frozen paths read were:

- the complete 13-file tree
  `math/g0_cycles/L588_corner_window_word_faithfulness/`, including the
  claim card, proof, author evidence/output, and every adopted keeper file;
- `.fractal/main.collatz.g0.verify_pool6/report.md`, lines 390–790 (the
  actual pool6 L588 license, verdict, survivor scope, and repair shapes);
- the pool6 base tree for the same dossier at
  `f5846e4a723a0204af3de740b1ea7deb75f726ec`, used only for the bytewise
  repair-breadth comparison; and
- the pool6 survivor-fence consumer inventory:
  `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report.md`,
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/report.md`,
  `math/g0_cycles/L619_corner_prefix_budget_exclusion/{_index.md,_proof.md}`,
  `math/g0_cycles/_index.md`,
  `math/spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/_index.md`,
  that route’s `evidence/corner_block_tiling/census_port.py`, and
  `math/lemmas.md`.

The prior verifier’s adopted `evidence/verify/report.md` was read as a
historical pool-2 report, not as the pool6 repair license.

For lot 4 the rooted frozen paths read were:

- `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index.md`;
- the complete six-file author-evidence tree
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/full_modulus_m2/`;
- the complete page-and-evidence tree
  `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/`;
- `.fractal/main.collatz.g0.verify_de_pool5/report/report.md`, lot 5, as the
  frozen license and exact wider-witness record answered by the re-scope; and
- `math/lemmas.md`, plus the adjacent page’s cited `mixed_rung.md` carrier
  located in the same frozen tree for dependency classification.

For lot 5 the rooted frozen paths read were:

- the complete 20-file tree
  `math/g0_cycles/L618_depth_m_collapse_identity/`, including
  `size_law_addendum.md`, the claim/proof/author-evidence/adopted-keeper
  context, and all five files under `evidence/size_law_135/`;
- `.fractal/main.collatz.g0.verify_de_pool5/report/report.md`, lot 6, as the
  frozen repair license and survivor record;
- `wiki/nodes/verify.md`, as the frozen report contract; and
- `math/lemmas.md`.

For lot 6 the rooted frozen paths read were:

- `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/carry_collapse.md`;
- the complete five-file evidence tree beside it,
  `evidence/carry_collapse/{_index.md,main.py,profile.json,profile_B.json,resolution_addendum.py}`;
- the full-modulus lead
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index.md`,
  including its named profile-checker debt;
- the corner-window door `_index.md`, `wiki/nodes/verify.md`, and
  `math/lemmas.md`.

All six lots are adjudicated below. Across the docket, sanctioned live reads
were limited to the per-lot dependency reads of
`main.collatz.g0:math/lemmas.md` and, for lot 1 only, the L2 and L3 claim pages
named above. No live surface replaced a frozen lot artifact.

## Verdicts and repair shapes (docket summary)

### Lot 1 — unconditional corner m-floor lead

**Verdict: refuted-as-stated.** The corrected \(m\ge92\) computation and the
saturation obstruction to \(m\ge93\) survived. The deciding surfaces are the
false inequality \(\log_2(1+2^{-73})<2^{-73}\), omission of positive
recurrence slack from the displayed climb cap without an absorption lemma,
and the reversed lower-bound logic in the “bare floor” \(m=91\) label.

**Repair shapes:** use a valid logarithm bound; carry
\(\operatorname{cap}_{\varepsilon}\) through the proof while reserving the
smaller cap only where conservative; relabel the bare-floor row and point the
exclusion to the full scan; and couple slack and bound-direction mutations to
the exit gate. Preserved harness: `harness/lot1_corner_m_floor/run.sh`, with
five planted controls. Run from the worktree root:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot1_corner_m_floor/run.sh
```

### Lot 2 — L587 repaired-dossier regrade

**Verdict: refuted-as-stated.** The single-seam divisibility exclusion, the
index-preserving magnitude-two rerun, and the honest Decimal docstring
survived. The keeper index nevertheless calls a historical 922-row scan the
“current warrant” while its script reads no current page bytes, and the card's
exact-through-\(j=22\) sentence has no matching engine.

**Repair shapes:** make the keeper explicitly historical and pin-scoped, add
a page-coupled current-repair leg, and delete/qualify the \(j=22\) sentence or
preserve an exact supporting engine; retain the two successful repairs.
Preserved harness: `harness/lot2_l587_regrade/run.sh`, with six planted
controls. Run:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot2_l587_regrade/run.sh
```

### Lot 3 — L588 repaired-dossier regrade

**Verdict: refuted-as-stated.** The repaired word-faithfulness mathematics,
the four-control count, and the bounded word engines survived. The adopted
README still calls \(x=1\) a counterexample to the now-qualified current card;
the licensed current-statement first-descent leg was never added; and the
\(j=123\) caps-family wall is overstated as universal residue necessity.

**Repair shapes:** relabel the \(x=1\) leg as historical boundary regression;
add a page-coupled current qualifier/first-descent leg; narrow the \(j=123\)
sentence to the proved cap family; retain the control-count and mathematical
engines. Preserved harness: `harness/lot3_l588_regrade/run.sh`, with six
planted controls. Run:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot3_l588_regrade/run.sh
```

### Lot 4 — m=2 kill and adjacent-cluster re-scope

**Verdict: refuted-as-stated.** The two-block contradiction and the expressly
width-three (\(k=2\)) adjacent-cluster computation, including the two-way exit
gate, survived. The m=2 prose confuses largest start with largest valuation;
the first wider witness row splices \(j=7\) values into \(j=8\); present-tense
frontmatter/prose/code still claim arbitrary-width verbatim transport; and the
proof delegates a load-bearing step to the ungraded `mixed_rung.md` candidate.

**Repair shapes:** say “largest valuation”; restore one internally consistent
wider witness; restrict transport surfaces to \(k=2\) while retaining only
arbitrary-width coalescence; and inline the mixed-rung step or first obtain an
admissible grade for it. Preserved harness:
`harness/lot4_m2_adjacent_rescope/run.sh`, with six planted controls. Run:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot4_m2_adjacent_rescope/run.sh
```

### Lot 5 — repaired L618 size-law addendum

**Verdict: refuted-as-stated.** The two-sided size law, rescaled law,
valuation/base statements, all 135 exact rows, manifest, backend receipt, and
planted-exception exit survived. The F-cap still quantifies undefined
configurations and \(m2,m3\); the proof explicitly consumes the inadmissibly
graded L618(ii) row; and “default reproduces the artifact” is false
byte-for-byte because `elapsed_seconds` is volatile. The displayed `O(3)` is
also not a hard three-bit certificate.

**Repair shapes:** define and prove or remove the F-cap inventory; derive the
matching expansion locally or wait for an admissible L618 grade; canonicalize
the receipt or state a tested normalization; and replace `O(3)` by a proved
hard error or honest \(O(1)\). Preserved harness:
`harness/lot5_l618_size_law/run.sh`, with six planted controls. Run:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot5_l618_size_law/run.sh
```

### Lot 6 — carry-collapse wall package

**Verdict: refuted-as-stated.** The collapse and bilinear identities,
2-adic decoder, fixed-unit coupling, one-sided kill direction,
\(\Delta>2^{A-74}\), entropy/count margin, terminal exhibit, and two-profile
pricing survived. Deciding surfaces are the undocumented `[:900]` cap omitting
2,722,322 advertised factor pairs; false \(c^*\) maximality because \(c^*+1\)
still satisfies the actual size inequality; a degree-only polynomial
corollary missing its magnitude premise; the false universal cylinder iff at
\(M=R=2\); a five-versus-four control inventory plus nonexistent rerun
filename; and an untested all-equalities classification with an explicit
\(q=5\) endpoint-product counter-instance.

**Repair shapes:** remove/scope the factor cap; narrow and rename the exponent
claim/control; restore coefficient and term-inventory magnitude bounds; weaken
the cylinder iff to a sufficient condition with endpoint conventions; correct
the control count and filename; and define plus test the equality
classification or remove it. Preserved harness:
`harness/lot6_carry_collapse_wall/run.sh`, with six planted controls. Run:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot6_carry_collapse_wall/run.sh
```

### Named debts and wrap checks

- The full-modulus lead records the absence of a standalone checker for the
  lot-6 witness profiles. The package also leaves the normalization of its
  printed minimum-R1-margin numerator undefined. This audit independently
  checked the semantic profile inequalities and did not use either absence as
  a new verdict witness.
- The deployed PREPARE profile names ancestor `f5846e4a…` while the mission
  pins `5204a79c…`; the mission pin governed. The deployed EXECUTE charge names
  the old `verify_corner_pool4` seed; canonical containment to this
  `verify_pool8` seed governed and the old seed was untouched.
- The 91.7 radio-first listing mistakenly repeated `--json --body` instead of
  staying metadata-only, passively re-exposing the same procedural parent
  acknowledgement for a second time. The row remained unread, supplied no
  artifact or proof fact, and was unused in every verdict. This process lapse
  is disclosed rather than treated as a mathematical witness.
- Every lot body records a final fresh harness run with its planted controls.
  The wrap adds only a six-script parse check and the full steward gate; no
  staged-but-unrun check remains.

## Independence

- **Subscriptions:** `fractal radio subs` printed only
  `sub_id,node,target,channel,created_at`: zero rows at first PLAN and again
  at the lot-3 verdict check. No subscription was added.
- **Inbox through lot 3:** the first check printed `0 unread (0 total)` and `[]`; the
  verdict-filing check `fractal radio messages --all --json --body` printed
  `[]`. The lot-3 passive `--all --json` listing also printed `[]`. There were
  no arrival UUIDs at those checks. The inbox remained sealed.
- **Committed-clean/no-merge condition:** the second PREPARE began from a
  committed-clean worktree at node commit `0ff6bf43`. At the lot-2 verdict
  check, `git status --short --branch` printed only changes under
  `.fractal/main.collatz.g0.verify_pool8/`: this report, this node’s memory,
  the lot-2 harness, and its plan. The explicit outside-node status filter
  printed `none`; no corpus path was modified.
  `git rev-parse -q --verify MERGE_HEAD` printed no hash (recorded as `none`);
  `git log --merges --oneline main.collatz.g0..HEAD` printed nothing.
  The lot-3 verdict check again printed only this node’s report, memory,
  plan, and new harness; the explicit outside-node status filter printed
  `none`, `MERGE_HEAD` printed `none`, and the merge log remained empty.
- **Invariant merge base:** `git merge-base HEAD main.collatz.g0` printed
  `5204a79cc259b282121763f233f2bc7486dde708`, equal to the first-PREPARE
  baseline.
- **Pin:** `git cat-file -t
  5204a79cc259b282121763f233f2bc7486dde708` printed `commit`.
- **Committed-byte route:** lot 2 was freshly extracted with
  `git archive 5204a79cc259b282121763f233f2bc7486dde708
  math/g0_cycles/L587_single_seam_shell_all_magnitudes ... | tar -x -C
  .fractal/main.collatz.g0.verify_pool8/tmp/frozen/91.2_lot2_fresh`.
  A final path-specific archive listing printed the claim page, proof, and
  aggregate driver. No working-tree copy of a lot was read.
  Lot 3 was independently re-extracted at
  `.fractal/main.collatz.g0.verify_pool8/tmp/frozen/91.3_lot3_restart` by
  `git archive 5204a79c…`; the printed inventory contains exactly the 13
  dossier files. The preserved lot-3 harness performs its own fresh
  extraction on every run.
- **Seed-pin discrepancy:** the deployed PREPARE profile names the older
  ancestor `f5846e4a723a0204af3de740b1ea7deb75f726ec`, whereas the mission and
  docket pin the 2.13 filing `5204a79c…`. Both resolve, the former is an
  ancestor, and the docket’s 2.13 files exist only at the latter. The mission
  pin governed; the commissioning parent was notified outbound before work.
- **Containment discrepancy:** the deployed EXECUTE charge accidentally names
  the old `verify_corner_pool4` seed while calling it this node’s seed. The
  active plan and actual node identity name `verify_pool8`. Under the canonical
  containment rule, every write stayed inside
  `.fractal/main.collatz.g0.verify_pool8/`; the old seed was untouched.
- **No integration:** no merge, checkout, or pull occurred. Live upstream
  reads were limited to the per-lot sanctioned dependency command
  `git show main.collatz.g0:math/lemmas.md` and the lot-1 L2/L3 claim-page
  reads named in the header; no live artifact replaced frozen lot bytes.
- **Process containment:** the final process census for the lot-2 harness and
  extraction paths printed `none`; no launched computation remained alive.
  The corresponding lot-3 census also printed `none`.
- **Lot-4 continuation of the blind:** the execute-start passive inbox listing
  printed `0 unread (0 total)` and `[]`; `fractal radio subs --json` printed
  `[]`. The lot was extracted into `tmp/execute/frozen_91_4/` from
  `5204a79c…`; the printed manifest contains the two target trees, their
  author evidence, and the pool5 report, with SHA-256 values recorded in the
  execute ledger. No subscription was added and no inbox message was opened.
- **Lot-4 process containment:** the first interrupted harness draft left one
  verifier `m2_audit.py` process alive in its transient extraction. The final
  census exposed PID 57390 and its exact command; it was terminated, its
  parent had already exited, and a post-kill census over the lot-4 scratch and
  author-engine patterns printed `none`. No result from that interrupted leg
  was adopted. The corrected full harness subsequently completed normally.
- **Lot-5 continuation of the blind:** subscriptions remained `[]`. A passive
  execute-start listing exposed one priority-3 parent acknowledgement, UUID
  `28612D68`, saying only that the already-recorded seed discrepancies were
  nonblocking and that there was no steering change. It was not a KILL/STOP,
  was not marked read, supplied no artifact or proof information, and changed
  no work. The later metadata-only listing showed the same sole arrival. No
  subscription was added and no radio message was sent.
- **Lot-5 committed-byte/process containment:** the complete L618 subtree, the
  pool5 lot-6 license, frozen ledger, and frozen verify charter were extracted
  from `5204a79c…` into `tmp/execute/frozen_91_5/`; the 20-file inventory and
  hashes were printed before any engine ran. The mid-verdict outside-node
  dirty-path filter printed nothing, `MERGE_HEAD` printed `none`, the merge log
  remained empty, and the merge base remained exactly `5204a79c…`. The final
  census over the author probe, disjoint engine, planted-exception probe, and
  lot-5 scratch printed `none`.
- **Lot-6 continuation of the blind:** the execute-start listing was
  metadata-only and showed only UUID `28612D68`, priority 3, still unread;
  `fractal radio subs --json` printed `[]`. The page, complete evidence tree,
  full-modulus context, corner-window index, frozen ledger, and frozen verify
  charter were extracted from `5204a79c…` into
  `tmp/execute/frozen_91_6/`; the ten-file inventory, line counts, and hashes
  were printed before either engine ran. No subscription was added and no
  message was opened or sent.
- **Lot-6 committed-byte/process containment:** the final dirty-path filter
  showed only this node's report, memory, harness, and plan; the merge base was
  exactly `5204a79c…`, the merge log was empty, and subscriptions were `[]`.
  The final census over lot-6 harness/extraction patterns printed `none`.
- **Iteration-6 PREPARE fence:** committed-clean; `MERGE_HEAD` absent; no merge
  commit after the parent; merge base exactly `5204a79c…`; both seed and
  artifact pins resolved; subscriptions zero. The sole arrival was logged
  unread as UUID `28612D68`, priority 3, not a KILL/STOP; the earlier passive
  body exposure is disclosed in the lot-5 row above.
- **Iteration-7 PREPARE fence:** the same clean/no-merge/base/pin/subscription
  checks passed. The same UUID was the only arrival and remained unread; there
  were no new arrivals.
- **91.7 execute-start radio disclosure:** the required radio-first passive
  listing used `--json --body` rather than metadata-only output and therefore
  re-exposed UUID `28612D68`'s already-known procedural body. This was the
  second passive exposure. It wrote no read receipt, changed no instruction,
  and supplied no mathematical or artifact information; the lapse is recorded
  in `tmp/execute/RECORD.md` and was not used in the wrap.
- **Verdict-time fence (91.7):** the fresh transcript
  `tmp/execute/fence_91.7.log` prints outside-node dirty paths `none`,
  `MERGE_HEAD=none`, no merge commits after the parent, literal merge base
  `5204a79cc259b282121763f233f2bc7486dde708`, pin type `commit`,
  subscriptions `[]`, and a metadata-only default-unread listing containing
  exactly UUID `28612D68` with no body field. It ends `FENCE_RESULT PASS`.
- **End-to-end attestation:** the isolation fence held across all seven
  iterations. No merge, checkout, pull, or push occurred; no live upstream
  read occurred beyond the per-lot sanctioned ledger dependency reads and the
  lot-1 L2/L3 page reads named above. Subscriptions stayed empty and the sole
  inbox arrival remained unread. Its procedural body was nonetheless
  passively exposed twice (at the lot-5 and 91.7 execute starts), a fully
  disclosed metadata-discipline lapse; neither exposure supplied evidence or
  entered any verdict. Every docket lot was read from committed bytes
  extracted by `git archive 5204a79c…`; all writes stayed under
  `.fractal/main.collatz.g0.verify_pool8/`.

## Lot 1(a) — Restatement

At the fixed corner cell
\[
(K,A)=(205632218873398596256,\;325919355854421968365)
       =(q_{43},p_{43})
\]
for \(\log_2 3\), let \(\Delta=2^A-3^K>0\),
\(\Theta=3^K/\Delta\), and let \(m\) count the local minima (odd block
starts) of a positive cycle of the shortcut Collatz map. The lead makes two
claims.

1. Every such cycle has \(m\ge 92\), using only L2’s cycle equation, the
   elementary \(+1\) run law, and cell-local arithmetic. In particular, it
   claims not to use the \(2^{71}\) verification floor, Hercher Theorem
   21/21′, Simons–de Weger 3(d), or the \(m=92\)-conditional closing price
   \(X^*\).
2. This counting family cannot be strengthened to \(m\ge93\): even at the
   smallest cell-admissible start, the 92-block climb allowance is about
   \(1.499970K\), while excluding \(m=92\) would require a start of at most
   \(49.404414\) bits, \(23.846004\) bits below the forced floor.

**Verdict: refuted-as-stated.** The main \(m\ge92\) conclusion and the
saturation numbers survived an independently repaired computation, but the
printed proof contains one false quantitative sentence and one unsupported
load-bearing transition:

- with \(u=2^{-73}\), the page asserts
  \(\log_2(1+u)<u\), whereas exactly
  \[
  \log_2(1+u)>u;
  \]
- after stating a recurrence with positive per-step slack, the displayed
  climb cap omits that slack without an absorption lemma. Already at run
  length \(n=2\), the cap justified by the stated recurrence is the displayed
  quantity plus exactly \(\varepsilon\). This is a proof gap; it does not rule
  out a sharper cap derived from additional integer structure.

A secondary evidence-label defect is the sentence “\(m=91\) excluded even at
the bare floor.” The bare floor is a **lower** bound on \(W_1\), and the cap is
increasing in \(W_1\); evaluating the cap at that lower endpoint cannot by
itself exclude \(m=91\). The full \(\nu\)-split scan does exclude \(m=91\), so
this is a direction/label defect rather than a failure of the repaired main
conclusion.

**Repair shapes (not executed):**

1. replace the false \(2^{-73}\) base-2 bound by the safe
   \(\log_2(1+2^{-73})<2^{-72}\), or consistently use the engine’s
   \(2^{-70}\);
2. define and use
   \[
   \operatorname{cap}_{\varepsilon}(w,n)
   =wG_n-(1-\varepsilon)\frac{G_n-n}{\delta-1}
   \]
   throughout the proof/evaluation, reserving the slack-free cap only for the
   saturation impossibility where its smaller value is conservative;
3. relabel the bare-floor \(m=91\) row as a best-case capacity comparison and
   point the actual exclusion to the full scan; and
4. add mutation controls tying the proof’s slack constant and lower-bound
   direction to exit-determining checks.

## Lot 1(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: not applicable.** The reduction is
   deterministic for an arbitrary finite cycle; no density statement is used.
2. **Induction presupposing termination: not applicable.** Only finite
   iteration over the already finite block inventory is used.
3. **Probabilistic/averaging heuristic as proof: survived.** The author’s
   3,000 random R2 segments are only a reproducibility check; R2 is derived
   algebraically. The allocation is a maximum, not an average.
4. **Circular Collatz-equivalent input: survived.** The executable and proof
   section contain none of the banned inputs. The page mentions \(X^*\) only
   to exclude it or compare the final deficit, not as a bound in the proof.
5. **Exceptional sets dropped from density: not applicable.** No density or
   exceptional-set step occurs.
6. **2-adic conjugacy misuse: not applicable.** The valuation
   \(v_2(y_j+1)\) is used directly on integers; no conjugacy transport is
   invoked.
7. **Finite verification overreach: survived with one evidence caveat.** The
   finite scan is exactly the bounded \(m\le93\) arithmetic left after the
   symbolic all-cycle reduction. Random-segment evidence is not treated as
   proof. The printed slack formula, however, is not the formula the scan
   runs; that mismatch is the refutation above.
8. **Relaxed/averaged dynamics replacing actual dynamics: survived.** The
   climb is an upper envelope derived from the exact block recursion, and the
   Bellman computation maximizes over every composition. No relaxed orbit is
   asserted realizable.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finite instances: survived.**
   The cell is fixed, constants do not claim uniformity in \((A,K)\), and
   every \(m\in[1,91]\) is enumerated after a symbolic cycle reduction.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** This is
   where the false base-2 inequality, unsupported cap-slack deletion, and reversed
   bare-floor evidence label bite.
4. **Sequence quantifiers carry inventory bounds: survived.** Runs partition
   the \(m\) block starts of one finite cycle; the proof never upgrades a
   per-inventory statement to unbounded depths.
5. **Reproducibility notes are claims: refuted-as-stated in content, reproduced
   byte-for-byte in execution.** The printed command produced all 18 `ok`
   rows and `RESULT PASS`, but one PASS formula uses the repaired
   \(\varepsilon=2^{-70}\) while the page displays the slack-free cap, and the
   “bare floor” label has the wrong implication direction.
6. **Verdict words spelled in full: survived.** This report uses
   `refuted-as-stated` throughout; the pinned page itself carries candidate
   language, not an abbreviated adjudication.
7. **Certified-bracket functions fail loudly: not applicable to the author
   driver; independently closed.** The author uses fixed-precision Decimal,
   not a cap-limited bracket API. The verifier leg supplied exact rational
   atanh-series and exponential enclosures and failed on any interval
   ambiguity.
8. **A harness leg with no failing input: survived.** The preserved runner
   demonstrated nonzero controls for the author \(t_0\) literal, the certified
   floor, reverse allocation, slack attack, and banned-ingredient scan.

The neighbouring evidence-clause discipline points to the same defect: the
author check does not go red when the page’s displayed cap drops its slack
without justification, because the code already uses a different repaired
formula. The
dedupe-before-testing discipline is not applicable (there is no ensemble
statistic).

## Lot 1(c) — Weakest steps re-derived

### 1. The exact floor chain

Exact rational atanh-series bounds for \(\ln2,\ln3\) enclose
\[
d=A\ln2-K\ln3>0,\qquad \Theta=(e^d-1)^{-1}.
\]
They give one common floor
\[
\lfloor\Theta\rfloor
=11235001691093021257301
\]
and fractional part in a rational interval strictly inside \((0.4,0.5)\).
The same interval yields \((q_{43},p_{43})=(K,A)\). Since \(K\) is even,
\[
\Theta-F=\frac{2^K}{\Delta}
=\frac{(2/3)^K}{e^d-1}
<2^{-K/2+74}<\frac14<\{\Theta\}.
\]
Thus \(t_0<F<\Theta<t_0+1\), so
\(\lceil F\rceil=t_0+1>\Theta\). The rational interval width was below
\(10^{-253}\); independent 80- and 250-digit evaluations agreed at the
precision each cancellation level permits.

### 2. R2 and the climb cap

Writing the exact block recursion as
\[
v_{j+1}=B_j+(1-2^{-e_j}),\quad
B_j=\frac{3^{k_j}v_j}{2^{k_j+e_j}}>2^{73},
\]
gives
\[
W_{j+1}\le\delta W_j-e_j+
\log_2(1+2^{-73}).
\]
For \(u=2^{-73}\),
\(\ln(1+u)>u/(1+u)>u\ln2\), hence
\(\log_2(1+u)>u\): the pinned page’s next inequality is false.
Conversely \(\ln(1+u)<u\) and \(\ln2>1/2\), so the local repair
\(\log_2(1+u)<2u=2^{-72}\) is valid.

With \(e_j\ge1\) and any safe slack \(\varepsilon\), iteration gives
\[
\sum_{r=1}^n W_r\le
wG_n-(1-\varepsilon)\frac{G_n-n}{\delta-1}.
\]
At \(n=2\) the right side is
\((1+\delta)w-1+\varepsilon\); the printed cap is
\((1+\delta)w-1\). This exact one-step difference is the refutation witness.

### 3. The \(\nu\)-split, allocation, and saturation

From the regrouped product,
\[
d=\ln(1+1/\Theta)<\sum_j\frac1{y_j}.
\]
If \(\nu\) starts lie in \([x,Y]\) and the other \(m-\nu\) exceed \(Y\),
then
\[
\sum_j\frac1{y_j}
\le \frac{\nu}{x}+\frac{m-\nu}{Y},
\]
with strictness supplied by every large term. Rearranging when the
denominator is positive gives exactly the page’s upper cap on \(x\); 2,898
small exact assignments independently confirmed the direction.

The verifier then iterated the recurrence explicitly and maximized partitions
by choosing the last run first in a reverse Bellman recursion, rather than
using the author’s closed-form Decimal primitive. It excluded every
\(m\le91\), while \(m=92\) and 93 survived; the worst ratios at
91/92/93 were respectively
\[
0.94740016362061,\quad1.5016122766673,\quad2.380028558955.
\]
The independent saturation computation gave threshold
\(49.404414079335\) bits and deficit \(23.84600434986\) bits.

## Lot 1(d) — Strongest refutation attack

The strongest attack was to make the page’s R2 logarithmic conversion and
climb summation exact rather than trusting the author PASS. It succeeded:
\[
\log_2(1+2^{-73})>2^{-73},
\]
and the recurrence as stated only yields a cap larger than the display by
\(\varepsilon\) already at \(n=2\). The first defect also has an exact
in-regime block witness:
\[
y_j=59920009019162780038949,\quad k_j=1,\quad e_j=3,\quad
y_{j+1}=11235001691093021257303,
\]
whose additive logarithmic cost is \(>2^{-73}\). These are exact rational
comparisons, not floating-point discrepancies. The preserved leg is
`harness/lot1_corner_m_floor/slack_attack.py`.

The attack did **not** refute the repaired \(m\ge92\) conclusion. Replacing the
slack by the engine’s conservative \(2^{-70}\) and propagating it through the
cap reproduced the exclusion margin; the disjoint reverse-allocation leg
agreed. A separate smuggling attack also failed: the executable and proof
section did not consume \(X^*\), the verification floor, Hercher 21/21′, or
SdW 3(d).

Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot1_corner_m_floor/run.sh
```

The final run printed `LOT1_RESULT PASS (verdict witness reproduced:
refuted-as-stated)` and exited 0. Every planted control printed
`CONTROL_FLIP … observed`.

## Lot 1(e) — Dependency check

At verdict-filing time the sanctioned command

```sh
git show main.collatz.g0:math/lemmas.md | rg '^\| L(2|3) \|'
```

printed L2 as proved at ledger tier 2 and L3 as proved at ledger tier 1.
Fresh live-card reads showed no `standing: stale` on either.

- **Minimal reading:** the derivation consumes L2; R4’s product is re-derived
  by multiplying R2, so the L3 link is identification only. This reading
  passes.
- **Strict citation reading:** count the explicit “This is L3(i)” sentence as
  consumption. L3 also meets the dependency condition, so this reading passes.

The \(+1\) run law is proved in-line. L4, L118, L119, L183, L230, L240, L371,
and the corner-door references are comparison, fence, target, or provenance
mentions; the proof’s validity does not ride on their asserted conclusions.
Lot 1 is first in the pooled verification ordering and has no batch-internal
premise.

## Lot 2(a) — Restatement

Let \(p_j/q_j\) be a continued-fraction convergent of
\(\alpha=\log_2 3\), let \(D_j=2^{p_j}-3^{q_j}\), and let \(s_j\) be the
standard cyclic word of length \(q_j\) and total height \(p_j\). At one cyclic
seam, including the wrap, transfer a signed integer amount \(\delta\),
\(|\delta|=\mu\), between the adjacent letters while preserving total height.
The resulting possibly letter-invalid word is evaluated in
\(\mathbb Z[1/2]\), where divisibility by the odd \(D_j\) is well-defined and
rotation-invariant.

Writing \(Q_j=\log_3q_{j+1}\), L587 claims that whenever

\[
q_j-q_{j-1}\ge 3.2Q_j+12
\]

(\(j=5\) and every \(j\ge7\)), no rotation, seam, sign, or integer magnitude

\[
1\le\mu\le
\frac{q_j-q_{j-1}-2Q_j-7}{2\log_3 2}
\]

gives \(D_j\mid\rho\). At the three failing levels, only \(\mu=2\) is
additionally treated: \(j=4,6\) have no formal hit, while \(j=3\) has one
canonical formal hit, which is letter-invalid. The integer-cycle consequence
is vacuous for every \(\mu\ge2\), because one changed letter is nonpositive;
\(\mu=1\) is L372’s area-1 shell.

This lot also claims that the three surfaces named by pool6 were repaired:
the keeper index is current, the magnitude-two rerun preserves its committed
index, and the cover docstring honestly describes its Decimal seeds.

**Verdict: refuted-as-stated.** The output-index and cover-docstring repairs
landed, the repair diff did not alter the exclusion mathematics, and the
central divisibility exclusion survived both the author rerun and a disjoint
466,572-configuration attack. The repaired dossier nevertheless retains two
exact statement/evidence contradictions:

1. The card says the verifier’s 922-row wrap scan is “corroboration, not the
   warrant” (`_index.md:229-233`), while the keeper index still calls that
   same scan “the wrap seams’ current warrant”
   (`evidence/verify/_index.md:30-31`). The linked keeper script still prints
   PASS for counterexamples to the already-repaired old \(V\), wrap-\(\nu\),
   and decimal sentences and reads no current page bytes. Thus the keeper
   body’s open/discharged sentence was changed, but the indexed keeper tree
   was not brought wholly current as claimed.
2. The card still says the cover’s overlap requirement “was verified exactly
   through \(j=22\)” (`_index.md:114-116`). The named cover driver constructs
   only 14 continued-fraction terms, checks imported rows only in
   `range(3,11)`, and runs certificate levels only at \(j=5,7,8\)
   (`evidence/cover/main.py:65,187-190,209-241`). No L587 engine contains a
   \(j=22\) leg. The adopted historical report records the same mismatch at
   `evidence/verify/report.md:170-174`.

These are refutations of the complete claim/evidence dossier as stated, not
counterexamples to its central divisibility exclusion.

**Repair shapes (not executed):**

1. change the keeper link description from “current warrant” to an explicitly
   historical, pin-scoped corroboration description; scope the old
   `uniform_and_surface.py` labels to their historical pin and add a
   page-coupled current-repair regression leg;
2. delete or qualify the \(j=22\) reproducibility sentence, or preserve an
   exact \(j\le22\) engine whose executed output supports it; and
3. retain the successful index-preserving generator and honest Decimal-seed
   docstring unchanged.

## Lot 2(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: not applicable.** The theorem is a
   deterministic conditional cover, not a density statement.
2. **Induction presupposing termination: not applicable.** There is no orbit
   induction or termination premise.
3. **Probabilistic/averaging heuristic as proof: not applicable.** The proof
   uses identities and explicit inequalities. The finite evidence is
   exhaustive on each inventory it actually names.
4. **Circular use of a Collatz-equivalent statement: survived.** The only
   load-bearing imports are L372’s shell/size package and L328’s effective
   denominator control. Neither is the L587 conclusion.
5. **Exceptional sets dropped: survived.** The \(j=3\) formal hit is explicit;
   \(j=4,6\) and \(\mu=2\) are separately scoped; no \(\mu\ge3\) claim is made
   at the three failing levels.
6. **2-adic conjugacy misuse: not applicable.** The extension is direct
   arithmetic in \(\mathbb Z[1/2]\) modulo an odd conductor. The exact wrap
   and rotation keeper tests reproduced with zero failures.
7. **Finite verification overreach: refuted-as-stated on the reproducibility
   surface.** The analytic all-level proof does not rest on the finite census,
   but the separate assertion of exact verification through \(j=22\) has no
   such engine. The actual cover import loop stops at \(j=10\).
8. **Relaxed/averaged dynamics replacing actual dynamics: not applicable.**
   Formal-word divisibility is exact, and the card states explicitly that the
   \(\mu\ge2\) integer-cycle consequence is vacuous.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finite instances: survived on
   the mathematical surface.** The uniform conclusion is carried by the
   displayed \(T/H\) inequalities and L372’s all-tail Cond+ result, not by
   extrapolating the \(j=5,7,8\) census.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** “Now
   corroboration, not the warrant” and “current warrant” are opposite
   present-tense descriptions of the same 922-row scan.
4. **Sequence quantifiers carry inventory bounds: survived.** Levels, seams,
   signs, rotations, magnitudes, and the three exceptional levels are all
   explicit.
5. **Reproducibility notes are claims: refuted-as-stated.** The fresh aggregate
   printed `ALL PROBES GREEN`, preserved all 14 output files byte-for-byte,
   and the repaired cover docstring matches its Decimal use. The separate
   \(j=22\) sentence remains unsupported, and the keeper’s current-warrant
   description is not page-coupled.
6. **Verdict words spelled in full: survived.** This section uses
   `refuted-as-stated`; no ambiguous abbreviation carries a verdict.
7. **Certified-bracket functions fail loudly: not applicable.** The author
   cover uses fixed-precision Decimal seeds rather than a cap-limited certified
   bracket API, and its repaired docstring now says so.
8. **A harness leg with no failing input: survived.** The preserved lot-2
   runner demonstrates six nonzero controls: resolving each residual page
   contradiction, regressing each successful repair, injecting a forbidden
   proof-file change into the repair diff, and replacing \(D_4=7153\) by \(1\).

The neighbouring evidence-clause discipline bites twice: neither the stale
“current warrant” link description nor the \(j=22\) sentence has a current
page-reading leg that turns red. Ensemble deduplication is not applicable.

## Lot 2(c) — Weakest steps re-derived

### 1. Seam transport and two-monomial collapse

At an interior seam, only prefix height \(E_s\) changes, so exactly

\[
\rho(w')-\rho(w)
=3^{q-1-s}2^{E_s}(2^\delta-1)
=\varepsilon(2^\mu-1)2^V3^{q-1-s},
\quad
V=E_s-\mu\mathbf1_{\delta<0}.
\]

At the wrap, direct summation instead gives

\[
2^\delta\rho(w')
=\rho(w)+(2^\delta-1)3^{q-1}.
\]

Since \(2^p\equiv3^q\pmod D\), the dossier’s Laurent wrap expression is
congruent to \(2^\delta\rho(w')\), a unit multiple. Multiplying by
\(D'=D_{j-1}\), then using L372’s identity

\[
\rho_jD'-\rho_{j-1}D=(-1)^j2^{p+p'-2},
\]

reduces divisibility to the stated two-monomial \(C\). The ordinary and
control keeper runs reproduced 7,656 interior identities, 2,148 wrap
identities, 2,148 wrap congruences, and 45,852 rotation identities.

### 2. The repaired odd-wrap estimate

For odd \(\mu\), \(c=v_3(2^\mu-1)=0\), so at the wrap normalization \(T\)
has \(\nu=-1\). Put \(a=\log_3 2\), \(g=q-q'\). After common-content removal,
the magnitudes are

\[
X_0=3\cdot2^{p+p'-2-V},
\qquad
X_1=(2^\mu-1)|D'|.
\]

With \(\theta'=p'-q'\log_2 3\), \(|\theta'|<1/12\), and L372’s upper size
bound,

\[
\log_3X_0<q'+1+\mu a,\qquad
\log_3X_1<q'+\mu a.
\]

The exact magnitude bound is

\[
g\ge2Q+2\mu a+7,
\]

which implies \(q'+1+\mu a<q-Q-2\). Thus both terms are below
\(3^{q-Q-2}=B_0/9<M/2\). \(X_1\) is odd while \(X_0\) has positive
2-exponent, so W2 makes the normalized sum nonzero. An independent
integer-power check covered all 464 odd-wrap rows with zero bound failures.

### 3. Exact magnitude inventory and direct finite attack

For integer \(\mu\), exponentiating the claimed bound gives the exact
equivalence

\[
\mu\le\mu_{\max}(j)
\iff
2^{2\mu}q_{j+1}^2\le3^{q_j-q_{j-1}-7}.
\]

It yields exact maxima \(11,185,265\) at \(j=5,7,8\), hence

\[
2(41)(11)+2(306)(185)+2(665)(265)=466572
\]

claimed configurations and \(2(11+185+265)=922\) wrap rows. The verifier
generated upper mechanical words, edited cyclic seams directly, and evaluated
the Laurent numerator modulo \(D_j\), without the author’s standard-word
recursion, \(D_{j-1}\) collapse, or certificate selection. It found zero
hits and zero direct-rebuild mismatches. At \(j=3,4,6,\mu=2\), the
\((\text{hits},\text{valid hits})\) counts were respectively
\((1,0),(0,0),(0,0)\).

## Lot 2(d) — Strongest refutation attack

The strongest whole-dossier attack cross-read every present-tense repair
sentence against the file it indexes, parsed the named cover’s actual level
inventory, snapshotted the author output tree around a fresh rerun, and
diffed the pool6 pin against the repair commit. It succeeded on the two exact
surfaces in part (a): the keeper still says “current warrant” where the card
says “not the warrant,” and the \(j=22\) verification sentence has no named
engine.

The attack failed against the other two licensed repairs and against the
central exclusion:

- the aggregate rerun exited 0, printed `ALL PROBES GREEN`, retained all 14
  committed output files, and reproduced their SHA-256 hashes exactly;
- the cover docstring explicitly identifies its uncertified Decimal seeds;
- the complete repair diff changes only the card roadmap, keeper index,
  generator cleanup, and docstring—never `_proof.md` or an exclusion
  algorithm; and
- the disjoint integer census reproduced all finite statement counts and the
  odd-wrap inequalities.

The preserved runner is
`harness/lot2_l587_regrade/run.sh`. Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot2_l587_regrade/run.sh
```

Its final run printed all six `CONTROL_FLIP ... observed` rows,
`VERDICT_SURFACE refuted-as-stated`, and
`LOT2_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`.

## Lot 2(e) — Dependency check

The frozen and sanctioned-live commands

```sh
rg '^\| L(328|372|587) \|' <frozen-extraction>/math/lemmas.md
git show main.collatz.g0:math/lemmas.md |
  rg '^\| L(328|372|587) \|'
```

agree: L328 and L372 are `proved`, ledger tier 1, with blank stale fields;
L587 remains open. L372 supplies the one-step Wronskian,
consecutive-conductor coprimality, size and balanced-height bounds, rotation
transport, the exceptional-level scope, and Cond+. L328 supplies the
effective denominator control consumed by L372’s all-tail Cond+ result. The
two-step identity is derivable from L372 and is optional; no L576 conclusion
is load-bearing. There is no batch-internal premise or citation cycle.
Contract part (e) passes under both ledger readings, but cannot cure the
**refuted-as-stated** dossier surfaces.

## Lot 3(a) — Restatement

For an odd positive \(x=x_0\), define its odd Syracuse orbit by

\[
a_{i+1}=v_2(3x_i+1),\qquad
x_{i+1}=\frac{3x_i+1}{2^{a_{i+1}}},\qquad
c_j=\sum_{h=1}^{j}a_h,
\]

and

\[
\rho_j=\sum_{i<j}3^{j-1-i}2^{c_i}.
\]

Then \(2^{c_j}x_j=3^jx+\rho_j\). A word descent at \(j\) means
\(2^{c_j}>3^j\), a word ascent means \(2^{c_j}<3^j\), and an integer
descent means \(x_j<x\). With

\[
X_w=8320000000000000000000,\qquad J=137528045312,
\]

the repaired candidate asserts:

1. every word ascent is an integer ascent;
2. below \(J\), word and integer descent agree whenever every proper-prefix
   orbit value exceeds \(X_w\), with a certified threshold
   \(\Theta^*<8.3185621513\cdot10^{21}<X_w\);
3. consequently, **for \(x>X_w\)** the first word- and integer-descent
   indices agree below \(J\), while \(x=1\) is explicitly recorded as the
   boundary showing this qualifier cannot be deleted;
4. the odd corner window is exactly
   \[
   11235001691093021257303\le x\le
   17233559145553948757361;
   \]
   and
5. on this window the frame may be deleted for \(1\le j\le122\), by the
   stated realisable-word envelope. That envelope first fails at
   \((j,c)=(123,195)\).

This regrade also asserts that pool6’s two refuted dossier surfaces were
repaired. The actual pool6 license says:

- the exact refutation was “the pinned keeper index’s count of three
  controls” versus the runner, README, and fresh count of four, together
  with stale adopted prose misdescribing the repaired frame
  (`.fractal/main.collatz.g0.verify_pool6/report.md:745-752`);
- the repairs were to change three to four, **and** to relabel
  `frame_scope.py` as historical **and add a current-statement leg** checking
  the \(x>X_w\) qualifier and first-descent derivation
  (`ibid.:715-721`); and
- the \(j=123\) wall was to remain expressly caps-only, not a necessity
  theorem for every frame-deletion proof (`ibid.:722-724`).

Pool6’s survivor fence states that “the author driver, every adopted ordinary
leg and control, the exact \(x=1\) scope check, all eight consumer files, and
the disjoint word-first reproduction found no counterexample,” with the latter
covering 24,309 compositions and \(953/922/609\)
ascent/framed/first-descent checks (`ibid.:706-713`). Those eight external
files were freshly archive-extracted and read in this pass. None consumes the
old unqualified sentence: L619 fences its candidate part out of its minted
claim, the return-time route and engine retain the above-\(X_w\)/corner-window
and \(j\le122\) restrictions, and the remaining hits are historical reports
or generated navigation.

**Verdict: refuted-as-stated.** The repaired mathematical statement survived,
and the control count really is four everywhere it is counted. The repaired
dossier nevertheless retains an exact stale-scope contradiction:

- the current card expressly assumes \(x>X_w\) and says \(x=1\) lies outside
  that frame (`_index.md:40-48`);
- the adopted keeper README still says that the first leg exhibits “the exact
  consequence-surface counterexample at `x = 1`”
  (`evidence/verify/README.md:26-29`) and that its \(x=1\) witness “attacks
  the card’s consequence sentence” (`ibid.:62-64`).

Those README sentences describe the repaired card falsely. Moreover, the
pool6 “relabel **and add**” repair was only half executed. The base-to-frozen
diff changes the `frame_scope.py` docstring/comments but no executable line;
no keeper Python file reads the current card, and no new current-statement
first-descent leg exists. Thus the card’s roadmap sentence “Both surfaces
repaired in place” (`_index.md:356-363`) is false as a whole-dossier claim.

A secondary statement-strength defect remains in the canonical statement.
After proving that every envelope using only the displayed chain and
realisability caps fails at \((123,195)\), it says without that qualifier that
frame deletion past \(122\) “needs residue-class information”
(`_index.md:65-73`). The scope section correctly leaves general frame deletion
open and proves only the caps-family wall (`_index.md:248-261`). The universal
necessity wording is therefore stronger than its proof. This secondary finding
is not needed for the verdict above.

**Repair shapes (not executed):**

1. describe the README’s \(x=1\) run as a historical boundary regression that
   demonstrates why the current qualifier is necessary, never as a
   counterexample to the current card;
2. add the promised page-coupled current-statement leg: it should read the
   frozen card, require the \(x>X_w\) qualifier, and separately check the
   first-descent derivation; keep the historical \(x=1\) leg distinct;
3. replace the residue-necessity sentence by the exact conclusion that the
   displayed cap-only envelope needs information beyond those two caps, with
   residue classes offered as a route rather than asserted as necessary; and
4. retain the successful four-control count and all mathematical engines
   unchanged.

## Lot 3(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: survived on the mathematical
   statement.** The below-\(J\) conclusion uses a complete 44-stretch
   partition and a symbolic lattice lemma; clause (iv) is a finite exact
   rectangle.
2. **Induction presupposing termination: not applicable.** All inductions are
   over finite prefix identities or carry bounds.
3. **Probabilistic/averaging heuristic as proof: survived.** The estimate for
   the possible scale of a frame-free witness is explicitly called heuristic
   and is not used.
4. **Circular use of a Collatz-equivalent statement: survived.** The expansion,
   threshold, lattice lemma, and finite envelope are derived within the
   dossier. Contextual references to L1/L2 and L369–L371 are not premises.
5. **Exceptional sets dropped: survived in the repaired claim, but the keeper
   README is refuted-as-stated.** The card now excludes \(x=1\) from the
   first-descent consequence and records it explicitly. The README still
   describes that excluded point as a current counterexample.
6. **2-adic conjugacy misuse: not applicable.** The word-first check solves
   literal odd residue classes modulo \(2^{c+1}\) and verifies them by the
   positive integer map.
7. **Finite verification overreach: survived on the mathematical claim.** The
   finite 44-row certificate is the exact finite residue after the symbolic
   partition lemma; the million-denominator scan is expressly redundant.
   Missing current-statement keeper coverage is a reproducibility defect, not
   support for the uniform theorem.
8. **Relaxed/averaged dynamics replacing actual dynamics: survived through
   \(j=122\).** The \(\mathrm{RHO}\) object is a proved coordinatewise upper
   envelope and is transferred back through the exact threshold. It is not
   claimed to characterize realisable words. Only the prose necessity beyond
   its cap family overreaches.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension or model classification appears.
2. **Uniformity over an infinite family from finitely many instances:
   survived.** Constants are uniform on the explicitly bounded inventory
   \(1\le j<J\); the continued-fraction partition proves coverage of every
   member, rather than extrapolating from samples.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** The README
   calls \(x=1\) a counterexample to a current sentence that expressly excludes
   it. The unqualified residue-necessity sentence is also stronger than the
   cap-only wall proved immediately before it.
4. **Sequence quantifiers carry inventory bounds: survived on the theorem.**
   The card distinguishes \(j<J\), \(j\le122\), \(123\le j<J\), and
   \(j\ge J\), and states the frame and corner-window inventories.
5. **Reproducibility notes are claims: refuted-as-stated.** The count repair
   reproduces exactly—four ordinary legs, four controls—but the keeper README
   still misstates the current scope and the specifically promised
   current-statement leg was not added.
6. **Verdict words spelled in full: survived.** The verdict here is
   `refuted-as-stated`.
7. **Certified-bracket functions fail loudly: survived.** The continued
   fraction is accepted only when both interval endpoints have the same floor;
   the optional scaled anchor aborts on a comparison inside its certified
   margin. The fresh default run completed all deciding brackets.
8. **A harness leg with no failing input: survived.** The adopted suite visibly
   flipped four mathematical controls. The preserved lot-3 harness additionally
   flips six independent inputs: regressed control count, repaired README,
   added current-statement leg, narrowed caps sentence, forbidden proof change,
   and wrong word modulus.

The neighbouring ensemble-deduplication discipline is not applicable. The
evidence-tests-its-own-clauses discipline fails on the repaired current-scope
surface: no adopted keeper reads the current page or goes red when the
\(x>X_w\) qualifier is removed.

## Lot 3(c) — Weakest steps re-derived

### 1. Sign, frame, and the repaired first-descent consequence

The exact recurrence gives

\[
2^{c_j}x_j=3^jx+\rho_j,\qquad
\rho_{j+1}=3\rho_j+2^{c_j},\qquad \rho_j>0.
\]

Thus word ascent implies

\[
x_j-x=\frac{(3^j-2^{c_j})x+\rho_j}{2^{c_j}}>0.
\]

At a word descent,

\[
x_j<x\iff x>\frac{\rho_j}{2^{c_j}-3^j}.
\]

Writing \(r_i=\rho_i/3^i\), \(\varepsilon_i=c_i-i\log_2 3\), and
\(\mu=\min_{i<j}x_i\) yields

\[
r_{i+1}=r_i+\frac13\,2^{\varepsilon_i},\qquad
2^{\varepsilon_i}=\frac{x+r_i}{x_i}\le\frac{x+r_i}{\mu},
\]

and hence

\[
r_j\le\frac{xj}{3\mu}\,
\exp\!\left(\frac{j-1}{3\mu}\right).
\]
For \(\mu>X_w\), \(j<J\), the certified multiplier is below
\(1+6\cdot10^{-12}\). Before the first word descent all indices are word
ascents, so every prior \(x_i>x\). Therefore \(x>X_w\) supplies the entire
proper-prefix frame at that first descent. At \(x=1\) the premise fails; the
current card’s repair is mathematically sound.

### 2. Complete ladder and the threshold envelope

Let \(\alpha=\log_2 3\) and
\(\delta(n)=\lceil n\alpha\rceil-n\alpha\). For unimodular upper and lower
lattice points

\[
U=(q,p),\quad L=(s,r),\quad
d=p-q\alpha>0,\quad \lambda=s\alpha-r>0,
\]

write \(P=(n,\lceil n\alpha\rceil)=uU+vL\). Then
\(\delta(n)=ud-v\lambda\). If \(0<\delta(n)<d\), positivity forces
\(u,v\ge1\), hence \(n=uq+vs\ge q+s\). Thus

\[
1\le n<q+s\implies\delta(n)\ge d.
\]

The same sign argument with \(k=\lceil n/q\rceil\) gives the refined
\(\delta(n)\ge kd\). Consecutive upper semiconvergents differ by their lower
partner and have determinant one, so their half-open denominator stretches
meet without gaps. The fresh engines independently printed 44 stretches
partitioning \([1,J)\).

At a word descent,
\(\varepsilon_j\ge\delta(j)\), and \(2^z-1\ge z\log2\). Combining this with
the carry bound gives on a stretch

\[
\frac{\rho_j}{2^{c_j}-3^j}
<
\frac{x}{\mu}\,
\frac{(q_{\rm next}-1)M}{3d\log2}.
\]

The exact outward-rational comparisons printed a maximum
\(8.318562151294\cdot10^{21}<X_w\), and the refined version printed
\(4.358487209841\cdot10^{21}\). No failed inequality was found.

### 3. Frame-free envelope and the \((123,195)\) cap wall

For a realised word of length \(j\), total weight \(c\), and
\(x\le X^*\), positivity and the transfer recurrence imply

\[
c_i\le c-(j-i),\qquad 2^{c_i}\le4^ix.
\]

Therefore

\[
\rho_j\le
3^{j-1}+\sum_{i=1}^{j-1}3^{j-1-i}
\min\!\left(2^{c-(j-i)},4^iX^*\right)
=\mathrm{RHO}(j,c).
\]

The exact checker verified

\[
\mathrm{RHO}(j,c)<
11235001691093021257303(2^c-3^j)
\]

for every admissible \(c\) through \(j=122\), with first failure
\((123,195)\). At that cell the cap-feasible letter vector
\((73,1,\ldots,1)\) has carry

\[
3^{122}(1+2^{73})-2^{195}
\ge
11235001691093021257303(2^{195}-3^{123}).
\]

So every envelope required to dominate all vectors satisfying only those two
caps fails there. This proves the cap-family limitation and no broader
necessity theorem.

## Lot 3(d) — Strongest refutation attack

The strongest repaired-dossier attack cross-read every present-tense keeper
description against the repaired card, compared the complete base and frozen
trees byte-for-byte, reran both evidence engines, and required each alleged
repair to have a verdict-flipping page mutation. It succeeded:

- the README still presents the historical \(x=1\) witness as an attack on the
  current qualified card;
- only `frame_scope.py` prose changed, so the pool6-required current-statement
  leg is absent; and
- fixing the two README sentences makes the refutation detector fail exactly,
  while planting a page-coupled current leg makes the missing-leg detector
  fail exactly.

The attack failed against the repaired mathematics and the count repair:

- the author driver printed `ALL 40 CHECKS PASSED` and reproduced the committed
  summary SHA-256
  `babad86067a7f010c64560d568fe1d8892ef4f252eb696f031b1df6262f87d7d`;
- the adopted aggregate printed four ordinary PASS results, four expected
  controlled failures, and `SUITE=PASS`;
- the repair changed exactly `_index.md`,
  `evidence/verify/_index.md`, and `evidence/verify/frame_scope.py`, never the
  proof or author engine; and
- the disjoint word-first reproduction covered all 24,309 compositions and
  exactly reproduced the \(953/922/609\) ascent/framed/first-descent counts
  with zero failures.

The author’s route starts from integers, iterates prefixes, and constructs a
continued-fraction/logarithm certificate. The verifier’s disjoint route starts
from positive exponent compositions, solves their unique odd classes modulo
\(2^{c+1}\), and invokes literal iteration only as a cross-check. These routes
cannot share a starting-value enumeration bug.

The preserved runner is
`harness/lot3_l588_regrade/run.sh`. Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot3_l588_regrade/run.sh
```

Its fresh run printed all six `CONTROL_FLIP ... observed` rows,
`VERDICT_SURFACE refuted-as-stated`, and
`LOT3_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`.

## Lot 3(e) — Dependency check

The frozen card declares `depends_on: []`, and its proof re-derives the
transfer identity, lattice lemma, threshold bounds, and corner arithmetic.
Contract part (e) therefore passes vacuously. L1/L2 and L369–L371 are
orientation/cross-check rows, not consumed premises; L588 is the target, not
a premise.

The frozen and sanctioned-live ledger readings agree that L588 is open with no
tier and no declared dependency. At the verdict check, the live parent commit
was `cb8b2a14b3f0c8103a5d09a42f691c15b41345bc`; its rows for L1 and L2 remain
proved at tier 2, while L369–L371 remain proved at tier 1 with no stale mark.
L619 is a downstream consumer, not a premise; its live row remains at tier 0
and expressly fences L588’s open candidate frame out of its minted theorem.
There is no batch-internal citation or dependency cycle. The vacuous
dependency result cannot cure the **refuted-as-stated** dossier surfaces.

## Lot 4(a) — Restatement

This lot contains two candidate surfaces and receives one verdict.

1. At the corner cell, a two-block word
   \(w=1^a0^e1^b0^f\), with \(a+b=K\), \(e+f=L\), is assumed to close at a
   positive integral fixed point \(x\in(t_0,X^*]\) that is the least element
   of its cycle. With
   \[
   \begin{aligned}
   S&=3^K+2^a3^b(2^e-1)-2^{K+e},\\
   R&=2^{a+f}(2^e-1)+3^a(2^f-1),
   \end{aligned}
   \]
   the section asserts
   \(3^bR-2^fS=\Delta\). Closure gives \(\Delta\mid R\);
   the \(+1\) run law gives \(a=v_2(x+1)\le72\); leastness gives \(e\le a\);
   and the corner exponents give \(0<R<\Delta\), a contradiction. It then
   identifies \(R=\Delta\,\operatorname{oddpart}(y+1)\), records the exact
   one-instance small-cell coverage, and fences out sign-blind transport with
   the \(\Delta=-139\) twin.
2. The adjacent-cluster page purports to repair the pool5 arbitrary-width
   failure by restricting its actual candidate statement to \(k=2\), three
   consecutive unit seams. It asserts a 32-cell nonzero coefficient table with
   \(\max|c|=74,\max|c'|=47\), 1,960 fixed-cut direct identities, exact
   \(j=7,8\) site certificates, and seven envelope rows at \(j=7,\ldots,13\).
   Its standing block also records the four- and nine-seam witnesses that
   invalidate wider “verbatim transport,” and its repaired envelope program is
   required to exit nonzero when any row fails.

**Verdict: refuted-as-stated.** Both intended mathematical cores survived:
the two-block contradiction is correct, and the expressly \(k=2\)
adjacent-cluster statement reproduces. Three exact claim surfaces nevertheless
fall.

- The m=2 page says “the largest admissible first-block start is
  \(x+1=3\cdot2^{72}\)” (`full_modulus_exponential_congruence/_index.md:69-71`).
  In the same window,
  \[
  X^*+1=17233559145553948757362
   >3\cdot2^{72}=14167099448608935641088
  \]
  is an even first-block start, with \(v_2(X^*+1)=1\). What is largest is the
  **valuation**: \(a=72\), attained uniquely at odd cofactor \(3\); no odd
  cofactor exists for \(a=73\).
- The repaired adjacent standing block assigns
  \(A-V=484\) and \(q-B=56\) to \(j=8,r=315\), then identifies
  \(3^{55}=3^{r+3}\) (`adjacent_cluster_transport/_index.md:33-36`).
  Already \(r+3=318\), not 55. Direct full-carry reconstruction at the printed
  coordinates gives
  \[
  c'=143,\quad V=499,\quad B=346,\quad A-V=1038,\quad q-B=319.
  \]
  The displayed \(A-V=484,q-B=56\) values belong to the pool5 witness
  \(j=7,r=52,c'=85,V=83,B=250\).
- Although the formal statement is now \(k=2\), the frontmatter still says
  **any** consecutive cluster is closed by the transport
  (`adjacent_cluster_transport/_index.md:4-11`), the observation says the
  transport applies “verbatim” before introducing the restriction
  (`ibid.:49-63`), and the author script repeats the arbitrary-width claim
  (`evidence/new_adjacent_cluster.py:1-20`). These present-tense assertions
  directly conflict with the standing block’s wider-cluster refutation.

**Repair shapes (not executed):**

1. replace “largest admissible first-block start” by “largest possible
   valuation,” retaining the unique \(3\cdot2^{72}\) witness and \(a=73\)
   exclusion;
2. either restore the first wider witness to \(j=7,r=52\), or replace all of
   its numbers by the correct \(j=8,r=315\) values;
3. restrict the frontmatter, observation, evidence docstring, and reusable-
   transport consequence to \(k=2\), while retaining arbitrary-width
   **coalescence** only as the true algebraic observation; and
4. make the \(k=2\) derivation self-contained or first obtain an admissible
   grade for the expressly cited `mixed_rung.md` carrier. Keep the repaired
   exit gate and all surviving engines unchanged.

## Lot 4(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: survived in the repaired \(k=2\)
   inventory.** The page now distinguishes fixed-cut counts 558/1,224 from
   cyclic counts 566/1,230. The residual arbitrary-width prose is a quantifier
   defect, not a density defect.
2. **Induction presupposing termination: not applicable.** All recurrences are
   finite word, convergent, or envelope recurrences.
3. **Probabilistic/averaging heuristic as proof: survived.** Neither deciding
   core uses probability; the full-modulus heuristic below the audited section
   is expressly labeled heuristic.
4. **Circular use of a Collatz-equivalent statement: survived.** The m=2
   contradiction uses the word equation, run law, leastness, and exact size
   bounds. No global termination assertion is consumed.
5. **Exceptional sets dropped: survived.** The m=2 result is explicitly
   conditional on the window and least start; the adjacent statement explicitly
   requires letter validity, \(k=2\), coefficient budget, \(A-V\ge1\), and
   Cond+.
6. **2-adic conjugacy misuse: not applicable.** All valuations and carries are
   ordinary integer identities.
7. **Finite verification overreach: refuted-as-stated on the stale adjacent
   prose.** Seven finite envelopes plus the tail Cond+ result prove the stated
   width-three constants, not arbitrary-width verbatim transport.
8. **Relaxed/averaged dynamics replacing actual dynamics: survived.** The
   checks use literal word carries and exact modular/exponent inequalities.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension occurs.
2. **Uniformity over an infinite family from finitely many instances:
   refuted-as-stated outside \(k=2\).** The surviving proof is uniform only
   after the width is fixed. The frontmatter and observation retain the
   refuted width-independent transport.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** The
   “largest start” sentence is numerically false; the standing witness attaches
   one coordinate pair to another pair’s invariants; and “applies verbatim” is
   contradicted by the page’s own wider witnesses.
4. **Sequence quantifiers carry inventory bounds: survived in the formal
   statement, failed in surrounding prose.** Lines 65–70 pin \(k=2\); the
   frontmatter, observation, and script docstring do not.
5. **Reproducibility notes are claims: survived on the printed counts and exit
   policy.** Fresh runs reproduced 3,025/8,281/2,701/46,539 m=2 rows, all four
   author controls, the 32-cell table, 1,960 rows, and seven envelopes. The
   repaired gate returned nonzero on a false coefficient bound.
6. **Verdict words spelled in full: survived.** The verdict is
   `refuted-as-stated`.
7. **Certified-bracket functions fail loudly: not applicable.** These engines
   use exact integers and no capped bracket routine.
8. **A harness leg with no failing input: survived.** The author m=2 suite has
   four visible failures. The preserved verifier harness additionally flips
   six inputs, including both directions demanded of the envelope gate.

The neighbouring ensemble-deduplication discipline is not applicable.
Evidence-tests-its-own-clauses survives for the repaired envelope exit gate but
fails for page accuracy: neither author engine reads the transplanted standing
witness or the stale arbitrary-width prose.

## Lot 4(c) — Weakest steps re-derived

### 1. Complement, oddpart, and the strict size contradiction

Direct affine word composition gives the displayed \(S\), and expansion gives
\[
3^bR-2^fS=2^{K+L}-3^K=\Delta.
\]
Since \(3\nmid\Delta\), closure \(\Delta\mid S\) implies \(\Delta\mid R\).
If \(y\) is the second block start, its run length is
\(b=v_2(y+1)\); direct substitution into the first-block landing equation gives
\[
\frac{R}{\Delta}=\frac{y+1}{2^b}
 =\operatorname{oddpart}(y+1).
\]
Thus \(R>0\) and \(R<\Delta\) would already be impossible.

For the independent size route, \(a\le72\), \(e\le a\), and \(f=L-e\) give
\[
2^{a+f}(2^e-1)<2^{L+72},\qquad
3^a(2^f-1)<2^{L+143},
\]
so \(R<2^{L+144}<2^{L+147}\). Meanwhile
\(\Theta<2^{74}\) gives
\(\Delta=3^K/\Theta>2^{K-74}\), and
\(K-74\ge L+147\). The contradiction is strict. Exhaustive affine
reconstruction on \(K,L\in[2,14]\) covered 8,281 words (7,014 at
\(\Delta>0\)) and found the unique positive closure
\((K,L,a,e,x)=(2,2,1,1,1)\), where
\(R=7=\Delta\,\operatorname{oddpart}(2)\).

### 2. The valuation cap versus the false “largest start” wording

For \(n=x+1=2^au\), \(u\) odd, the exact window contains
\(3\cdot2^{72}\), contains no odd multiple of \(2^{73}\), and is below
\(2^{74}\). Hence \(\max a=72\). But numerical order and valuation order are
different: the upper endpoint \(X^*+1\) displayed above is larger and has
valuation one. The proof needs only the correct valuation statement, so the
mathematical kill survives this sentence-level refutation.

The twin fence also reproduces exactly. At the \(\Delta=-139\) cell the
\((4,1,3,3)\) split has
\[
S=2363=17\cdot139,\qquad R=695=5\cdot139,
\]
and the run law is \(v_2(x-1)\), so the positive-sign argument cannot be
transported.

### 3. Width-three direct carries and the corrupted wider witness

The verifier generated \(s_j\) as phased rational mechanical words, not by the
author’s recursive concatenation. For each seam cluster it changed the letters
first, computed both full carries, and factored their difference by its actual
2- and 3-valuations. This independently gives 32 nonzero width-three cells,
\(\max|c|=74,\max|c'|=47\), and all seven envelope rows true.

The same calculation separates the two four-seam fixtures:
\[
\begin{array}{c|c|c|c|c|c}
(j,r)&c'&V&B&A-V&q-B\\ \hline
(7,52)&85&83&250&484&56\\
(8,315)&143&499&346&1038&319.
\end{array}
\]
The page joined the second row’s coordinates to the first row’s values. The
nine-seam row is correct:
\((j,r,c',V,B,A-V,q-B)=(8,317,401,502,339,1035,326)\).

## Lot 4(d) — Strongest refutation attack

The attack reran every named author engine from a fresh archive. The m=2
aggregate ended `AGGREGATE RESULT PASS`; the adjacent site engine ended
`ALL CLOSED IN CLAIMED SCOPE`; and the envelope engine printed all four
predicates true at every \(j=7,\ldots,13\) and ended `ALL OK`.

It then used independent affine carry composition for m=2 and
mechanical-word/direct-full-carry reconstruction for adjacent clusters. That
route produced the exact false-sentence witness \(X^*+1\), the two distinct
four-seam rows above, and the residual arbitrary-width page contradiction.
It failed to refute the complement, oddpart, exponent envelope, twin fence,
width-three table, or seven finite envelopes.

The preserved runner is
`harness/lot4_m2_adjacent_rescope/run.sh`. Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot4_m2_adjacent_rescope/run.sh
```

Its fresh run printed six visible nonzero controls: 72 changed to 73, the
\(R\)-bound direction inverted, 401 changed to 402, `CMAX` changed to one
million, the exit guard inverted, and the stale scope sentence repaired. It
ended `VERDICT_SURFACE refuted-as-stated` and `LOT4_RESULT PASS`.

## Lot 4(e) — Dependency check

The frozen and sanctioned-live ledger readings agree: L119, L328, and L372 are
proved at ledger tier 1, with blank stale fields. L119 and the batch-internal
unconditional m-floor lead appear only as stronger contextual kills in the
m=2 standing paragraph; the audited two-block derivation does not consume
either. The run law and least-start inequality were re-derived directly, so
the m=2 core has no unresolved external premise.

The adjacent statement consumes L372’s size and Cond+ interfaces, with L328
feeding L372’s all-tail Cond+ closure. Those ledger dependencies satisfy part
(e) under both readings. Strict part (e) nevertheless fails because the proof
expressly says “the mixed rung’s sections 2–3” are its proof
(`adjacent_cluster_transport/_index.md:80-86`), while the frozen carrier
`mixed_rung.md:22-23` calls itself an author-recorded candidate whose
non-author audit is open. It is neither a passing claim nor another passing
lot in this batch. The verifier’s self-contained finite reconstruction
supports the survivor scope but cannot repair the pinned proof’s dependency
record.

The pool5 report is refutation/license context, not a premise. No batch-internal
citation cycle exists. The satisfactory ledger rows cannot cure the
**refuted-as-stated** page surfaces or the candidate-carrier dependency.

## Lot 5 — refuted-as-stated

### Lot 5(a) — Restatement

The frozen surfaces read for this lot were the complete
`math/g0_cycles/L618_depth_m_collapse_identity/` tree, in particular
`size_law_addendum.md` and all five files under `evidence/size_law_135/`;
the pool5 license at
`.fractal/main.collatz.g0.verify_de_pool5/report/report.md`, lot 6; the frozen
verify charter and ledger; and the L618 claim/proof/author-evidence/adopted-
keeper context. The only live surface was
`git show main.collatz.g0:math/lemmas.md` for part (e).

Let \(p_n/q_n\) be the convergents of \(\alpha=\log_2 3\), with digits
\(a_n\) and errors \(\delta_n=p_n-\alpha q_n\). Put

\[
\begin{aligned}
A_n&=\sum_{t=0}^{a_n-1}
  3^{q_{n-2}+(a_n-1-t)q_{n-1}}2^{tp_{n-1}},\\
B_n&=2^{a_np_{n-1}},
\end{aligned}
\]

and define \(K_{r,r}=0,K_{r,r+1}=1\),
\(K_{r,n}=A_nK_{r,n-1}+B_nK_{r,n-2}\). If \(N_{r,j}\) is the classical
continuant of \((a_{r+2},\ldots,a_j)\) and the intended window sum is
\(c_{r,j}=\sum_{n=r+2}^j a_n|\delta_{n-1}|\), the addendum asserts

\[
3^{q_j-q_{r+1}}2^{-c_{r,j}}
 \le K_{r,j}\le
N_{r,j}2^{c_{r,j}}3^{q_j-q_{r+1}},\qquad c_{r,j}\le4,
\]

and

\[
v_2(K_{r,j})=0,\qquad
v_3(K_{r,j})=q_r[\,j-r\text{ even}\,].
\]

It also gives a conductor estimate, sufficient pass/fail conditions for the
size clause, an upper-interval statement for the valuation-stripped cofactor
\(T_{r,j}\), the repaired \((3,5)\) and \((2,4)\) base witnesses, a rescaled
classical-continuant law, an F-cap/two-column “equivalent dual,” two exact wall
fixtures, and a 135-pair evidence receipt.

**Verdict: refuted-as-stated.** The central size, rescaled, valuation, base,
and numeric-evidence repairs survived. The repaired whole nevertheless fails
on three exact surfaces.

1. The pool5 license expressly found that “every configuration,” \(m2\),
   \(m3\), admissibility, and the shift inventory were undefined. The repaired
   page still says, at `size_law_addendum.md:160-169`,
   \(F:=m2+\alpha m3\) and “for every configuration”
   \(F\le b_r=p_{r+1}+p_r-2\), without defining any of those quantified
   objects or proving the bound. Thus one pool5-named surface was not repaired;
   the advertised F-cap/equivalent-dual claim remains uncheckable.
2. At `size_law_addendum.md:92-100` the growth proof explicitly begins “By
   L618(ii)” and consumes its universal positive matching expansion. At verdict
   filing, both the frozen and sanctioned-live ledger rows were
   `L618 | ... | proved | 0`, with no stale marker. A load-bearing tier-0
   premise fails report-contract part (e) outright.
3. The standing paragraph unqualifiedly says the default reproduces the
   committed artifact. A fresh default-parameter run reproduced `pairs.tsv`
   byte-for-byte and every mathematical JSON field, but `result.json` was not
   byte-identical: its committed `elapsed_seconds` value
   `14.409275624988368` became `24.744001625018427` in the final full run.
   No receipt-level normalization contract excludes that volatile field. This
   is a narrow reproducibility-wording defect, not a numerical failure.

The `O(3)` in the displayed M-formula also remains non-certifying. At
\((r,j)=(11,13)\), exact integer comparison gives

\[
2^{24}q_{12}<q_{13}q_{14}<2^{25}q_{12},
\]

so the displayed main term exceeds the exact integer \(M\) by strictly between
three and four bits. This refutes a hard “within three bits” reading; under
standard big-O notation `O(3)` is merely an unspecified \(O(1)\), not a usable
three-bit certificate.

**Repair shapes (not executed):** define the configuration inventory,
\(m2,m3\), admissible shifts, and prove the F-cap, or remove/demote the entire
F-cap/equivalent-dual consequence; either derive the positive matching
expansion locally from the displayed recurrence or wait until L618 itself has
an admissible live grade; make the receipt canonical by excluding timing data
or state and test an explicit normalization contract; and replace `O(3)` by a
proved hard error (at least four bits for the displayed fixture) or honest
\(O(1)\) language. Keep the surviving page and checker repairs unchanged.

### Lot 5(b) — Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: survived after the evidence repair.** No
   density claim occurs. The former 75/135 all-row overclaim is repaired:
   `TARGET_JS=set(range(2,17))`, and both exact routes checked 135/135 rows.
2. **Induction presupposing termination: not applicable.** The continuant,
   matching, and valuation inductions are finite in \(n\).
3. **Probabilistic/averaging heuristic as proof: survived.** Every deciding
   size and valuation step is a positive-term identity or exact CF bound.
4. **Circular use of a Collatz-equivalent statement: survived.** No orbit
   termination or cycle exclusion is assumed. The L618 standing failure is a
   dependency-grade defect, not circularity.
5. **Exceptional sets dropped from density arguments: not applicable.** There
   is no density argument; the three finite exception lists are explicit and
   now gate status and exit.
6. **2-adic conjugacy misuse: not applicable.** The page uses ordinary integer
   valuations of \(K\), not a shift-space transport.
7. **Finite verification overreach: survived for the central law.** The page
   offers a symbolic positive-matching proof; the 135 rows are accurately
   scoped to \(2\le j\le16\). The unproved F-cap is a missing quantified
   argument, not evidence that the finite rows imply it.
8. **Relaxed/averaged dynamics replacing actual dynamics: not applicable.**
   No dynamical convergence is used.

#### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finitely many instances:
   refuted-as-stated on the F-cap only.** The \(c\le4\) law follows from a
   uniform summable CF tail. “Every configuration” has no defined inventory or
   proof, so the claimed F-cap uniformity is unsupported.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** The repaired
   base-honesty sentence is exactly true, but the F-cap/equivalent-dual
   consequence is unproved and the unqualified artifact-reproduction sentence
   is false byte-for-byte. The upper-interval sentence survived through
   \(j=16\) in the exact disjoint sweep; no universal proof beyond the page's
   rescaled-law argument was inferred from that finite check.
4. **Sequence quantifiers carry inventory bounds: refuted-as-stated.** The page
   never defines the objects quantified by “every configuration,” exactly the
   residual pool5 finding.
5. **Reproducibility notes are claims: mostly repaired, with one residual
   wording failure.** Coverage is 135/135; all three exception lists determine
   exit status; the manifest hashes exactly `probe.py`, `pairs.tsv`, and
   `result.json`; the backend is `gmpy2 2.3.1`; and default sign coverage is 18
   conductors. Literal artifact identity fails only on volatile elapsed time.
6. **Verdict words spelled in full: survived.** The verdict is
   `refuted-as-stated`.
7. **Certified-bracket functions fail loudly: survived.** Exact factor-two
   comparisons raise immediately; an in-program alarm exits 124; and a planted
   exception changes status to `exceptions` and exits exactly 1.
8. **A harness leg with no failing input: survived.** Six verifier controls
   visibly failed: planted exception, wrong hash, changed base constant,
   reversed sandwich direction, tampered result, and changed matching term.

The neighbouring ensemble-deduplication discipline is not applicable.
Evidence-tests-its-own-clauses now survives for every finite receipt predicate
but still fails for the F-cap and for byte-level artifact reproduction: neither
has a page-coupled author leg.

### Lot 5(c) — Weakest steps re-derived

1. **Positive matchings give the two-sided law.** Each expanded unmatched term
   is exactly
   \[
   3^{q_{n-2}+(a_n-1-t)q_{n-1}}2^{tp_{n-1}}
   =3^{q_n-q_{n-1}}2^{t\delta_{n-1}},
   \]
   while a matched edge contributes
   \[
   B_n=3^{q_n-q_{n-2}}2^{a_n\delta_{n-1}}.
   \]
   A path matching partitions \(r+2,\ldots,j\) into singletons and adjacent
   pairs, so the powers of 3 telescope to \(q_j-q_{r+1}\). Its total binary
   slip has absolute value at most
   \(c_{r,j}=\sum_{n=r+2}^j a_n|\delta_{n-1}|\). The number of expanded
   positive terms is the ordinary continuant \(N_{r,j}\). Consequently the
   slightly stronger lower bound
   \[
   N_{r,j}3^{q_j-q_{r+1}}2^{-c_{r,j}}
   \le K_{r,j}\le
   N_{r,j}3^{q_j-q_{r+1}}2^{c_{r,j}}
   \]
   holds. Since \(|\delta_{n-1}|<1/q_n\),
   \(a_n|\delta_{n-1}|<1/q_{n-1}\), and
   \(q_{k+2}\ge2q_k\), the two parity tails sum to less than 3. Thus the
   page's slots 3.3 and 4 are conservative.

2. **The two valuations require different extremal matchings.** Every \(A_n\)
   is odd with exact \(v_3(A_n)=q_{n-2}\); every \(B_n\) is even and prime to
   3. Hence \(A_nK_{r,n-1}\) is odd and \(B_nK_{r,n-2}\) is even, proving
   every \(K\) odd. For \(v_3\), the bases are 0 at depth one and \(q_r\) at
   depth two. At odd depth the two recurrence summands have valuations
   positive and 0; at even depth they have valuations greater than \(q_r\) and
   exactly \(q_r\). Strictly unequal valuations preclude cancellation and
   prove the stated alternating law. The repaired example is exact:
   \(A_3A_2=153\) is the unique odd term, \(B_3=64\) is the distinct perfect
   matching and 3-adic minimum, and \(K_{0,3}=217\).

3. **The rescaled law and repaired base witnesses.** Setting
   \(\kappa_{r,n}=K_{r,n}2^{p_{r+1}-p_n}\) turns the recurrence into
   \[
   \kappa_{r,n}=a_n^*\kappa_{r,n-1}+\kappa_{r,n-2},\qquad
   a_n^*=2^{\delta_{n-1}-\delta_n}
          \sum_{t=0}^{a_n-1}2^{t\delta_{n-1}}.
   \]
   The same reciprocal-denominator tails bound the accumulated digit
   perturbation by \(7/q_{r+1}\), yielding the displayed rescaled estimate.
   Direct exact construction gives
   \[
   4K_{3,5}=812529386124876
   <420491770248316829=|D_5|
   \]
   and, after exact valuation stripping,
   \(4T_{2,4}=1996<7153=|D_4|\). Thus both page repairs are correct. Neither
   derivation defines \(m2,m3\) or entails the F-cap; calling that cap an
   equivalent dual is the earliest unsupported transition.

### Lot 5(d) — Strongest refutation attack

The attack first compared every pool5-named kill with the repaired bytes. The
matching and base sentences were repaired exactly; sandwich coverage is now
all 135 rows; exception lists gate the exit; the manifest has exactly the three
payload entries and correct hashes; default sign coverage is restored; and the
backend version is in the receipt. The comparison nevertheless found the
pool5 F-cap/inventory finding unchanged at lines 160–169. It then applied the
strict dependency rule and found L618 itself still at live tier 0. Either
finding independently fixes the whole-lot verdict at `refuted-as-stated`.

The strongest mathematical attack failed. The author probe printed 18 exact
conductor certifications, `pair_count: 135`, three empty exception lists, the
wall fixtures, and status `complete`. The separate L618 core engine printed all
16 PASS rows and `ALL 16 CHECKS PASSED`. The verifier then discovered the CF
digits from a 220-digit Decimal logarithm, certified every decision by exact
unimodularity and integer-power signs, constructed each \(A_n\) as its literal
positive monomial sum rather than the author's conductor quotient, and applied
path-continuant matrices. It independently checked 135/135 factor-two brackets,
135/135 \(c=4\) sandwiches, 135/135 splitting identities, and 135/135 exact
valuations, and reproduced

\[
(\operatorname{bits}K_{11,14},b_{11},
\operatorname{bits}(2^{b_{11}}K_{11,14}),
\operatorname{bits}|D_{14}|,\text{excess})
=(16609676,301992,16911668,16785897,125771).
\]

Disjointness is structural: the frozen probe hardcodes the digit prefix, forms
\(H_n\) by exact division by \(D_{n-1}\), and advances one scalar recurrence
per \(r\); the verifier discovers the prefix independently, forms the expanded
monomial sum directly, and uses continuant matrices. It imports no target
module. Agreement therefore cannot share a bad target helper or quotient-
divisibility bug.

The preserved command is:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot5_l618_size_law/run.sh
```

The fresh full run printed all six `CONTROL_FLIP ... observed` rows. In
particular the docket-mandated synthetic sandwich exception printed
`status: exceptions` and exited 1. The runner ended
`VERDICT_SURFACE refuted-as-stated` and
`LOT5_RESULT PASS (verdict witness reproduced: refuted-as-stated)`.

### Lot 5(e) — Dependency check

The sanctioned verdict-time read was
`git show main.collatz.g0:math/lemmas.md` at parent commit
`1e851280c914a128a068a7a82fccfd129f5d9e4b`; its SHA-256 was
`c043e3278164b2deaee0271ccf42725418f1af5dc452ef94394430dc09c51000`.
The relevant rows have no stale marker.

| Row | Use | Frozen standing | Live standing |
| --- | --- | --- | --- |
| L618 | Universal positive matching expansion explicitly consumed at lines 92–100 | proved, tier 0 | proved, tier 0 |
| L372 | Standard-ladder context inherited by L618; not directly invoked as an addendum premise | proved, tier 1 | proved, tier 1 |
| L375 | L618 context; not directly consumed by the size proof | proved, tier 2 | proved, tier 2 |
| L5/L118/L167 | Expressly described as assembly fences, not proof premises | proved, tier 1 | proved, tier 1 |

Part (e) fails under the current reading because L618(ii) is load-bearing and
L618 is below tier 1. There is no same-batch L618-core row in this six-lot
docket, hence no batch-internal rescue and no citation cycle. The verifier's
finite reconstruction proves the recurrence and matching arithmetic on the 135
receipt pairs; it does not re-audit the whole universal L618 identity package
or change its ledger standing. A future admissible L618 grade would clear this
dependency obstruction but would not define the page's F-cap or repair its
receipt-normalization wording.

## Lot 6 — refuted-as-stated

### Lot 6(a) — Statement in the verifier's words and verdict

The package fixes a closed shortcut-map word \(w\) in the corner cell and
claims, for every realized cyclic factor \(V:y\to z\),

\[
S(V)=2^{A(V)}z-3^{K(V)}y.
\]

It expands this identity to a bilinear factor-pair formula and a wall for every
integer-linear carry instrument; supplies a one-sided pre-kill test for terms
of carry degree at most one; classifies the terminal cylinder as a per-suffix
enumeration with \(n_0=46\), \(a_0=73\), and the exact \(r=1\) hit
\(x_1=15505637205963202947134\); and prices interior cylinders only on the two
committed witness profiles. It then claims that \(S\) is injective at fixed
\((K,A)\), that the full-modulus block residue is
\(-3^{-K}S\pmod\Delta\), and that the residue-plus-exact-window coupling has
full word resolution. Finally it gives the smallness dichotomy, the corner
bound

\[
\Delta>2^{A-74}>(X^*)^{c^*},\qquad
c^*=4404315619654350922,
\]

the entropy/count margin, and a bounded quadratic-carry probe.

**Verdict: refuted-as-stated.** The main algebra, one-sided kill direction,
corner inequalities, entropy direction, terminal exhibit, and two-profile
pricing survived. The package nevertheless fails on independently decisive
mathematical and reproducibility surfaces.

1. **The advertised all-factor-pairs evidence is not all-factor-pairs.** The
   page says `main.py` checks “all contiguous cyclic factors, all ordered factor
   pairs” at `carry_collapse.md:325-330`, and the engine labels W2 the same way.
   But `main.py:154-165` truncates each cycle's factor list with `[:900]`.
   The 40-cycle inventory has 6,568 factors and

   \[
   \sum_w (A(w)^2)^2=5,980,768
   \]

   ordered within-cycle factor pairs. The engine checks 3,258,446 and omits
   2,722,322: 113,521 at the \(q=17\), length-31 cycle based at 23, and
   2,608,801 at the \(q=23\), length-43 cycle based at 41.
2. **The \(c^*+1\) control does not flip the actual size inequality.** The
   page says the exponent is “not slack” at `carry_collapse.md:258-266`, its
   evidence description calls this “\(c^*\) maximality” at lines 333–338, and
   `resolution_addendum.py:370-381` labels the control as failure of the
   exponent inequality. In fact, exactly,

   \[
   X^*<15\cdot2^{70}=\frac{15}{16}2^{74},\quad
   74(c^*+1)=A-74+11,
   \]

   \(c^*+1\ge120\), and \(2^{11}15^{120}<16^{120}\). Hence the independently
   certified \(\Delta>2^{A-74}\) gives

   \[
   (X^*)^{c^*+1}
   <2^{A-74+11}(15/16)^{c^*+1}
   \le2^{A-74+11}(15/16)^{120}
   <2^{A-74}<\Delta.
   \]

   The control flips only the coarse sufficient comparison
   \(74c\le A-74\), exactly as the page's narrower phrase “this bound's shape”
   permits; it does not establish the ensuing maximality/non-slack claim.
3. **The universal polynomial consequence drops its magnitude hypothesis.**
   The dichotomy at `carry_collapse.md:245-253` is correct under
   \(|E|<\Delta\). Lines 267–276 then call *any* polynomial of degree
   \(<c^*\) in window-bounded quantities an instance, with no coefficient or
   monomial-count bound. The constant polynomial \(E=\Delta\) has degree
   \(0<c^*\), satisfies \(\Delta\mid E\), and does not satisfy \(E=0\). Degree
   alone therefore does not imply the needed magnitude premise. This refutes
   the unqualified “in particular,” not the preceding smallness dichotomy.
4. **The cylinder criterion is not an iff as written.** Lines 162–164 say a
   modulus-\(M\) residue pins an integer in an interval of length \(R\)
   “exactly when \(M>R\).” Take \(M=R=2\) and
   \((0,2]\cap\mathbb Z=\{1,2\}\): each residue modulo 2 occurs once, so the
   residue pins although \(M>R\) is
   false. The strict inequality is a safe sufficient condition and suffices
   for the actual corner thresholds; necessity needs endpoint/uniformity
   conventions and is false in the displayed generality.
5. **Two evidence/reproduction descriptions are literally false.** The page
   and evidence index say `main.py` has five controls
   (`carry_collapse.md:325-331`, evidence `_index.md:4-18`), while the committed
   command list at evidence `_index.md:49-52` and implementation expose exactly
   four: `shift-endpoint`, `swap-endpoints`, `twin-sign`, `alter-period`.
   Separately, `resolution_addendum.py:19-23` tells the reader to run
   `python3 resolve_wall.py`; no such committed sibling exists—the file is
   `resolution_addendum.py`.
6. **The bounded-probe equality classification is not tested and has an exact
   counter-instance under its natural endpoint-product reading.** The page
   says all 2,309 exact equalities are orbit-product coincidences at lines
   315–320. At `resolution_addendum.py:462-485` the equality branch merely
   increments a counter; it never compares orbit products (the tuple even
   stores `zu*zv` and the identical `zv*zu`). In the engine's own \(q=5\)
   cycle \((23,37,58,29,46)\), let \(U:23\to37\) have carry 5 and scale
   \((1,1)\), \(V:23\to58\) carry 25 and scale \((2,2)\), and
   \(W:37\to58\) carry 5 and scale \((1,1)\). The pairs \((U,V)\) and
   \((V,W)\) both have scale \((3,3)\) and carry product 125, but their
   start products are \(529\ne851\) and their end products are
   \(2146\ne3364\). At minimum, the printed “all” classification lacks the
   claimed evidence leg.

The profile page also prints a “minimum R1 margin numerator”
`3444377820496411293106` without defining that numerator's normalization in
the committed package. The full-modulus lead already records the standalone
profile checker as a named debt, so this audit does not use the missing checker
or undefined normalization as a fresh verdict witness. It did independently
check the semantic R1 inequalities and every other stated profile invariant it
could reconstruct.

**Repair shapes (not executed):** remove the `[:900]` cap or scope the pair
coverage to the exact checked subset/count; call \(c^*\) the exponent delivered
by the coarse 74-bit template and rename its control, deleting “maximality/not
slack,” or certify a genuinely maximal exponent; restore an explicit
\(\ell^1\)-coefficient/monomial magnitude hypothesis to the polynomial
corollary; replace the cylinder iff by the sufficient \(M>R\) statement with
endpoint conventions; correct the 4-control inventory and rerun filename; and
either define and test “orbit-product coincidence” or remove the all-equalities
classification. Preserve the surviving identities, brackets, count margin,
one-sidedness, and profile scope.

### Lot 6(b) — Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: refuted-as-stated on evidence coverage.**
   The page's “all ordered factor pairs” drops 2,722,322 pairs behind an
   undocumented per-cycle cap. No density-to-universal upgrade occurs in the
   mathematical carry lemma itself.
2. **Induction presupposing termination: survived.** The injectivity induction
   strips one known odd term at a time for exactly \(K\) steps; no orbit
   termination is assumed.
3. **Probabilistic/averaging heuristic as proof: survived.** The birthday
   expectation is expressly labeled heuristic. The entropy and count bounds
   use exact inequalities, not the heuristic.
4. **Circular use of a Collatz-equivalent statement: survived.** L526 is the
   target, not a premise. The factor identities are conditional on a realized
   closed word and make no existence or exclusion inference.
5. **Exceptional sets dropped from density arguments: not applicable.** There
   is no deciding density argument; the bounded \(q\)-probe is scoped.
6. **2-adic conjugacy misuse: survived.** The decoder is an ordinary finite
   integer valuation argument. Strictly increasing exponents give one minimal
   valuation at every subtraction step.
7. **Finite verification overreach: refuted-as-stated on the evidence prose.**
   Exhaustion through length 18 is correctly corroborative for injectivity
   because a symbolic decoder proof is also present. In contrast, the W2
   all-pairs label and the 2,309-equality classification exceed what their code
   checks.
8. **Relaxed/averaged dynamics replacing actual dynamics: survived.** The
   \(q\)-shortcut cycles corroborate word algebra only; the universal
   identities are proved algebraically for the actual (+1) map.

#### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finitely many instances:
   refuted-as-stated on the polynomial corollary.** Degree \(<c^*\) does not
   uniformly bound a polynomial without coefficient and inventory bounds. The
   profile interior numbers are, by contrast, honestly limited to two named
   profiles.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** The
   cylinder iff, polynomial “in particular,” exponent non-slack sentence, and
   equality classification each fail independently of the preceding true
   display.
4. **Sequence quantifiers carry inventory bounds: refuted-as-stated.** “Any
   polynomial” omits coefficient/monomial inventory; “all ordered factor
   pairs” disagrees with the executable factor inventory.
5. **Reproducibility notes are claims: refuted-as-stated.** The pair count is
   partial while labeled all, the main engine has four controls rather than
   five, and the addendum's printed rerun filename does not exist.
6. **Verdict words spelled in full: survived.** The verdict is
   `refuted-as-stated`.
7. **Certified-bracket functions fail loudly: survived for the actual
   brackets, refuted for the control description.** Exact positive-series and
   atanh routes agree on the 74-bit and entropy bounds; a 74→73 mutation fails.
   The `c-star-plus` control detects failure of a proof template, not of the
   size inequality it names.
8. **A harness leg with no failing input: survived in the verifier harness.**
   Six controls visibly failed: entropy threshold, bracket exponent,
   kill-gate direction, profile numerator, one-sided page prose, and removal of
   the factor cap. All nine author controls that actually exist also printed
   `status=control-detected`; the problem is the claimed tenth control.

The neighbouring ensemble-deduplication discipline is not applicable.
Evidence-tests-its-own-clauses fails for the all-pairs, maximality, polynomial,
and equality-classification sentences.

### Lot 6(c) — Weakest steps re-derived

1. **Injectivity and coupling unit.** With one-positions
   \(p_1<\cdots<p_K\),

   \[
   S=\sum_{j=1}^{K}3^{K-j}2^{p_j-1}.
   \]

   In the remainder beginning at \(j\), the \(j\)-term has the unique least
   2-valuation \(p_j-1\). Thus \(v_2\) identifies \(p_j\); subtracting the
   known term \(3^{K-j}2^{p_j-1}\) strictly reduces the remaining term count.
   Fixed \(A\) supplies the trailing-zero inventory. For the block residue,
   summing a run geometrically gives a factor \((u^{k_j}-1)/(u-1)\), and
   \(u-1\equiv-3^{-1}\pmod\Delta\). Multiplication by the outer
   \(3^{K-1}\) therefore gives exactly \(-3^K\) times the block sum, i.e.
   block residue \(\equiv-3^{-K}S\pmod\Delta\). The independent formal-word
   route checked 131,070 words, 1,200 constructed realizations, 6,000 bilinear
   pairs, and 1,673 small-cell unit words.

2. **The corner and entropy directions.** A positive Taylor series for
   \(-\log(1-t)\), with its geometric tail, independently brackets
   \(\log 2\), \(\log(3/2)\), and hence
   \(d=A-K\log_2 3>0\). Writing \(x=d\log 2\), the elementary bounds
   \(x<e^x-1<x/(1-x)\) prove
   \(\Delta>2^{A-74}\) and disprove the planted 73-bit strengthening. For
   \(q=1261/2000>1/2\),
   \(H'(q)=\log_2((1-q)/q)<0\); exact series give

   \[
   H(q)=0.9502874056181416609\ldots<0.950288.
   \]

   Since \(K/A>q\) by integer cross-multiplication, the monotonicity direction
   is correct, and the resulting conservative margin exceeds
   \(1.620210\times10^{19}\) bits, stronger than the printed
   \(1.6166\times10^{19}\).

3. **Terminal and profile pricing.** Solving
   \(2^{30}x\equiv-1\pmod{3^{48}}\) directly gives the unique window residue
   \(x_1=15505637205963202947134\), with
   \(z_1=208722497\) and \(y_1=58750159982064966828031\). Both JSON profiles
   have 184 positive blocks, total exactly \((K,A)\), terminal suffix
   \((48,30)^2\), normalized sums
   \(1.3335837543\ldots\) and \(1.3335849132\ldots\), and formal fixed points
   inside \((t_0,X^*]\). Using the neighboring convergent
   \((q_{42},p_{42})\) and
   \(Aq_{42}-Kp_{42}=1\), the least strict proper-prefix drift numerator is
   exactly `245875282659861121781` in both. Their maximum prefix drift is
   \(7.850503\times10^{19}\) bits, giving approximately
   \(4.953116\times10^{19}\) odd letters and the stated
   \(1.075411\times10^{18}\) boundary ratio. The page's two-profile scope
   limit is honest.

### Lot 6(d) — Strongest refutation attack

The attack first targeted decoder uniqueness, the \(\Delta\) bracket, entropy
direction, kill-test one-sidedness, and profile numerators. Those all survived.
It then applied the pool-wide formula/prose-drift query to the engine's own
inventory. The literal `[:900]` cap immediately contradicted “all ordered
factor pairs”; an independent no-global-pruning functional-graph traversal
reproduced the same 40 cycles and fixed the omitted count at 2,722,322.

The strongest mathematical consequence attack separated the true bound
\(\Delta>(X^*)^{c^*}\) from its false maximality gloss. The exact
\(15/16\) comparison above proves \(c^*+1\) still works, so the built-in
control's printed interpretation is wrong even though its coarser arithmetic
test flips. The coefficient-free constant-polynomial witness and the
\(M=R=2\) interval witness then independently refuted two universal consequence
sentences. Finally, the explicit \(q=5\) factor-pair witness showed why the
bounded-probe equality classification cannot be trusted.

The author defaults still printed `status=pass`: 40 words, 6,568 factors,
3,258,446 selected pairs, the exact terminal exhibit, zero decoder collisions
through length 18, all three unit cells, the brackets, and the 3,641/2,309
bounded probe counts. Every one of the four plus five implemented author
controls printed `status=control-detected`.

The preserved command is:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot6_carry_collapse_wall/run.sh
```

The final fresh run printed all six `CONTROL_FLIP ... observed` rows and ended
`VERDICT_SURFACE refuted-as-stated` and
`LOT6_RESULT PASS (verdict witness reproduced: refuted-as-stated)`.

Disjointness is structural. The author discovers bounded \(q\)-shortcut
cycles, calls its own position-sum/factor helpers, and uses atanh brackets. The
verifier exhausts arbitrary formal words, constructs realizations from the
opposite parity-cylinder congruence, uses a separate affine accumulator, and
brackets logarithms with the positive \(-\log(1-t)\) series. The profile leg
parses only JSON block data and recomputes rotations at two Decimal precisions;
the coverage leg follows every bounded start without the author's global
`seen` pruning. Agreement cannot share the target's factor cap, cycle-pruning,
position-sum, or atanh-tail bug classes.

### Lot 6(e) — Dependency check

The sole sanctioned verdict-time upstream read was
`git show main.collatz.g0:math/lemmas.md`. Its SHA-256 was
`c043e3278164b2deaee0271ccf42725418f1af5dc452ef94394430dc09c51000`;
the frozen ledger's was
`322cb92fb07db62851c9132e2c8a29c27411502f78cd47e99b14ad2bdd72f66b`.
No relevant row carries a stale marker.

| Row | Use | Frozen standing | Live standing |
| --- | --- | --- | --- |
| L2 | Affine cycle/carry equation and positive-cell sign; also re-derived locally | proved, tier 2 | proved, tier 2 |
| L229 | Conservative provenance for the corner cell and \(X^*\) used by the evidence comments | proved, tier 1 | proved, tier 1 |
| L526 | Identification target of the door, not a proof premise | open, no tier | open, no tier |

The full-modulus lead is a lead at candidate standing, not a ledger claim. Its
one load-bearing line for this package—the block residue/unit algebra—was
re-derived above rather than accepted as an external premise. Part (e)
therefore passes; it does not rescue the false consequence and reproducibility
surfaces deciding the whole-lot verdict.
