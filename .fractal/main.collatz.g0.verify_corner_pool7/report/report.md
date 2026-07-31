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
2. **Merge-base.** The first-iteration baseline and the re-read merge-base were
   both `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`. This node had no own commit
   at the time of the lot read.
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
   because no row existed. No subscription was added.
6. **Inbox.** PREPARE and PLAN recorded zero arrivals. EXECUTE's passive
   `fractal radio messages --json` listing printed `[]` and
   `0 unread (0 total)`. Arrival UUID log: none. No inbox message was opened,
   replied to, or acted on.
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
discriminating row (f) (its `(3x+1) % 4 == 0` conjunct fails on any
non-1-mod-4 residue class), exercised through the rerun, and by the
re-derivation in (c)(3) — no independent verifier leg or planted control
targets the mod-4 clause. The non-discriminating landing row belongs only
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
mutated probe; the harness summary line counts all five as attack legs — an
overcount noted at audit), the evidence-surface finding, disjointness
statement, and summary.

**Structural disjointness.** The author's tail route enumerates every complete
binary word as an integer and examines all of its prefixes. The verifier fixes
\((k,f,r,e)\), generates the positions of the \(r\) odd symbols by
`itertools.combinations`, directly minimizes the exact rational tail within
that fibre, and compares its unique minimizer with the closed form. These
routes do not share word decoding, prefix accumulation, or enumeration
direction.

**Planted controls.** The control run catches all seven planted failures:
author constant \(K\mapsto K+1\); odds-first tail order replaced by
evens-first; flipped \(K\)-parity; deletion of nonminimum cycle rotations;
predicate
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

The binding order is lots 1 through 6. Lot 1 was audited first and does not use
any later lot as support. Lots 2–6 remain unread and unadjudicated. No
batch-internal citation has been credited at candidate standing.

## Debts (staged-but-unrun checks, named exactly)

No lot-1 check was staged and silently dropped. Both preserved lot-1 commands
were run and their printed outputs read. Lots 2–6 are the remaining mission
docket, expressly outside this one-lot EXECUTE pass, not hidden lot-1 check
debt.
