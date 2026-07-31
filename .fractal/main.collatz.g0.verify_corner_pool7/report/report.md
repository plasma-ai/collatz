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

  No signed-residual, demand-set, HR, or pool-4 report page was opened.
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
   `MERGE_HEAD`, and no branch merge commit.
2. **Merge-base.** The first-iteration baseline and the re-read merge-base were
   both `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`. Lot 2's PREPARE re-read the
   same hash after this node's own lot-1 commit; the cause was outward work
   only and the base remained unmoved.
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
   table. No subscription was added.
6. **Inbox.** PREPARE and PLAN recorded zero arrivals. EXECUTE's passive
   `fractal radio messages --json` listing printed `[]` and
   `0 unread (0 total)`. Lot 2 repeated the same passive result. Arrival UUID
   log: none. No inbox message was opened, replied to, or acted on.
7. **No integration.** No merge, pull, fetch, push, or checkout of another
   branch occurred. Parent movement was observed only through the sanctioned
   read-only ledger query.
8. **Anchoring control.** The pool-4 first-cycle report was not read. No author
   plan, memory, or sibling report informed this verdict.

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

## Lot 4 — demand_set (DE(b) = HR ∧ WR ∧ CP)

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

The binding order is lots 1 through 6. Lots 1 and 2 were audited in that order
and neither uses a later lot as support. Lot 2 does not credit lot 1 as a
passing premise: its narrow reading re-derives the needed block-boundary
inequality from Lemma A, while its literal-dependency reading records lot 1's
failed batch standing. Lots 3–6 remain unread and unadjudicated. No
batch-internal citation has been credited at candidate standing.

## Debts (staged-but-unrun checks, named exactly)

No lot-1 or lot-2 check was staged and silently dropped. The repaired lot-1
audit and all eight controls were run and their printed outputs read. For lot
2, all nine frozen-engine invocations (eight engines), the extraction carrier,
all six independent adjudication legs, and all eight verifier controls were
run and their printed outputs read. Lots 3–6 are the remaining mission docket,
expressly outside this one-lot EXECUTE pass, not hidden check debt.
