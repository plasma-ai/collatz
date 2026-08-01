# Pooled fresh-context verification report

**Vehicle:** `verify_pool10`  
**Branch:** `main.collatz.g0.verify_pool10`  
**Frozen pin:** `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`  
**Docket order:** universal ladder; 2-adic depth wall; theta-phase
certificate; L620 survival-density law.  This filing adjudicates Lots 1--3.
Lot 1 remains a tier-0 candidate until the commissioner grades this report;
Lots 2 and 3 are refuted below.  This verifier moves no tier.

The following frozen, pin-rooted paths were read:

- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/_index.md`;
- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/universal_ladder_lemma.md`;
- the adjacent `universal_ladder_adversarial.md`,
  `universal_ladder_audit.py`, `universal_ladder_audit_results.json`, and
  `universal_ladder_audit_run.log`;
- the adjacent evidence `_index.md`, `formulation.md`, and
  `falsifier_report.md`, for the route claims that consume the candidate;
- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/padic_depth_wall.md`;
- its complete `evidence/padic_depth_wall/` tree: `_index.md`, `main.py`,
  `resolve_check.py`, and `sieve_calibration.py`;
- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/theta_phase_certificate/_index.md`;
- its complete evidence tree, `evidence/_index.md` and `evidence/main.py`;
- `d4dcc55e…:/math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index.md`
  for the filed consequence sentences;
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

### Lot 2 isolation recheck

- **Subscriptions and inbox:** `fractal radio subs` again printed its header
  only.  The radio-first EXECUTE command `fractal radio messages --json`
  printed `0 unread (0 total; --all shows everything)` and `[]`.  No arrival
  UUID and no KILL/STOP existed; no subscription was created.
- **Committed-clean:** `git status --porcelain` printed nothing;
  `git rev-parse -q --verify MERGE_HEAD` printed no hash and exited 1; and
  `git log --merges main.collatz.g0..HEAD` printed nothing.  HEAD was this
  verifier's own prior filing commit `375ea578…`; no upstream bytes entered.
- **Invariant merge-base:** `git merge-base HEAD main.collatz.g0` printed
  `00703a1c78a4a18e7a8556277012b3b1a1ce92ce`, exactly the first-iteration
  baseline.
- **Resolving pin and archive:**
  `git cat-file -e d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`
  exited 0 with no output; `git archive d4dcc55e… | tar -tf -` exited 0; and
  the re-read extraction printed the same eight-root inventory.  Every Lot 2
  source was read under `tmp/frozen/`, never from `math/`, `wiki/`, or an
  author worktree.

### Lot 3 isolation recheck

- **Subscriptions and inbox:** `fractal radio subs` printed its header only;
  the table was empty.  The radio-first EXECUTE command
  `fractal radio messages --json` printed `0 unread (0 total; --all shows
  everything)` and `[]`.  There was no arrival UUID and no KILL/STOP; no
  subscription was created.
- **Committed-clean:** PREPARE's `git status --porcelain` printed nothing;
  `git rev-parse -q --verify MERGE_HEAD` printed no hash and exited 1; and
  `git log --merges main.collatz.g0..HEAD` printed nothing.  HEAD was this
  verifier's own Lot 2 filing commit `2756d084…`; no upstream byte entered.
- **Invariant merge-base:** `git merge-base HEAD main.collatz.g0` printed
  `00703a1c78a4a18e7a8556277012b3b1a1ce92ce`, exactly the first-iteration
  baseline.
- **Resolving pin and archive:** `git cat-file -e
  d4dcc55ec53b488eb8d590eaab41c065ebfebbc7` exited 0 with no output, and
  PREPARE's `git archive d4dcc55e… | tar -tf -` pipeline exited 0/0.  EXECUTE
  made a new targeted archive extraction; it printed the exact pin, the five
  extracted paths, and their SHA-256 hashes.  The frozen engine hash was
  `865b0fc3915916d5ab314fbce4c431aa3492c923fd71fd32fd63db9f18869d7e`.
  Every Lot 3 source was read from that extraction, never a working tree.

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

## Lot 2 (a) Restatement

Use the same shortcut map

\[
T(n)=\begin{cases}n/2,&n\text{ even},\\(3n+1)/2,&n\text{ odd}.
\end{cases}
\]

For integers `1 <= k <= a`, the cell carry set is

\[
C(a,k)=\left\{\sum_{j=1}^k3^{k-j}2^{q_j}:
0\le q_1<\cdots<q_k\le a-1\right\}.
\]

The frozen page makes seven claims.

1. At its pivot `(a,k)` and `H=a-k+1`, reduction modulo `2^H` has every
   nonzero residue and not zero.  Exactly the `H` singleton low subsets have
   multiplicity one; their literal carries are
   `2^H(3^(k-1)-2^(k-1))+3^(k-1)2^s`.  The sum of the multiplicity-one
   residues after translation by `t` is
   `-3^(k-1)+Ht (mod 2^H)`, which identifies `t` because `H` is odd.
2. At every depth `1 <= h <= a`, a low-position subset `R` has injective code
   `F_{k,h}(R)`.  Its fiber in `C(a,k)` has exactly
   `binom(a-h,k-|R|)` members when the remaining high positions fit, and zero
   otherwise.  When `h <= k`, these codes biject with all residues modulo
   `2^h`; Theorem 1 is the case `h=a-k+1` under the pivot inequalities.
3. The twisted peel modulo `2^N` bijects residues with subsets of `[0,N)`.
   Applied to `-x`, for positive odd `x`, its positions are exactly the times
   below `N` at which the literal `T`-orbit is odd.  At `N=A`, peel length `K`
   plus the displayed integer carry identity is equivalent to closure at cell
   `(K,A)`.
4. A depth-`h` one-block support test has unconditioned strength at most
   `h <= a`, whereas the other 91 balanced source blocks contribute at least
   `91k/2` bits.  Thus a density-only union bound has exact deficit
   `(91k-2a)/2` bits, safely greater than `9.8155e19`, and source/strength
   shortfall greater than `28.70`.
5. Modulo `3^m`, a carry sees only its `m` largest exponent positions.  For a
   closing word their co-depths give
   `x = sum_i 3^i 2^(-d_i) (mod 3^m)`.  The page further claims that `m=47`
   is the *least* depth pinning a corner minimum exactly, and describes this
   decode as branching rather than bijective.
6. If `A >= 6m`, the co-depth sums in Theorem 5 fill exactly the units modulo
   `3^m`; hence that depth excludes only multiples of 3.
7. If `gcd(M,6)=1` and `M <= min(k,a-k)+1`, the image of `C(a,k)` modulo `M`
   is the whole ring.  The proof embeds a Boolean cube of `s=min(k,a-k)`
   unit increments and grows its subset-sum image by at least one residue per
   increment.

The page then uses these statements, L573, L5, L619, and adjacent wall prose
to say that the local directions are closed and that only a global oriented
full-modulus comparison remains.  Those consequence sentences are included as
claim surfaces; they are not silently identified with Theorems 1--7.

## Lot 2 (b) Checklist verdicts

### Eight canonical modes

1. **“Almost all” upgraded to “all” — clear for Theorems 1, 2, 3, 6, and
   7.**  Their generality comes from arbitrary-subset, finite-lift, or sumset
   arguments, not the bounded tables.  Theorem 5(iii) fails for a different,
   exact endpoint reason recorded below.
2. **Induction presupposing termination — not applicable.**  The peel's
   valuations strictly increase below a fixed `N`; the 3-adic construction has
   exactly `m` stages; the covering induction has exactly `s` increments.
3. **Probabilistic/averaging heuristic as proof — hit on the page-wide closure
   prose, not on Theorems 1--7.**  Section 4a labels its entropy numbers
   heuristic, correctly.  But the later sentence that the 3-adic direction is
   closed “by cost at the only depth that is not feasible” has no proved cost
   lower bound for the entire interval `A/6 < m < K`; the small-analogue
   calibration and an approximate `binom(A,K)` tree price do not prove that
   consequence.
4. **Circular use of a Collatz-equivalent statement — clear.**  Theorem 3
   openly identifies the peel with orbit simulation and does not use that
   identification to prove cycle nonexistence.  The cycle clause retains both
   peel length and the exact integer closure identity.
5. **Exceptional sets dropped from density arguments — not applicable.**
   Theorem 4 explicitly prices an unconditioned residue density rather than a
   distributional statement about source images.
6. **2-adic conjugacy misuse — clear.**  Only the finite parity-word
   bijection modulo `2^N` is used.  No property of arbitrary 2-adic shift
   orbits is transported to positive integer trajectories.
7. **Finite verification overreach — clear for the seven formal arguments.**
   The author tables are corroboration and the proofs are quantified.  The
   15-cell Section 5a calibration is labeled computational evidence.  It does
   not repair Theorem 5(iii)'s missing endpoint comparison.
8. **Relaxed/averaged convergence replacing an orbit — not applicable.**

### Eight named patterns

1. **Model-class transport instead of entailment — not applicable.**
2. **Infinite-family uniformity from finite samples — clear for the formal
   theorems.**  Theorem 2's least-symmetric-difference proof, Theorem 6's
   six-integer windows, and Theorem 7's unit-translation lemma carry the
   quantifiers.  The page's high-depth cost synthesis is excluded from this
   verdict and is the consequence hit above.
3. **Consequence sentences as claim surfaces — hit.**  First, Theorem 5(iii)'s
   “least depth 47” consequence omits the other half of the interval
   comparison and is false: `X* < 2*3^46`.  Second, Theorem 6 proves saturation
   only for `m <= A/6`; it does not prove that only a depth near `K` can bite.
4. **Sequence quantifiers without inventory bounds — hit in prose, clear in
   theorems.**  The formal inventories are `h<=a`, `m<=K`, `A>=6m`, and
   `M<=min(k,a-k)+1`.  “Every feasible depth” has no mathematical definition,
   and cannot extend Theorem 6 across `A/6 < m < K`.
5. **Reproducibility notes are claims — hit on one of three engines.**  Fresh
   frozen-byte runs were:

   ```text
   nice -n 15 python3 <FROZEN>/evidence/padic_depth_wall/main.py \
     .fractal/main.collatz.g0.verify_pool10/tmp/lot2_author_runs/main_1442
   checks=19 failures=0
   status=pass

   nice -n 15 python3 <FROZEN>/evidence/padic_depth_wall/resolve_check.py \
     .fractal/main.collatz.g0.verify_pool10/tmp/lot2_author_runs/resolve_1442
   checks=12 failures=0
   status=pass

   nice -n 15 python3 <FROZEN>/evidence/padic_depth_wall/sieve_calibration.py \
     .fractal/main.collatz.g0.verify_pool10/tmp/lot2_author_runs/sieve_1442 \
     --max-a 24
   cells=15
   2-adic sieve at h=a is exactly the cycle test on every cell: False
   cells where head/tail consistency beats BOTH sides alone: []
   status=pass
   ```

   The first two engines returned 0 through explicit aggregate gates.  The
   third returns 0 and prints `status=pass` unconditionally.  A scratch
   one-line mutation changed the two positive-cycle outputs from `[1]` to
   `[1001]`; it still printed pass and exited 0.  Thus its numbers were read
   and agree in the unmutated run, but its advertised terminal verdict is not
   evidence.
6. **Verdict words spelled in full — clear.**  The overall verdict below is
   **refuted-as-stated**; surviving subclauses are explicitly called
   **refutation-failed**.
7. **Certified-bracket functions fail loudly — clear, with a decimal-direction
   warning.**  Fixed-term series have explicit rational tails; the
   square-and-compare engine raises on interval straddling.  `main.py` displays
   nearest-rounded `9.8156e+19` and `28.71` under descriptive keys; neither is
   a safe lower bound.  `resolve_check.py` correctly prints the exact-side
   values `9.815594e+19`, `28.7073` and calls the larger decimals overstatements.
   The pinned theorem uses the safe lower constants `9.8155e19` and `28.70`.
8. **A harness leg with no failing input is decoration — hit for the author
   calibration leg; clear for the preserved verifier leg.**  Mutating the
   expected `H` in `main.py` and equation (6) in `resolve_check.py`, then
   running under `python -O`, produced one failure and exit 1 in each case.
   The calibration mutation above exited 0.  The keeper has four controls,
   all on normal decision paths and all exiting 1 under `-O`.

The dedupe-before-testing discipline is not applicable: Section 5a performs
exact per-cell censuses and makes no significance claim over a merged-orbit
ensemble.  The evidence-tests-its-own-clauses discipline is **violated** twice:
the calibration engine has no aggregate gate, and both mathematical engines
check `3^47>X*` and `3^46<t0` without testing the load-bearing missing inequality
`X*<2*3^46`.  That omission is exactly where Theorem 5(iii) falls.

## Lot 2 (c) Weakest steps re-derived

1. **Theorem 4's exponent bookkeeping.**  In the balanced 92-block frame, each
   of the 91 non-pivot blocks has `A_i>=a`, `K_i<=k+1`, and `K_i>=k`.  The exact
   positive integer

   \[
   a^2-2(k+1)^2
   =2558389371806087854029259416928767809
   \]

   gives `a/(k+1)>sqrt(2)`.  Since
   `binom(n,m)>= (n/m)^m`, every source factor exceeds `2^(k/2)`, hence
   `|P|>2^(91k/2)`.  A nonempty support modulo `2^h` has density at least
   `2^-h`, so its unconditioned strength is at most `h<=a`.  Therefore the
   density-only deficit is exactly

   \[
   \frac{91k}{2}-a
   =\frac{196311882671417699093}{2}
   =98155941335708849546\tfrac12.
   \]

   Exact cross-products give
   `9.8155e19 < deficit < 9.8156e19` and
   `28.70 < (91k/2)/a < 28.71`.  This validates the frozen theorem's safe
   directions, while rejecting the larger rounded displays as lower bounds.

2. **Theorem 3's `u_j=3^j w_j` identification.**  Multiplication by the odd
   unit `3^j` preserves `v_2` modulo `2^N`, and the peel recurrence becomes

   \[
   u_j=3u_{j-1}-2^{r_j}.
   \]

   If `u_{j-1}=2^r m` with `m` odd, then
   `u_j=2^r(3m-1)` is divisible by `2^(r+1)`.  Thus the positions strictly
   increase and the process stops within `N` positions.  Telescoping recovers
   `y=sum_j 3^{-j}2^{r_j}`; two different subsets are distinguished at their
   least symmetric-difference position, proving the finite bijection.  Starting
   with `u_0=-x`, if
   `x_{j+1}=(3x_j+1)/2^{v_j}` and `sigma_j=sum_{i<=j}v_i`, induction gives
   `u_j=-2^{sigma_j}x_{j+1}`.  Hence `r_{j+1}=sigma_j`, precisely the next odd
   time of the literal shortcut orbit.  No sample generalization is involved.

3. **Theorems 6 and 7's induction boundaries.**  At a nonfinal 3-adic digit,
   choose `d>d_prev` with `2^{-d}=z_i (mod 3)`.  In any six consecutive
   integers the three choices of the required parity run through the three
   units above that mod-3 residue modulo 9.  Exactly one makes the quotient
   `(z_i-2^{-d})/3` divisible by 3, leaving at least two valid unit choices.
   The last level needs only the mod-3 match.  Consequently
   `d_i<=6(i+1)` and `A>=6m` is sufficient, including equality.

   For Theorem 7, the `s` disjoint position pairs plus the frozen tail give a
   translate of subset sums of units `v_1,...,v_s` modulo `M`.  If nonempty
   `S` fails to gain a point under union with `S+v`, then `S=S+v`; because a
   unit has additive order `M`, this forces `S=Z/M`.  Otherwise the image gains
   at least one point.  Starting at one point, `s>=M-1` yields the whole ring.
   The cube fits because `s<=a-k`.  This argument covers composite `M` as well
   as primes.

## Lot 2 (d) Strongest attack

The strongest attack was the endpoint arithmetic in Theorem 5(iii).  Its
relation at depth `m` reveals `x mod 3^m`.  The corner interval constants on
the page satisfy, exactly,

\[
3^{46}=8862938119652501095929<t_0,
\qquad
X^*=17233559145553948757361
   <2\cdot3^{46}=17725876239305002191858.
\]

The second inequality has positive margin `492317093751053434497` and is the
comparison omitted by the author engines.  Hence every integer in the stated
window has quotient exactly one on division by `3^46`:

\[
x=3^{46}+(x\bmod3^{46})\qquad(t_0<x\le X^*).
\]

Thus the top **46** co-depths already pin `x` exactly.  Depth 45 does not pin
using the same window even after using oddness: the two exact integers

\[
x=11235001691093021257303,
\quad
y=17143627104194688654589=x+2\cdot3^{45}
\]

are distinct, odd, lie in `(t0,X*]`, and have the same residue modulo `3^45`.
So 46 is the exact least depth for the stated interval-plus-residue reading.
If the intended claim was instead “least depth at which the canonical residue
itself equals `x` without using the already-stated lower endpoint,” then 47 is
correct, but that is a different and weaker statement; it is not what “pins a
corner cycle minimum exactly” says.  The pinned statement is therefore
refuted, not merely under-documented.

The preserved independent leg is
`report/harness/lot2_padic_depth_wall/verify_lot2.py`.  It imports no author
module.  Direct exponent tuples replace bitmask and top-recursion carry
generation; closed-form parity-residue synthesis followed by literal orbit
simulation replaces both peels; exact `Fraction`/integer comparisons replace
printed decimals.  Its normal output was:

```text
T1_T2_DIRECT_OK cells=55 depth_pairs=385
T3_DIRECT_ORBIT_OK residues=2046 odd_orbit_rows=1023
T4_EXACT_PRICE_OK doubled_deficit=196311882671417699093 shortfall=203397086059557307099/7085203388139608006
T5_TOP_CONGRUENCE_OK rows=9216
T5_III_REFUTED_AS_STATED claimed_least=47 corrected_least=46 modulus_3^46=8862938119652501095929 depth45_odd_witness=(11235001691093021257303,17143627104194688654589)
T6_BOUNDARY_SATURATION_OK depths=5 m5_units=162
T7_DIRECT_COVERING_OK rows=16 control_8_5_M13_missing=(0,)
LOT2_REFUTATION_VERIFIED theorem=5(iii) corrected_window_pinning_depth=46
```

It exited 0, meaning the refutation witness and surviving cross-checks all
reproduced.  Under `python -O`, its controls printed these exact failures and
each exited 1:

```text
CONTROL_DETECTED unsafe-deficit: deficit lower endpoint is unsafe: deficit=196311882671417699093/2, lower=98156000000000000000
CONTROL_DETECTED bad-lift-unit: lift-unit reconstruction failed: depths=(2, 4, 6, 8), value=11
CONTROL_DETECTED over-cover: mutated covering bound admits false case (8,5),M=13; missing=(0,)
CONTROL_DETECTED wrong-pinning-depth: least window-pinning depth: computed=46, claimed=47
```

The author `main.py` and `resolve_check.py` runs agree with every surviving
cross-check and their explicit gates survive `-O`.  The author calibration's
unconditional pass line is an evidence defect, but the decisive mathematical
refutation is independent of that defect.

## Lot 2 (e) Dependency check

At verdict filing, the sanctioned command
`git show main.collatz.g0:math/lemmas.md` gave the following dependency state;
none of the listed rows carried `standing: stale`.

| Row | Role in this lot | Live status/tier | Classification |
|---|---|---|---|
| L2 | Shortcut-map cycle/carry identity and interpretation of Theorem 3's closure clause | proved, tier 2 | consumed, although the page also re-derives the telescope |
| L370 | Exact corner `(A,K)`, `t0`, `X*`, and balanced-window coordinates | proved, tier 1 | consumed by the corner applications and the Theorem 5(iii) endpoint claim |
| L371 | `T=3^K/Delta`, carry-floor coordinates, and `Delta>0` | proved, tier 1 | consumed by the window/carry interpretations |
| L5 | Archimedean-only barrier in the final six-direction census | proved, tier 1 | consumed only by the page-wide route synthesis, not Theorems 1--7 |
| L573 | “fixed-prime conductor fence” used in the final local-census conclusion | proved, tier 0 | load-bearing under an unconditional reading of that consequence; part (e) fails on that reading |
| L619 | Banked `t0` cross-check and the claim that its prefix budget is strictly sharper | proved, tier 0 | not needed for the seven theorems: `t0,X*` already stand at L370; load-bearing only for the comparative prose |
| L526 | No-nontrivial-cycle statement | open | identification/refutation target, never a premise |

L118 and L167 are named as barrier fences left untouched, not used to prove a
theorem here.  L618 and L620 are neither cited nor consumed.  The classical
Terras/Everett references are novelty attributions: the frozen page supplies
its own finite parity-bijection proof, so no external theorem is load-bearing.
The pivot block quotients are arithmetic definitions recomputed from `(A,K,92)`;
L573's theorem content is not needed to define them.

Dual reading of the final synthesis: if “with L573” is intended as an explicit
conditional route inventory, then formal Theorems 1--7 have no tier-0 premise,
but the conclusion must remain conditional and cannot warrant an unconditional
“every local direction” closure.  If it is intended as an unconditional result
of this page, tier-0 L573 and the tier-0 L619 comparison fail part (e).  This
dependency failure is additional to, and not needed for, the exact Theorem
5(iii) refutation.

**Per-theorem verdicts:** Theorems 1--4, Theorem 5(i),(ii),(iv), and Theorems
6--7 are **refutation-failed** under the stipulated attacks.  Theorem 5(iii) is
**refuted-as-stated**: depth 46, not 47, already pins every integer in the
stated corner window from its `3^46` residue.

**Lot 2 verdict: refuted-as-stated.**  One formal clause of Theorem 5 is false,
the calibration engine does not gate its claims, and the page-wide closure
synthesis additionally outruns both Theorem 6's proved depth range and its
tier-0 dependencies.  No tier moves.

**Consequence routing:** the p-adic depth wall cannot be accepted whole.  The
minimal mathematical repair is to replace Theorem 5(iii)'s 47 by 46 (or state
the distinct canonical-residue-only reading explicitly); the surviving
Theorems 1--4, 5(i),(ii),(iv), 6, and 7 may be graded separately only after the
page's high-depth and dependency prose is re-scoped.

## Lot 3 (a) Restatement

At the convergent pair `(j,r)=(7,5)`, put

\[
P=44{,}835{,}377{,}399,
\qquad W=203{,}490,
\]

and form the 57 signed residues

\[
\Sigma=\{(z,+):-22\le z\le6\}\cup
       \{(z,-):-4\le z\le23\}
\]

using `beta*G^z` and `-beta*G^z/2` modulo `P`.  The frozen lead makes these
surfaces auditable.

1. The least cyclic separation of the 57 residues is exactly `20,073,029`,
   greater than `W`.  Consequently any cyclic interval of `W` residues
   contains at most one alphabet state, and fixing the first two states of an
   unordered triple gives the uniform bound
   `N(t)<=binom(58,2)=1,653` for every translate `t`.
2. With baseline `b0=33,002,611,711`, all 1,653 first-two multiset queries at
   the literal phase are empty.  Thus `N(0)=0` even in the unrestricted
   three-state relaxation.  Its least positive pin is `2,147,978`, and the
   page exhibits pairwise-nonadjacent sites `(2,24,253)`, so translating by
   `2,147,977` creates a genuine hit.
3. For the normalized nonnegative Gaussian kernel

   \[
   F_s(r)=\rho_s(\varphi^{-1}(r))/\rho_s(\ker\varphi),
   \qquad
   Q(t)=\sum_{x\in S,c\in C}F_s(x-c-t),
   \]

   exact rational majorants give `Q(0)<1` at `s=1/2` and at `s=9/20`.
   The filed threshold claims are 1,729 but not 1,730 shifts under the
   `s=1/2`, `|S|<=32,509` relaxation; 3,091 but not 3,092 after using
   `pi>3.14`; and closure by the trivial support bound for every
   `s<=0.4588`.
4. Since `F_s(0)=1` exactly and `F_s` is nonnegative, every literal hit has
   unit central weight.  Hence `Q(t)>=N(t)` identically.  The carrier page's
   eighth amendment states the same fact for every nonnegative kernel
   normalized by `K(0)=1`, and concludes that proving the aggregate below one
   is already a proof that the cell is empty.
5. The lead also files a dual Fourier identity with phase `e(-kt/P)`, a closed
   `h_3(A_1,A_2,A_3)` source factor, and sampled weight-concentration data.
   It calls the identity proved and the 4,000-frequency measurement
   computational evidence.

The finite spacing, emptiness, rational bounds, and zero-mode inequality
survived.  The dual identity did not: its translate phase has the wrong sign.

## Lot 3 (b) Checklist verdicts

### Eight canonical modes

1. **“Almost all” upgraded to “all” — clear on the surviving uniform
   statement.**  The bound for every translate follows from exact separation
   in the finite cyclic group and 1,653 possible first-two multisets, not from
   sampling translates.
2. **Induction presupposing termination — not applicable.**  The standard-word
   construction and finite triple enumeration have fixed lengths.  No orbit
   termination hypothesis occurs.
3. **Probabilistic/averaging heuristic as proof — clear with a scope
   qualification.**  The 4,000-frequency squeeze is explicitly labeled
   computational evidence.  It cannot establish an unsampled universal
   squeeze, but the general no-free-lunch conclusion already follows from the
   exact central-weight inequality and does not need that measurement.
4. **Circular use of a Collatz-equivalent statement — clear.**  `Q>=N` is an
   elementary property of a normalized nonnegative kernel.  The page says the
   certificate does not advance L526.
5. **Exceptional sets dropped from a density argument — not applicable.**
   The overlap and emptiness statements exhaust finite alphabets.  The
   displayed zero Fourier mode is a finite density, not an orbit-density
   theorem.
6. **2-adic conjugacy misuse — not applicable.**  No 2-adic shift-space result
   is transported to integer trajectories.
7. **Finite verification overreach — clear for the exemplar claims.**  The
   page limits its 57-state computation to `(7,5)` and derives translate
   uniformity combinatorially.  The sampled dual-weight values remain labeled
   measurements.
8. **Relaxed or averaged convergence replacing an orbit — not applicable.**
   The relaxed triple collection is used only as a superset for finite
   avoidance; no convergence claim is substituted for an orbit.

### Eight named patterns

1. **Model-class transport instead of entailment — not applicable.**
2. **Infinite-family uniformity from finite samples — clear for `N(t)` and the
   kernel wall.**  All `t` lie in one finite cyclic group and are covered by
   the exact spacing argument; `A(t)>=N(t)` is termwise for arbitrary finite
   `S,C`.  The dual-weight sample is not promoted to a proved theorem.
3. **Consequence sentences as claim surfaces — hit.**  From the page's own
   definitions, Fourier expansion of `F_s(x-c-t)` has phase `e(+kt/P)`, not
   the filed `e(-kt/P)`.  The exact witness in part (d) shows that the two
   sides differ, so the sentence calling the displayed dual formula an
   identity is false.
4. **Sequence quantifiers without inventory bounds — clear.**  The relevant
   inventories are 57 states, unordered triples of size three, 46 lattice
   coordinates, and the finite group modulo `P`.  The page does not infer an
   unbounded-depth orbit claim from them.
5. **Reproducibility notes are claims — hit, independently of the sign
   error.**  The frozen engine's docstring says that every number on the lead
   page is recomputed and printed.  Its 34 checks do not compute the tight
   `0.955733…` bound, the `1,729/1,730`, `3,091/3,092`, or `0.4588`
   thresholds, the displayed maximum-overlap measurements, the `6.44`
   character mean, or the 4,000-frequency table.  The narrower six-part
   evidence mandate does rerun successfully, but the docstring's whole-page
   coverage claim is false.
6. **Verdict words spelled in full — clear.**  This lot's verdict is
   **refuted-as-stated**; surviving subclaims are explicitly separated below.
7. **Certified-bracket functions fail loudly — not applicable, with a display
   caveat.**  No capped enclosure routine is used.  The page's certified upper
   decimals are safe: the two exact values are
   `0.955733278814338995…` and `0.955850174498398738087…`, strictly below the
   filed `…9005` and `…8739`.  The engine's diagnostic conversion through
   `float` prints `0.955850174498398708`, which is below the exact rational and
   must not itself be read as an upper enclosure; the terminal comparison is
   nevertheless the exact `Fraction < 1` test.
8. **A harness leg with no failing input is decoration — clear.**  Scratch
   mutations of each filed author control reached the normal accumulator:
   replacing the planted phase by the literal one printed `0 vs 0`; changing
   twin coefficient 80 to 81 printed two rather than three hits; neutralizing
   the residue mutation printed zero mismatches.  Each produced one terminal
   failure and exit 1 under both ordinary Python and `python -O`.  The
   preserved keeper has three further controls, also exiting 1 under both
   interpreters.

The dedupe-before-testing discipline is not applicable: there is no statistical
claim over merged orbit samples.  The evidence-tests-its-own-clauses discipline
is violated by the false whole-page coverage note and, more importantly, by
the absence of any evidence check for the filed Fourier phase sign.

## Lot 3 (c) Weakest steps re-derived

1. **Central weight and the zero-mode wall.**  Let
   `Lambda=ker(phi)`.  The zero fiber is literally `Lambda`, hence

   \[
   F_s(0)=\frac{\rho_s(\Lambda)}{\rho_s(\Lambda)}=1.
   \]

   Every summand is nonnegative.  The zero-difference pairs in
   `Q(t)=sum_{x,c}F_s(x-c-t)` are exactly the pairs with `x=c+t`, counted by
   `N(t)`.  Their total contribution is `N(t)` and all remaining terms are
   nonnegative, proving `Q(t)>=N(t)`.  This derivation needs only `s>0`,
   finite `S,C`, nonnegativity, and the stated normalization.  It is not a
   Collatz premise.  Thus the central no-free-lunch conclusion survives the
   lot's refutation.

2. **Spacing, literal emptiness, and threshold endpoints.**  The keeper built
   the 57 residues solely from the geometric presentation and enumerated all
   ordered pairwise cyclic differences, rather than using adjacent gaps.  It
   found the exact minimum `20,073,029`.  It then directly generated all
   `binom(59,3)=32,509` unordered state triples instead of making prefix
   queries.  There were 31,998 distinct relaxed residues, none in `[1,W]`, and
   the least positive one was `2,147,978`.

   With `x=1/160000`, the coefficientwise inequality

   \[
   \vartheta(x)\le 1+2x+\frac{2x^4}{1-x^5}
   \]

   follows from `m^2>=4+5(m-2)` for `m>=2`.  Exact rational evaluation gives

   \[
   Q_{1729}=0.999433278814338995\ldots<1
   <1.000008278814338995\ldots=Q_{1730}.
   \]

   The occurrence on the page explicitly sits under `s=1/2` and the larger,
   more conservative census-free bound `|S|<=32,509`; the audit brief's 32,444
   is the smaller admissible-configuration count, not a missing hypothesis.  Positive Taylor
   lower sums also give

   \[
   Q_{3091}<0.999736<1<Q_{3092}<1.000059,
   \qquad
   Q(0.4588)<0.994048,
   \]

   and `Q(9/20)=0.551505467146238…<0.5516`.  Both endpoints of every filed
   least-threshold claim therefore survive.

3. **The Fourier translate sign.**  The source factor displayed on the page
   fixes the convention
   `hat(S)(k)=sum_x e(-kx/P)`.  Fourier inversion of the fiber gives

   \[
   F_s(r)=\frac{\sum_k e(-kr/P)T(k)}{\sum_kT(k)}.
   \]

   Substituting `r=x-c-t` yields

   \[
   Q(t)=
   \frac{\sum_k T(k)e(+kt/P)\widehat S(k)
          \overline{\widehat C(k)}}{\sum_kT(k)}.
   \]

   The sign is forced by the three minus signs in `-k(x-c-t)`.  The frozen
   display has `e(-kt/P)`, which is the formula for `Q(-t)`, not `Q(t)`.

## Lot 3 (d) Strongest attack

The strongest attack combines that sign derivation with a translate where
`Q(t)` and `Q(-t)` provably lie on opposite sides of one.  Direct exhaustive
triple enumeration gives, for

\[
t=2{,}147{,}977,
\]

one relaxed unordered triple/residue in `t+{1,...,W}` and none in
`-t+{1,...,W}`.  (The author's prefix scanner reports three candidate
completions because the same unordered triple appears under three pair
prefixes; the keeper counts the triple once.)  Therefore the unit central
weight gives

\[
Q(t)\ge N(t)\ge1.
\]

At the opposite phase, `N(-t)=0`.  The exact uniform-overlap product majorant
at `s=1/2` gives

\[
Q(-t)\le
0.955850174498398738087116921685\ldots<1.
\]

But the frozen dual display evaluated at `t` is exactly this `Q(-t)`.  Hence
its left and right sides differ at the exhibited phase: this is an exact
counterexample, not a convention-only complaint.  Replacing `e(-kt/P)` by
`e(+kt/P)` repairs this particular identity.

There is a second notation surface requiring repair.  The `h_3` factor counts
all 32,509 unordered triples **with multiplicity**, whereas direct enumeration
finds only 31,998 distinct relaxed residues.  If `S` means the residue set in
the displayed `#(S cap (t+C))`, `h_3` is not its Fourier transform; if `S`
means the multiset measure, that convention must be stated and the set-count
notation adjusted.  The phase-sign witness works under either interpretation.

The frozen engine, rerun from the archived bytes, printed 34 passes including
the exact gap, zero literal candidates, the least pin and realizing sites, the
two rational closures, the inhabited twin, and the 32,444/31,939 admissible
census counts; it ended `TOTAL: 0 FAILURES` and exited 0 under ordinary and
optimized Python.  Its SHA-256 was the recorded
`865b0fc3915916d5ab314fbce4c431aa3492c923fd71fd32fd63db9f18869d7e`.
Those results do not check the bad dual sign.

The preserved disjoint leg is
`report/harness/lot3_theta_phase_certificate/verify_lot3.py`.  It imports no
author module.  Geometric residue generation replaces the standard-word
route; exhaustive triple enumeration replaces prefix/bisect queries and the
admissible-census dynamic program; pairwise differences replace sorted
adjacent gaps.  The phase leg compares the frozen display's recorded sign
(`-1`) against the derived sign (`+1`) as constants — the derivation itself
is part (c)'s prose, not a keeper computation — while the enumeration and
exact rationals compute the witness facts that separate the two phases.  Its
normal output ended:

```text
[PASS] opposite planted phases separate :: N_multiset(+t)=1 N_set(+t)=1 N_multiset(-t)=0
[PASS] 1729/1730 exact boundary :: Q1729=0.999433278814338995789306416558 Q1730=1.000008278814338995789306416558
[PASS] 3091/3092 boundary under pi>3.14 :: Q3091=0.999735242344048305353354624542 Q3092=1.000058128284400134962445090341
[PASS] filed dual phase has the wrong sign :: filed=-1 derived=+1
[PASS] exact phase-sign refutation witness :: t=2147977: Q(t)>=N_set(t)>=1, while the filed RHS is Q(-t)<=0.955850174498398738087116921685<1
LOT3_REFUTED_AS_STATED: dual formula uses e(-kt/P), but exact expansion requires e(+kt/P); witness t=2147977
```

It exited 0 under ordinary Python and `python -O`.  Its controls mutate the
actual literal-window query, the filed phase sign, and the displayed coarse
upper bound.  Each printed `CONTROL_FLIPPED` and exited 1 under both
interpreters:

```text
CONTROL_FLIPPED widen-window: target=literal interval is empty
CONTROL_FLIPPED repair-dual-sign: target=filed dual phase has the wrong sign
CONTROL_FLIPPED unsafe-decimal: target=coarse printed decimal is a safe upper bound
```

## Lot 3 (e) Dependency check

At verdict filing, the sanctioned command
`git show main.collatz.g0:math/lemmas.md` gave the following dependency state;
none of the listed tier-1-or-higher rows carried `standing: stale`.

| Row | Role in this lot | Live status/tier | Classification |
|---|---|---|---|
| L119 | Hercher ladder stall named in the eighth amendment's corner context | proved, tier 1 | consumed only by surrounding route placement, not by the finite theta identities |
| L183 | repaired Theorem 21 chain named with L119 | proved, tier 1 | same contextual role |
| L369 | corner slice and source-coordinate context | proved, tier 1 | consumed by the statement that the exemplar sits inside the filed corner program, not by the sign calculation |
| L370 | duty-atlas corner constants | proved, tier 1 | contextual corner inventory |
| L371 | exact corner threshold coordinates | proved, tier 1 | contextual definition of the target cell |
| L374 | free full-window kills and surviving-cell context | proved, tier 1 | contextual route placement |
| L526 | no-nontrivial-cycle statement | open | identification target only, explicitly not advanced |

The lead's spacing, aggregate, and Fourier formulas are proved or refuted from
their displayed finite definitions and consume no ledger theorem.  L2 is tier
2 but is not needed for this self-contained finite calculation.  L5, L118,
and L167 are surrounding barrier fences, not premises.  L618, L619, and L620
stand at tier 0 and are neither cited nor consumed.  The
Heath-Brown--Konyagin/Bourgain--Konyagin names identify an analytic surface;
no external theorem attributed to them is invoked.  Thus part (e) passes; the
lot fails on its own dual identity and evidence-coverage statement, not on a
tier-0 dependency.

**Surviving-substatement verdicts:** the exact 57-state spacing certificate,
the uniform `N(t)<=1,653` bound, the census-free `N(0)=0` proof, the rational
thresholds, and the central identity `Q(t)>=N(t)` are
**refutation-failed** under the stipulated attacks.  The dual expansion as
displayed is **refuted-as-stated**.

**Lot 3 verdict: refuted-as-stated.**  The filed phase factor has the wrong
sign, with the exact translate witness above; the evidence docstring also
overstates whole-page coverage.  No tier moves.

**Consequence routing:** the normalized-kernel no-free-lunch wall survives,
because it rests only on `K(0)=1` and nonnegativity.  The exemplar spacing and
literal emptiness certificates also survive.  The dual identity must replace
`e(-kt/P)` by `e(+kt/P)` and disambiguate set versus multiset source weights
before that subsection or its phase-sensitive consequence can be accepted.
