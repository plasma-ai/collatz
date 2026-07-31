# Verify report — corner pool 7 (six-lot docket)

## Header — vehicle, freeze, paths

- Verify vehicle: `main.collatz.g0.verify_corner_pool7`.
- Branch: `main.collatz.g0.verify_corner_pool7`.
- Frozen artifact: commit
  `95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d` from
  `main.collatz.g0`.
- Extraction: committed bytes were materialized by
  `.fractal/main.collatz.g0.verify_corner_pool7/harness/extract.sh` under
  `.fractal/main.collatz.g0.verify_corner_pool7/tmp/frozen/`. The extractor
  first resolves the commit, uses `git archive`, writes `.frozen-pin`, and
  prints the resolved pin and destination.
- Frozen claim/proof/code paths read for lot 1:

  - `math/g0_cycles/L619_corner_prefix_budget_exclusion/_index.md`
  - `math/g0_cycles/L619_corner_prefix_budget_exclusion/_proof.md`
  - `math/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/_index.md`
  - `math/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/main.py`
  - `math/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/output/result.json`

  The committed JSON was read only as a reproducibility comparator; it carried
  no evidentiary weight.
- Frozen page/code paths read for lot 2:

  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/block_compression.md`
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index.md`
    (third-amendment context only)
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/`
    (the `_index.md` and all eight Python engines)
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index.md`
    (context for the in-scope congruence engine only)

  No demand-set, HR, or pool-4 report page was opened.
- Frozen page/code paths read for lot 3:

  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/signed_residual_carry.md`
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/signed_residual_carry/_index.md`
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/signed_residual_carry/independent_recheck.py`
  - `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index.md`
    (the signed-residual summary and consequence sentence only)

  No demand-set, HR, or pool-4 report page was opened.
- Frozen page/code paths read for lot 4:

  - `math/g0_cycles/L372_area1_shell/_index.md` (dependency inventory only)
  - `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/demand_set.md`
  - `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/_index.md`
    (the demand-set summary only)
  - `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/_index.md`
    and `evidence/depth_free/_index.md` (the demand-set descriptions and
    control contract)
  - `evidence/depth_free/demand_set_check.py`,
    `independent_audit.py`, `demand_set_output.json`,
    `cond3_scope.py`, and `cp_witness_periods.py`
  - `selector_l328_obstruction.md` (only the attributed
    \(j^*(10)=950\) sentence)

  The committed JSON was used only as a reproducibility comparator and
  verifier input; fresh execution supplied the evidence. No
  `hr_geometric_gap` page or engine and no pool-4 report page was opened.
- Frozen page/code paths read for lot 5:

  - `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/hr_geometric_gap.md`
  - the same door's `selector_theorem.md`, `demand_set.md`, and `_index.md`,
    solely for definitions and cross-reading;
  - the complete frozen `evidence/` subtree, with the four advertised
    engines `depth_free/hr_geometric_gap.py`, `norm_bound_check.py`,
    `cp_witness_periods.py`, and `cond3_scope.py`, their committed JSON/log
    payloads, and canonical `depth_free/main.py`.

  The four JSON files were reproducibility comparators only. Fresh execution,
  independent exact implementations, and disposable mutations supplied the
  evidence. The pool-4 report and every lot-6 re-scope surface remained
  unopened.
- Frozen page/code paths read for lot 6:

  - `.fractal/main.collatz.g0.verify_corner_pool4/report/report.md`, solely as
    the line-anchored license being compared;
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_index.md`,
    `evidence/_index.md`, and `evidence/main.py`;
  - `math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index.md`;
  - `math/g0_cycles/L574_corner_unit_interval_certificate/_index.md`,
    `_proof.md`, `evidence/util/theorem_g.py`, and
    `evidence/verify/report.md`;
  - `math/g0_cycles/L618_depth_m_collapse_identity/_proof.md`;
  - `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung.md`
    and its `evidence/mixed_rung/` programs
    `per_site_certificate.py`, `census.py`, `independent_audit.py`, and
    `kill_tests.py`.

  The narrow parent-to-pin diff was also computed from archived bytes at
  `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf` and the mission pin. It was
  used only to delimit the re-scope wave; neither working tree was read as
  artifact evidence.
- Frozen governing pages read for method only:
  `wiki/anatomy.md`, `helm/orders.md`, `wiki/nodes/verify.md`,
  `wiki/nodes/node_types.md`, `wiki/nodes/node_authoring.md`,
  `wiki/nodes/steps.md`, `helm/chart.md`, and
  `wiki/approach_vetting.md`.
- The only live substantive read was the charter-authorized dependency query
  `git show main.collatz.g0:math/lemmas.md`.

## Independence

1. **Committed-clean / no merge.** At PREPARE, and again before the lot read,
   `git status --porcelain=v1 --untracked-files=no` printed nothing. The only
   untracked surface was this node's own seed. There was no `MERGE_HEAD`, and
   `git log --merges main.collatz.g0..HEAD` printed no branch merge commit.
   The next PREPARE, before lot 2, again printed a committed-clean tree, no
   `MERGE_HEAD`, and no branch merge commit. Lot 3's PREPARE repeated all
   three checks with the same result. Lot 4's PREPARE and final EXECUTE
   isolation sweep again printed an empty tracked-status interval, no
   `MERGE_HEAD`, and no branch merge commit.
2. **Merge-base.** The first-iteration baseline and the re-read merge-base were
   both `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`. Lot 2's PREPARE re-read the
   same hash after this node's own lot-1 commit; the cause was outward work
   only and the base remained unmoved. Lot 3's PREPARE again read the same
   hash. Lot 4's final sweep again printed the same merge-base.
3. **Pin resolution.** The mission pin
   `95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d` resolved as a commit whose sole
   parent is the merge-base above. The older profile pin
   `f5846e4a723a0204af3de740b1ea7deb75f726ec` also resolved and is an ancestor
   of the mission pin; no artifact was extracted from the older pin.
4. **Archive-only artifact read.** The full frozen tree was obtained by
   `git archive 95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d`; no lot content was
   read from a working tree.
5. **Subscriptions.** PREPARE printed an empty subscription table. The first
   PLAN recorded the mandatory state as empty, and EXECUTE re-ran
   `fractal radio subs --json`, which printed `[]`. Nothing was unsubscribed
   because no row existed. Lot 2's PREPARE and EXECUTE again printed an empty
   table. Lot 3's PREPARE and EXECUTE again printed `[]`. Lot 4's PREPARE,
   opening EXECUTE check, and final sweep all printed `[]`. No subscription
   was added.
6. **Inbox.** PREPARE and PLAN recorded zero arrivals. EXECUTE's passive
   `fractal radio messages --json` listing printed `[]` and
   `0 unread (0 total)`. Lots 2 and 3 repeated the same passive result. Lot 4's
   opening and final passive listings again printed `0 unread (0 total)` and
   `[]`. Arrival UUID log: none. No inbox message was opened, replied to, or
   acted on.
7. **No integration.** No merge, pull, fetch, push, or checkout of another
   branch occurred. Parent movement was observed only through the sanctioned
   read-only ledger query.
8. **Anchoring control.** The pool-4 first-cycle report was not read during
   lots 1–5. Lot 6 then required that report as the frozen license under
   judgment; it was read only from the mission-pin archive and only after the
   earlier lots had been filed. No author plan, author memory, or sibling
   narrative other than that expressly docketed report informed a verdict.
9. **Current-stamp predecessor.** EXECUTE found a `77.4` record and partial
   lot-4 harness left by a dead predecessor. Its record stamp and file
   inventory were inspected only to identify the collision, then the whole
   surface was moved intact under
   `tmp/execute/prev/predecessor_77_4_20260731T040430Z/`. No source file,
   result, or classification was copied. The frozen tree was re-extracted,
   the harness was recreated from blank paths, and every mathematical,
   mutation, author-control, and dependency result was rerun before use.
10. **Lot-5 isolation continuation.** The opening passive inbox/feed listings
    again printed no arrivals, and `fractal radio subs --json` again printed
    `[]`. The merge-base remained
    `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`; no merge commit or
    `MERGE_HEAD` appeared. The prior `77.4` execute surface was archived
    intact under `tmp/execute/prev/77.4_before_77.5/`, then every lot-5 result
    was recreated. A 17-input archive comparison printed byte matches, and a
    later full-evidence extraction matched `depth_free/main.py` against its
    direct frozen-object hash. No subscription was added and no message was
    opened.
11. **Lot-5 final sweep and corpus fingerprint.** The closing passive
    inbox/feed listings again printed zero arrivals and the subscription table
    again printed `[]`. Parent tip remained
    `1a6475f4f402b8044b5a38bc4a40260f64daa56f`, the merge-base remained
    `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`, `MERGE_HEAD` was absent, and
    the branch interval contained zero merge commits. Direct frozen-object
    comparisons matched all 17 scoped page/engine/payload/log files after the
    last run. Hashing every tracked diff and untracked byte outside
    `.fractal/**` produced the empty-input hash
    `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`; the corpus surface is
    untouched.
12. **Lot-6 isolation continuation and final sweep.** Its opening and closing
    passive inbox listings each printed `0 unread (0 total)` and `[]`; its
    subscription queries printed `[]`. Nothing was opened and no subscription
    was added. The merge-base remained
    `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`, with no `MERGE_HEAD` and no
    branch merge commit. The prior execute surface was archived intact under
    `tmp/execute/prev/77.5_before_77.6/`; all lot-6 comparisons, author runs,
    mutations, audit legs, and controls were recreated. The sole live
    substantive read was
    `git show main.collatz.g0:math/lemmas.md`, at parent tip
    `1a6475f4f402b8044b5a38bc4a40260f64daa56f`; its saved bytes have SHA-256
    `322cb92fb07db62851c9132e2c8a29c27411502f78cd47e99b14ad2bdd72f66b`.
    No merge, pull, fetch, push, cross-branch checkout, or upstream working-tree
    read occurred. The closing corpus diff and untracked-file query printed no
    path outside this node, the pin marker still matched the mission commit,
    and no launched evidence or harness process remained.

## Lot 1 — L619 corner-prefix budget exclusion (second cycle)

### (a) Claim restated

Fix the named corner cell

\[
(K,A)=(205632218873398596256,\;325919355854421968365),
\qquad
\Delta=2^A-3^K>0,
\]

put \(T_c=3^K/\Delta\) (the subscript distinguishes the cell threshold from
the shortcut map), \(t_0=\lfloor T_c\rfloor\), and
\(D=X^*-t_0\), with the constants on the frozen card. For a shortcut parity
prefix of length \(k\), let \(f_i\) count earlier odd steps, \(f=f_k\), and

\[
B_k=\sum_{\substack{i<k\\x_i\ {\rm even}}}\frac{2^i}{3^{f_i}}
    =\frac b{3^f}.
\]

The minted assertion has two clauses.

1. If an integer \(x\in(T_c,X^*]\) closes after \(A\) shortcut steps with
   exactly \(K\) odd steps, then for every \(2\le k\le122\),

   \[
   B_k\le \frac{x}{T_c}-1+
       2^{k-f}\left(\frac23\right)^K
       <\frac{D+1}{t_0}.
   \]

   Thus a prefix class satisfying
   \(b\,t_0>(D+1)3^f\) contains no such cycle element in the named window.
   This is an element statement, not merely a minimum statement: rotation of a
   cycle still supplies the same closure and odd-count hypotheses. No
   exclusion outside the window, at another cell, or for \(k>122\) is asserted.
2. A least element \(x>1\) of a nontrivial positive shortcut cycle is
   \(3\bmod4\). Hence enumerating candidate minima in that residue class loses
   no cycle minimum.

The proof dossier's L588-dependent coefficient branch and its landing-time fact
are expressly fenced out of these minted clauses.

### (b) Item-by-item audit verdict

| Canonical mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Not present.** The universal quantifier is proved from an exact closure identity and a fixed-count tail minimization, not density data. |
| Induction presupposing termination | **Not applicable.** No induction over orbit termination occurs. Closure is a hypothesis on the object being excluded. |
| Probabilistic/averaging heuristic as proof | **Not present.** The proof uses exact rational inequalities. The verifier's samples are counterexample probes only. |
| Circular use of a Collatz-equivalent statement | **Not present.** The argument assumes a hypothetical cell closure to derive a necessary prefix bound; it does not assume global cycle exclusion. |
| Exceptional sets dropped from density arguments | **Not applicable.** There is no density argument. The window, cell, closure, and \(k\)-inventory are explicit. |
| 2-adic conjugacy misuse | **Not applicable.** No 2-adic conjugacy transports an integer conclusion. |
| Finite verification used beyond base coverage | **Not used in the proof.** The card distinguishes the universal adjacent-swap proof from finite evidence and fences the separate \(k\le25\) computational envelope. |
| Relaxed/averaged convergence substituted for the orbit | **Not applicable.** Actual parity prefixes of an assumed exact closure are used. |

| Named pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable.** No theory-extension classification occurs. |
| Infinite-family uniformity inferred from finite instances | **Not present in the mathematical proof.** Uniformity in \(k\le122\) follows from \(2^{k-f}\le2^{122}\). The finite harness is labelled as an attack, not the proof. |
| Consequence sentences are claim surfaces | **Attacked separately.** The class predicate is exactly equivalent to comparing \(B_k\) with \((D+1)/t_0\); the all-elements strengthening uses closure after rotation and not minimality; the equality case is conservatively left unpruned although the strict necessary inequality also rules equality out; the mod-4 minimum consequence is a two-step descent. No mathematical counterexample was found. |
| Sequence quantifiers carry inventory bounds | **Present.** The statement fixes the cell, window, actual closure inventory, and \(2\le k\le122\). Actual closure ensures the residual odd/even counts are nonnegative. |
| Reproducibility notes are claims | **Author output reproduced, but an evidence-surface defect was found.** The frozen command printed all 16 PASS rows and regenerated byte-identical JSON. However, its advertised landing-time row is non-discriminating, as detailed below. |
| Verdict words spelled in full | **Observed in this report.** |
| Certified-bracket functions fail loudly | **Not applicable.** No capped bracket routine is used by this claim driver. |
| Harness leg with no failing input is decoration | **Found at frozen `evidence/main.py` lines 145–156.** `last_odd` is defined as the maximum odd index below \(k\); searching for an odd index strictly after that maximum and below \(k\) is identically false. The preserved probe found zero firing inputs across all 393,233 eligible word-prefix pairs through length 14. |

The neighbouring dedupe-before-testing discipline is not applicable because no
orbit statistic or significance test occurs. Under the evidence-tests-its-own-
clauses discipline, the minted budget clause has discriminating independent
legs and planted controls; the mod-4 clause is covered by the author's
discriminating row (f), exercised through the rerun, by the independent
re-derivation in (c)(3), and by a planted mutation of its residue conjunct
from zero to two modulo four that makes the author driver fail. The
non-discriminating landing row belongs only
to fenced Part II; that fact narrows the defect but does not make the advertised
check non-decorative.

### (c) Weakest steps re-derived

1. **Closure budget.** Set
   \(Y_i=2^i(x_i+1)/3^{f_i}\). At an odd step,
   \(x_{i+1}+1=3(x_i+1)/2\), so \(Y_{i+1}=Y_i\). At an even step,
   \(Y_{i+1}-Y_i=2^i/3^{f_i}\). Telescoping gives

   \[
   \frac{2^k(x_k+1)}{3^f}=x+1+B_k.
   \]

   With \(x_A=x\) and \(f_A=K\),
   \(B_A=(x+1)(2^A/3^K-1)=(x+1)\Delta/3^K=(x+1)/T_c\).
   Oddness or minimality of the starting element is not used.

2. **Exact tail minimum.** Suppose a tail contains an adjacent even step and
   then an odd step. If \(q\) odd steps precede the pair, the even
   contribution is \(2^i/3^q\). Swapping to odd-even changes it to
   \(2^{i+1}/3^{q+1}=(2/3)2^i/3^q\), while all later contributions are
   unchanged because the pair exits with the same time and odd inventory.
   Repeated swaps put all \(K-f\) remaining odds first. The remaining evens
   occupy indices \(k+K-f,\ldots,A-1\), hence

   \[
   R_{\min}=\frac{2^A-2^{k+K-f}}{3^K}.
   \]

   Therefore

   \[
   B_k\le B_A-R_{\min}
       =\frac{x}{T_c}-1+2^{k-f}\left(\frac23\right)^K.
   \]

3. **Strict cap and consequences.** Since \(A\) is odd,
   \(\Delta\equiv2\pmod3\). Since \(A\ge3\) and \(K\) is even,
   \(\Delta\equiv7\pmod8\). Positivity gives \(\Delta>1\), while
   \(\gcd(\Delta,3)=1\); thus \(\Delta\nmid3^K\), \(T_c\) is not an integer,
   and \(T_c>t_0\). Hence \(x/T_c-1<D/t_0\). Also

   \[
   2^{k-f}(2/3)^K
   <2^{122-\lfloor K/3\rfloor}
   \le2^{-75}<2^{-74}<1/t_0.
   \]

   Adding yields the strict cap. Multiplying positive denominators gives the
   exact integer predicate. Starting at any cycle element retains closure, so
   the same contradiction applies without minimum status. Separately, an even
   minimum is impossible, and for odd \(x\equiv1\pmod4\), \(x>1\),
   \(T^2(x)=(3x+1)/4<x\); therefore a nontrivial minimum is \(3\bmod4\).

### (d) Strongest attack and outcome

The strongest mathematical attack enumerated every fixed-count tail ordering
in 1,386 fibres (42,987 orderings) through residual length 10 using
combination-position generation, not the author's integer-encoded full-word
loop. Every fibre had the claimed unique odds-first minimum. A second exact
attack recomputed 70,777 cyclic rotations through length 12 and explicitly
exercised the nonminimum even element \(2\) of the trivial shortcut cycle.
A third attacked the strict class predicate on 189 integer pairs immediately
around exact boundaries and 4,096 fresh recurrence states. These attacks failed
to refute the mathematical clauses because the swap strictly decreases the
only affected carry, cycle rotation preserves the closure inventory, and the
predicate is an exact cross-multiplication.

The source-gating attack did succeed on the pinned reproducibility surface.
At frozen `evidence/main.py:147`, `last_odd` is set to
\(\max\{i<k:w_i=1\}\); lines 148–149 then increment `bad_landing` only if
some \(i\) satisfies `last_odd < i < k` and \(w_i=1\). Such an \(i\) is
impossible by the definition of the maximum. Consequently the PASS row at
lines 155–156 survives every binary-word input whether or not an independently
computed landing-time implementation is correct. This is the exact witness to
the evidence-surface refutation.

### (e) Dependency check

The minted proof consumes the following external rows. The live ledger was read
from `main.collatz.g0` at verdict filing; the exact filing tip is recorded in
the final row below.

| Row | Use | Live status |
| --- | --- | --- |
| L2 | Exact cycle traversal / positive closure inventory; minimum context | proved, tier 2, no stale mark |
| L230 | Named \(X^*\) closing-price constant | proved, tier 1, no stale mark |
| L370 | Certified corner floor \(t_0\) and cell/window constants | proved, tier 1, no stale mark |
| L371 | \(T_c=3^K/\Delta\) and the cell transfer identity | proved, tier 1, no stale mark |

L588 is open, but it is consumed only in proof Part II, explicitly fenced out
of L619's minted statement. Under both readings—L588 unavailable, or its
framed statement later accepted—the verdict on clauses (i)–(ii) and the
evidence-gating witness above are unchanged.

Parent ledger filing tip:
`019f03137a4d3ed1b31b8a8a7550edd2dd9689b9`.

### Audit checklist

All canonical and named modes are itemized in part (b). No checklist item was
silently omitted. The one positive finding is the non-discriminating frozen
landing-time row; no mathematical counterexample, missing hypothesis,
inventory leak, or dependency failure was found.

### Harness and legs

Preserved paths:

- `.fractal/main.collatz.g0.verify_corner_pool7/harness/extract.sh`
- `.fractal/main.collatz.g0.verify_corner_pool7/harness/lot1_l619/run.sh`
- `.fractal/main.collatz.g0.verify_corner_pool7/harness/lot1_l619/audit.py`
- `.fractal/main.collatz.g0.verify_corner_pool7/harness/lot1_l619/requirements.lock`

Re-run:

```sh
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot1_l619/run.sh
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot1_l619/run.sh --controls
```

The adjudicating run explicitly bounds the independent searches at
`tail_max=10`, `closure_max=12`, `samples=4096`, and
`word_gate_max=14`. It uses Python integers and `fractions.Fraction` only; no
floating-point decision path exists. The default run prints the author 16/16
rerun, byte comparison, four independent attack-leg rows plus the
`scope_inventory` fence-documentation row (its only failing input is its own
mutated probe), the evidence-surface finding, disjointness statement, and
summary.

**Structural disjointness.** The author's tail route enumerates every complete
binary word as an integer and examines all of its prefixes. The verifier fixes
\((k,f,r,e)\), generates the positions of the \(r\) odd symbols by
`itertools.combinations`, directly minimizes the exact rational tail within
that fibre, and compares its unique minimizer with the closed form. These
routes do not share word decoding, prefix accumulation, or enumeration
direction.

**Planted controls.** The control run catches all eight planted failures:
author constant \(K\mapsto K+1\); the author mod-4 residue conjunct changed
from zero to two; odds-first tail order replaced by evens-first; flipped
\(K\)-parity; deletion of nonminimum cycle rotations; predicate
constant \(D+1\mapsto D\) with witness
\((b,f)=(4732072587778593411131,46)\); admission of \(k=123\); and a false
externally supplied last-odd index. The control harness exits zero only after
all expected failures fire.

### Verdict

**refuted-as-stated.**

The exact refutation is narrow: the pinned artifact advertises 16 checking
rows, but its landing-time row has no failing binary-word input and is
decoration under the mandatory audit checklist. The mathematical budget
theorem and mod-4 clause survived the independent attacks; this verdict does
not exhibit a counterexample to either clause.

**Repair shape.** Remove the landing-time row and its coverage claim from
L619's evidence driver, leaving the definition-level observation in fenced
proof Part II; or replace it with an independently computed Syracuse landing
index whose expected value is supplied separately and whose planted wrong
index makes the check fail. Do not change the minted budget statement. Re-run
the author evidence and this second-cycle audit after that evidence-only
repair.

## Lot 2 — block_compression (cover-pricing walling brick)

### (a) Claim restated

The page makes four mathematical assertions and one judgmental identification
about the corner-cell \(m=92\) block language.

1. For a block word
   \(1^{k_1}0^{e_1}\cdots1^{k_m}0^{e_m}\), its terminal carry is

   \[
   H_0=B_A=
   3\sum_{j=1}^m\frac{2^{P_j}}{3^{I_j}}
     \left(1-\left(\frac23\right)^{k_j}\right)
   +\frac{2^A-3^K}{3^K},
   \]

   where \(P_j\) and \(I_j\) are the preceding total-length and odd-count
   indices. This is Lemma A, including its all-depth block-boundary ceiling.
2. If the permitted lattice has spacing \(4\delta\), every lattice-free
   interval meets at most two \(4\delta\)-cells. Therefore a certificate whose
   leaves cover the residual language and close only by lattice-disjointness
   needs at least \(\lceil N_{\rm occ}/2\rceil\) interval *pieces*, even when a
   leaf is a finite union. This is Lemma C.
3. For the four block maps
   \(f_{k,e}(x)=3(1-(2/3)^k)+(2^{k+e}/3^k)x\),
   \((k,e)\in\{5,6\}\times\{1,2\}\), the infinite IFS attractor is asserted to
   be
   \(I=[1995/601,633/115]\). The page then identifies the actual finite
   91-knob corner family with that interval closure, asserts depth-91 error
   \(r_{\max}^{91}|I|=2^{-83.03}\), and concludes
   \(N_{\rm occ}\ge1200537821090292886602>2^{70.02}\), with a
   depth-20-compliant floor above \(2^{68.09}\). Together with Lemma C this is
   the mode-5a cover-pricing wall.
4. The ascending-comb theorem is invoked to put every such corner member in
   the held min-rotation class: each of its first 91 blocks has multiplicative
   drift \(>1\), block starts strictly ascend, and the absorbing block returns
   to the initial minimum.
5. For the parity-cylinder horn, the exact census
   \(P(n)=\#\{w:|w|=n,\ B_n(w)\le(X^*+1)/T\}\) is asserted to be a lower
   bound on the required cylinder leaves; the page quotes
   \(P(16)=2835\), \(P(24)=282764\), \(P(32)=34028047\), extrapolates to the
   working depth, and labels the identification with the L619 sweep as prose
   judgment. The complete-bar sentence nevertheless concludes that neither
   closure mode can lower the finishing price.

### (b) Item-by-item audit verdict

| Canonical mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Not present.** The analogue and sampled rows are labelled computational evidence; they are not used as the proof of the exact IFS cover. |
| Induction presupposes termination | **Not applicable.** No orbit-termination induction occurs. |
| Probabilistic/averaging heuristic presented as proof | **Partly avoided, then overrun by a consequence sentence.** The \(P(73)\) estimate is expressly extrapolated and the 5b identification is expressly prose judgment. But the final “either closure mode” sentence treats the still-open 5b horn as closed. |
| Circular use of a Collatz-equivalent statement | **Not present.** The interval-cover calculation is finite combinatorics and does not assume L526. |
| Exceptional sets dropped from density arguments | **Found in the finite/infinite transfer.** The infinite attractor cover is exact, but the actual corner set has only \(4^{91}\) members. Its absorbing tail is outside \(I\), so it is not the page's claimed depth-91 truncation inside an \(I\)-cylinder. |
| 2-adic conjugacy misuse | **Not present.** L118(A) is used only for parity cylinders/classes modulo \(2^n\). |
| Finite verification cited beyond base coverage | **Found on the evidence surface, not needed by the repaired theorem.** The membership source says its depth-4 exhaustive leg covers 65,536 members, while its loop and output cover \(4^4=256\). Random coverage of 4,096 depth-91 words is not exhaustive; the universal theorem survives instead by its symbolic strict-growth proof. |
| Relaxed/averaged system substituted for the actual object | **Found.** Frozen page lines 128–145 substitute the infinite IFS attractor for the finite \(m=92\) family and use the attractor diameter as a tail bound although the actual absorbing tail does not lie in the attractor. |

| Named pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable.** No extension is classified by models. |
| Infinite-family uniformity from finitely many instances | **The theorem survives, the machine-coverage prose does not.** Strict growth of each alphabet letter proves the membership hypotheses uniformly; the claimed per-member machine check is only finite/random and its depth-4 count is misstated. |
| Consequence sentences are claim surfaces | **Refuted in three places.** The literal finite-closure and \(r_{\max}^{91}|I|\) sentences are false; the \(P(n)\) leaf floor reverses the only stated subset implication; the complete “either mode” verdict contradicts the immediately following admission that a theorem-grade 5b floor remains open. |
| Sequence quantifiers carry inventory bounds | **Present for the block family.** The finite family has exactly 91 knob positions and one absorbing block. That very bound refutes the claim that its closure is a nondegenerate interval. The \(P(73)\) row is labelled extrapolation rather than uniform theorem. |
| Reproducibility notes are claims | **Refuted narrowly.** All nine author invocations (eight engines, with the corner-family engine run in both modes) re-ran and every quoted row printed, including n=28/30/32 after the declared range widening. But four false-content mutations still exited zero, and the membership source's 65,536 count disagrees with its executable 256-member loop. |
| Verdict words spelled in full | **Observed in this report.** |
| Certified-bracket functions fail loudly | **Not satisfied as an evidence claim.** The committed IFS engines use a cancellation-sensitive 60-digit `Decimal` value for \(T\), not exact arithmetic, and exit only on unrelated structural checks. That approximation is \(48{,}605.299\ldots\) below the certified floor \(t_0\). The independent verifier leg supplies exact-Fraction cover and conservative cell bounds instead. |
| Harness leg with no failing input is decoration | **Found repeatedly.** `ifs_interval.py` accepts a depth error of `2*GAP`; `ifs_depth20.py` accepts removal of all three hardened rows; `full_modulus_congruence.py` exits zero while printing `RESULT FAIL`; and `block_compression.py` accepts doubled census counts while still printing its final PASS. |

The neighbouring dedupe-before-testing rule is not applicable: no significance
test over merged orbits occurs. The evidence-tests-its-own-clauses discipline
fails on the four concrete source mutations just listed. The third amendment's
description of 5b as a *prose judgment* is honest, but its unconditional
mode-5a numerical scale needs the finite-net repair below, and the page's
“candidate proof (floor)” label for 5b does not cure a reversed implication.

### (c) Weakest steps re-derived

1. **Exact IFS cover, then the finite-family correction.** The four maps are

   \[
   \begin{array}{c|cc}
   (k,e)&c&r\\ \hline
   (5,1)&211/81&64/243\\
   (5,2)&211/81&128/243\\
   (6,1)&665/243&128/729\\
   (6,2)&665/243&256/729 .
   \end{array}
   \]

   Their extreme fixed points are exactly \(1995/601\) and \(633/115\).
   Sorting their exact images gives consecutive positive overlap margins

   \[
   \frac{3760288}{16794945},\qquad
   \frac{2558432}{16794945},\qquad
   \frac{1769632}{5598315}.
   \]

   Each image is contained in \(I\) and their union covers \(I\), so the
   *infinite* IFS attractor really is \(I\).

   The actual corner family is different: it chooses 91 maps and then one
   absorbing block, hence has at most \(4^{91}\) residuals and finite closure.
   For any target in \(I\), choose its first 91 IFS symbols and the
   corresponding actual corner word. In \(H\)-coordinates the safe error is

   \[
   \varepsilon<
   \frac13\left(\frac{128}{243}\right)^{91}\frac{633}{115}
   <\frac{2}{t_0+1}<2\delta,
   \]

   by exact rational comparison and \(T<t_0+1\). Thus the finite family is
   less than half a \(4\delta\)-cell from the attractor interval. Counting
   cell midpoints with the same exact floor argument yields the conservative

   \[
   N_{\rm occ}\ge
   \left\lfloor\frac{X^*}{4}
     -\frac{1995}{601}\frac{t_0+1}{12}\right\rfloor-1
   =1200537821090292873155.
   \]

   Its interval-piece floor is
   \(600268910545146436578>2^{64.44}\). Repeating the finite-net argument
   after the fixed \((20,9)\) first block gives
   \(N_{\rm occ}\ge314966467209331221738\), hence
   \(157483233604665610869>2^{67.09}\) interval pieces. Thus the important
   mode-5a *scale* is salvageable, but not by the statement/proof as frozen.

   There is a separate numerical defect in the frozen engines. Reproducing
   their cancellation-sensitive calculation gives
   \(T_{60}-t_0=-48605.2994477\ldots\), impossible for the certified
   \(t_0=\lfloor T\rfloor\), whereas precision 80 gives
   \(T_{80}-t_0=0.4388770\ldots\). Thus the printed precision-60 integer
   counts are not exact bounds; the conservative counts above use only the
   certified inequalities \(t_0<T<t_0+1\).
2. **Union form of Lemma C.** Consecutive permitted lattice points are
   \(4\delta\) apart. A closed interval avoiding all of them has length
   \(<4\delta\), so it meets at most two grid cells. If a leaf contains a
   union of \(u\) intervals, each piece separately has that property and the
   union meets at most \(2u\) occupied cells. Since the leaves cover every
   language point, their total number of pieces is at least
   \(\lceil N_{\rm occ}/2\rceil\). The preserved finite model checks all 132
   half-grid lattice-free intervals and all 31 nonempty occupied subsets of
   five cells, including explicit two-cell witnesses.
3. **Horn-2 direction.** The page proves only
   \(\{\text{actual corner prefixes}\}\subseteq
   \{w:B_n(w)\le (X^*+1)/T\}\). Therefore \(P(n)\) is an upper bound on the
   number of possible actual prefix classes, not a lower bound on classes a
   certificate must close. At \(n=4\), the preserved exact integer census has
   \(P(4)=6\); the one-word hypothetical actual language \(\{1111\}\)
   satisfies the stated necessary premise and needs one cylinder. This
   finite logical model refutes the inference without claiming it is the
   actual Collatz language. An extendability theorem or an equality of
   languages is the missing hypothesis.

### (d) Strongest attack and outcome

The strongest attack did **not** fail. Frozen page lines 128–145 say that the
corner comb family's residual closure is the interval and that every
attractor point is within \(r_{\max}^{91}|I|\) of a depth-91 truncation.
There are two exact witnesses.

- The actual \(m=92\) family has at most \(4^{91}\) points; a finite subset of
  \(\mathbb R\) is closed and cannot equal the nondegenerate interval \(I\).
- Take the target \(633/115\), whose first 91 symbols may all be the
  \((5,2)\) map. The corresponding actual absorbing run has
  \(k_{92}=K-455\), hence
  \(c_{k_{92}}=3(1-(2/3)^{k_{92}})<3<1995/601\). Its exact error is
  \((128/243)^{91}(633/115-c_{k_{92}})\), strictly *greater* than the claimed
  \((128/243)^{91}(633/115-1995/601)\).

The independent exact cover itself resisted attack, as did Lemma A, Lemma C,
and the min-rotation theorem. The membership attack used 88,660 carry
numerators across all rotations of 1,364 fresh comb words, rather than the
author's stepwise rational-orbit simulation, and correctly detected periodic
ties outside the strict-growth hypotheses.

### (e) Dependency check

The sole live read was `git show main.collatz.g0:math/lemmas.md` at parent tip
`019f03137a4d3ed1b31b8a8a7550edd2dd9689b9`.

- L118, L229, L230, L370, and L371 were `proved`, tier 1, with no stale mark.
  L118(A) supplies only the cylinder/residue-class bijection; the corner
  constants may be read through the other four rows.
- L526 was open and is the identification target, not a premise.
- L573, L574, and L575 were `proved`, tier 0. The page expressly says their
  predicates are optional and not held, so they are not credited as premises.
- L619 was `proved`, tier 0 in the live ledger and is batch-internal here.
  Under the narrow reading, its name identifies an “inequality shape” only:
  Lemma A plus monotonicity directly gives \(B_i\le B_A=H_0\), so L619 is not a
  premise. Under a literal consumption reading, (e) fails because lot 1 was
  refuted-as-stated in this same report and therefore cannot satisfy the
  batch-internal citation rule. Both readings are filed; neither rescues the
  mathematical defects above.

### Harness and legs

Preserved paths:

- `.fractal/main.collatz.g0.verify_corner_pool7/harness/lot2_block_compression/rerun.sh`
- `.fractal/main.collatz.g0.verify_corner_pool7/harness/lot2_block_compression/audit.py`
- the five named independent mathematical legs, the source-mutation leg,
  `controls.py`, `controls.sh`, and `requirements.lock` in the same directory.

Re-run:

```sh
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot2_block_compression/rerun.sh
.fractal/main.collatz.g0.verify_corner_pool7/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_corner_pool7/harness/lot2_block_compression/audit.py \
  --root .fractal/main.collatz.g0.verify_corner_pool7/tmp/frozen \
  --scratch .fractal/main.collatz.g0.verify_corner_pool7/tmp/lot2_audit
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot2_block_compression/controls.sh
```

The author rerun made nine invocations of eight engines and printed all nine
required carriers. The audit printed six of six independently adjudicated
legs: three survivors and three exact finding families. All eight verifier
controls fired: a Lemma-A exponent, IFS map,
interval endpoint, finite-net error, Lemma-C cell cap, Lemma-C floor,
membership predicate, and quoted \(P(16)\) count. The IFS leg is structurally
disjoint because it uses closed-form `Fraction` endpoints and exact image
unions; the author uses iterative `Decimal`. The membership leg compares carry
numerators of all cyclic rotations; the author simulates the rational orbit
step by step.

### Verdict

**refuted-as-stated.**

Exact witnesses are frozen `block_compression.md:128-145` (finite family
identified with an infinite attractor and the false absorbing-tail error
bound), `block_compression.md:190-195` (necessary budget condition reversed
into a \(P(n)\) leaf floor), and the exit-gating sites
`ifs_interval.py:97-128`, `ifs_depth20.py:28`,
`full_modulus_congruence.py:91`, and `block_compression.py:203,303`.
`comb_membership.py:40,262` is the reproducibility-count witness.

**Repair shape.** Rename Lemma D's interval object as the *infinite IFS
attractor*, not the finite corner family. Replace the
\(r_{\max}^{91}|I|\) line by an absorbing-tail finite-net lemma and use the
conservative exact counts above (including the fixed-depth variant); the
mode-5a walling exponent then remains available. Remove or demote the
\(P(n)\) cylinder floor and narrow the “either closure mode” verdict to 5a
unless an extendability/equality theorem is supplied. Make every quoted
numeric row exit-determining, make `RESULT FAIL` nonzero, and correct the
membership depth-4 count. Replace the cancellation-sensitive precision-60
cell counts by exact inequalities from the certified floor \(t_0\). The
parent must also decide whether the mention of L619 is definitional context
or a dependency; it cannot be credited as a passing batch premise in the
present report.

## Lot 3 — signed_residual_carry (mod-Δ collider first lemma)

### (a) Claim restated

For either shortcut sign \(c\in\{-1,+1\}\), the page attaches to a length-\(A\)
parity word with \(K\) odd symbols the residual

\[
H_i=\frac{3^{f_i}}{2^i}\left(c\delta(x+c)-B_i\right),\qquad
\delta=\frac{2^A-3^K}{3^K}.
\]

It asserts five linked facts.

1. The exact lift is
   \[
   H_i=c\left(\frac{2^{A-i}(x+c)}{3^{K-f_i}}-(x_i+c)\right),
   \qquad H_A=c(x-x_A).
   \]
2. One odd symbol sends \(H\) to \(3H/2\), while one even symbol sends it
   to \((H-1)/2\).
3. On a closed word, \(H_i\) is the remaining word's carry budget in
   \(\mathcal R_{K-f_i,A-i-(K-f_i)}\). The first-symbol recursion
   \[
   \mathcal R_{o,e}=\tfrac23\mathcal R_{o-1,e}
     \mathbin{\dot\cup}(1+2\mathcal R_{o,e-1})
   \]
   is disjoint, the word-to-budget map is injective, and the cell has
   \(\binom{o+e}{o}\) elements. Thus closed residuals are nonnegative and are
   at least one just before an even symbol.
4. Grouping an odd symbol with its following \(a-1\) evens gives
   \(h'=(3h+2-2^a)/2^a\), the displayed inverse and unit-run aggregation,
   with \(3h+2=2^a\) on the terminal letter.
5. At the named positive corner cell, \(H_0=(x+1)/T\) lies strictly between
   one and two throughout the window.

The two supplied consequences are that
\(\min\mathcal R_{K,A-K}=(2^A-2^K)/3^K>1\) exactly when
\(\Delta>2^K\), and that replacing \(x>T\) by the integral bound
\(x\ge t_0\) adds only \(x=t_0\), which is \(1\bmod4\) and cannot be a
nontrivial cycle minimum. The sign-site says only that the demand is inhabited
on the \(3n-1\) twin: the anchor and language are not themselves a
sign-consuming spend certificate.

### (b) Item-by-item audit verdict

| Canonical mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Not present.** The universal algebra is proved symbolically; bounded executions are separately described. |
| Induction presupposes termination | **Not present.** The grammar induction descends in the finite integer \(o+e\); no orbit-termination premise enters. |
| Probabilistic/averaging heuristic presented as proof | **Not present.** All deciding arithmetic is exact; the high-precision corner recomputation is only a cross-check of a ledger constant. |
| Circular use of a Collatz-equivalent statement | **Not present.** Closure is a hypothesis to the residual identity, not a conclusion that cycles do or do not exist. L526 is the target. |
| Exceptional sets dropped from density arguments | **Not applicable.** There is no density statement. Boundary cells \(e=0\), \(o=0\), and the trivial cycle are explicitly separated in the verifier. |
| 2-adic conjugacy misuse | **Not present in the proof.** The argument uses the ordinary 2-adic valuation of rational numerators with odd denominator, not a shift-to-integer transport. |
| Finite verification cited beyond base coverage | **The mathematics avoids it; the evidence contract does not.** The universal injectivity proof is an induction. However the engine's advertised finite inventories are not exit-determining: three inventories can be made empty or incomplete while the terminal PASS remains. |
| Relaxed/averaged system substituted for the actual object | **Not present.** The residual is evaluated on the actual signed shortcut recurrence and exact parity words. |

| Named pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable.** |
| Infinite-family uniformity from finitely many instances | **Avoided in the proof.** The first-even valuation plus induction proves all cells. The author run through length 12 is corroboration only. |
| Consequence sentences are claim surfaces | **Survived.** The internal floor, the unique dropped integer, the mod-4 exclusion, the terminal power equation, and the demand-only twin sentence were attacked separately. |
| Sequence quantifiers carry inventory bounds | **Present.** The word cell fixes \(K,A\), tail cells fix \(o,e\), and machine domains state length/range bounds. |
| Reproducibility notes are claims | **Refuted.** The pristine engine reproduces all quoted counts, but concrete source-copy mutations zero the prefix and closure domains or drop a twin representative and still exit zero with `INDEPENDENT RECHECK PASS`. |
| Verdict words spelled in full | **Observed here.** |
| Certified-bracket functions fail loudly | **Not applicable as a proof dependency.** No capped bracket routine is used. Decimal 300/500/800/1000 all give the same floor with fractional part in \((0.43,0.45)\), while the exact theorem consumes the certified ledger floor. |
| Harness leg with no failing input is decoration | **Found on the frozen evidence surface.** Rows 1–3 pass on an empty prefix inventory, row 10 passes on an empty closure inventory, and the twin rows pass after reducing 15 representatives to 14. The `bad_v2` row checks only odd denominator; a separate set-intersection row checks disjointness, but the source comment's first-even valuation equality is not itself an executable predicate. |

The neighbouring dedupe-before-testing discipline is not applicable. The
evidence-tests-its-own-clauses discipline fails at the exact inventory
mutations below. The page's rung label, “candidate proof awaiting adversarial
audit,” is conservative and honest; it neither calls the proof independently
passed nor converts the twin demand into a spend certificate.

### (c) Weakest steps re-derived

1. **Lift and branches by a third route.** Put
   \(Y_i=2^i(x_i+c)/3^{f_i}\). It is unchanged at an odd step and gains
   \(c2^i/3^{f_i}\) at an even step, so
   \(Y_i=x+c+cB_i\). Substitution and
   \(1+\delta=2^A/3^K\) give the displayed lift. Independently, start at
   \(H_A=c(x-x_A)\) and run backwards:
   \[
   H_i=\tfrac23H_{i+1}\quad(\epsilon_i=1),\qquad
   H_i=1+2H_{i+1}\quad(\epsilon_i=0).
   \]
   This backwards construction agreed with both forward formulas on 25,600
   states from 1,024 fresh 220–256-bit signed-orbit words. The dynamics leg
   also checked every word through length 12 and 256 depth-128 words directly
   from the residual definition.
2. **Disjointness and injectivity.** Give every word in a fixed
   \((o,e)\)-cell the common denominator \(3^o\). Its numerator is
   \[
   N(w)=\sum_{\substack{j<o+e\\w_j=0}}
       2^j3^{o-f_j}.
   \]
   If \(j_0\) is the first even position, its term has valuation \(j_0\)
   and every later term has larger valuation, hence \(v_2(N)=j_0\).
   The even-first branch has valuation zero and the odd-first branch has
   positive valuation; they are disjoint. Scaling by \(3/2\) or applying
   \((u-1)/2\) recovers the suffix, so induction gives injectivity and the
   binomial count. A disjoint implementation enumerated fixed-count
   combinations and common-denominator integers—not the author's binary
   products/Fractions—and found no collision in 32,767 words through length
   14, checking 32,752 first-even valuations.
3. **Floor, anchor, and lattice.** Moving an odd symbol left across an even
   symbol multiplies that even contribution by \(2/3\); therefore the unique
   minimum is the odds-first word:
   \[
   \min\mathcal R_{o,e}
     =\frac{2^o(2^e-1)}{3^o}.
   \]
   Its specialization is \(>1\) iff \(\Delta>2^K\). From the certified
   \(t_0=\lfloor T\rfloor\), \(T+1<t_0+2<2^{74}\) and
   \(A-74>K\), so
   \(\Delta=2^A/(T+1)>2^K\) exactly. Also
   \(X^*+1<2t_0\le2T\). Finally an even candidate minimum descends in one
   step, and an odd \(x\equiv1\bmod4,\ x>1\), descends in two; hence a
   nontrivial minimum is \(3\bmod4\), while \(t_0\equiv1\bmod4\).

### (d) Strongest attack and outcome

The strongest *mathematical* attack failed. It searched common-denominator
numerator collisions rather than replaying the author's recursion, used a
backwards endpoint construction for the lift, raised the corner precision to
800/1000, enumerated both boundary grammar cells, reconstructed all three
\(3n-1\) cycles from integers, and treated the eleven named fixtures
separately from all fifteen cycle states. No formula, quantifier, boundary, or
sign-scope counterexample was found.

The strongest evidence attack succeeded. On copies of frozen
`independent_recheck.py`, each of the following still exits zero and prints
`INDEPENDENT RECHECK PASS: 0 failures`:

- line 81's `range(1, 400)` changed to `range(1, 1)`: rows 1–3 report
  `0 prefix states, bad=0`;
- lines 177–205's closure domain changed to empty: the closure row reports
  `0 closed orbits, bad=0`;
- line 266's representative list with `34` removed: the twin rows report
  `14 representatives` and `14/14`;
- line 102's `prefix_states += 1` changed to `+= 2`: the engine reports
  103,740 states while retaining the terminal PASS.

In addition, the comment at lines 139–140 attributes branch separation to the
first-even \(v_2\)-identity and says to check that directly. Lines 141–167
instead check denominator parity and branch-set intersection; they do verify
disjointness on the bounded table, but there is no executable first-even
valuation calculation. The four inventory findings are preserved, runnable
witnesses, not hypothetical objections.

### (e) Dependency check

The sole live read was `git show main.collatz.g0:math/lemmas.md` at parent tip
`019f03137a4d3ed1b31b8a8a7550edd2dd9689b9`.

- L119, L183, L229, L230, L370, and L371 were `proved`, recorded standing 1,
  with no stale mark. They supply the corner pair/window provenance, \(X^*\),
  the certified \(t_0\), and \(T=3^K/\Delta\).
- L118 was `proved`, recorded standing 1, with no stale mark, but the page
  mentions it only as a discarded historical proof route. It is not consumed.
- L526 was open and is the identification target, not a premise.

There is no batch-internal premise. Lot 2 is cited nowhere in the proof; the
door index's later cover-pricing consequence is context and was not credited
to this lot.

### Audit checklist

All canonical and named modes are itemized in (b). The exact adverse finding is
the reproducibility/evidence-clause failure, not a refutation of the five
mathematical clauses. No staged search, higher-precision comparison, twin
fixture, or dependency row was dropped.

### Harness and legs

Preserved under
`.fractal/main.collatz.g0.verify_corner_pool7/harness/lot3_signed_residual_carry/`:

- six independent mathematical/scope legs:
  `exact_lift.py`, `two_branch_dynamics.py`,
  `grammar_injectivity.py`, `block_event_corner_anchor.py`,
  `supplied_facts.py`, and `twin_scope.py`;
- `restatement_fidelity.py`, `engine_screening.py`,
  `author_gate_mutations.py`, and `dependency_inventory.py`;
- `rerun.sh`, `audit.py`, `controls.py`, `controls.sh`,
  `dependency_snapshot.tsv`, and `requirements.lock`.

Re-run:

```sh
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot3_signed_residual_carry/rerun.sh
.fractal/main.collatz.g0.verify_corner_pool7/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_corner_pool7/harness/lot3_signed_residual_carry/audit.py \
  --root .fractal/main.collatz.g0.verify_corner_pool7/tmp/frozen \
  --scratch .fractal/main.collatz.g0.verify_corner_pool7/tmp/lot3_audit
bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot3_signed_residual_carry/controls.sh
```

The adjudicating run printed six of six independent mathematical/scope legs
and three of three fence legs. All fourteen verifier controls fired, including
the six mandated mutation families. The exact-lift route is disjoint because
it transports backwards from \(H_A\), whereas the author compares two forward
forms. The grammar route is disjoint because it enumerates fixed-count
combinations as common-denominator integer numerators, whereas the author
enumerates binary products into `Fraction` budgets.

### Verdict

**refuted-as-stated.**

The mathematical exact lift, branch dynamics, grammar/injectivity, block map,
corner anchor, two supplied facts, and demand-only sign scope survived every
attack. The exact refutation witnesses are frozen
`independent_recheck.py:81-109,390-392` (zero prefix inventory accepted),
`:177-205,390-392` (zero closure inventory accepted),
`:264-292,390-392` (14/15 twin inventory accepted), and
`:102,390-392` (false printed prefix count accepted), instantiated by
`author_gate_mutations.py`. The secondary proof-comment coverage limitation is
at `independent_recheck.py:139-167`.

**Repair shape.** Make the advertised inventory sizes exit-determining:
assert exactly 51,870 prefix states, 47 closures, and 15 distinct listed twin
states before reporting success, and either derive or independently pin every
printed coverage count. Replace the odd-denominator row by an executable check
that computes \(v_2\) of each common-denominator numerator and compares it with
the first even position (with the \(e=0\) boundary explicit). The mathematical
page and its demand-only sign fence need no change on the evidence here.

## Lot 4 — demand_set (DE_sel = HR ∧ WR ∧ CP; pinned title says DE(b))

### (a) Claim restated

For \(\alpha=\log_2 3\), let \(p_i/q_i\) be its continued-fraction
convergents and \(D_i=2^{p_i}-3^{q_i}\). At level \(j\ge8\), a depth
\(3\le r\le j-2\) is active when
\[
N_r=p_{r+1}-3p_r-21\ge0.
\]
The nested depth sets successively impose
\[
\begin{aligned}
G(r,j)&:\ q_j>2^{j-r+1},\\
W(r,j)&:\ 2^{N_r}q_{r+1}^4>
  \bigl(q_j(q_j+q_{j+1})9^{j-r-2}\bigr)^4,\\
C(r,j)&:\ \gcd(D_r,D_j)=1.
\end{aligned}
\]
Thus \({\cal A}_j\supseteq{\cal G}_j\supseteq{\cal W}_j
\supseteq{\cal C}_j\).

The body distinguishes two questions. \(DE_b(J)\) asks that
\({\cal W}_j\ne\varnothing\) at every Cond\(_3\)-failing
\(j\ge J\); full selector availability \(DE_{\rm sel}(J)\) asks that
\({\cal C}_j\ne\varnothing\). It defines:

- HR: the greatest active depth satisfies \(G\);
- WR: if HR holds, \({\cal W}_j\ne\varnothing\);
- CP: if \({\cal W}_j\ne\varnothing\), then
  \({\cal C}_j\ne\varnothing\).

The mathematical theorem is
\[
DE_{\rm sel}(J)\iff
(\forall j\in{\cal U}_J)\,[HR(j)\wedge WR(j)\wedge CP(j)],
\]
while \(DE_b\) is the same bookkeeping statement with CP dropped. The page
then gives the activation and normalized-continuant identities (1)–(6), the
window-expiration bounds (7)–(8), and the exact conductor identity
\[
\gcd(D_r,D_j)=
\gcd\!\left(H_d,D_r\bmod H_d,D_j\bmod H_d\right),\qquad
H_d=\gcd(2^d-1,3^d-1),
\]
where \(d=|p_rq_j-p_jq_r|\).

The finite claim is that every \(8\le j\le117\), not merely the 68
Cond\(_3\)-failing levels, has a \(W/G/\)coprime depth; the largest chosen
determinant is 667 and the minimum last-active \(G\)-ratio is
\(665/8\) at \((r,j)=(6,8)\). The asymptotic demand remains open. The sign
section claims only hypothesis supply: it does not turn sign-neutral CF
arithmetic into an area-3 exclusion.

The pinned title and H1 instead call the three-clause theorem a theorem “for
DE(b).” That is not the theorem the body's definitions state, and it is an
audited surface rather than a harmless alternate notation.

### (b) Item-by-item audit verdict

| Canonical mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Not present in the mathematical body.** The finite range and the still-open asymptotic demand are separated explicitly. |
| Induction presupposes termination | **Not applicable.** The arguments are finite recurrences and set bookkeeping. |
| Probabilistic/averaging heuristic presented as proof | **Avoided.** The page rejects the arithmetic-average surrogate and uses exact continuants. |
| Circular use of a Collatz-equivalent statement | **Not present.** The page supplies hypotheses to a selector theorem it explicitly does not re-prove. |
| Exceptional sets dropped from density arguments | **Not applicable.** The quantified inventory is the named Cond\(_3\)-failure set; the finite engine checks the larger full range. |
| 2-adic conjugacy misuse | **Not present.** Identity (9) is an ordinary modular prime-power argument. |
| Finite verification cited beyond base coverage | **Avoided in prose.** The finite certificate is stated only for \(8\le j\le117\), and the asymptotic clauses remain open. The primary engine nevertheless accepts a 109-level source mutation, so its reproducibility gate does not enforce that scope. |
| Relaxed/averaged system substituted for the actual object | **Not present.** Raw integer \(W,G,C\) predicates drive the theorem and certificate. |

| Named pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable.** |
| Infinite-family uniformity from finitely many instances | **Avoided.** Symbolic identities are separated from the finite certificate; L328 supplies the one all-\(j\) Cond\(_3\) implication. |
| Consequence sentences are claim surfaces | **Partly refuted.** The all-2 expiration, post-certificate split, exact counts, and sign-only scope survived. The title/H1's DE(b) identification conflicts with the body, and the promised exact-witness file is absent. |
| Sequence quantifiers carry inventory bounds | **Present.** \(j\), \(r\), \({\cal U}_J\), and the finite interval are explicit. |
| Reproducibility notes are claims | **Refuted.** The named witness file does not exist; the primary and second engines accept concrete false-content mutations while retaining exit 0. |
| Verdict words spelled in full | **Observed here.** |
| Certified-bracket functions fail loudly | **No cap exhaustion occurs, but the evidence gate is defective.** Halving the author’s stated positive tail bound—making the enclosure proof invalid—still produces exit 0 in both author engines because the coincident digits remain unchanged. |
| Harness leg with no failing input is decoration | **Found for advertised payload fields.** The second implementation ignores six mutated fields and exits 0: active count, maximum determinant, a Cond\(_3\) row label, undecided-W inventory, direct-gcd row, and minimum-\(G\) ratio. |

The dedupe-before-testing discipline is not applicable. The neighbouring
evidence-tests-its-own-clauses discipline fails at the exact mutations in (d).
The rung label “candidate proof awaiting adversarial audit” is conservative.
The author `independent_audit.py` is honestly a code-separated second
implementation over the payload, but it shares the primary atanh route and is
not a structurally disjoint verification leg.

### (c) Weakest steps re-derived

1. **Theorem (D), including vacuous conditionals.** Since \(G(r,j)\) is
   upward-monotone in \(r\), \({\cal G}_j\ne\varnothing\) iff the greatest
   active depth satisfies \(G\), which is HR. Under HR, WR is equivalent to
   \({\cal W}_j\ne\varnothing\); once that set is nonempty, CP is equivalent
   to \({\cal C}_j\ne\varnothing\). Conversely, any element of
   \({\cal C}_j\) lies in \(W\subseteq G\subseteq A\), forces HR by
   monotonicity, and makes both material conditionals true. The verifier
   exhausted 376 ordered nested-set systems—including vacuous cases—and
   checked 36,289 actual monotonicity pairs at all 110 levels. Dropping CP
   gives exactly the \(DE_b\) equivalence. Since all levels 8–117 have a
   coprime witness, both truth values of the tail give
   \(DE_{\rm sel}(8)\iff{\mathfrak D}(118)\).
2. **HR and WR constants.** The CF recurrence gives
   \[
   N_r=(a_{r+1}-3)p_r+p_{r-1}-21.
   \]
   With \(h=r+1,\ t=j-r-1\), \(G(r,j)\) is
   \(q_j/2^t>4\), and division of
   \(q_{h+s}=a_{h+s}q_{h+s-1}+q_{h+s-2}\) by \(2^s\) gives the
   \(1/4\)-recurrence (3). The all-1 specialization gives
   \(F_{t+1}q_h+F_tq_{h-1}\), while positive recurrence coefficients make it
   the minimum over every \(\{1,2\}^t\) word. Independent exact checks covered
   115 activation rows, 252 recurrence rows, and 8,184 such words, recovering
   \(c_\varphi=3.270559453959\ldots\). For WR,
   \(14.3(8/5)=572/25\); substituting the low-run bound into the single L328
   use yields (7), and multiplying by four yields (8). Exact exponent
   comparisons checked 145 low-run rows and 67 instances where (8) fires.
3. **Identity (9), including prime powers.** Every \(D_i\) is odd and nonzero
   modulo 3, so a common prime power is invertible modulo 6. From
   \(2^{p_r}\equiv3^{q_r}\) and
   \(2^{p_j}\equiv3^{q_j}\), cross-powering and cancellation give both
   \(2^d\equiv1\) and \(3^d\equiv1\); hence the common prime power divides
   \(H_d\). The reverse containment is immediate from the three-way gcd.
   This proof uses convergents only to ensure \(d>0\). Direct construction
   agreed for all 39 pairs with \(8\le j\le13\) and for 9,722 bounded
   non-convergent exponent pairs. It reproduced
   \((8,13,d,H_d,\gcd)=(8,13,12,455,1)\) and found the residue-sensitive
   witness \((r,j,d,H_d,\gcd)=(4,11,1551,285407,23)\).

### (d) Strongest attack and outcome

The strongest mathematical attacks failed. A fresh implementation of the
nested sets found a coprime witness at every level. The HR and WR identities
survived exact boundary, recurrence, coefficient, and expiration checks.
Identity (9) survived direct construction and a non-convergent generality box.
A structurally disjoint CF computation used the Mercator series for
\(\ln2\) and the alternating series for \(\ln(3/2)\), with different tail
theorems from the author's two positive atanh series; its rational interval
certified 140 common digits and matched all 120 used digits.

The as-stated and evidence attacks succeeded:

- `demand_set.md:3,25` assign HR∧WR∧CP to DE(b), while
  `:94-99,125-130` assign it to \(DE_{\rm sel}\) and explicitly drop CP from
  \(DE_b\).
- `demand_set.md:42-44` promises the exact average counter-witness and
  correction in `average_failure_and_correction.md`; an exhaustive filename
  search over the entire frozen commit found no such file.
- On disposable copies of `demand_set_check.py`, four false-content mutations
  still exited 0: line 259's range changed to 109 levels; line 266's
  \(N_r\ge0\) active predicate removed; a wrong digit inserted after lines
  236–237; and lines 36–50's certified upper-tail allowance halved. The
  second implementation rejected the range and digit corruptions but accepted
  the dropped-active and invalid-tail cases.
- On corrupted payload copies, `independent_audit.py:145-195,267-283`
  rejected a wrong CF digit, missing chosen depth, wrong chosen determinant,
  and missing row, but exited 0 after each of six false fields generated at
  `demand_set_check.py:296-347`: wrong active count, wrong maximum chosen
  determinant, a deleted Cond\(_3\)-failure row label, a fake undecided-W
  entry, a wrong direct-gcd cross-check, and a wrong minimum-\(G\) ratio.

All sixteen mutations and their exit classifications are preserved in
`engine_screening.py`; these findings refute coverage and reproducibility
claims, not the surviving theorem (D), constants, finite witnesses, or
identity (9).

### (e) Dependency check

The one sanctioned live read was
`git show main.collatz.g0:math/lemmas.md` at parent tip
`1a6475f4f402b8044b5a38bc4a40260f64daa56f`.

- L328 was `proved`, recorded standing 1, with no stale mark, and carried
  exactly \(q_{k+1}<360q_k^{133/10}\) for all \(k\ge0\). This is the sole
  load-bearing external premise, used in (7)–(8) and the all-\(j\)
  Cond\(_3\) scope fact.
- L372 was `proved`, recorded standing 1, with no stale mark. Here it is the
  door owner and sign-site/identification context, not a premise of theorem
  (D).

The frozen L372 card declares only `depends_on: [L328]`. There is no
batch-internal premise, so lots 1–3 are not credited as support.

### Audit checklist

All canonical and named modes are itemized in (b). The mathematical theorem,
finite witnesses, exact constants, determinant identity, and sign-scope fence
survived. The exact adverse findings are the title/body mismatch, missing
promised artifact, and false-content acceptance. No planned clause,
source/payload mutation, author control, dependency row, or independent digit
check was silently dropped.

### Harness and legs

Preserved under
`.fractal/main.collatz.g0.verify_corner_pool7/harness/lot4_demand_set/`:

- `restatement_fidelity.py`, `theorem_d_equivalence.py`,
  `hr_identities.py`, `wr_expiration.py`, `identity9_cp.py`,
  `cf_digits_independent.py`, `engine_screening.py`, and
  `dependency_inventory.py`;
- `exact_common.py`, `dependency_snapshot.tsv`, `rerun.sh`, `audit.py`,
  `controls.py`, `controls.sh`, and `requirements.lock`.

Re-run:

```sh
PYTHON=/path/to/python3 bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot4_demand_set/rerun.sh
PYTHONPATH=.fractal/main.collatz.g0.verify_corner_pool7/harness/lot4_demand_set \
  /path/to/python3 .fractal/main.collatz.g0.verify_corner_pool7/harness/lot4_demand_set/audit.py \
  --root .fractal/main.collatz.g0.verify_corner_pool7/tmp/frozen \
  --scratch /tmp/lot4_audit
PYTHON=/path/to/python3 bash .fractal/main.collatz.g0.verify_corner_pool7/harness/lot4_demand_set/controls.sh
```

The fresh author rerun printed four clean engines, byte-identical regenerated
payload, and all seven author controls firing. The adjudicating driver printed
all eight attack legs, two restatement findings, and ten false-content
acceptances. All twelve verifier-leg controls fired. The CF route is
structurally disjoint for the series identities, tail bounds, and
implementation; agreement on all 120 exact digits cannot share the author's
two-atanh bug class.

### Verdict

**refuted-as-stated.**

The mathematical theorem correctly belongs to \(DE_{\rm sel}\), with the
drop-CP form belonging to \(DE_b\); theorem (D), identities (1)–(9), the exact
finite certificate, and the restrained sign-site statement survived. The
exact refutation witnesses are the frozen title/body sites
`demand_set.md:3,25,94-99,125-130`, the missing-target citation at
`:42-44`, and the accepted false-content mutations at
`demand_set_check.py:36-50,236-240,259,266,296-347,525-530` and
`independent_audit.py:145-195,267-283`, instantiated by the preserved
`engine_screening.py`.

**Repair shape.** Rename the title, H1, and checker docstring to identify the
three-clause theorem as \(DE_{\rm sel}\), while keeping the body's explicit
drop-CP \(DE_b\) form. Either add the promised
`average_failure_and_correction.md` with its executable witness or remove the
promise and inline the exact witness. Make the primary range, active inventory,
all 120 certified digits, and every quoted summary carrier exit-determining;
bind the returned atanh upper width to the proved tail formula. Either validate
all payload fields in the second implementation or narrow its advertised scope
and remove unchecked carriers. Re-run the mutation inventory after repair; no
change to the surviving mathematical formulas is indicated by this audit.

## Lot 5 — hr_geometric_gap (HR pair)

### (a) Claim restated

Let \(p_i/q_i\) be the convergents of \(\alpha=\log_2 3\), let
\[
N_r=p_{r+1}-3p_r-21,
\qquad
G(r,j):q_j>2^{j-r+1},
\]
and let \(r_j\) be the greatest active depth \(r\le j-2\), where
\(N_r\ge0\). With \(h=r_j+1\) and \(t=j-h\), the first named result is the
exact ladder reformulation
\[
HR(j)\iff q_j>2^{t+2}
\iff q_j2^{r_j-1}>2^j .
\]
It supplies the sufficient Fibonacci condition
\(F_{j+1}>2^{t+2}\), and, if \(n_k\) are successive positions of digits at
least \(3\), the sufficient geometric-gap condition
\[
F_{n_{k+1}+1}>2^{n_{k+1}-n_k+2}.
\]
Its closed form has sharp asymptotic ratio
\[
c_\varphi=\frac1{1-\log_2\varphi}=3.2705594539\ldots,
\qquad
n_{k+1}<c_\varphi n_k-c_\varphi(2+\log_2\varphi).
\]
The page reports the exact subtractive constant in
\((8.8116,8.8119)\), 45 large-digit positions and 44 passing adjacent
pairs on \(8\le j\le117\), and a single-\(3\) completion whose last HR
levels approach \(j/h=c_\varphi\).

The second named result is the transfer-matrix bound. For a word
\(w\in\{1,2\}^t\) containing \(a\) twos, with
\(M(d)=\left(\begin{smallmatrix}d&1\\1&0\end{smallmatrix}\right)\),
\[
\lambda(M(w))\le(1+\sqrt2)^a\varphi^{t-a}. \tag{N}
\]
Consequently every periodic word of two-density at most \(1/2\) eventually
loses HR. The critical rate
\[
\sigma_*=
\frac{1-\log_2\varphi}
{\log_2(1+\sqrt2)-\log_2\varphi}
\]
is certified in \((0.5296,0.5297)\). The page further gives finite Perron
censuses, WR-expiration comparisons, witness-period facts for CP, and the
Cond\(_3\) small-digit characterization. It labels the main results
author-recorded/candidate, says the actual infinite demand remains open, and
says the whole page is a sign-neutral hypothesis feeder rather than a cycle
exclusion.

Three stronger consequence sentences are also part of the frozen statement:
the “some-survive crossover” lies in \((\sigma_*,7/13]\); above it HR never
fails; and HR is *exactly* a recent-large-digit position condition at
Cond\(_3\)-failing levels. The audit treats those consequence sentences, and
the stated ten-level \(H_d\) census, as claim surfaces.

### (b) Item-by-item audit verdict

| Canonical mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Not used in (N).** The norm argument is word-uniform. The false density-only consequence is a different overgeneralization: a scalar density is made to decide an order-dependent matrix product. |
| Induction presupposing termination | **Not applicable.** Only continuant recurrences and finite/infinite matrix products occur. |
| Probabilistic or averaging heuristic as proof | **Refuted in a consequence sentence.** The page correctly says normalized continuants, not averages, are invariant, but later says density alone decides which clause binds. Exact words of one density have both outcomes. |
| Circular use of a Collatz-equivalent statement | **Not present.** HR is a selector hypothesis and the cycle consequence is fenced off. |
| Exceptional sets dropped from density arguments | **Present as order information.** At \((t,a)=(18,10)\), 33,201 words survive and 10,557 fail; the page records this, then contradicts it with “Above it, HR never fails.” |
| 2-adic conjugacy misuse | **Not applicable.** |
| Finite verification used beyond base coverage | **Refuted for the ten-level CP sentence and weakened for the engines.** The CP engine prints but does not compute that inventory. Four engines also accept scope-shortening mutations. |
| Relaxed/averaged convergence substituted for the object | **Refuted in the reconciliation only.** The exact norm theorem survives; its density upper bound is one-directional and cannot classify every order. |

| Named pattern | Verdict |
| --- | --- |
| Model-class transport instead of entailment | **Found in the position-only “exactly” sentence.** The ladder-aware identity is exact; the recent-large-digit conditions are only sufficient, and no reverse implication is supplied. |
| Infinite-family uniformity from finitely many instances | **Avoided by (N), but the crossover noun is undefined.** Under its natural infimum meaning its lower endpoint is \(\sigma_*\), not strictly above it. |
| Consequence sentences are claim surfaces | **Refuted.** Both the above-crossover HR sentence and the ten-level \(H_d\) census have exact counterexamples. |
| Sequence quantifiers carry inventory bounds | **Mostly present.** The certified prefix and finite word boxes are explicit; thirteen source mutations demonstrate that the engines do not enforce several printed bounds. |
| Reproducibility notes are claims | **Refuted.** Canonical `depth_free/main.py` invokes none of the four advertised engines, and their generated payloads have no author-side Python consumer. |
| Verdict words spelled in full | **Observed here.** |
| Certified-bracket functions fail loudly | **Refuted.** `exact_reach_all_twos` returns its live cap as an exact answer instead of rejecting cap exhaustion. |
| Harness leg with no failing input is decoration | **Found repeatedly.** Thirteen content-changing engine mutations retain exit 0; the hard-coded ten-level prose row is especially direct. |

The page's standing and sign-scope labels are honest. The exact mathematical
core \((A)\)–\((D)\), the norm theorem, the finite Perron rows, the WR
constants checked here, the base witness-period facts, and Cond\(_3\) scope
survived. The as-stated consequence and evidence claims did not.

### (c) Weakest steps re-derived

1. **HR algebra, monotonicity, closed form, and sharpness.** At the greatest
   active depth, \(r_j=h-1\), so the exponent in \(G\) is
   \(j-r_j+1=t+2\), proving \((A)\); multiplication by \(2^{r_j-1}\)
   proves \((A'')\). Since the right side of \(G(r,j)\) decreases with \(r\),
   the smallest admissible depth is hardest. The recurrence
   \(q_n=a_nq_{n-1}+q_{n-2}\) gives \(q_n\ge F_{n+1}\), hence (B).
   Exact independent CF intervals, using Mercator \(\ln2\) and alternating
   \(\ln(3/2)\) series rather than the author's positive-atanh route,
   certified 160 common digits. They reproduced all 110 \((A)/(A'')\)
   rows, first active depth \(6\), all 44 gap pairs, and worst ratio \(14/9\).
   Exact Fibonacci comparisons give
   \(8.8116<c_\varphi(2+\log_2\varphi)<8.8119\).

   On \(1^{h-1}3\,1^\infty\), the depth \(h-1\) is active for every supplied
   \(h\), including \(h=20\); its last levels are exactly
   \(60,158,322,649,1303\). Since
   \(\log_2 q_{h+t}=(h+t)\log_2\varphi+O(1)\), equality with the HR threshold
   gives
   \(t/h\to\log_2\varphi/(1-\log_2\varphi)\), hence
   \(j/h\to c_\varphi\). Thus the advertised sharp constant is the correct
   limit.

2. **Norm theorem and strict endpoint handling.** Each factor is symmetric,
   with norms \(\varphi\) and \(1+\sqrt2\); the product need not be symmetric.
   Spectral-radius domination plus norm submultiplicativity gives (N).
   For \(0<a\le t/2\),
   \[
   \left(\frac{1+\sqrt2}{2}\right)^a
   <\left(\frac2\varphi\right)^a
   \le\left(\frac2\varphi\right)^{t-a},
   \]
   because \(\varphi(1+\sqrt2)<4\). The \(a=0\) endpoint is separate:
   \(1<(2/\varphi)^t\) for \(t>0\). This repairs the proof prose's false
   phrase that both sides exceed one when \(a=0\), without changing the
   theorem. Integer square-root upper brackets give
   \(\sqrt2+\sqrt5+\sqrt{10}<6.812560<7\). Fixed within-period norm growth
   then turns the strict per-period contraction into eventual failure of
   \(q_j/2^{j-h}>4\) for every incoming ladder.

3. **Critical-rate directions and the finite Perron criterion.** Rational
   algebraic brackets independently prove
   \[
   (1+\sqrt2)^{5296}\varphi^{4704}<2^{10000}
   <(1+\sqrt2)^{5297}\varphi^{4703},
   \]
   with the directions required for
   \(0.5296<\sigma_*<0.5297\). For a positive \(2\times2\) word matrix,
   after checking \(2^t>\operatorname{tr}(M)/2\), the sign of
   \(f(2^t)=2^{2t}-\operatorname{tr}(M)2^t+\det M\) decides on which side
   of \(2^t\) the Perron root lies. Independent sweeps recover the period
   trace \(127\), the 13 rotations at \((13,7)\), zero failures among all
   31,824 \((18,11)\) words, and the mixed \((18,10)\) census.

4. **Secondary facts.** Exact recurrence checks give
   \(T_1(8)=37\), with the next numerator
   \(1012694259971\le2^{40}\), and reproduce the all-2 \(\beta_{10}\)
   expiration at 949/950 while \(G\) persists at 950 and 1100. The
   witness-period equivalence follows prime by prime from
   \(\ell\mid H_d\) iff both orders divide \(d\); the first 19 periods,
   determinant identities, 88/110 adjacent count, and all \(d\le120\)
   coverage were independently recovered. The Cond\(_3\) inventory is
   exactly 68/110 and matches \(a_j\le2\). The safe L328 constants and
   threshold \(L_0=17\) were rechecked rather than imported from lot 4.

### (d) Strongest attack and outcome

The principal exact counterexample is
\[
w=222222121212121111.
\]
It has length \(18\), ten twos, density \(5/9>7/13\), word-matrix trace
\(257579\), determinant \(1\), and
\[
f(2^{18})=1196687361>0,\qquad 2^{18}>\frac{257579}{2}.
\]
Therefore \(\lambda(M(w))<2^{18}\): its periodic tail loses HR. This
directly contradicts `hr_geometric_gap.md:327-331`, even if “crossover” is
read as the page's finite upper witness. It also exposes the internal
conflict with `:289-292`, which correctly says order decides at
\((18,10)\).

There are three further as-stated failures.

- `hr_geometric_gap.md:211-214,272-282` never defines the crossover. If it
  means the infimum of densities admitting a surviving finite word, the norm
  bound excludes densities below \(\sigma_*\), while blocked products
  \(M(2)^{na}M(1)^{nb}\) have exponential Perron rate
  \[
  \frac{a}{a+b}\log(1+\sqrt2)
  +\frac{b}{a+b}\log\varphi
  \]
  (the positive Perron-eigenvector overlap changes only the bounded
  prefactor). Thus every fixed rational density above \(\sigma_*\) survives
  at a sufficiently large scale and the infimum is exactly \(\sigma_*\), not
  in the open interval claimed. A finite blocked witness already survives at
  \(52/98=26/49<7/13\).
- `hr_geometric_gap.md:373-378` says that at ten listed levels every
  \(W/G\) survivor has \(H_d\ne1\). At \((r,j)=(15,24)\), the raw exact
  predicates say active, \(G\), and \(W\); yet
  \(d=|p_{15}q_{24}-p_{24}q_{15}|=13263\) and
  \(\gcd(2^{13263}-1,3^{13263}-1)=1\). The advertised engine merely prints
  the sentence at `cp_witness_periods.py:153-158`; it never computes the
  ten-level inventory.
- `hr_geometric_gap.md:398-400` calls HR exactly a recent-large-digit
  condition, although \((A'')\) is ladder-aware and (C)/(D) are only
  sufficient. An abstract CF with a huge old digit at index 20 and all later
  digits one has HR at \(j=100\) but no digit at least three in indices
  33–99. This does not alter the actual digits of \(\log_2 3\); it proves
  that the displayed one-way lemmas cannot entail the asserted pure-position
  equivalence. No reverse proof or exact checker row is supplied.

The evidence attack found thirteen exit-0 false-content mutations:
`hr_geometric_gap.py:129-153,232-238,250,466-506` accepts a shortened range,
a false closed-form constant, deletion of \(h=20\), and cap 100;
`norm_bound_check.py:55,93,110` accepts a shorter theorem sweep, a wrong
sigma exponent, and removal of the half-density boundary;
`cp_witness_periods.py:125,130-156` accepts a shortened range, a wrong
89/200 census range, and “11 levels”; and
`cond3_scope.py:87-122` accepts a shortened range and two false proof
constants. In particular the capped HR mutation prints
`(13,100,114)` as exact and exits 0 while the predicate is still live at the
cap. Canonical `depth_free/main.py:1-108` invokes none of these engines, and
no other frozen Python file reads any of their four JSON payloads.

### (e) Dependency check

The sole sanctioned live read was
`git show main.collatz.g0:math/lemmas.md` at parent tip
`1a6475f4f402b8044b5a38bc4a40260f64daa56f`.

- L328 is proved, not marked stale, and has the required recorded standing.
  Its carried statement is exactly
  \(q_{k+1}<360q_k^{133/10}\) for all \(k\ge0\), the interface used only in
  §(S).
- L372 is proved and not marked stale; it is the identification target and
  sign-site owner, not a proof premise for the HR or norm results.

The HR and norm theorems consume no batch-internal premise. The WR constants
and determinant identity quoted from the adjacent demand-set page were
independently re-derived here; lot 4 is not credited as support.

### Audit checklist

All canonical and named modes are itemized in (b). The exact norm chain,
endpoint cases, sigma directions, sharpness activation, raw CF predicates,
finite Perron censuses, WR boundary, witness-period base facts, Cond\(_3\)
scope, standing label, and sign fence were checked. Every advertised author
control fired. Every planned mutation family was run; no staged check was
silently dropped. The density consequence, G2 prose census, crossover
endpoint, position-equivalence derivation, cap behavior, content sensitivity,
aggregation, and payload readback are reported rather than hidden beneath the
surviving core.

### Harness and legs

Preserved under
`.fractal/main.collatz.g0.verify_corner_pool7/harness/lot5_hr_pair/`:

- `exact_common.py`, `restatement_fidelity.py`, `reframing.py`,
  `norm_crossover.py`, `secondary.py`, `engine_screening.py`, and
  `dependency_inventory.py`;
- `dependency_snapshot.tsv`, `audit.py`, `controls.py`, `controls.sh`,
  `rerun.sh`, `requirements.lock`, and `README.md`.

Re-run from the repository root:

```sh
NODE=.fractal/main.collatz.g0.verify_corner_pool7
PY="$NODE/tmp/venv_77_5/bin/python"
timeout 1800 env PYTHONPATH="$NODE/harness/lot5_hr_pair" \
  "$PY" "$NODE/harness/lot5_hr_pair/audit.py" \
  --root "$NODE/tmp/frozen" --scratch /tmp/lot5_audit
timeout 1800 env PYTHON="$PY" bash "$NODE/harness/lot5_hr_pair/controls.sh" \
  "$NODE/tmp/frozen" /tmp/lot5_controls
timeout 1800 env PYTHON="$PY" bash "$NODE/harness/lot5_hr_pair/rerun.sh" \
  /tmp/lot5_author
```

The adjudicating driver printed six legs, ten findings, thirteen accepted
false-content mutations, and the verdict below. All thirteen planted verifier
controls fired, covering every leg. The author rerun printed four clean
engines, four byte-identical regenerated JSON payloads, and all seven
advertised controls firing. The independent CF route uses different series
identities and tail bounds from the author, while all matrix, gcd, and
Perron decisions use exact integers or rational brackets.

### Verdict

**refuted-as-stated.**

The ladder-growth reframing, sharp \(c_\varphi\), geometric-gap sufficient
criterion, norm theorem, strict half-density corollary, certified
\(\sigma_*\) bracket, finite Perron rows, WR boundary, base witness-period
facts, Cond\(_3\) scope, and restrained sign-site statement survived. The
exact refutations are the density counterexample at
`hr_geometric_gap.md:327-331`, the \(H_{13263}=1\) W/G survivor against
`:373-378`, and the undefined/false crossover endpoint at `:211-214,272-282`.
The exact-position statement at `:398-400` is not entailed by its one-way
lemmas. The evidence witnesses occur at the frozen engine lines named in (d).

**Repair shape.** Replace the density-only reconciliation with three honest
regimes: the norm-certified death band, an order-dependent intermediate band,
and any separately proved all-survive band. Define the crossover explicitly;
for the natural infimum definition, use lower endpoint \(\sigma_*\). Delete
or recompute the false ten-level \(H_d\) sentence, and weaken the pure-position
“exactly” claim to a sufficient condition unless a reverse implication is
proved. Make cap exhaustion raise while the predicate is live. Make all
printed ranges, constants, census rows, and theorem boundaries
exit-determining, and either aggregate the four engines into the canonical
wrapper with payload readback or narrow the reproducibility claim to what the
wrapper actually runs.

## Lot 6 — corner re-scope batch vs pool4 license

### (a) Claim restated

This lot is a narrow fidelity claim, not a new audit of the mathematical
wholes. Relative to pool 4's frozen report, the 2.11 wave claims to have made
exactly these licensed changes:

1. L575 replaces the false verbatim \(3x-1\) transport by the mirrored laws
   \(a_i=1\iff x_i\equiv1\pmod4\) and \(v_2(x-1)\), retains the \(5\to7\to5\)
   witness, and corrects the advertised battery from \(15+12\) to
   \(15+13=28\), without moving the frontmatter proposition.
2. L573 declares that its candidate-relevance clause is conditional on L575
   at the required standing, while the fixed-cell nonintegrality theorem
   consumes no such premise. It must not attribute a broader adjudication to
   pool 4.
3. L574 fences the depth-two staircase at \(J=91\), warns that a general
   \(J\) needs a \(J-2\)-dependent budget, retains the exact counterexample to
   the unfenced sentence, corrects `theorem_g.py` to its positive-\(\Delta\)
   domain, and brackets rather than rewrites the old 34-row report sentence
   with the actual 44-row count.
4. L618 says that two preserved implementations cover all four clauses,
   retaining exact rational elimination only as a methodologically distinct
   cross-check.
5. M21-X replaces the absent exit gate by a gate recognizing the documented
   five base-level size failures and no others, and `mixed_rung.md` describes
   the resulting exit contract. The license requires the acceptance condition
   to carry the dossier's exact advertised totals, not merely the names of the
   five failures.

A passing lot would require every item above, no omitted repair, and no
re-scope broader than pool 4's words.

### (b) Item-by-item audit verdict

Per-surface license grades:

| Frozen surface | Grade | Exact frozen witness |
| --- | --- | --- |
| L575 twin duty and counts | **EXACT MATCH** | `_index.md:135-140,195-207`; `evidence/main.py:18`; `evidence/_index.md:14` |
| L573 declared L575 conditionality | **BROADER THAN LICENSE** | The statement annotation at `_index.md:55-70` is an exact match; the roadmap at `:219-225` additionally invents and adopts a pool-4 conditional-clear. |
| L574 fence, sign domain, report correction | **EXACT MATCH** | `_index.md:59-66,206-222`; `_proof.md:134-137`; `evidence/util/theorem_g.py:14-18`; `evidence/verify/report.md:935-936` |
| L618 implementation sentence | **EXACT MATCH** | `_proof.md:24-28` names two full implementations and a distinct cross-check. |
| M21-X pinned-baseline source gate | **LICENSED DIRECTION, MISSED COVERAGE CONDITION** | `per_site_certificate.py:26-37,115-135` records the five real failures but accepts solely on `ALL_FAILS == EXPECTED_FAILS`. |
| `mixed_rung.md` exit-contract sentence | **ACCURATE TO THE IMPLEMENTATION; OVERSTATES LICENSE-FIDELITY** | Lines 383–393 state the failure-set-equality contract for `per_site_certificate.py` — true of the frozen gate, which the level-deletion mutant still satisfies — but their "repaired per pool4 lot 6" provenance overstates: the gate described is strictly weaker than pool4's exhibited exact-advertised-totals control gate, and the level-deletion witness exhibits the gap. [Corrected at attached audit 77.6: the row previously read "BROADER THAN THE IMPLEMENTATION" with the witness "Lines 382–394 say the checker exits 0 iff all of its stated checks pass"; the frozen sentence splits the contract per program and states the failure-set iff for the per-site checker, so the defect is license-fidelity of the provenance clause, not prose-versus-implementation truth.] |

The parent's replacement judgment is therefore graded **sound in direction but
incomplete**. A blanket zero-failure gate would reject the true baseline, so
pinning the five expected failures is necessary. It is not sufficient for the
license's exact-total acceptance condition.

Canonical modes:

- **“Almost all” upgraded to “all”: not applicable.** No density or
  almost-everywhere inference is made by this re-scope.
- **Induction presupposing termination: not applicable.** No induction is a
  premise of the fidelity claim.
- **Probabilistic or averaging heuristic presented as proof: not
  applicable.** Every lot-6 decision is textual, integer-exact, or an
  exhaustive run over the stated finite inventory.
- **Circular use of a Collatz-equivalent statement: not applicable.** This lot
  compares repair surfaces with a report license; it does not close an orbit
  theorem.
- **Exceptional sets dropped from density arguments: not applicable.** No
  density argument occurs.
- **2-adic conjugacy misuse: survived on the repaired L575 surface.** The twin
  law is expressly not verbatim and changes both \(x+1\) to \(x-1\) and
  residue \(3\bmod4\) to \(1\bmod4\), with the \(5\to7\to5\) witness.
- **Finite verification cited beyond base-case coverage: refuted on the M21-X
  exit contract.** The source's enumerated range is \(3\le j\le13\), but the
  acceptance predicate checks only the failure set. Deleting all of level 13
  preserves that set and still exits 0.
- **Relaxed or averaged convergence substituted for the orbit: not
  applicable.** No convergence argument occurs.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No model
  class is classified.
- **Uniformity over an infinite family inferred from finite instances:
  survived where in scope.** L574 now limits the 89-term staircase to
  \(J=91\) and expressly demands a \(J-2\)-dependent budget in general.
- **Consequence sentences are claim surfaces: refuted.** L573's roadmap
  purports to adopt “pool4's own conditional-clear,” although that quoted
  ruling is absent from the license and contradicts the license's explicit
  whole-row verdict. M21-X's prose also overstates what its gate enforces.
- **Sequence quantifiers carry inventory bounds: survived on L574, refuted on
  the M21-X executable inventory.** The \(J=91\) fence is present in statement
  and proof. By contrast, levels \(3,\ldots,13\) are part of the per-site
  advertised inventory but are not acceptance-determining.
- **Reproducibility notes are claims: refuted.** L575's 13-check correction,
  L574's sign domain and bracketed 44-row correction, and L618's
  two-implementation sentence match the license. The `mixed_rung.md:383-393`
  note's "repaired per pool4 lot 6" provenance overstates: the failure-set
  sentence is true of the frozen gate, but that gate accepts the
  level-deletion witness which pool4's exhibited exact-totals gate rejects.
  [Corrected at attached audit 77.6: this row previously said the "exits 0
  iff" sentence itself fails under the level-deletion witness; it does not —
  the witness kills the gate's license-completeness, not the sentence's
  truth.]
- **Verdict words spelled in full: survived.** Every adjudicating surface uses
  `refuted-as-stated` or `refutation-failed` in full.
- **Certified-bracket functions fail loudly: not applicable.** No capped
  numerical enclosure is used to decide this lot.
- **A harness leg with no failing input is decoration: survived.** Eight
  planted controls each flip a distinct audit leg; the repaired-total control
  specifically removes the dynamic M21-X refutation.

The two neighbouring disciplines were also checked at their home rules. There
is no orbit-ensemble statistic to deduplicate. The evidence-tests-its-own-
clauses discipline bites exactly at M21-X: the advertised finite coverage is
printed but is not enforced by the exit predicate.

### (c) Weakest steps re-derived

1. **What pool 4 actually licenses.** The report says the L575 twin transport
   changes \(x+1\) to \(x-1\) and \(3\bmod4\) to \(1\bmod4\)
   (`report.md:490-500`), records \(15+13=28\) (`:515-540`), calls L573's
   candidate clause additional and conditional (`:638-643`), requires
   \(J=91\) or a \(J-2\)-dependent budget for L574 (`:1016-1019`), counts only
   two full L618 implementations (`:1356-1365`), and describes an M21-X
   conditional gate requiring exact advertised totals, including the five
   base failures (`:2270-2275`). These anchors were extracted before any
   target-surface classification.
2. **The four literal repair groups.** The L575 frontmatter statement block
   has SHA-256
   `0cb6d0806d3c933a968cdfb873e8e7cf3c08d0f9c88cd02bd17f890c299c9cc1`,
   identical to the pre-wave block; only its roadmap/twin/count surfaces
   changed. L574 contains the \(J=91\) fence in both statement and proof, the
   positive-\(\Delta\) count \(2{,}014{,}585\) out of \(2{,}015{,}538\), and
   the bracketed 44-row correction. L618 names exactly the author and pool-3
   implementations while retaining rational elimination as a cross-check.
   L573's statement correctly carries L575's provisional conditionality.
3. **Why an exact failure set is not an exact census gate.** Let \(F\) be the
   set of observed failure tuples and \(F_0\) the five documented base
   failures. The frozen predicate accepts exactly when \(F=F_0\). This
   implication detects added or missing failure tuples, but says nothing about
   whether every advertised passing site was visited. Therefore it cannot
   imply the claimed coverage totals without a separate inventory assertion.

### (d) Strongest attack and outcome

Two independent attacks succeeded.

First, deleting the top advertised level by changing only

```python
for j in range(3, 14):
```

to `range(3, 13)` removes all 64,754 \(j=13\) sites. The mutant prints only
81,254 certified sites, with \(T=37{,}756\) and \(H=43{,}498\), yet retains
exactly the five expected base failures and exits 0. The pristine source
prints 146,008 sites, \(T=64{,}711\), \(H=81{,}297\), five size failures and
zero witness failures. Conversely, pool 4's analytic mutation
`M = 1 if j == 7 else abs(D)` creates 104 new failures (109 total) and the
new gate correctly exits 1. Thus the repair is real but incomplete: it prices
failure identity, not finite-inventory completeness.

Second, frozen
`math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index.md:219-225`
attributes to “pool4's own conditional-clear” the sentence beginning “if the
commissioner classifies…”. That text occurs nowhere in the pool-4 report.
Pool 4 instead states at its lines 893–908 that part (e) fails under both
readings and that the only contract-compliant whole-row verdict is
`refuted-as-stated`. L573's newly explicit conditional statement survived;
the roadmap's provenance and adopted adjudication did not.

The other strongest surface attacks failed: the L575 frontmatter hash did not
move; every mirrored-law/count anchor was present; L574 carried all four
licensed corrections; and L618 named exactly the two complete carriers.

### (e) Dependency check

The sanctioned live ledger snapshot, read from parent tip
`1a6475f4f402b8044b5a38bc4a40260f64daa56f`, lists L372 as proved at tier 1
and L573, L574, L575, and L618 as proved at tier 0; none of those rows is
marked stale.

This narrow fidelity lot does not consume the tier-0 mathematical assertions
as proof premises. L575 is the expressly conditional target named on L573 and
L574, while the pages themselves say its required standing is not yet met.
L372, L573, L574, L575, and L618 identify the re-scoped surfaces; their
content is not credited at candidate standing. The frozen pool-4 report is the
mission-specified license, not a theorem premise. The pre-wave commit is used
only for byte-diff scope. Accordingly, no batch-internal result is used to
support another docket lot, and the two refutations above are direct
license/exit-contract witnesses.

### Audit checklist

All eight canonical modes and all eight named patterns are explicitly
adjudicated in (b), including not-applicable outcomes. The L575 mirrored
transport, all repaired count statements, L573 conditional statement and
roadmap attribution, L574 inventory/sign/report surfaces, L618 implementation
inventory, M21-X prose/source equivalence, live dependencies, and the exact
parent-to-pin scope were checked. The author programs `census.py`,
`independent_audit.py`, and `kill_tests.py` were rerun and printed their clean
advertised results. `per_site_certificate.py` and both bounded mutations were
run with their full output read. No staged lot-6 check was silently dropped.

### Harness and legs

Preserved under
`.fractal/main.collatz.g0.verify_corner_pool7/harness/lot6_corner_rescope/`:

- `audit.py`, containing the report-license, L575, L573, L574, L618, M21-X
  static, M21-X dynamic, and dependency legs;
- `controls.py`, with one planted flip for each of the eight legs;
- `rerun.sh`, `README.md`, and `requirements.lock`.

The verifier's route differs from the repaired author surface in the
verdict-bearing dimension: the author enumerates the complete range and then
compares failure identities; the verifier removes an entire passing level and
asks whether acceptance depends on coverage. Exact subprocess exits, integers,
text anchors, and SHA-256 decide every leg; no floating point is used.

Re-run from the repository root, with a fresh output directory:

```sh
NODE=.fractal/main.collatz.g0.verify_corner_pool7
bash "$NODE/harness/extract.sh"
git show main.collatz.g0:math/lemmas.md > /tmp/lot6_live_lemmas.md
python3 -m venv /tmp/lot6_venv
PYTHON=/tmp/lot6_venv/bin/python timeout 2400 \
  bash "$NODE/harness/lot6_corner_rescope/rerun.sh" \
  "$NODE/tmp/frozen" /tmp/lot6_live_lemmas.md /tmp/lot6_corner_rescope
```

The accepted full run printed all eight audit legs, the verdict below, all
eight intended control flips, and `LOT6 CONTROLS: 8/8 FLIPPED`.

### Verdict

**refuted-as-stated.**

L575's mirrored transport/count repairs, L573's statement conditionality,
L574's four repairs, L618's two-carrier correction, and the M21-X gate's
ability to reject added failure tuples survived. The batch nevertheless
exceeds or misses its license at two exact surfaces:

1. L573 attributes and adopts a conditional-clear that pool 4 did not make
   and in fact expressly rejected as a whole-row verdict.
2. M21-X accepts a 64,754-site coverage deletion because it gates only the
   failure set, not the exact level/site/frame totals that pool 4 licensed.

**Repair shapes.** Remove the false pool-4 quotation and adoption claim; state
instead that pool 4 refuted the whole row while the fixed-cell fragment and
new conditional statement survived, leaving any successor adjudication
author-recorded pending a fresh whole-row pass. Strengthen
`per_site_certificate.py` so acceptance also requires levels \(3,\ldots,13\)
and exact totals
`sites=146008, T=64711, H=81297, size_fail=5, wit_fail=0` (or an exact
per-level table), then make `mixed_rung.md` describe that full gate.

## Verification ordering and batch-internal citations

The binding order is lots 1 through 6, and all six were audited in that order;
none uses a later lot as support. Lot 2 does not credit lot 1 as a
passing premise: its narrow reading re-derives the needed block-boundary
inequality from Lemma A, while its literal-dependency reading records lot 1's
failed batch standing. Lot 3 consumes no batch-internal premise. Lot 4
consumes only external L328 and does not credit an earlier docket lot. Lot 5
re-derives the WR constants and determinant facts it cross-reads from lot 4;
lot 4 is not credited as support. Lot 6 compares its targets directly with
the pool-4 license and credits none of lots 1–5. No batch-internal citation
has been credited at candidate standing.

## Pooled verdict summary

| Dependency order | Lot | Verdict |
| ---: | --- | --- |
| 1 | L619 second cycle | **refuted-as-stated** |
| 2 | cover-pricing walling brick | **refuted-as-stated** |
| 3 | signed residual-carry first lemma | **refuted-as-stated** |
| 4 | demand-set package | **refuted-as-stated** |
| 5 | HR pair | **refuted-as-stated** |
| 6 | corner re-scope batch | **refuted-as-stated** |

## Debts (staged-but-unrun checks, named exactly)

No lot-1, lot-2, lot-3, lot-4, or lot-5 check was staged and silently dropped. The
repaired lot-1 audit and all eight controls were run and their printed outputs
read. For lot 2, all nine frozen-engine invocations (eight engines), the
extraction carrier, all six independent adjudication legs, and all eight
verifier controls were run and their printed outputs read. For lot 3, the
frozen engine, all six independent mathematical/scope legs, all three fence
legs, all four accepted author-coverage mutations, and all fourteen verifier
controls were run and their printed outputs read. For lot 4, all four scoped
frozen engines, seven author controls, eight adjudicating legs, sixteen
source/payload mutations, and twelve verifier controls were run and their
printed outputs read. For lot 5, all four frozen engines, seven advertised
author controls, six adjudicating legs, thirteen source mutations, and
thirteen verifier controls were run and their printed outputs read. For lot 6,
the three auxiliary author programs, pristine per-site program, both per-site
mutations, eight adjudicating legs, and all eight verifier controls were run
and their printed outputs read. No docket lot or staged check remains hidden
as debt.
