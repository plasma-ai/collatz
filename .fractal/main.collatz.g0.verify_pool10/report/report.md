# Pooled fresh-context verification report

**Vehicle:** `verify_pool10`  
**Branch:** `main.collatz.g0.verify_pool10`  
**Frozen pin:** `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`  
**Docket order:** universal ladder; 2-adic depth wall; theta-phase
certificate; L620 survival-density law.  This filing adjudicates Lot 1 only.
The subject remains a tier-0 candidate until the commissioner grades this
report; this verifier moves no tier.

The following frozen, pin-rooted paths were read:

- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/_index.md`;
- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/universal_ladder_lemma.md`;
- the adjacent `universal_ladder_adversarial.md`,
  `universal_ladder_audit.py`, `universal_ladder_audit_results.json`, and
  `universal_ladder_audit_run.log`;
- the adjacent evidence `_index.md`, `formulation.md`, and
  `falsifier_report.md`, for the route claims that consume the candidate;
- `d4dcc55e…:/wiki/nodes/verify.md`, `/wiki/approach_vetting.md`, and
  `/wiki/nodes/node_authoring.md` for the report and evidence contracts.

The only live corpus read was the sanctioned dependency command
`git show main.collatz.g0:math/lemmas.md` at filing time.

## Independence

- **First-PLAN subscription check:** `fractal radio subs` printed exactly the
  header `sub_id,node,target,channel,created_at` and no row.  The same empty
  table was re-read during EXECUTE.  No subscription was created.
- **Inbox:** the radio-first command
  `fractal radio messages --json --body` printed `0 unread (0 total; --all
  shows everything)` and `[]`.  There were no arrival UUIDs and no KILL/STOP.
- **Committed-clean PREPARE fact:** `git status --porcelain` printed only
  `?? .fractal/main.collatz.g0.verify_pool10/`, the node seed awaiting its
  first commit.  `git rev-parse -q --verify MERGE_HEAD` produced no hash and
  exited 1; `git diff --check HEAD` and
  `git log --merges main.collatz.g0..HEAD` printed nothing.  Thus no tracked
  overlay, conflict, or merge commit entered the judged world.
- **Invariant merge-base PREPARE fact:** both HEAD and
  `git merge-base HEAD main.collatz.g0` printed
  `00703a1c78a4a18e7a8556277012b3b1a1ce92ce`, the recorded baseline.
- **Resolving pin PREPARE fact:**
  `git cat-file -e d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`
  exited 0 with no output.
- **Archive PREPARE fact:** `git archive` of that pin extracted under the
  node's scratch `tmp/frozen/`; the printed root inventory was `AGENTS.md`,
  `CLAUDE.md`, `README.md`, `helm`, `lean`, `math`, `tools`, `wiki`.  Every
  lot read above came from that extraction, never a working tree.

## Lot 1 (a) Restatement

Use the shortcut map convention

\[
T(n)=\begin{cases}n/2,&n\text{ even},\\(3n+1)/2,&n\text{ odd}.
\end{cases}
\]

For every pair of integers `1 <= K <= A`, put `h=A-K`.  A cell word is a
strictly increasing tuple `0 <= q_0 < ... < q_{K-1} < A`, with carry

\[
S(q)=\sum_{i=0}^{K-1}3^{K-1-i}2^{q_i},\qquad m_K=3^K-2^K.
\]

After scaling deviations by `2^(K-3)`, the portion strictly below

\[
B(A,K)=\min\{4(2^{h+1}-1),\;8((3/2)^{K+1}-1)\}
\]

is exactly the cell-independent ordered set

\[
U\cap[0,B),\qquad
U=\left\{4\sum_{j\ge0}(3/2)^j(2^{e_j}-1):
e_0\ge e_1\ge\cdots\ge0,\ e\text{ finitely supported}\right\}.
\]

The cap is deliberately cell-dependent and the boundary is deliberately
excluded.  At the stated corner cell, the height cap is the first cap.  The
eight sequences `(h,h-4,1^r)`, `0 <= r <= 7`, give eight distinct spectrum
values strictly above every live target and strictly below that cap.  Thus the
local spectrum ruler is universal there; deciding whether a distinguished
target hits it remains the displacement problem.  Neither the lemma nor its
route consequence asserts target avoidance or L526.

## Lot 1 (b) Checklist verdicts

### Eight canonical modes

1. **“Almost all” upgraded to “all” — clear.**  Universality for every cell
   follows from a bijection and two monotone obstruction inequalities.  The
   bounded program is corroboration, not the quantifier source.
2. **Induction presupposing termination — not applicable.**  There is no orbit
   induction or termination premise.
3. **Probabilistic/averaging heuristic as proof — not applicable.**  Every
   decision is an exact identity or rational inequality.
4. **Circular use of a Collatz-equivalent statement — clear.**  The proof is a
   finite-word identity.  The route explicitly leaves displacement membership
   and L526 open.
5. **Exceptional sets dropped from density arguments — not applicable.**  No
   density statement occurs.
6. **2-adic conjugacy misuse — clear.**  Least 2-adic valuation is used only to
   show injectivity of a finite carry encoding; no shift-space conclusion is
   transported to integer orbits.
7. **Finite verification overreach — clear.**  The author calls its engine
   bounded and supplies a quantified paper argument.  The independent leg also
   labels its domain `1 <= K <= A <= 14` rather than extrapolating it.
8. **Relaxed/averaged convergence replacing an orbit — not applicable.**

### Eight named patterns

1. **Model-class transport instead of entailment — not applicable.**  No
   axiom-system or certificate-class extension is classified.
2. **Infinite-family uniformity from finite samples — clear.**  For an
   arbitrary `(A,K)`, the proof shows that every sequence excluded by height
   costs at least `B_H` and every sequence excluded by support costs at least
   `B_L`.  Constants and the moving cap's dependence on `(A,K)` are explicit.
3. **Consequence sentences as claim surfaces — clear, with scope checked.**
   Eight exhibited values imply that the eight nearest successors are below
   the cap.  Prefix equality then makes both successors and available
   predecessors values of the same ruler `U`.  The route's “decision content
   migrates” sentence is the exact equivalence between target membership and
   displacement membership in `U`, not a non-hit theorem; its
   displacement-tautology fence remains in force.
4. **Sequence quantifiers without inventory bounds — clear.**  `U` requires
   finite support; the cell has explicit height `h` and length `K`; the corner
   rung family uses nine positions at most and records `K>=9`, `h>=8`; live
   targets carry the explicit bound `x<=X*`.
5. **Reproducibility notes are claims — clear with a documentation
   qualification.**  The frozen page gives no literal command line for this
   particular engine.  Reconstructing its uniquely accepted parser values and
   running, from the worktree root,
   `python3 .fractal/main.collatz.g0.verify_pool10/tmp/frozen/math/spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/universal_ladder_audit.py --max-K 10 --max-height 6 --output .fractal/main.collatz.g0.verify_pool10/tmp/execute/author_universal_ladder_results.json`
   printed 48 cells, 31,696 identity checks, 125,399 expanded prefix values,
   the five committed rational margins, and
   `UNIVERSAL_LADDER_AUDIT_OK`, then exited 0.  The missing literal command is a
   reproducibility-documentation omission, not a mismatched result.
6. **Verdict words spelled in full — clear.**  This report uses only
   `refutation-failed` and `refuted-as-stated` in their defined senses.
7. **Certified-bracket functions fail loudly — not applicable.**  No iterative
   enclosure or printed-decimal decision occurs.
8. **Harness leg with no failing input — clear for the preserved verifier leg,
   with an author-engine hardening caveat.**  A scratch mutation of the
   author's load-bearing identity assertion produced `AssertionError` and
   inner exit 1 under the ordinary recorded interpreter.  The author engine
   files no native planted-control mode and implements its gates with Python
   `assert`: rerunning that false mutation under `python3 -O` disabled the
   gates, printed `UNIVERSAL_LADDER_AUDIT_OK`, and exited 0.  Thus its evidence
   is valid only under the unoptimized invocation actually rerun, not robust to
   optimization.  The independent keeper uses explicit exceptions and has
   three planted controls; each traverses the real comparison path and exits 1
   with an exact witness.

The dedupe-before-testing rule is not applicable because no orbit ensemble or
hypothesis test occurs.  The evidence-tests-its-own-clauses rule is met by the
combined legs: the keeper independently tests omitted small-cell edges, strict
cap handling, the corner rung formulas, and their inventories.  It would go
red on a false anchor, cap convention, or rung.

## Lot 1 (c) Weakest steps re-derived

1. **The all-cell bijection and identity.**  Set `d_i=q_i-i` and
   `e_j=d_{K-1-j}`.  Strict increase of `q` is equivalent to
   `h>=e_0>=...>=e_{K-1}>=0`, with a two-sided inverse.  The geometric identity

   \[
   m_K=\sum_{i=0}^{K-1}3^{K-1-i}2^i
   \]

   gives, after subtracting and reversing the index,

   \[
   \frac{S(q)-m_K}{2^{K-3}}
   =4\sum_{j=0}^{K-1}(3/2)^j(2^{e_j}-1).
   \]

   This proves the cell description without sampling any `(A,K)`.  It also
   gives the needed injectivity: pad two finite sequences into one sufficiently
   large common cell.  Equality of their `Phi` values gives equality of their
   carries.  The least 2-adic valuation of a carry is `q_0`; after subtracting
   `3^(K-1)2^(q_0)`, the next least valuation is `q_1`, and iteration recovers
   the whole word.  Hence distinct sequences give distinct ladder rungs.

2. **Both obstructions and the half-open boundary.**  A sequence too high has
   `e_0>=h+1`, so its value is at least `B_H`.  A sequence too long has
   `e_0,...,e_K>=1`, so its value is at least
   `4 sum_{j=0}^K(3/2)^j=B_L`.  Therefore a universal value strictly below
   `min(B_H,B_L)` satisfies both cell inventories.  Conversely, the identity
   puts every cell value in `U`.  At equality the forbidden sequences
   `(h+1)` or `(1^{K+1})` attain the cap, so replacing `<B` by `<=B` is false;
   the keeper control exhibits `(A,K,B)=(1,1,4)` and the missing value `4`.

3. **Corner caps and eight rungs.**  Scaling by `2^(K-3)` gives
   `D_H=2^A-2^(K-1)` and `D_L=3^(K+1)/2-2^K`.  The held floor and
   `T=3^K/Delta` imply `Delta/3^K=1/T<=1/t0<1/1000`; with `K>=9`, the exact
   positive margin
   `499/1000-(2/3)^9=9309817/19683000` is more than sufficient for
   `D_H<D_L`.  Also `500 X* < 767 t0`, with cross-product margin
   `466724291372925669367`.  Only `T>=t0` is needed to conclude
   `x/T<767/500`; the proof page writes the stronger `T>t0`, a harmless
   non-load-bearing strengthening.

   Formally dividing by `2^K`, the first rung is
   `(35/64)2^h-5/4`.  Its margin above the target bound is already
   `523/500` at `h=8`.  The seven increments total `18531/512<37`, while the
   remaining height-cap margin after them is already `11549/512>0` at `h=7`.
   Since the eight sequences are distinct, nonincreasing, and use at most nine
   entries, they furnish eight actual rungs strictly inside the cap.

## Lot 1 (d) Strongest attack

The strongest mathematical attack targeted the quantifiers the author's
bounded engine omits and the exact cap boundary.  The independent leg built
every cell directly from bit masks for all `1 <= K <= A <= 14`, including
`K=1,2` and `A=K`, evaluated each carry by a Horner recurrence, and independently
generated `U` by recursive integer partitions bounded only by exact value
comparisons.  It found equality in all 105 cells, over 32,752 distinct cell
words and 2,272 in-prefix values.  Closing the cap immediately failed at
`(A,K,B)=(1,1,4)`, proving that the attack reaches the vulnerable boundary.

The second attack treated the route's consequence as a possible disguised
containment proof.  It is not: below the cap the spectrum becomes the fixed
ruler `U`, but the literal target displacement still chooses its insertion
position and membership.  The page says this problem remains open and bans
re-reading that displacement as a decision.  Thus no conclusion is smuggled
past the route's tautology fence.

The exit-gating attack also found a reproducible engineering weakness, not a
mathematical counterexample: the author engine's assertions catch a false
identity in its ordinary invocation (exit 1), but `python3 -O` erases those
assertions and lets the same mutation print OK (exit 0).  The preserved verifier
leg does not use `assert` for verdict gates.

The preserved leg is
`report/harness/lot1_universal_ladder/verify_lot1.py`, with exact commands in
`RERUN.md`.  Normal output was:

```text
EXHAUSTIVE_PREFIX_OK A=1..14 cells=105 distinct_cell_words=32752 in_prefix_values=2272
CORNER_ARITHMETIC_OK ratio_cross_margin=466724291372925669367 lower_margin_h8=523/500 tail_over_2K=18531/512 upper_margin_h7=11549/512 support_margin_k9=9309817/19683000 rungs=8
LOT1_REFUTATION_FAILED
```

The controls printed the following exact failures and each exited 1:

```text
closed-cap: prefix mismatch A=1 K=1 B=4; cell_only=[] universal_only=[Fraction(4, 1)]
wrong-anchor: prefix mismatch A=1 K=1 B=4; cell_only=[Fraction(-8, 1)] universal_only=[Fraction(0, 1)]
wrong-rung: rung D0 identity: got (19/32)*2^h + (-5/4)
```

This leg is structurally disjoint from the author's combination enumeration:
mask/Horner cell construction, recursively value-bounded partitions, and
formal coefficient pairs replace the author's two coordinate enumerations.
No author module is imported and no float controls a verdict.

## Lot 1 (e) Dependency check

At filing time the sanctioned live-ledger read reported:

| Row | Role in this lot | Live status/tier | Stale mark |
|---|---|---|---|
| L2 | Carry-sum/cycle-target interpretation on the shortcut map | proved, tier 2 | none |
| L369 | Corner slice and admissible-target context used by the route | proved, tier 1 | none |
| L370 | Exact corner `(K,A)`, `t0`, `X*`, and live-window endpoint | proved, tier 1 | none |
| L371 | Exact `T=3^K/Delta` and cell coordinates | proved, tier 1 | none |

The universal-prefix equality itself is elementary from its displayed
definitions and consumes no corpus claim.  The corner application consumes the
L370 constants and L371 identity; its `Delta/3^K<1/1000` bound follows from
those tier-1 data using `T>=t0>1000`, so it does not need tier-0 L619's stronger
nonintegrality observation.  L2/L369 support the route-level interpretation of
the spectrum and live targets.

L5, L118, and L167 are barrier/refutation targets, not premises.  L526 is the
open theorem the route seeks, not a premise.  L618, L619, and L620 are tier-0
instruments and are not used.  There is no batch-internal dependency and no
tier-0 load-bearing citation.

**Lot 1 verdict: refutation-failed.**  The universal-prefix lemma and its
properly scoped corner/route consequence survived the stipulated attacks.
This verdict does not prove displacement avoidance and does not move a tier.

**Consequence routing if the commissioner accepts the pass:** the shape layer
is decision-empty at the demand and all decision content migrates to the
DISPLACEMENT layer; the commissioner and R3 crew consume this verdict.
