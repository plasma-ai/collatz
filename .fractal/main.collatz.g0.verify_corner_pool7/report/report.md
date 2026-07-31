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
8. **Anchoring control.** The pool-4 first-cycle report was not read. No author
   plan, memory, or sibling report informed this verdict.
9. **Current-stamp predecessor.** EXECUTE found a `77.4` record and partial
   lot-4 harness left by a dead predecessor. Its record stamp and file
   inventory were inspected only to identify the collision, then the whole
   surface was moved intact under
   `tmp/execute/prev/predecessor_77_4_20260731T040430Z/`. No source file,
   result, or classification was copied. The frozen tree was re-extracted,
   the harness was recreated from blank paths, and every mathematical,
   mutation, author-control, and dependency result was rerun before use.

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

PENDING — not read in this pass.

### (b) Item-by-item audit verdict

PENDING.

### (c) Weakest steps re-derived

PENDING.

### (d) Strongest attack and outcome

PENDING.

### (e) Dependency check

PENDING.

### Audit checklist

PENDING.

### Harness and legs

PENDING.

### Verdict

PENDING.

## Lot 6 — corner re-scope batch vs pool4 license

### (a) Claim restated

PENDING — not read in this pass. The pool-4 report remains unread.

### (b) Item-by-item audit verdict

PENDING.

### (c) Weakest steps re-derived

PENDING.

### (d) Strongest attack and outcome

PENDING.

### (e) Dependency check

PENDING.

### Audit checklist

PENDING.

### Harness and legs

PENDING.

### Verdict

PENDING.

## Verification ordering and batch-internal citations

The binding order is lots 1 through 6. Lots 1, 2, 3, and 4 were audited in that
order and none uses a later lot as support. Lot 2 does not credit lot 1 as a
passing premise: its narrow reading re-derives the needed block-boundary
inequality from Lemma A, while its literal-dependency reading records lot 1's
failed batch standing. Lot 3 consumes no batch-internal premise. Lot 4
consumes only external L328 and does not credit an earlier docket lot.
Lots 5–6 remain unread and unadjudicated. No batch-internal citation has been
credited at candidate standing.

## Debts (staged-but-unrun checks, named exactly)

No lot-1, lot-2, lot-3, or lot-4 check was staged and silently dropped. The
repaired lot-1 audit and all eight controls were run and their printed outputs
read. For lot 2, all nine frozen-engine invocations (eight engines), the
extraction carrier, all six independent adjudication legs, and all eight
verifier controls were run and their printed outputs read. For lot 3, the
frozen engine, all six independent mathematical/scope legs, all three fence
legs, all four accepted author-coverage mutations, and all fourteen verifier
controls were run and their printed outputs read. For lot 4, all four scoped
frozen engines, seven author controls, eight adjudicating legs, sixteen
source/payload mutations, and twelve verifier controls were run and their
printed outputs read. Lots 5–6 are the remaining mission docket, expressly
outside this one-lot EXECUTE pass, not hidden check debt.
