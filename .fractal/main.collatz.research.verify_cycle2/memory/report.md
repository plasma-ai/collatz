---
name: report
title: Second-cycle verification report
desc: |
  Second-independent-cycle adversarial report for the frozen BARRIER and
  STEPCL docket, with Lot A complete and Lot B explicitly pending.
tags: []
sources: []
created: 2026-07-31T16:35:40Z
updated: 2026-07-31T16:36:27Z
---

# Second-cycle verification report

## Header block

- **Verify vehicle:** `main.collatz.research.verify_cycle2`, an isolated
  second-cycle verify steward and not an author or consumer of the package.
- **Frozen branch and commit:** `main.collatz.research` at
  `481aa091a36a0ab7c77f9bca3de595b024b3ff88`.
- **Lot A claim page:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/_index.md`.
- **Lot A code tree:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/`
  (`_index.md`, `main.py`, and the zero-warrant `run.log`). The frozen tree has
  no `evidence/verify/` directory.

- **Lot A context page:**
  `math/spine_potential/L315_reaching_one_iff_kills/_index.md`.
- **Pinned dependency cards read:** L5
  (`math/g0_cycles/L5_real_relaxation_barrier/_index.md`), L16
  (`math/g2_divergence/c2/L16_negation_transfer_isomorphism/_index.md`), L19
  (`math/models_computation/L19_immortal_tag_configurations/_index.md`),
  L26/L27/L38/L62 (their claim folders under `math/spine_potential/`), L31
  (`math/wall/foundations/L31_divergent_boundary_conditions/_index.md`),
  L32--L35 and L49 (their claim folders under `math/g2_divergence/b2/`),
  L96--L98 (under `math/g2_divergence/bx/`), L99--L101 (under
  `math/g2_divergence/kl/`), L118 and L167 (under `math/g0_cycles/`), L146
  (`math/wall/sign_datum/L146_additive_sign_datum/_index.md`), L175
  (`math/wall/format/L175_windowed_format_infeasibility/_index.md`), L328 and
  L580 (under `math/g1_tower/`), and L568
  (`math/g2_divergence/L568_coset_minimum_reduction/_index.md`). The proof page
  `math/g2_divergence/b2/L34_ghost_ray_divergence/_proof.md` was read to audit
  the new ray's class-A membership argument.
- **Artifact authentication:** the Lot A page SHA-256 is
  `65f951daa22d73443d0cb2aacc70372a8de01b9fb6a18f0918bca854e60f3f08`; its
  `evidence/main.py` SHA-256 is
  `2d7795da1aa32342e76c667ce9e5e20674b5610440bb872feda0be0380e412e8`.
- **Method and dependency surfaces:** the checklist and contract were read from
  `wiki/nodes/verify.md`; the dependency ledger was read only as the parent
  branch's committed bytes with
  `git show main.collatz.research:math/lemmas.md`.

Lot B's frozen page and code tree were deliberately not read in this pass. Its
headings below are the plan-mandated pending stubs, not a verdict.

## Independence

- **Committed-clean/no-merge boundary.** PREPARE printed a committed-clean
  worktree, absent `MERGE_HEAD`, and no merge commit in
  `main.collatz.research..HEAD`. The later node-owned plan, isolation record,
  report, and harness writes are the expected current-pass changes; no corpus
  path was edited.
- **Merge-base and the pre-adjudicated outward merge.** The original isolation
  base was the frozen pin
  `481aa091a36a0ab7c77f9bca3de595b024b3ff88`. The current command output gives
  `HEAD = 4c69f8d4f45e328317ef40b72778a0330c900804`, parent
  `c064fd443687931d1646484f950c58c7d221922e`, and merge-base
  `4c69f8d4f45e328317ef40b72778a0330c900804`. The cause is exactly the standing
  pre-adjudicated case: `git merge-base --is-ancestor HEAD
  main.collatz.research` returned yes; the reverse returned no; the parent
  contains merge `5f2b16df` of this node; `main.collatz.research..HEAD` is
  empty; and no parent commit or merge entered this worktree. The new literal
  base is therefore recorded and the blind proceeds.
- **Pin resolution.** `git cat-file -t
  481aa091a36a0ab7c77f9bca3de595b024b3ff88` printed `commit`.
- **Archive read.** `git archive` at that pin produced the L315 context card
  and exactly four Lot A files. Every target byte was read from that extracted
  archive, never from a working tree. `git ls-tree -r --name-only` independently
  printed the same four-file Lot A inventory.
- **Subscriptions.** `fractal radio subs --json` printed `[]`. No subscription
  was created.
- **Inbox seal.** `fractal radio messages --json` printed `[]` (0 unread, 0
  total). There are no inbox-arrival UUIDs to log, and no body was opened.
- **No delegation or cross-docket read.** This leaf spawned nothing. It did not
  read Lot B, PERTIF, or ALET.
- **Second-cycle separation.** The author's route is the frozen driver's ledger
  parser, direct forward ghost/cycle iteration, two-atom truth table, forward
  offset-product enumeration, and k-step forward-feedback construction. The
  first-cycle record on Lot A lines 60--67 names its attacked families: typed
  portfolio and universal direction law; the five-vs-L5/L118 classification;
  balanced branching and the (Nd)-drop example; finite-modulus survival and
  fixed-`C_1` collapse; and the read-exemption classification. The pin contains
  no separate first-cycle harness. Those routes were treated as off-limits.
  This pass's reproduction uses a new scaling conjugacy across all moduli,
  described below, and its decisive artifact attack is a digest-authenticated
  complete-tree carrier census. Neither is a rerun or paraphrase of either
  prior route.
- **Ordering.** Lot A precedes Lot B only because the docket says so. The lots
  share no files and cite neither one another; there is no batch dependency.

## Lot A claim BARRIER — (a)–(e)

**(a) Restatement in my own words.** As docketed, BARRIER says that the frozen
lead carries one typed semantic mechanism covering nine distinct no-go entries
without identifying their targets; proves the universal companion direction
law and its one-companion asymmetry; classifies exactly two entries as free
full-interface upgrades, two as inhabited component-relative barriers, and five
as unavailable fixed method shapes; locates the Type-M ceiling at full 2-adic
affine integrality with (Nd); constructs, for every finite modulus, an abstract
class-A divergent ray satisfying parity coherence and affine exactness, with
collapse only at the fixed-`C_1` uniform limit; states the read-exemption
boundary only as a classification; carries a `Pi-0-2` preamble; and carries the
five-part evidence package as filed.

**Artifact-completeness finding.** The `Pi-0-2` component is absent. A scan of
the complete digest-authenticated four-file tree found neither a `Pi-0-2` /
`Π^0_2` carrier nor an arithmetical-hierarchy preamble. The only two Greek
`π` hits are the parity symbol in the Ax4/Ax5 construction. Page line 77 instead
disclaims any formal-complexity hardness theorem; a disclaimer is not the
docketed preamble. Because the docket defines one package claim with all parts
included, this missing carrier refutes the package as stated even though the
mathematical parts below survived.

**(b) Audit-checklist verdicts, item by item.**

- **"almost all" quietly upgraded to "all": not triggered.** The ghost is
  explicitly housed in the density-zero exceptional set. The two full-reach
  upgrades use direct countermodels to universal target formulas, not density.
- **induction that presupposes termination: not triggered.** Balanced branching
  is finite cardinality. The ray is a forward recursive infinite construction;
  its invariant below proves every stage without assuming an orbit stops.
- **probabilistic or averaging heuristics presented as proofs: not triggered.**
  All new deductions are semantic logic, finite cardinality, or exact affine
  arithmetic. Ax3 is an imported proved row, not a heuristic.
- **circular use of a statement equivalent to Collatz: not triggered.** L315
  names the G0 component but is not used to prove any kill. The direction law
  proves non-entailment from explicit countermodels and carefully reverses no
  sufficient condition.
- **exceptional sets dropped from density arguments: not triggered.** The
  sparse exceptional ray is the point of L34 and remains explicit.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  not triggered.** The finite-modulus ray lives on fresh abstract points and is
  never asserted to be an integer orbit. Positive-integer realization under
  (Nd) is left as a same-species divergence problem.
- **finite verification (~2^71) cited as more than base-case coverage: not
  triggered.** The driver calls its censuses corroboration and its ray run a
  checked prefix. The universal statements have page proofs.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not applicable.** No convergence claim is used, and the real-relaxation
  row is explicitly only a component-relative insufficiency result.
- **Model-class transport instead of entailment: not triggered.** The mechanism
  is typed by model class, the targets remain disjoint, and the page performs
  the entailment test explicitly:
  `A ∪ {COL} ⊨ Q` iff every `A ∧ ¬Q` model falsifies `COL`.
- **Uniformity over an infinite family asserted from finitely many instances:
  not triggered mathematically.** The proof works for each arbitrary `k`, and
  the Ax2 constant is openly `C_1 = 2^k+1`, not uniform. The finite driver is
  labeled a prefix check.
- **Consequence sentences are claim surfaces: decisive finding.** The package's
  own all-parts sentence includes the missing `Pi-0-2` preamble. The two/five
  census consequences were separately attacked; their table census is correct,
  but their evidence coverage is not, as recorded after (d).
- **Sequence quantifiers carry inventory bounds in the claim text: not
  triggered.** The nine-entry inventory is explicit; `every companion` ranges
  over `M ⊨ A ∧ ¬Q`; the finite driver states its modulus, offset, depth, and
  census bounds; constants depend on `k` where required.
- **Reproducibility notes are claims: author rerun survived, package carrier
  census failed.** The full author command printed the same eleven lines and
  final PASS as the reference transcript. Conversely, the exact frozen-tree
  inventory disproves the claimed presence of the preamble.
- **Verdict words spelled in full: satisfied in the frozen record and here.**
- **Certified-bracket functions fail loudly: not applicable.** No certified
  bracket routine is used. The finite `T_{-1}` census completed at the stated
  bound and is not promoted to an infinite theorem.
- **A harness leg with no failing input is decoration: no whole author leg is
  decoration, but one clause is unwatched.** Row removal/tier drift, a ghost
  recurrence mutation, a broken cycle/threshold, a false valuation, an
  unbalanced injective image, and a half-modulus ray jump respectively make the
  five logical legs fail. The exact Type-C census has no such input in the
  driver; that distinct pointed-discipline defect is recorded below.

**(c) Three weakest steps re-derived.**

1. **Direction law and the exact census.** For any structure `M`,
   `M ⊨ A ∧ COL ⇒ M ⊨ Q` is pointwise equivalent by contraposition to
   `M ⊨ A ∧ ¬Q ⇒ M ⊨ ¬COL`; quantifying over all `M` proves the iff. For a
   single recorded companion, falsifying `COL` is sufficient for
   `A ⊬ COL`, but not necessary for global consequencehood: the page's two
   valuations `(COL,Q)=(0,0)` and `(1,0)` demonstrate this. Reading the nine
   table entries against their pinned row statements gives
   `M={L34,L16}`, `R={L5,L118}`, and
   `C={L26/L27,L38/L62,L167,L175,L19}`: exactly two, two, and five. L5's real
   solutions and L118's cylinder arithmetic progressions make the two R-domains
   inhabited.
2. **Balanced branching and the Type-M ceiling.** Under (Nd), the domain of odd
   residues modulo `2^(j+1)` and the codomain modulo `2^j` both contain `2^j`
   elements. Injection is therefore bijection, and exactly `2^(j-1)` images are
   odd. Dropping (Nd) at `j=2`, `b(1)=3,b(3)=1` gives image list
   `[3,1,1,3]`; for `n=4a+1` the image is `6a+3>n`, and for `n=4a+3` it is
   `6a+5>n`, while every all-ones cylinder has density `1/2` rather than
   `2^{-r}`. Thus divergence is cheap only after an order-N Ax3 violation.
   Keeping (Nd), an infinite all-odd certificate cannot be finite-congruential;
   L35's proved aperiodicity theorem supplies the stated arithmetic ceiling.
3. **Finite-modulus ray and discontinuity.** Fix `k≥1`. Define
   `b_0=1`, `b_{i+1}=ceil(3b_i/2)`, `ε_i=b_i mod 2`, and
   `d_i=2^(k+1)b_i-1`. Then
   `2b_{i+1}=3b_i+ε_i`, hence exactly

   `d_{i+1}=(3d_i+1)/2+2^k ε_i`.

   Every `d_i` is `-1 mod 2^(k+1)`, so parity coherence holds; the perturbation
   is divisible by `2^k`; `b_i` and `d_i` increase; and
   `|d_{i+1}-3d_i/2|=1/2+2^k ε_i < 2^k+1`. The ray is logarithmically sparse,
   so the L34 Ax1/Ax3 count argument applies with enlarged constants. This proves
   every modulus, including `k=1`, without the page's k-step feedback. For fixed
   `C_1`, exactness at unbounded `k` makes the integer branch error divisible by
   arbitrarily large powers of two while bounded by `C_1+1/2`, hence zero. Since
   `ε_0=1`, the finite-`k` witnesses require drift of scale `2^k`; the recorded
   collapse scale is therefore real and discontinuous.

**(d) Strongest attacks.** The strongest successful attack was the complete-tree
carrier census: it found no `Pi-0-2` preamble, authenticated both load-bearing
file digests, and has a negative control that exits nonzero after injecting a
carrier. The strongest unsuccessful mathematical attack targeted the ray's
look-ahead induction and the untested `k=1` boundary. It failed because the
scaling invariant in (c)(3) gives an explicit all-`k` construction and the
preserved exact harness verified 4,096 steps for every `k=1..32`. A separate
attempt to overcount Type-C entries also failed: direct row-by-row classification
returns exactly five.

**Pointed-discipline finding on evidence coverage (not a checklist line
item).** The verify checklist points this issue to
`wiki/nodes/node_authoring.md`'s evidence-tests-its-own-clauses rule. A
wrap-aware scratch mutation changed the page's theorem sentence from exactly
five Type-C entries to false exactly six, left the table and driver untouched,
and reran `main.py` at the full filed bounds. Every normal line and the final
PASS remained unchanged. `main.py` contains no `Type-C`, `Type-R`, exact-two,
or exact-five assertion. Thus both exact census clauses are unwatched by the
filed evidence leg. This is an evidence-compliance defect even though the
manual census itself is correct.

**(e) Dependency check against the live parent ledger.** The filing-time read
finds the portfolio inputs L5, L16, L19, L26, L27, L38, L62, L118, L167, and
L34 proved at tier 1 and L175 proved at tier 2, none stale. The Type-M and
class-A definitions/results L31--L35 are proved at tier 1, none stale. The
backward-package descriptive rows L49 and L96--L101, the sign/exemplar inputs
L146, L328, and L580, and the L315 component dictionary are respectively live
at tier 1 (L315 tier 2), none stale. No proof step consumes L600 or L601.

L568 is live at tier 0. On the page's explicit reading it is only the
identification target for the `conditional_routes_market` row and its recorded
condition; no BARRIER theorem depends on its asserted obstruction. Under that
reading, (e) passes. **Dual reading:** if §5(7)'s wrong-direction/wrong-object
obstruction is treated as a substantive premise rather than condition-setting
identification, (e) fails outright because L568 remains tier 0. This lot does
not cite STEPCL, so no batch-internal dependency exists.

## Lot A — disjoint reproduction leg

The preserved harness is under
`.fractal/main.collatz.research.verify_cycle2/memory/harness/`.

The author's ray route selects `ε_i` by directly advancing `F^k` from the next
size; its other legs use direct forward orbit/cycle enumeration and offset
products. The first-cycle record says it rechecked finite-modulus survival and
fixed-`C_1` collapse, but the commissioned pin carries no preserved first-cycle
harness. My route first constructs the single normalized recurrence
`b_{i+1}=ceil(3b_i/2)` and then transports it simultaneously to every modulus
through `d_i^(k)=2^(k+1)b_i-1`. A bug in forward look-ahead, parity propagation,
or a per-modulus control choice cannot occur in this primitive; conversely, a
scaling/coefficient error would not be shared by the author's direct `F^k`
simulation. This is structural, not merely code-level, disjointness.

Rerun, in the local stdlib-only Python 3.13.12 venv, with exact integers and no
floats:

```sh
.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_scaling \
  --steps 4096 --max-k 32
```

The printed artifact reports PASS for all `k=1..32`, 4,096 steps each, the
cross-modulus control prefix `10110001101001101010011010010100`, and successful
negative controls for a flipped control bit and a half-modulus jump. Those are
the inputs that make this leg fail.

The decisive artifact leg is rerun after extracting the pin to the named
scratch root:

```sh
.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_docket_presence \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin
```

It authenticates the exact inventory and two digests before reporting the
missing carrier. A repaired artifact containing the preamble makes it fail. The
evidence-coverage mutation is separately reproducible with
`lot_a_coverage_mutation` at `--ghost-steps 2000 --census-n 1000000`, as
documented in `memory/harness/README.md`; it is an adversarial mutation audit,
not the disjoint mathematical leg.

## Lot A — verdicts

- Typed nine-entry portfolio, targets kept distinct: **refutation-failed**.
- Universal direction law and one-companion asymmetry: **refutation-failed**.
- Exactly two M, two inhabited R, and five C entries: mathematically
  **refutation-failed**; evidence coverage of the exact census is defective.
- Type-M balanced-branching ceiling and (Nd)-drop example:
  **refutation-failed**.
- Every-finite-modulus ray and fixed-`C_1` discontinuity:
  **refutation-failed**.
- Read-exemption boundary at classification grade: **refutation-failed**.
- Docketed `Pi-0-2` preamble: **refuted-as-stated** — absent from the frozen
  package.
- **Candidate package verdict: refuted-as-stated.** One missing filed part is
  fatal to the one-claim all-parts package; the independent evidence-coverage
  defect reinforces but is not needed for this verdict.

## Lot B claim STEPCL — (a)–(e)

Pending — next iteration. Lot B's frozen page and evidence were not read, no
part (a)--(e) judgment was attempted, and no verdict is filed here.

## Lot B — disjoint reproduction leg

Pending — next iteration. No Lot B harness exists yet.

## Lot B — verdicts

Pending — next iteration. No candidate verdict has been issued.

## Attacks that failed

- The direction-law quantifier-order attack failed: the universal statement is
  exactly contraposition, while the page explicitly rejects the invalid
  some-companion converse.
- The typed-target identification attack failed: the page uses a disjoint union
  of nine target-specific interfaces and does not infer a common target.
- The exact-two/exact-five overcount attack failed mathematically: the nine
  entries census to `2 M + 2 R + 5 C`. It succeeded only as an evidence-coverage
  mutation, not as a counterexample to the census.
- The balanced-branching counterexample search failed by cardinality: (Nd) is a
  bijection between equal finite sets and therefore forces exact half parity.
- The ray parity/look-ahead attack, including the omitted author-code boundary
  `k=1`, failed under the independent scaling invariant and exact 4,096-step
  cross-modulus run.
- The fixed-constant continuity attack failed: the first control is one, so
  finite-modulus drift genuinely costs order `2^k`, while unbounded exactness at
  fixed drift forces zero error.

## Verdict summary

- **Lot A / BARRIER:** candidate verdict **refuted-as-stated**, because the
  exact one-claim docket includes a `Pi-0-2` preamble absent from every frozen
  Lot A file. The mathematical mechanism, direction law, censuses, Type-M
  ceiling, ray, collapse, and classification otherwise survived; the evidence
  driver also leaves the exact census clauses unwatched.
- **Lot B / STEPCL:** pending — next iteration; untouched in this pass.
