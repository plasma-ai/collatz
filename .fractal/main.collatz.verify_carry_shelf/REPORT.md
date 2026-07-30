# Fresh-context verification report: carry shelf

## Vehicle and frozen artifact

- **Verify vehicle:** `main.collatz.verify_carry_shelf`
- **Vehicle branch:** `main.collatz.verify_carry_shelf`
- **Pinned commit:** `c94a7329c1042d84e801c2b19aa64c3d75d83af3`
- **Artifact access:** every adjudicative claim/evidence input was extracted
  with `git archive`, or read with `git show`, from the pinned commit.  One
  discarded Lot 5 context query accidentally traversed seven byte-identical
  worktree files; the exact blob comparison and containment are disclosed in
  the report-level and Lot 5 Independence sections.
- **Frozen claim/lead pages read:**
  - `math/spine_potential/L528_g2_prime_top_density_kill/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/cofinal_clearance_inventory_fence/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index.md`
- **Frozen supporting page read:** after verdict filing, the page that Lot 2
  itself names for the full \(c=2\) band proof was read from the same pin:
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md`.
  It was used only to adversarially check the defect's repair shape, not as a
  verdict premise.
- **Frozen code/evidence trees read:**
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/cofinal_clearance_inventory_fence/evidence/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence/`
- **Sanctioned live input:** `math/lemmas.md` from the committed bytes of
  parent branch `main.collatz`, using `git show main.collatz:math/lemmas.md`.
  At the dependency read, the parent head was
  `91c1fca6f2386723ecd7151886b2c49aaa4deac2` and the ledger blob was
  `1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`.
- **Independent keeper legs:**
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot1/verify_lot1.py`
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot2/verify_lot2.py`
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot3/verify_lot3.py`
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot4/verify_lot4.py`
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot5/verify_lot5.py`

The page hashes from the frozen extraction were
`858dd73b12f486f7856ef5ba40d296f632d58dfea3e83178ebfbd25a26ba2b89`
for Lot 1 and
`daff25594797aa4f0c508afd472b00fa96954ef464d96bf72986cc13723b0f38`
for Lot 2. The post-verdict supporting-page hash was
`90e56494a1625d7167997b65960b8b3be2acd00e92a174938b342c0b6a72a742`.
The Lot 3–5 page hashes are, respectively,
`f7aa99cb2f6987bdb06ee8414fa48bff645d3ccf62b0248ad71de22081891eab`,
`1acc455523422472a67fd8f12cac99b9c3a1c15b5ca529dfac5955f74e9e3bfb`,
and
`267b314b6b85c6ce04eec6e54ff485b9fd0de5f66c3c4c96654477a9a3a0fc93`.

## Independence

The four isolation facts were re-read from command output.

1. **Tracked project surface and merge history.**

   ```text
   $ git status --short --branch
   ## main.collatz.verify_carry_shelf
   ?? .fractal/main.collatz.verify_carry_shelf/

   $ git diff --name-only HEAD
   [no output]

   $ git log --oneline --merges main.collatz..HEAD
   [no output]
   ```

   Thus the only untracked surface is this verify vehicle's own first-commit
   seed/report/harness tree; the tracked project surface has no modification,
   there is no `MERGE_HEAD`, and the branch has no merge commit.

2. **Invariant merge base.**

   ```text
   $ git merge-base HEAD main.collatz
   c94a7329c1042d84e801c2b19aa64c3d75d83af3
   ```

   This equals the first-PREPARE hash recorded in
   `.fractal/main.collatz.verify_carry_shelf/memory/isolation.md`.

3. **Resolving pin and committed-byte extraction.**

   ```text
   $ git cat-file -t c94a7329c1042d84e801c2b19aa64c3d75d83af3
   commit

   $ git archive c94a7329c1042d84e801c2b19aa64c3d75d83af3 \
       math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling \
       math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap |
       tar -tf - | wc -l
         16
   ```

   The adjudicated bytes came from the corresponding archive extraction under
   this node's `tmp/execute/frozen/`, not from the worktree copies.

4. **Subscription isolation.**

   ```text
   $ fractal radio subs
   sub_id,node,target,channel,created_at
   ```

   PREPARE found two auto-wired parent subscriptions (`public` and `outbox`)
   before any feed read, while the inbox had zero messages, and removed both.
   The table remained empty through verdict filing.

Inbox metadata at verdict time was:

```text
$ fractal radio messages
0 unread (0 total; --all shows everything)
message_id,node,message_uuid,parent_message_id,parent_message_uuid,channel,sender,session,priority,subject,metadata,created_at,replies,pos_reacts,neg_reacts
```

There were no arrival UUIDs and no KILL/STOP. No inbox body was opened.

PREPARE also recorded a seed anomaly: a stale
`main.collatz.verify_seam_chain` splice sentence and a boilerplate
`ca13c57a...` pin coexist with the binding five-lot mission. Both hashes
resolve, but only the mission pin `c94a7329...` contains the FLOOR-status
docket. The anomaly was radioed to the commissioner as `D991D21A`; every
adjudicative artifact read in this report uses the mission pin.

### Iteration-42.2 isolation refresh

PREPARE began iteration 42.2 from committed-clean branch commit `0d29c8d5`;
`git status` printed `nothing to commit, working tree clean`, no `MERGE_HEAD`
existed, and `git log --merges main.collatz..HEAD` was empty.  The merge base
was again the literal first-iteration hash
`c94a7329c1042d84e801c2b19aa64c3d75d83af3`; both seed pins resolved; an
archive listing from the mission pin contained all five docket directories;
the subscription table was empty; and inbox metadata printed zero unread and
zero total.

After the three new verdicts were written, the same commands printed:

```text
$ git diff --name-only HEAD -- . ":(exclude).fractal/main.collatz.verify_carry_shelf"
[no output]
$ test ! -f "$GIT_DIR/MERGE_HEAD"
PASS no MERGE_HEAD
$ git log --oneline --merges main.collatz..HEAD
[no output]
$ git merge-base HEAD main.collatz
c94a7329c1042d84e801c2b19aa64c3d75d83af3
$ git cat-file -t c94a7329c1042d84e801c2b19aa64c3d75d83af3
commit
$ git archive PIN LOT3 LOT4 LOT5 | tar -tf - | wc -l
      25
$ fractal radio subs
sub_id,node,target,channel,created_at
$ fractal radio messages --channel=inbox --json
0 unread (0 total; --all shows everything)
[]
```

Thus all current dirt is confined to this node's own report, record, plan,
memory, and harness surface; the project surface is clean, the base is
unmoved, the frozen pin resolves and archives, and radio isolation remains
sealed.  The literal output is preserved at
`tmp/execute/isolation_42_2.txt`.

# Lot 1 — `reset_toll_ceiling`

## (a) Restatement

Work on a positive shortcut-\(T\) orbit after its first anchor. An anchor \(r\)
has
\[
x_r+1=2^d m,\qquad e=r+d,\qquad A=x_e+1=3^d m,
\]
and its consecutive successor \(r'=e+g\) has
\[
g=v_2(A-1)\ge1,\qquad x_{r'}+1=2^{d'}m',\qquad
2^{d'+g}m'=A+(2^g-1)=B.
\]
The clearance and immediate demand are
\[
Q_r=\max_{h\ge0}\bigl(3v_2(x_{e+h}+1)-2h\bigr),\qquad
q_r=\max(0,3d'-2g).
\]

For every such hop, the page claims \(q_r\le Q_r\),
\(3d'\le2g+q_r\le2g+Q_r\), and
\[
A^3<2^{5g+q_r}(m')^3.
\]
Writing \(\theta_r=2g+q_r-3d'\), it claims
\(\theta_r\ge0\), \(\theta_r=0\) iff \(3d'\ge2g\), and
\[
2^{3(d'+g)}(m')^3=B^3,\qquad
2^{5g+q_r}(m')^3=2^{\theta_r}B^3.
\]
On the inclusive branch \(3d'\ge2g\), any bounds \(q_r\le5V\) and
\(m'\le M\) put \(g\) in the stated interval of width
\(V+(3/5)\log_2M\). On a divergent orbit, along any infinite anchor
subsequence with one fixed \(V\), \(Q_r\le5V\), and
\(g=o(\log A)\), the page claims
\(\log_2m'/\log_2A\to1\).

For every later \(k=e+\tau>e\), with
\(x_k+1=2^aM\), odd/even counts \(O,E\) on \([e,k)\), and
\[
P_{e,k}=\prod_{\substack{e\le t<k\\x_t\ {\rm even}}}
  \left(1+\frac1{x_t+1}\right)>1,
\]
the exact transfer and the clearance cone give
\[
2^{\tau+a}M=A3^OP_{e,k},\qquad
A^3 3^{3O}P_{e,k}^3\le2^{5\tau+Q_r}M^3.
\]
The equivalent slope-excess displays, their bank-dropped strict forms, the
bounded-odd-part return exclusion, and the record-return charge are claimed
with the stated bounded-clearance and slope-record hypotheses. If
\(Q_r\le5V\), every later anchor \(\rho_i\) obeys the single-charge cone
\[
3d_i\le2(G_i+D_{i-1})+Q_r.
\]

For every finite **consecutive-anchor** window, the page multiplies the local
hop inequalities to
\[
27^O m_{\rm start}^3
 <2^{5E+\sum Q_j}m_{\rm end}^3.
\]
After substituting the exact transfer, its slack is exactly
\[
\frac{2^{5E+\sum Q_j}m_{\rm end}^3}
     {27^O m_{\rm start}^3}
=2^{\sum Q_j-S_1}P^3,\qquad
S_1=3O-2E+3d_{\rm end}-3d_{\rm start}.
\]
The bank-containing window alone does not imply
\(\sum Q_j\ge S_1\); that inequality is obtained independently by summing
L577(C)'s entries.

The obstruction following this identity is asserted only for a
**consecutive tail** on which every \(Q_r\le5V\). It is not asserted for the
merely cofinal selected anchors supplied by H2. The two displayed periodic
max-plus words are exact grammar countermodels to that forbidden wider
reading, not orbit realizations. At \(V=0\), a consecutive \(Q_r=0\) tail
forces \(3d'\le2g\) hop by hop; H2 itself gives only cofinally many selected
anchors.

The narrowed first reopening item says a successful inventory law must also
control skipped blocks. Its prosecution record says the all-anchor aggregate
is an exact depth/position telescope, gives the \(\{1,2\}\)-depth,
\(g\equiv1\) equality family, a positive rational \(c=1\) lift, and arbitrarily
high honest finite completions; hence ledger, ordered-field, and
finite-cylinder input alone do not supply the missing budget. The former bank
injection is closed by the Lot 2 cap/equivalence at the ledger level; cofactor,
Diophantine, and word-arithmetic lanes remain explicitly named.

Finally, past the first-anchor fence,
\[
\mathrm{H2}\iff
\exists V\ \text{such that cofinally many pd anchors }r
\text{ satisfy }Q_r\le5V.
\]
A positive-depth pd time maps to its block anchor by L577(E); conversely a
positive \(Q_r\le5V\) supplies a pd run point of depth
\(\lceil Q_r/5\rceil\). At the boundary \(Q_r=V=0\), the converse uses the
block's pd **even exit**, not a nonexistent depth-zero odd-run point. No clause
asserts a kill, orbit realization of a grammar word, or control of the opening
even segment.

## (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not found after check.** The hop and
   finite-window identities are universal on their stated domains; grammar
   countermodels remain explicitly non-orbit objects.
2. **Induction presupposing termination: not applicable.** The page uses an
   attained maximum and telescoping, not a termination induction.
3. **Probabilistic/averaging heuristic as proof: not applicable.** All
   inequalities are exact; averages occur only in the proved consecutive-tail
   obstruction.
4. **Circular Collatz-equivalent premise: not found after check.** The page
   explicitly stops at a fence and claims no L527/L528/L529 kill.
5. **Exceptional sets dropped from density reasoning: not found after
   check.** The selected/skipped-anchor distinction is the centerpiece of the
   repaired statement.
6. **2-adic conjugacy misuse: not applicable.** No 2-adic transport supplies a
   conclusion.
7. **Finite verification overreach: not found after check.** The frozen driver
   says it cannot establish an asymptotic quantifier; the infinite claims were
   re-derived algebraically.
8. **Relaxed/averaged system substituted for an orbit: not found after
   check.** Both periodic words and the equality family are fenced as grammar
   objects.

Named patterns:

1. **Model-class transport instead of entailment: not found after check.**
   Grammar models are used only to refute ledger entailment, never to assert an
   orbit.
2. **Infinite-family uniformity from finitely many instances: not found after
   check.** The window width displays its \(V,M\) dependence, and the
   consecutive-tail argument is symbolic.
3. **Consequence sentences: not refuted.** The bounded-odd-part consequence
   follows already from
   \(A^3<2^{5\tau+Q}M^3\); the ceiling implication keeps the bank sign in the
   correct direction.
4. **Sequence quantifier missing its inventory: not found after check.** The
   obstruction says consecutive tail; H2 says cofinal selection; the initial
   segment is separately fenced.
5. **Reproducibility notes: passed.** From the pinned archive,
   `python3 main.py` printed the advertised 48,028 hop rows, both exact
   countermodels, the H2 bridge, and ended
   `OVERALL PASS -- every leg green`.
6. **Verdict words spelled in full: passed in this report.**
7. **Certified-bracket routine failing silently: not applicable.** Lot 1 has no
   capped enclosure routine.
8. **Harness leg with no failing input: passed.** The independent leg names
   `(d',g,Q')=(1,1,5)`, `(S_1,\sum Q,P)=(1,0,4/3)`, both periodic words, and
   seed \(4\) as mutation inputs.

Under the two pointed-elsewhere disciplines: orbit-ensemble deduplication is
not applicable; every material Lot 1 clause has a red-capable author or
independent leg, including the injection-1 aggregate record.

## (c) Weakest steps re-derived

### Named check — tie-INCLUSIVE L577(C)

Put
\[
q=\max(0,3d'-2g),\qquad
C=Q_{r'}-2(d'+g).
\]
Then L577(C) is simply \(Q_r=\max(q,C)\). Assigning equality to reset means
“reset” is \(q\ge C\), while carry is only \(C>q\). Every toll conclusion uses
only \(Q_r\ge q\), so it survives equality. At the row's named witness
\((d',g,Q_{r'})=(1,1,5)\), \(q=C=1\); both branches attain, reset has priority,
and the local toll remains true. At \(3d'=2g\), the zero and demand terms also
tie, but \(q=0\), \(\theta=0\), and the page correctly includes this equality
in the identity branch. The independent leg exhausted 13,968 integer boxes,
including 144 reset/carry ties and 48 triple ties.

**Ceiling and bank sign.** Multiplying the honest-hop cubed inequalities over
\(n\) consecutive blocks gives the displayed window. The exact \((x+1)\)
transfer over that window is
\[
2^{O+E+d_n}m_n
=2^{d_0}m_0\,3^O P.
\]
Substitution gives
\[
\frac{2^{5E+\sum Q}m_n^3}{27^Om_0^3}
=2^{\sum Q-[3O-2E+3d_n-3d_0]}P^3.
\]
Thus \(P>1\) weakens, rather than strengthens, the lower bound on \(\sum Q\).
The independent summed recursion is
\[
\sum Q_j\ge\sum(3d_{j+1}-2g_j)
=3O-2E+3d_n-3d_0.
\]
The input \((S_1,\sum Q,P)=(1,0,4/3)\) gives slack \(32/27>1\) while
\(\sum Q\ge S_1\) is false, so the page's repaired implication direction is
necessary.

**Cofinal/consecutive seam and H2 boundary.** For anchor positions \(p_i\),
the future anchor score relative to exit \(e_i=p_i+d_i\) is
\(3d_k-2(p_k-e_i)\). Hence a run point of remaining depth \(a\) is pd exactly
when \(5a\ge Q_i\), with equality included. A depth-zero exit is pd exactly
when \(Q_i=0\). These two statements give both H2 directions, including
\(Q=V=0\), after discarding the finite pre-anchor segment. They do not control
skipped blocks. Direct suffix unrolling gives
\[
Q=(4,7,13,19,25)
\quad\text{and}\quad
Q=(0,4,7,13,19,25)
\]
on the two periodic words. Their selected phases satisfy H2, while
\(3^{17}>2^{22}\), \(2^{40}>3^{18}\), and
\(2\cdot7<3(18-9)\) refute the cofinal mutation.

The injection-1 prosecution record was also reproduced without Lot 5's code:
all 128 length-seven \(\{1,2\}\)-depth, gap-one words satisfy the exact
aggregate telescope; the rational recurrence
\(m_{j+1}=(9m_j+1)/8\) gives the positive \(c=1\) lift; and
\[
m_j=C\cdot9^j8^{N-j}-1\qquad(0\le j\le N,\ C\ {\rm even})
\]
gives honest integer completions for every finite constant-word prefix at
unbounded heights. If \(k\) of \(N\) blocks have depth \(1\), then
\[
R_N=N(2\log_2 3-3)-k(\log_2 3-1),
\]
so positive asymptotic slope is exactly
\(k/N<2-1/(\log_2 3-1)\), the density threshold quoted on the page. On the
constant depth-two lift, \(Q/(d+g)=4/3\).

## (d) Strongest attack

The attack combined the three most dangerous mutations: make reset/carry
exclusive, widen the obstruction from a consecutive tail to cofinal selected
anchors, and erase the initial-segment fence. All three mutations fired, but
the frozen repaired statements do not make them.

The verdict-carrying route is structurally disjoint from the frozen driver:
the author advances forward shortcut orbits and computes clearances from
terminating tails; this leg generates hops backwards from \((d',g,m')\),
iterates whole anchor blocks, and computes suffix maxima on abstract words.

Exact rerun command:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot1/verify_lot1.py
```

Printed output:

```text
LOT 1 INDEPENDENT ANCHOR/MAX-PLUS AUDIT -- exact int/Fraction
PASS backward-hop route: hops=688, identity-branch=482
PASS tie-INCLUSIVE recursion: boxes=13968, reset=carry ties=144, zero/reset/carry triple ties=48
     named tie input (d',g,Q')=(1,1,5): reset=carry=1; reset priority used and all toll conclusions remain true
PASS direct anchor chains: chains=120, windows=12960, strict-carry branches=851; exact ceiling slack reproduced
PASS cofinal-scope attacks: V=1 Q=(4, 7, 13, 19, 25); V=0 Q=(0, 4, 7, 13, 19, 25); both refute the forbidden cofinal reading
PASS finite L577(E) suffix audit: words=2187, tie-inclusive pd equalities=729
PASS injection-1 prosecution record: equality-family words=128, rational c=1 lift steps=20, power-of-two honest completions=96
PASS mutations fired on named inputs: exclusive cases (1,1,5); bank deletion (1,0,4/3); initial-segment extension seed=4
OVERALL PASS -- no Lot 1 statement refuted
```

The initial-segment mutation's exact witness is seed \(4\): its depth sequence
starts \(0,0,1,0\), time \(0\) is pd, and the first anchor is only at time
\(2\). This confirms that the page's “past the first anchor” fence is
load-bearing and correctly present.

## (e) Dependency check

The sanctioned live-ledger read found no stale mark among the rows below.

- **L577 — tier 0:** load-bearing for the anchor frame, inclusive recursion,
  closed cone, and H2 bridge.
- **L578 — tier 0:** mentioned for the superseded SEAM/financing context; no
  current toll formula needs L578(c).
- **L29 — tier 1:** load-bearing only where divergence is converted to
  archimedean escape.
- **L379 — tier 1:** load-bearing for the filed two-sided factor bracket in the
  closed bank-injection disposition.
- **L325 — tier 1:** cited as mechanism kin; the anchor-bank equivalence is also
  derived on the page and in Lot 2.
- **L393 — tier 0:** an identification target/cell vocabulary, not a premise
  needed for the toll identities.

Dual reading required by the seed:

1. **As a mathematical statement audit,** the page accurately says that its
   L577/L578 ground is tier 0 and asserts no higher tier. A tier-0 dependency is
   therefore not a false statement on the page and does not refute it.
2. **As strict tier-1 promotion eligibility under verify.md clause (e),** the
   load-bearing L577 citation fails the \(\ge1\) requirement. The commissioner
   must hold promotion until that dependency is independently graded, or grade
   this as the seed-authorized tier-0-ground exception. This report does not
   promote anything.

The Lot 2 fragments used in reopening item 2—factorisation, cap, and both
directions of the equivalence—were independently reproduced before being used
here; Lot 2's separate refutation below concerns only its new \(c=2\)
near-critical wording.

## Independence

Lot 1 uses the report-level four-check record above. Its page and driver came
from the pinned archive, with SHA-256 hashes
`858dd73b12f486f7856ef5ba40d296f632d58dfea3e83178ebfbd25a26ba2b89`
and
`764160f033986b978bf4f3c36b76836eccc0e524566d985cbb43ffa5f1d16704`.
No later-lot page, inbox body, subscription, or working-tree claim byte entered
the verdict.

**Lot 1 verdict: refutation-failed.**

# Lot 2 — `even_bank_ledger_cap`

## (a) Restatement

For every positive shortcut-\(T\) orbit past its first anchor, let consecutive
blocks have depths \(d_j\), gaps \(g_j\), carry factors
\[
u_j=\frac{2^{g_j}-1}{A_j}>0,\qquad
P_j=\prod_{i<j}(1+u_i),
\]
and cumulative
\[
D_j=\sum_{i<j}d_i,\quad E_j=\sum_{i<j}g_i,\quad
R_j=(\log_2 3-1)D_j-E_j.
\]
The page claims, for every \(j\),
\[
x_{r_j}+1=(x_{r_0}+1)\frac{3^{D_j}}{2^{D_j+E_j}}P_j
=(x_{r_0}+1)2^{R_j}P_j.
\]

Using L379's two-sided factor bracket, it claims in extended-real form
\[
\sum_{j\ge0}u_j
\le\frac{2}{x_{r_0}+1}\sum_{j\ge1}2^{-R_j},
\quad
\log_2P_\infty
\le\frac{2}{\ln2\,(x_{r_0}+1)}\sum_{j\ge1}2^{-R_j}.
\]
The constant \(2\), not the experimentally sharper constant \(1\), is the
proved claim.

For the grammar word \(g_j=1\), \(d_j=2\) except at powers of two where
\(d_j=1\), the page claims linear \(R_j\), exact coefficient certificates,
and the whole-series bound
\(\sum_{j\ge1}2^{-R_j}<31\). This is conditional on orbit realization and
does not supply mantissas.

The retained restrictive-sign consumer is
\[
A^3 3^{3O}P_{e,k}^3\le2^{5\tau+Q_r}M^3.
\]
On the linearly runaway fence word the bank is \(O(1)\); no such bound is
claimed on every runaway word.

The central equivalence, in both directions and on every positive orbit past
its first anchor, is
\[
P_\infty=\infty
\iff\sum_j2^{-R_j}=\infty
\iff\sum_j\frac1{x_{r_j}}=\infty
\iff\sum_j\frac{2^{g_j}}{A_j}=\infty.
\]
Anchor and all-odd reciprocal sums are equivalent up to a fixed factor because
each odd run grows geometrically.

The FLOOR-status paragraph consumes L683 only on divergent positive orbits.
It claims that the all-odd reciprocal sum, hence the anchor subseries, even
factor bank, ledger series, and carry-mass series, all converge. Therefore the
old divergent-series \(NT\wedge H2\) corner is orbit-unrealizable, while its
grammar obstruction remains legitimate. The moved live ledger corner has
\(\sum2^{-R_j}<\infty\); the constant \((d,g)=(2,1)\) word and the fence word
witness it. The paragraph additionally describes a greedy word on
\(\{(2,1),(1,1)\}\) “tracking \(2\log_2(j+2)\) within one,” with NT, convergent
ledger series, \(Q_j\in\{1,4\}\), and no claimed orbit realization.

The preserved pre-FLOOR characterization says divergent series plus NT forces
dips below every \((1+\varepsilon)\log_2j\) margin infinitely often, but not an
\(O(1)\) window or positive density. It identifies that ledger corner with
L393(a)'s `kill(FD)` cell only as vocabulary/conditional routing.

The repaired divergent-series grammar witness is defined by
\[
\alpha=\log_2(9/8),\quad \beta=\log_2(4/3),\quad
\tau_j=\tfrac12\log_2(j+2),
\]
\[
R_{j+1}=\begin{cases}
R_j+\alpha,&R_j<\tau_j,\\
R_j-\beta,&R_j\ge\tau_j.
\end{cases}
\]
It claims \(|R_j-\tau_j|<1\) for every \(j\), hence NT and a divergent
ledger series, and strict suffix-score descent makes every anchor pd with
\(Q_j\in\{1,4\}\). The removed stage-doubled word is retained only as a
convergence certificate with total series \(<108\); it is no longer a witness.
All grammar statements remain explicitly nonrealizing and every eventual
orbit statement is past the first anchor.

## (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not found after check.**
2. **Induction presupposing termination: not found after check.** The
   \(c=1/2\) band induction is a genuine induction on all \(j\), with an
   explicit base and invariant.
3. **Probabilistic/averaging heuristic as proof: not applicable.**
4. **Circular Collatz-equivalent premise: not found after check.** FLOOR is
   consumed as the tier-1 reciprocal-sum theorem only.
5. **Exceptional sets dropped from density reasoning: not applicable.** No
   density conclusion is used.
6. **2-adic conjugacy misuse: not applicable.** Grammar words are not
   transported to integer orbits.
7. **Finite verification overreach: not found in the \(c=1/2\) claim.** The
   first 30,000 steps are a replay; the displayed inequalities prove the
   invariant for all \(j\).
8. **Relaxed/averaged system substituted for an orbit: not found after
   check.** Both witness words are fenced as grammar-only.

Named patterns:

1. **Model-class transport instead of entailment: not found after check.**
2. **Infinite-family uniformity from finite instances: not found in the
   repaired \(c=1/2\) witness.** Its constants are explicit.
3. **Consequence sentences: defect found.** The new FLOOR paragraph's phrase
   “tracking \(2\log_2(j+2)\) within one” is false under the ordinary
   all-index reading fixed by the page's \(R_0=0\) convention.
4. **Sequence quantifier/inventory discipline: defect found at the same
   sentence.** It omits the needed “eventually”; exact computation and
   induction give the band only from \(j=66\).
5. **Reproducibility notes: passed.** The frozen `python3 main.py` ended
   `OVERALL PASS`, reproduced 31,306 factorisation/cap checks, the \(<31\) and
   \(<108\) certificates, correct endpoint pairing, and the all-step
   \(c=1/2\) certificate.
6. **Verdict words spelled in full: passed in this report.**
7. **Certified brackets fail loudly: passed.** The exact binary-search
   enclosure is structurally bounded and asserts both endpoint comparisons;
   no cap artifact is returned.
8. **Harness leg with no failing input: passed.** Inputs are the \(c=2\) word
   at \(j=0\), enclosure data \(B=65536,q=2^{20}\), and the constant
   \((d,g)=(2,1)\) word under the inverted-series mutation.

The dedupe-before-testing discipline is not applicable. Under the
evidence-tests-its-own-clauses discipline, the adjacent frozen Lot 2 driver
does not test the new \(c=2\) FLOOR-compatible sentence; the independent leg
does, and that unwatched sentence is exactly where the defect occurs.

## (c) Weakest steps re-derived

**Endpoint bookkeeping and the cap.** One block has
\[
x_{r_{j+1}}+1
=(x_{r_j}+1)\frac{3^{d_j}}{2^{d_j+g_j}}(1+u_j).
\]
Multiplication over \(i<j\) gives (a), with no endpoint factor omitted. Also
\[
\frac1{x_{r_j}}
=\frac{2^{-R_j}}{(x_{r_0}+1)P_j}\,
  \frac{x_{r_j}+1}{x_{r_j}}
\le\frac{2}{x_{r_0}+1}2^{-R_j}.
\]
Together with \(u_{j-1}<1/x_{r_j}\), this gives the stated index shift and
constant \(2\). The independent anchor-level leg checked 3,150 prefixes.

For the removed word, if \(L\in[L_{\rm lo},L_{\rm hi}]\), its stage net is
\[
A(2L-3)+B(L-2).
\]
Both coefficients of \(L\) are positive. Therefore the lower enclosure must
pair \(L_{\rm lo}\) with \(L_{\rm lo}\), and the upper must pair
\(L_{\rm hi}\) with \(L_{\rm hi}\). Cross-pairing narrows each endpoint by
\(B(L_{\rm hi}-L_{\rm lo})\), exactly \(1/16\) at
\(B=65536\), denominator \(2^{20}\).

**Both directions of (e).** If \(\sum2^{-R_j}=\infty\) but \(P_j\le C\), (a)
implies
\[
\frac1{x_{r_j}+1}\ge
\frac{2^{-R_j}}{(x_{r_0}+1)C}.
\]
The lower bracket then makes \(\sum u_j=\infty\), and
\(P_N\ge1+\sum_{j<N}u_j\), contradiction. Conversely,
\(P_\infty=\infty\) gives \(\sum u_j=\infty\) because
\(\log(1+u)\le u\). The upper bracket forces
\(\sum1/(x_{r_j}+1)=\infty\), and (a) with \(P_j\ge1\) gives
\[
2^{-R_j}\ge\frac{x_{r_0}+1}{x_{r_j}+1}.
\]
The same brackets give the reciprocal-sum equivalence, and
\(u_j\le2^{g_j}/A_j\le2u_j\) gives carry-mass equivalence. Neither direction
assumes its conclusion.

**Adaptive-band induction, line by line.** The first two choices are gains:
\(R_0=0<\tau_0\), and
\(\alpha<\tau_1\) is exactly \((9/8)^2<3\). Hence \(R_2=2\alpha\), while
\(\tau_2=1\); \(1<(9/8)^2<2\) gives
\(-1<R_2-\tau_2<0\).

For \(j\ge2\),
\[
\Delta_j=\tau_{j+1}-\tau_j
\le\tfrac12\log_2(5/4)<\tfrac16<\alpha,
\qquad \beta<\tfrac12,\quad\Delta_j<\tfrac12.
\]
The exact certificates are
\((5/4)^3<2\), \((9/8)^6>2\), and \(16<18\).
If \(e_j=R_j-\tau_j\in(-1,1)\) and \(e_j<0\), then
\[
e_{j+1}=e_j+\alpha-\Delta_j>-1,\qquad
e_{j+1}<\alpha-\Delta_j<1.
\]
If \(e_j\ge0\), then
\[
e_{j+1}=e_j-\beta-\Delta_j<1,\qquad
e_{j+1}\ge-\beta-\Delta_j>-1.
\]
This proves the all-\(j\) \(c=1/2\) band. Finally
\[
S_j-S_{j+1}=5d_j+2-3d_{j+1}\ge1
\]
on \(d_j\in\{1,2\}\), so the next anchor is the strict suffix attainer and
\(Q_j=\max(0,3d_{j+1}-2)\in\{1,4\}\).

**FLOOR status.** L683 gives convergence of the all-odd reciprocal sum on
every divergent positive orbit. The anchor subseries converges; the upper
factor bracket gives \(\sum u_j<\infty\), hence \(P_\infty<\infty\); and (a)
rewritten as
\[
2^{-R_j}=\frac{(x_{r_0}+1)P_j}{x_{r_j}+1}
\]
gives convergence of the ledger series. Thus the old divergent-series corner
is indeed orbit-dead, with no use of L393's unverified factorization sentence.
This part claims nothing beyond L683 plus (a)/(e).

## (d) Strongest attack

The strongest attack targeted the newly added near-critical FLOOR sentence at
frozen page lines 244–251. The frame defines \(D_0=E_0=0\), hence \(R_0=0\).
The stated target is \(2\log_2(j+2)\), which equals \(2\) at \(j=0\). Therefore
\[
\left|R_0-2\log_2(0+2)\right|=2,
\]
not \(<1\). This is an exact counterexample to the unqualified unit-band
phrase.

Using the natural greedy rule—choose \((2,1)\) when
\(R_j<2\log_2(j+2)\), otherwise \((1,1)\)—the independent integer recurrence
finds the first unit-band index at \(j=66\) and the last bad index at \(65\).
At \(j\ge66\),
\[
8(j+3)^2<9(j+2)^2,\qquad
4(j+3)^2<6(j+2)^2,
\]
so the two induction sides preserve the band forever. Thus the intended
asymptotic consequence is repairable, but the page must say **eventually**
(indeed, for this initialization, for every \(j\ge66\)). Alternatively it can
shift the target and prove a new all-index base. The current sentence states
neither repair locally.

The frozen supporting page cited at the end of that sentence confirms the
quantifier distinction: its displayed \(c=2\) theorem states
\(\lvert R_j-2\log_2(j+2)\rvert<1\) only for every \(j\ge74\), after an
all-depth-two prefix. Thus the cited construction proves exactly the eventual
repair, not the unqualified all-index reading of the docket sentence.

The verdict-carrying leg is structurally disjoint: it works at anchor level,
groups the fence series by dyadic intervals, and uses log-free integer greedy
comparisons; the frozen driver advances forward orbits and sums a 12,000-term
head.

Exact rerun command:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot2/verify_lot2.py
```

Printed output:

```text
LOT 2 INDEPENDENT ANCHOR/DYADIC AUDIT -- exact int/Fraction
PASS anchor algebra: chains=210, prefixes=3150; factorisation, page cap, P-sandwich, and product expansion exact
     largest exact cap ratio against the page's constant 2: 2047/4096
PASS dyadic-group whole-series certificate: 30977632650/10^9 < grouped head < 30977632651/10^9, tail<1/10^200, total<31
PASS removed-word signs on stages=9; correct enclosure pairs lo+lo and hi+hi; each old cross-gap=1/16
PASS c=1/2 all-step proof certificates and exact replay: gains=21298, D=51298, E=30000, checked through j=30000
PASS c=2 FLOOR-compatible word under EVENTUAL reading: unit band starts at j=66 and is invariant thereafter; last bad prefix index=65
     all-j mutation fails at j=0 because |R_0-2log2(2)|=2, not <1
PASS mutations fired on named inputs: cross-pair B=65536,q=2^20; inverted series on constant (d,g)=(2,1)
OVERALL PASS -- core Lot 2 formulas survive; c=2 wording is valid only as an eventual-band statement
```

This defect is narrow. The block telescope, cap, whole-series certificate,
both equivalence directions, corrected endpoint pairing, FLOOR elimination of
the old corner, \(c=1/2\) all-step witness, and removed-word convergence
certificate all survived.

## (e) Dependency check

The live ledger showed:

- **L577 — tier 0:** load-bearing for anchor coordinates and the hop.
- **L579 — tier 0:** load-bearing for the bank-telescope identification.
- **L379 — tier 1:** load-bearing for both factor-bracket inequalities.
- **L325 — tier 1:** load-bearing for the cited odd-clock transport; the
  anchor equivalence was independently derived as well.
- **L683 — tier 1:** load-bearing only for the FLOOR-status orbit statement.
- **L393 — tier 0:** identification/refutation target and cell terminology,
  not a premise of (a)–(e) or of the old-corner elimination.

No row above carried `standing: stale`, and the page's stated tier descriptions
match the live ledger. The FLOOR paragraph does not assert L683's forbidden
downstream sentence “hence kill(DIV) and kill(FD)”; its narrower old-corner
elimination follows directly from L683 plus this page's own equivalence.

Under strict verify.md clause (e), L577 and L579 at tier 0 independently block
promotion. Under the seed's instructed dual reading, that is a dependency hold,
not the page defect: the page explicitly declares those tiers and claims no
promotion. The actual `refuted-as-stated` verdict instead rests on the
dependency-free \(j=0\) counterexample above.

Batch ordering is acyclic for the material used here: Lot 1's repaired
reset-toll identities were adjudicated first. Lot 1's verdict remains valid
because the Lot 2 defect lies outside the factorisation/cap/equivalence
fragments it cites.

## Independence

Lot 2 uses the report-level four-check record above. Its page and driver came
from the pinned archive, with SHA-256 hashes
`daff25594797aa4f0c508afd472b00fa96954ef464d96bf72986cc13723b0f38`
and
`6c3feef126344aa20852e9b0a2ade1fa3e5977b83907042ec5d6d5dcfddc8bf0`.
No later-lot page, inbox body, subscription, or working-tree claim byte entered
the verdict.

**Lot 2 verdict: refuted-as-stated.**

# Lot 3 — `cofinal_clearance_inventory_fence`

## (a) Restatement

At the L577 depth/position projection, anchors have integer positions \(p_i\),
depths \(d_i\ge1\), gaps \(g_i\ge1\), exits \(e_i=p_i+d_i\), and scores
\[
p_{i+1}=p_i+d_i+g_i,\qquad S_i=3d_i-2p_i.
\]
Their clearance and positional pd predicate are
\[
Q_i=\max\!\left(0,\max_{k>i}
  \{3d_k-2(p_k-e_i)\}\right),\qquad
i\text{ is pd}\iff S_i\ge S_k\quad(k>i).
\]
The page works only in this max-plus grammar.  It asserts neither mantissas nor
an infinite positive orbit.

H2 gives some fixed \(V\) and a cofinal selected inventory of pd anchors with
\(Q\le5V\), not a consecutive tail.  The lead claims that this inventory alone
does **not** entail any of four specified kinds of law:

1. positive selected-anchor density or bounded selected gaps;
2. a uniform, sublinear, or selected-count-only bound on skipped clearances or
   their total mass;
3. a bound on a run of skipped anchor blocks; or
4. one-sided growth, decay, or monotonicity for
   \(R=(\log_2 3-1)\sum d-\sum g\).

The surviving universal constraint is exactly the closed cone from each
selected exit,
\[
3d_p\le2(p-e_n)+Q_{s_n}
\]
for every later anchor \(p\).

**Family P.**  For arbitrary integer sequences \(K_n,G_n\ge1\) and
\(H_0\ge1\), a selected anchor of depth \(H_n\) is followed, after gap \(G_n\),
by \(K_n\) depth-two, gap-one fillers.  With
\[
L_n=G_n+3K_n,\quad
H_{n+1}=\left\lfloor\frac{2L_n+4}{3}\right\rfloor,\quad
q_n=3H_{n+1}-2L_n\in\{2,3,4\},
\]
every selected anchor is pd and
\[
Q_{s_n}=\max(0,6-2G_n,q_n)\le4,
\qquad
Q_{n,t}=2G_n+6t+q_n-2\quad(1\le t\le K_n).
\]
Thus the skipped mass in macro-block \(n\) is exactly
\[
K_n(2G_n+q_n-2)+3K_n(K_n+1).
\]
Consequently H2 holds at \(V=1\), while arbitrary \(K_n\) allow zero selected
anchor density, unbounded skipped runs, and quadratic mass.  In the stated
\(G_n=1,\ K_n=n+1,\ H_0\ge2\) specialization,
\[
\frac{3^{H_n+2K_n}}{2^{H_n+3K_n+1}}
=\frac{(3/2)^{H_n}(9/8)^{K_n}}2
\ge(9/8)^{K_n+1},
\]
so \(R\to+\infty\).

**Family Z.**  For arbitrary \(K_n\ge1,\ G_n\ge2\), insert first a depth-one
filler and then \(K_n\) depth-two, gap-one fillers.  Put
\[
L_n=G_n+2+3K_n,\quad
H_{n+1}=\left\lfloor\frac{2L_n}{3}\right\rfloor,\quad
q_n=3H_{n+1}-2L_n\in\{-2,-1,0\}.
\]
Every selected anchor is pd with \(Q_{s_n}=0\); the depth-one filler and the
\(t\)-th depth-two filler have, respectively,
\[
q_n+2G_n+2,\qquad q_n+2G_n+6t+2.
\]
The selected block's pd even exit supplies H2 at \(V=0\), while density can
again vanish and skipped mass is again quadratic.

The two displayed periodic predecessor words are likewise exact max-plus
objects with
\[
Q=(4,7,13,19,25),\qquad Q=(0,4,7,13,19,25);
\]
their selected phases are cofinal and pd.  The seed-63 computation is claimed
only as a finite genuine-map shadow.

Across a P macro-block,
\[
\Delta R_n=(\log_2 3-1)H_n+(2\log_2 3-3)K_n-G_n.
\]
Since both logarithmic coefficients are positive, \(G_n=1\) and large \(K_n\)
cross any prescribed finite upper target, while \(K_n=1\) and large \(G_n\)
cross any prescribed finite lower target.  Recursion therefore permits
alternating crossings, showing that the cofinal clearance inventory itself
chooses neither the CT nor NT side and supplies no one-sided rate.

The page expressly does not promote the computational repetition-density wall
to a theorem.  It says that an escape must consume one of the cofactor,
S-unit/Diophantine, or sparse-separator word-arithmetic lanes.  The plus sign
enters only with THEOREM U's positive carry/even-bank factors; the abstract
score families themselves remain sign-blind.  Finite parity cylinders are
realizable, but no finite realization is used as an infinite-orbit assertion.

## (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not found after check.**  Universal
   claims are confined to the grammar family; density-zero examples are
   explicitly parameter-conditioned.
2. **Induction presupposing termination: not found after check.**  Score
   descent is ordinary induction over the infinite macro index and assumes no
   orbit termination.
3. **Probabilistic/averaging heuristic as proof: not applicable.**  Every
   family and density statement is deterministic.
4. **Circular use of a Collatz-equivalent statement: not found after check.**
   The page proves a model-theoretic fence and claims no kill.
5. **Exceptional sets dropped from density reasoning: not found after
   check.**  Selected and skipped anchors are separately counted, and the
   zero-density condition is stated as
   \(N/(N+\sum_{n<N}K_n)\to0\).
6. **2-adic conjugacy misuse: not found after check.**  Finite parity-cylinder
   realization is not transported to an infinite integer orbit.
7. **Finite verification overreach: not found after check.**  The driver calls
   its finite schedules replays; the infinite conclusions are supplied by the
   symbolic score proof.
8. **Relaxed/averaged system substituted for an orbit: not found after
   check.**  The scope twice says max-plus grammar only.

Named patterns:

1. **Model-class transport instead of entailment: passed.**  Families P and Z
   are used to refute entailment by the L577 ledger, not to classify positive
   orbits.
2. **Infinite-family uniformity from finitely many instances: passed.**
   \(K_n,G_n,H_0\) remain arbitrary in the proof; no constant is inferred from
   the 80/73/60 author replays.
3. **Consequence sentences: passed.**  The density, run, mass, and slope
   consequences each have a parameter that independently destroys the
   proposed universal law.  “No law” is limited to the four enumerated forms
   and to ledger-only entailment.
4. **Sequence quantifier missing its inventory: passed.**  The selected
   inventory is cofinal, the density is anchor-density, and the scope excludes
   mantissa/orbit realization.
5. **Reproducibility notes: passed.**  From the pinned archive, the exact
   command on the evidence page printed both periodic tuples, all P/Z replay
   lines, slope alternation, the seed-63 shadow, and `OVERALL PASS`.
6. **Verdict words spelled in full: passed in this report.**
7. **Certified-bracket function failing silently: not applicable.**  No
   capped enclosure routine occurs.
8. **Harness leg with no failing input: passed.**  The independent leg names
   `P(1,2)` and `Z(1,2)` for rounding mutations, a 20-block density mutation,
   `P(64,1)` for a skipped-clearance cap, and alternating signed targets for a
   monotonicity mutation.

The dedupe-before-testing discipline is not applicable.  Under the
evidence-tests-its-own-clauses discipline, the frozen driver checks each
displayed formula on independent finite schedules, while the verifier leg
separately checks the quantifier-bearing sparse, unbounded, slope, and
finite-cylinder consequences.

## (c) Weakest steps re-derived

**Global-score dominance for Family P.**  In a P macro, the \(t\)-th filler
lies \(G+3(t-1)\) steps after the selected exit and hence has relative score
\[
6-2G-6(t-1).
\]
The next selected anchor has relative score \(q\).  Since
\(q\in\{2,3,4\}\), it is at least every filler score.  Also
\[
S_{s_{n+1}}+2e_{s_n}=q<5H_n=S_{s_n}+2e_{s_n},
\]
so selected global scores strictly descend.  The next selected anchor
therefore dominates every omitted later macro.  This proves
\[
Q_{s_n}=\max(0,6-2G_n,q_n).
\]
From filler \(t\)'s exit, the next selected anchor is
\(3(K_n-t)+1\) steps away, so its relative score is
\[
3H_{n+1}-2(3(K_n-t)+1)
=2G_n+6t+q_n-2.
\]
Summing gives the claimed mass exactly.  Ties do not hurt: all definitions use
inclusive maxima.

**Family Z and the \(Q=0\) boundary.**  Relative to the selected exit, the
depth-one score is \(3-2G<0\), the first depth-two score is \(2-2G\le-2\),
and the next selected score is \(q\le0\).  Hence the selected clearance is
exactly zero.  From the depth-one exit, the next selected anchor is
\(3K+1\) steps away, giving \(q+2G+2\); from depth-two filler \(t\), it is
\(3(K-t)+1\) steps away, giving \(q+2G+6t+2\).  The next selected anchor
dominates the remaining fillers and its whole tail, so these are infinite,
not truncated, maxima.  L577(E)'s equality-inclusive depth-zero clause is
exactly why the pd even exit supplies the \(V=0\) H2 witness.

**Quantifier strength of the fence.**  At one selected count, arbitrary \(K\)
already destroys a selected-count-only clearance or mass cap:
\[
Q_{\rm last}=2G+6K+q-2,\qquad
M_{\rm skip}\ge3K(K+1).
\]
Choosing \(K_n=n+1\) makes
\[
\frac{N}{N+\sum_{n<N}(n+1)}\longrightarrow0
\]
and makes skipped runs unbounded.  Exact power comparisons implement the slope
crossings: \(R>t\) iff \(3^D>2^{D+E+t}\), and \(R<-t\) iff
\(3^D2^t<2^{D+E}\).  Thus arbitrary alternating integer targets suffice for
arbitrary finite real targets.  Finally, every finite shortcut parity word is
realized by one residue modulo \(2^N\): extending a length-\(N\) parity word by
one bit uniquely chooses one of the two lifts modulo \(2^{N+1}\), since the
current affine multiplier is odd.  This proves the finite-cylinder sentence
without turning it into infinite realization.

## (d) Strongest attack

The attack tried to break the page at its broadest quantifier.  It enumerated
all two-macro parameter pairs in the boxes
\[
1\le K\le5,\quad1\le G\le6\quad(P),\qquad
1\le K\le5,\quad2\le G\le7\quad(Z),
\]
including the sharp \(H_0=1\) boundary.  Instead of using the frozen driver's
forward clearance routine, it ranked every anchor by global \(S=3d-2p\), then
proved that the terminal selected score dominates every omitted continuation.
It separately attacked the fence with sparse, large-clearance, rounding, and
alternating-slope mutations.

The route is structurally disjoint: the author replays several long generated
schedules and computes a future maximum on each; this leg exhausts two-macro
boxes, uses global-score ordering plus a certified tail cutoff, and linearly
minimizes exact power witnesses rather than doubling parameters.

Exact rerun command:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot3/verify_lot3.py
```

Printed output:

```text
LOT 3 INDEPENDENT GLOBAL-SCORE AUDIT -- exact integers
PASS exhaustive two-macro boxes: schedules=1800, P formula checks=12600, Z formula checks=16200; H_0=1 boundary included
PASS infinite-tail certification: selected S strictly descends; next-selected dominance makes every finite maximum exact
PASS periodic predecessors by four literal periods: V1 Q=(4,7,13,19,25), V0 Q=(0,4,7,13,19,25)
PASS sparse/mass attacks: first 20 K_n=n+1 blocks have selected density=20/230<1/10; last block mass=1340
PASS unbounded skipped inventory: P(K,G)=(64,1) has last filler Q=388>100
PASS alternating selected-boundary slope targets: +1[K=5,G=1] -2[K=1,G=11] +3[K=6,G=1] -4[K=1,G=16] +5[K=14,G=1] -6[K=1,G=29] +7[K=9,G=1] -8[K=1,G=27] +9[K=34,G=1] -10[K=1,G=61]
PASS finite-cylinder scope stress: every one of 2^12 parity words has a residue mod 2^12
PASS mutations fired on named inputs: upward rounding P(1,2) gives q=5 and Z(1,2) gives q=1; density floor uses 20-block prefix; monotonicity uses +/- targets
OVERALL PASS -- no Lot 3 ledger-level statement refuted
```

The mutations all fired.  Upward rounding changes P's \(q\) from \(2\) to
\(5\) and Z's from \(-2\) to \(1\) at \((K,G)=(1,2)\); a \(1/10\) density
floor fails at \(20/230\); a cap \(Q\le100\) fails at \(Q=388\); and the slope
crosses \(+1,-2,\ldots,+9,-10\).  None is a statement made by the frozen page.

## (e) Dependency check

The sanctioned live read at this verdict used parent head
`91c1fca6f2386723ecd7151886b2c49aaa4deac2` and ledger blob
`1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`.  No relevant row carried
`standing: stale`.

- **L577 — tier 0:** load-bearing for the anchor clearance, pd criterion,
  closed cone, and H2 bridge.
- **L379 — tier 1:** THEOREM U supplies the named cofactor/carry escape lane
  and sign-site interpretation; no P/Z max-plus formula assumes an orbit
  realization.
- **L578 and L579 — tier 0:** not consumed by the family proof.  Their
  financing/recycling vocabulary is contextual only.
- **L325 and L683 — tier 1; L393 — tier 0:** not consumed by Lot 3.

The earlier batch order is acyclic.  Lot 1's consecutive/cofinal repair was
adjudicated first and survived.  Lot 2 was `refuted-as-stated`, but Lot 3 uses
only its separately reproduced even-bank cap fragment; Lot 2's defect is the
unrelated unqualified \(c=2\) tracking sentence.

Dual reading required by the seed:

1. **Statement audit:** the page labels itself tier 0, calls the proofs
   candidates, and does not assert a stronger tier.  Its statements survived
   the present attacks.
2. **Strict verify.md promotion eligibility:** the load-bearing L577 row is
   tier 0, so clause (e) blocks promotion until L577 is independently graded.
   Per the commission, that tier-0 dependency is a hold, not a refutation of
   this page.  This report promotes nothing.

## Independence

Lot 3 uses the report-level four-check record, including the iteration-42.2
recheck.  Its page, evidence index, and driver came from the pinned archive,
with SHA-256 hashes
`f7aa99cb2f6987bdb06ee8414fa48bff645d3ccf62b0248ad71de22081891eab`,
`d438653c651eb0ec24e3daa717cd573c9296243d48c9cb2d5149ec5f9485a242`,
and
`318dbe42d41bed701330dd18f1d52eef4a57de55bbbc5486977175bdb968b7a1`.
No working-tree claim byte, inbox body, subscription, or later-lot argument was
used in the verdict.

**Lot 3 verdict: refutation-failed.**

# Lot 4 — `near_critical_sparse_selection_fence`

## (a) Restatement

Lot 4 combines the sparse H2 selection of Lot 3 with the near-critical ledger
corner.  At the L577 max-plus level it claims a Family N for which all four
properties coexist:

1. \(R_i\to+\infty\) at every anchor;
2. \(\sum_i2^{-R_i}=\infty\);
3. the pd-anchor set is cofinal but has anchor-density zero; and
4. skipped clearances are unbounded with quadratic mass per macro-block.

Consequently no positive-density, bounded-selected-gap, skipped-mass,
skipped-run, or one-sided-slope law follows from
\[
\text{L577 ledger}+\mathrm{H2}+(R_i\to\infty)
  +\left(\sum_i2^{-R_i}=\infty\right)
\]
alone.  The construction is explicitly a grammar countermodel, not an orbit.

The ledger is
\[
p_{i+1}=p_i+d_i+g_i,\quad e_i=p_i+d_i,\quad S_i=3d_i-2p_i,
\]
\[
Q_i=\max\!\left(0,\max_{k>i}
  \{3d_k-2(p_k-e_i)\}\right),
\]
with \(i\) pd iff \(S_i\ge S_k\) for every \(k>i\), equivalently
\(Q_i\le5d_i\).  Also
\[
R_i=(\log_2 3)D_i-p_i,\qquad D_i=\sum_{j<i}d_j.
\]

For arbitrary \(\Delta_0\ge3\), block \(n\) consists of a deep anchor of depth
\(\Delta_n\), then one depth-one shallow anchor, then \(G_n\ge0\) depth-two
anchors, then \(L_n-1\) depth-one anchors, with \(L_n\ge1\) and every gap one.
Put
\[
\ell_n=3G_n+2L_n+1,\qquad
\Delta_{n+1}=\left\lfloor\frac{2\ell_n+5}{3}\right\rfloor,
\]
\[
\sigma_n=2\ell_n+5-3\Delta_{n+1}\in\{0,1,2\}.
\]
The page claims
\[
Q_{\mathrm{deep}(n)}=5-\sigma_n\in\{3,4,5\},
\]
every deep anchor is pd, no shallow anchor is pd, and for a shallow exit
\(e_j\),
\[
Q_j=(5-\sigma_n)+2(e_j-e_n).
\]
Thus H2 holds at \(V=1\), and skipped mass has quadratic order in \(\ell_n\).

The page then makes the following additional general-family density sentence:
because block \(n\) contains \(1+G_n+L_n\) anchors, the selected density
vanishes **exactly when** \(G_n+L_n\to\infty\).  This sentence is part of the
frozen statement surface and is false; the counterexample is in part (d).

For the all-\(n\) band theorem, the page restricts exactly to
\(G_n\equiv0\) and assumes \(\Delta_0\ge7\).  Let
\[
a=\log_2 3-1,\qquad \beta=\log_2(4/3)=1-a,
\]
\[
\rho_n=R_{\mathrm{deep}(n)},\quad \tau_n=\log_2(n+2),\quad
e_n=\rho_n-\tau_n,\quad \delta=\frac1{20}.
\]
The available block moves form the descending progression
\[
\Delta R_n=a\Delta_n-1-L\beta,\qquad L\ge1.
\]
The unique \(L_n\) is chosen in one of two half-open windows:
\[
\begin{array}{ll}
e_n<0:&\Delta R_n\in
[\Delta\tau_n+\delta,\ \Delta\tau_n+\delta+\beta),\\[2mm]
e_n\ge0:&\Delta R_n\in
[\Delta\tau_n-\beta-\delta,\ \Delta\tau_n-\delta).
\end{array}
\]
Reachability reduces exactly to \(a\Delta_n\ge41/20\); growth satisfies
\(\Delta_{n+1}\ge\Delta_n+1\) from \(\Delta_n\ge7\).  The exact certificates
named are
\[
3^{80}>2^{121},\quad 3^{220}>2^{341},\quad 3^7>2^{10}.
\]
The mutations \(\Delta_0=3\) and \(4\) must fail with
\[
3^{60}<2^{101},\qquad 3^{100}<2^{161}.
\]

The error recurrence is
\[
\begin{array}{ll}
e_n<0:&e_{n+1}\in[e_n+\delta,e_n+\delta+\beta),\\
e_n\ge0:&e_{n+1}\in[e_n-\beta-\delta,e_n-\delta).
\end{array}
\]
Since \(\beta+\delta<1/2\), the steady region is invariant.  Starting from
\(e_0=-1\), the climb enters it, and the asserted band is
\[
|\rho_n-\tau_n|<1\quad(n\ge1),
\]
with the equality \(e_0=-1\) retained at \(n=0\).

The upper band gives
\[
2^{-\rho_n}>\frac1{2(n+2)}
\]
and hence divergent ledger series.  The lower band gives
\(\rho_n\to\infty\).  Inside a block, the forced order yields
\[
R_i\ge\min(\rho_n,\rho_{n+1}),
\]
so runaway is pointwise.  Growth forces \(L_n\to\infty\); this sufficient
condition makes deep-anchor density zero and skipped mass quadratic.

No all-\(n\) theorem is asserted for the two-letter \(G_n>0\) greedy: that
driver is finite verification only.  The FLOOR paragraph excludes from
divergent positive orbits only the divergent-series sub-family
\(G_n\equiv0,\ \Delta_0\ge7\), using L683 plus the anchor factorisation; it
does not widen the exclusion to all Family N.  Independently, if any
infinite Family-N tail were realized by a divergent orbit, then all gaps being
one and L579(iv)–(v) would force unbounded mantissas.  The sign site and the
three reopening lanes remain cofactor, S-unit/Diophantine, and sparse-separator
word arithmetic.  No claim of THEOREM-U compliance, infinite orbit
realization, or a Collatz kill is made.

## (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not found.**  The all-\(n\) band has a
   symbolic induction; the separate two-letter replay is expressly finite.
2. **Induction presupposing termination: not found after re-derivation.**
   Global deep scores strictly descend, so finite induction on block distance
   proves tail dominance; the band induction proceeds over every \(n\) and
   assumes no orbit termination.
3. **Probabilistic/averaging heuristic as proof: not applicable.**  The
   construction and all decisions are deterministic.
4. **Circular use of a Collatz-equivalent statement: not found.**  L393 is
   used as cell vocabulary and L683 only for the separately fenced
   orbit-unrealizability paragraph.
5. **Exceptional sets dropped from density reasoning: no exceptional-set
   drop, but a different density defect was found.**  The page confuses
   termwise block growth with the Cesàro condition controlling global density.
6. **2-adic conjugacy misuse: not found.**  Finite parity cylinders are not
   promoted to an infinite orbit.
7. **Finite verification overreach: passed for the theorem actually stated.**
   The all-\(n\) claim is only the one-letter sub-family and has a proof; the
   two-letter family is labelled finite-only.
8. **Relaxed/averaged system substituted for an orbit: not found.**  The
   grammar/orbit fence is explicit, including in the FLOOR section.

Named patterns:

1. **Model-class transport instead of entailment: passed.**  Family N refutes
   ledger-only entailment; it is never classified as a positive orbit.
2. **Infinite-family uniformity from finite instances: passed on the band,
   failed nowhere else.**  The one-letter constants are uniform by exact
   inequalities; no all-\(n\) two-letter claim is made.
3. **Consequence sentences: defect found.**  Frozen lines 132–137 say selected
   density vanishes “exactly when” \(G_n+L_n\to\infty\).  The displayed
   block count proves only a statement about Cesàro averages.
4. **Sequence quantifier carries its inventory: defect found at the same
   sentence.**  Termwise divergence is sufficient, not necessary, for global
   anchor-density zero.
5. **Reproducibility notes: passed.**  Both commands from the pinned evidence
   index were run.  `main.py` ended
   `OVERALL PASS -- Family N certified on every checked leg`; `band.py` ended
   `OVERALL PASS -- the all-n band closes and the alphabet reduces to one
   shallow letter`.
6. **Verdict words spelled in full: passed in this report.**
7. **Certified-bracket functions fail loudly: passed.**  Ambiguous bit
   extraction returns a still-outward certified interval, not an uncertified
   cap artifact, and the result is cross-checked inside two direct power
   brackets.
8. **Harness leg with no failing input: passed.**  The density counterexample
   is an exact infinite parameter family; \(\Delta_0=3,4\) and the
   upward-rounded cone are separate named mutation inputs.

The dedupe-before-testing discipline is not applicable.  Under the
evidence-tests-its-own-clauses discipline, the frozen drivers have no leg that
tests the reverse implication in “exactly when”; that unwatched consequence
sentence is precisely where the refutation lands.

## (c) Weakest steps re-derived

**Clearances and exact pd set.**  Relative to a deep exit, the first depth-one
score is \(1\), the \(t\)-th depth-two score is \(-6(t-1)\), trailing
depth-one scores are smaller, and the next deep score is
\[
3\Delta_{n+1}-2\ell_n=5-\sigma_n.
\]
Each deep global score is strictly larger than the next deep score because
\[
S_{\mathrm{deep}(n)}+2e_n=5\Delta_n>5-\sigma_n
=S_{\mathrm{deep}(n+1)}+2e_n.
\]
Each deep also dominates the shallow anchors of its own block.  Induction on
the finite number of intervening blocks therefore majorizes the entire future
without an induction-at-infinity.  This gives \(Q_{\rm deep}=5-\sigma\).

For a shallow exit at offset \(\delta'=e_j-e_n\), the next deep contributes
\[
(5-\sigma_n)+2\delta'.
\]
It dominates all nearer shallow scores and every later block.  The first
depth-one has \(\delta'=2\), hence \(Q=9-\sigma\ge7>5\); the first depth-two
has \(\delta'=5\), hence \(Q=15-\sigma>10\); every later shallow offset is
larger.  Thus no shallow anchor is pd.  This derivation is independent of the
band.

**Reachability and growth.**  The progression top is
\(a\Delta_n-1-\beta\).  Since
\(\Delta\tau_n\le\Delta\tau_0=a\), reaching either window follows from
\[
a\Delta_n-1-\beta\ge a+\delta
\iff a\Delta_n\ge\frac{41}{20}.
\]
At \(\Delta_n\ge4\) this is \(3^{80}>2^{121}\).

The chosen move always obeys
\[
\Delta R_n<\Delta\tau_n+\delta+\beta,
\]
so
\[
L_n>\frac{a\Delta_n-1-\Delta\tau_n-\delta}{\beta}-1.
\]
Since
\[
\Delta_{n+1}=\left\lfloor\frac{4L_n+7}{3}\right\rfloor
\ge\frac{4L_n+5}{3},
\]
it exceeds \(\Delta_n\) when
\[
\Delta_n(4a-3\beta)
\ge4(1+\Delta\tau_n+\delta)-\beta.
\]
The right side is at most \(5\log_2 3-9/5\), while
\(4a-3\beta=7\log_2 3-10>0\).  At \(\Delta_n=7\), the remaining inequality is
exactly \(3^{220}>2^{341}\).  Hence
\(\Delta_{n+1}\ge\Delta_n+1\).

At \(\Delta_0=3\), reachability would require
\(3^{60}\ge2^{101}\), which is false.  At \(\Delta_0=4\), \(L_0=1\) is the
unique choice and cone-tightness gives \(\Delta_1=3\); the block-one window
would require \(3^{100}\ge2^{161}\), also false.  Both named mutations are
therefore exact.

**Band, pointwise floor, and four coexistence conclusions.**  Substitution
gives the two error intervals verbatim.  If \(|e_n|<1/2\), either case yields
\(|e_{n+1}|<\beta+\delta<1/2\), where
\[
4^{20}<2^9\,3^{20}
\]
is exactly \(\beta+\delta<1/2\).  While \(e_n<0\), the increment is at least
\(\delta\).  Equality with \(\delta=1/20\) is actually impossible: after
raising the equality to the twentieth power, its two-adic valuations differ
by \(1\bmod20\).  Thus from \(e_0=-1\) the open steady interval is reached
within the stated ten blocks.  Already the first step gives \(e_1>-1\), so
the strict unit band holds for every \(n\ge1\).

The harmonic lower bound proves series divergence, while the lower band and
the in-block ordering prove pointwise runaway.  With \(G=0\),
\(\Delta_{n+1}\to\infty\) and
\(3\Delta_{n+1}\le4L_n+7\) force \(L_n\to\infty\); this is sufficient for
density zero.  The \(j\)-th shallow exit has offset \(2j\), so its clearance
is \(5-\sigma+4j\), and the skipped mass is
\[
L(5-\sigma)+2L(L+1),
\]
quadratic in \(L\).  Thus all four advertised coexistence conclusions survive
the refutation below.

## (d) Strongest attack

The strongest attack separated **local block density** from the global natural
density of the selected set.  Take the valid infinite Family-N parameters
\[
G_n=0,\qquad L_{2k}=1,\qquad L_{2k+1}=2k+2,
\qquad \Delta_0=3,
\]
with every subsequent \(\Delta_n\) cone-tight as on the page.  The clearance
theorem still makes exactly one deep anchor pd in each block.

After \(2M\) blocks, the number of pd/deep anchors is \(2M\), while the total
number of anchors is
\[
\sum_{k=0}^{M-1}\bigl[(1+1)+(1+(2k+2))\bigr]
=M^2+4M.
\]
Hence the boundary density is
\[
\frac{2M}{M^2+4M}=\frac2{M+4}\longrightarrow0.
\]
The ratio at the beginning of each intervening block has the same zero limit,
and it only decreases while shallow anchors are traversed, so the full natural
density is zero.  Yet \(G_{2k}+L_{2k}=1\) for every \(k\); the sequence does
not tend to infinity.  This is an exact counterexample to “exactly when.”

The exact repair is
\[
\frac1N\sum_{n<N}(G_n+L_n)\longrightarrow\infty,
\]
which is equivalent to selected density zero, or simply replacing “exactly
when” with the sufficient “whenever.”  No repair to the all-\(n\) band is
needed.

The independent leg also rebuilt the \(G=0,\Delta_0=7\) band.  It makes every
window decision by twentieth-power integer comparisons, not by the author's
rational logarithm enclosure or midpoint choice; clearances are recovered from
global score order.  This disjoint route therefore does not share either
driver's enclosure/greedy bug class.

Exact rerun command:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot4/verify_lot4.py
```

Printed output:

```text
LOT 4 INDEPENDENT LOG-FREE BAND AUDIT -- exact integers
PASS exact certificates: beta<1/2, beta+1/20<1/2, reachability_delta4, growth_delta7, positive_growth_coefficient, delta3_block0_break, delta3_block1_break
PASS one-letter greedy by twentieth-power comparisons: blocks=12, terminal depth=5998, materialized anchors=9620
PASS all checked boundary bands and structure: e_0=-1 tie, skipped anchors=9607, skipped mass=56478063; pd set exactly the deep anchors
PASS reachability/growth hypotheses are live: Delta_0=3 fails at block 0; Delta_0=4 forces L_0=1, Delta_1=3, then fails at block 1
PASS cone-rounding mutation fires at L=1: ceiling depth 4 gives next-deep score 6, outside Q_deep<=5
REFUTATION density iff, input G_n=0, L_(2k)=1, L_(2k+1)=2k+2: at M=100, pd=200, anchors=10400, density=1/52=2/(M+4), max_L=200; density tends to zero but G_(2k)+L_(2k)=1 forever
REPAIR exact criterion: (1/N) sum_{n<N}(G_n+L_n) -> infinity; alternatively replace 'exactly when' by 'whenever'
OVERALL REFUTATION -- Lot 4 is refuted as stated at frozen page lines 132-137; the all-n G_n=0 band itself survived
```

Every mutation is red-capable: \(\Delta_0=3\) and \(4\) make the specified
windows unreachable, and replacing the cone floor by a ceiling at \(L=1\)
raises the next-deep score to \(6\), violating \(Q_{\rm deep}\le5\).

## (e) Dependency check

At this verdict the sanctioned live read again used parent head
`91c1fca6f2386723ecd7151886b2c49aaa4deac2` and ledger blob
`1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`.  It printed:

- **L577 — tier 0:** load-bearing for the clearance, pd, and H2 ledger.
- **L579 — tier 0:** load-bearing only for the unbounded-mantissa realization
  price.
- **L379 — tier 1:** its factor bracket is used in the FLOOR transport and its
  positive carry names the sign site.
- **L683 — tier 1:** load-bearing only for orbit-unrealizability of the
  divergent-series sub-family \(G_n\equiv0,\Delta_0\ge7\).
- **L393 — tier 0:** the `kill(FD)` identification target/cell vocabulary; it
  is not needed for the max-plus countermodel.
- **L578 — tier 0 and L325 — tier 1:** not independently consumed here.

No row carried `standing: stale`, and the page asserts no false tier.  The
FLOOR paragraph does not claim L683's forbidden downstream kill sentence and
does not widen its exclusion to the two-letter family.

Batch order is acyclic: Lot 3 was verified first and survived.  Lot 2's overall
verdict is `refuted-as-stated`, but Lot 4 uses only its separately reproduced
factorisation/equivalence fragments; the \(c=2\) wording defect is irrelevant
to this construction.

Under strict verify.md clause (e), tier-0 L577 and L579 would already block
promotion.  The present `refuted-as-stated` verdict does not rest on that hold:
it rests on the dependency-free Family-N density counterexample above.

## Independence

Lot 4 uses the report-level four-check record, including the iteration-42.2
recheck.  Its page, evidence index, `main.py`, and `band.py` came from the
pinned archive, with SHA-256 hashes
`1acc455523422472a67fd8f12cac99b9c3a1c15b5ca529dfac5955f74e9e3bfb`,
`12a3866d1216b94b44f40ac0d2798980247e4c49a8d54bb0ad73a1bacce08b08`,
`93b04e32123c019ae4926b526dfb1ebba4bfb56238bd20a2340837adb55732bb`,
and
`9ec777802344d58c1a913230a171ff351a08eb432055398f5fa5ec194e835439`.
No working-tree claim byte, inbox body, or subscription entered the verdict.

**Lot 4 verdict: refuted-as-stated.**

# Lot 5 — `aggregate_clearance_is_ledger_visible`

## (a) Restatement

**Exact aggregate.**  Fix \(N\ge1\) and consecutive pd anchors
\[
p_0<p_1<\cdots<p_N
\]
of one positive shortcut-\(T\) orbit.  For every \(i<N\), the clearance at
the exit \(e_i=p_i+d_i\) is assumed positive.  Write
\[
d_i=v_2(x_{p_i}+1),\qquad
\tau_i=p_{i+1}-e_i,\qquad
m_i=\frac{x_{p_i}+1}{2^{d_i}},\qquad
\Lambda_i=\frac{x_{p_i}+1}{x_{p_i}}.
\]
On \([e_i,p_{i+1})\), let \(O_i,E_i\) count odd/even steps and let \(P_i\)
be the product of the exact odd-step \(1+1/(3x)\) factors.

The earliest later anchor attaining L577(B)'s closed maximum is asserted to
be \(p_{i+1}\), the next pd anchor.  Consequently
\[
Q_i=3d_{i+1}-2\tau_i
\]
without H1.  The page expressly says that this positional inference uses
L577(A)/(B) and unconditional L578(b), and that H1-scoped L578(e) must not be
cited.

The per-window multiplicative identity is
\[
2^{Q_i+5\tau_i}m_{i+1}^3
=x_{e_i}^3\,3^{3O_i}P_i^3\Lambda_{i+1}^3.
\]
After multiplying the \(N\) identities, the initial-run factors,
Archimedean factors, endpoint \((x+1)/x\) corrections, and mantissas form a
coboundary and cancel exactly.  The claimed equivalent ledger forms are
\[
\sum_{i<N}Q_i+5\sum_{i<N}\tau_i
=3\bigl((p_N-p_0)+d_N-d_0\bigr),
\]
\[
\sum_{i<N}Q_i
=3\sum_{i<N}d_i-2\sum_{i<N}\tau_i+3(d_N-d_0),
\]
and
\[
\sum_{i<N}Q_i
=5\sum_{i\le N}d_i-3d_0-2d_N-2(p_N-p_0).
\]
This is identified with, but independently re-derived from, L527's filed
aggregate; no new aggregate inequality is claimed.

**Formal equality family.**  At every anchor index \(i\), take \(g_i=1\),
\(d_i\in\{1,2\}\), \(p_{i+1}=p_i+d_i+1\), and
\(S_i=3d_i-2p_i\).  The particular aperiodic member has \(d_i=1\) at
positive powers of two and \(d_i=2\) elsewhere.  For every binary depth word,
\[
S_i-S_{i+1}=5d_i+2-3d_{i+1}\ge1.
\]
Thus every scheduled anchor is a strict global pd record, the next anchor is
the clearance witness,
\[
Q_i=3d_{i+1}-2\in\{1,4\},
\]
L577(C) takes its reset entry while the carry entry is nonpositive, and H2
holds with \(V=1\).

For the powers-of-two member, if \(D_n=\sum_{i<n}d_i\), then
\[
\frac{3^{D_n}}{2^{D_n+n}}
=\left(\frac98\right)^n\left(\frac23\right)^{h(n)}
\longrightarrow\infty
\]
for a logarithmic exceptional count \(h(n)\).  Its aggregate clearance divided
by block clock tends to \(4/3\), while the summed reset toll is attained
termwise.  For an arbitrary binary depth word, the page states the exact NT
criterion
\[
(\log_2 3-1)D_n-n\longrightarrow\infty
\]
and the sufficient density condition
\[
\limsup_{n\to\infty}\frac{\#\{i<n:d_i=1\}}n
<2-\frac1{\log_2 3-1}.
\]
The frozen parenthetical prints the latter constant as
`0.29047…`.

**Two realizations, with their fences.**  The rational \(c=1\) lift starts at
\(m_0=1\) and obeys
\[
x_i=2^{d_i}m_i-1,\qquad
m_{i+1}=\frac{3^{d_i}m_i+1}{2^{d_{i+1}+1}}.
\]
It remains positive, obeys the exact prescribed branch and financing
identities, and grows under NT.  It is expressly not an integer orbit:
\(m_1=5/2\).

For every *finite* binary depth word, the page also claims infinitely many
honest positive-integer completions ending in a power-of-two tail.  Adding a
period \(\varphi(3^O)\) to the terminal exponent gives arbitrarily high
representatives with the same finite parity word, scheduled global pd anchors,
and clearances, while the finite \(+1\)-products tend to \(1\).  These are
convergent completions, not one infinite divergent realization.

**Closure and reopening.**  The frozen consequence sentence says that this
closes “any non-pointwise clearance budget” obtained from (i) the
depth/position ledger alone, (ii) ordered-field reasoning from the exact
transfer identities alone, or (iii) finite-cylinder/height-free reasoning
alone.  It does not claim an honest divergent counterexample.  It names exactly
three successor inputs: cofactor arithmetic (injection 3), S-unit finiteness
(injection 4), or word arithmetic beyond consecutive repetition, such as
nonconsecutive recurrence or a proved density pinch.  It further says that the
exhibited infinite powers-of-two grammar and every member with unbounded early
squares are already excluded by the tier-1 repetition rows L11(3)/L35, while
the whole low-density corner is only empirically pinched.

**Reproducibility assertions.**  The page advertises the primary exact battery
reported in its evidence index.  It additionally says that a *second, fully
disjoint implementation* checked 20,200 seeds, 105,792 chains, and 433,757
windows, including positional earliest attainment, the full rational lift,
and the completions.  This latter coverage sentence is part of the frozen
claim surface.

## (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: no mathematical-family upgrade found.**
   The completion theorem has a word-independent proof, rather than being
   inferred from its 502 finite tests.  The separate reproducibility overclaim
   is filed below.
2. **Induction presupposing termination: not found.**  Score descent is an
   explicit adjacent inequality, and positivity of the rational lift is
   ordinary finite induction over its prescribed blocks.
3. **Probabilistic or averaging heuristic presented as proof: not found in the
   proved clauses.**  The approximately \(1/3\) repetition-density wall is
   labelled computational evidence and the whole-corner pinch is labelled
   open.
4. **Circular use of a Collatz-equivalent statement: not found.**  Honest
   completions are convergent and are used only to defeat finite-cylinder
   inference; they are not divergent counterexamples.
5. **Exceptional sets dropped from density reasoning: no set was dropped, but
   the displayed density decimal is false.**  The symbolic threshold is
   correct; its printed decimal is not.
6. **2-adic conjugacy misuse: passed.**  A finite parity cylinder is realized
   only for each finite word.  No compatible sequence of those completions is
   promoted to an infinite integer orbit.
7. **Finite verification overreach: defect found in the coverage prose, not
   in the completion theorem.**  The theorem is proved symbolically.  Frozen
   lines 199–203, however, report a large second implementation absent from the
   frozen evidence tree.
8. **Relaxed/averaged system substituted for an orbit: passed.**  The rational
   lift is repeatedly fenced as nonintegral and supports only the
   ordered-field non-entailment claim.

Named patterns:

1. **Model-class transport instead of entailment: one literal-scope defect.**
   The three models validly show that no consequence *incompatible with those
   models* follows from the corresponding inputs.  They do not establish the
   unqualified absence of “any non-pointwise budget”; for example
   \(\sum_{i<N}Q_i\le4N\) is itself a non-pointwise ledger-only budget on every
   displayed binary word.
2. **Infinite-family uniformity from finite instances: passed for the
   mathematical constructions.**  The score-drop proof is uniform in the
   word, and the completion proof uses the full unit group modulo \(3^O\).
3. **Consequence sentences: defects found.**  The exact density expression is
   followed by a false decimal equality, and the closing “any budget” sentence
   is wider than the countermodel argument warrants.
4. **Sequence quantifiers carry their inventory: passed.**  The formal family
   is explicitly \(d_i\in\{1,2\}\), \(g_i=1\); infinite honest realizability is
   expressly not claimed.
5. **Reproducibility notes: refuted.**  Both committed commands were rerun.
   The primary driver reproduced all of its advertised counts.  The only
   second driver printed ten completion reconstructions and six full-clearance
   replays, not the page's 20,200-seed / 105,792-chain / 433,757-window
   battery.  Its source contains no such orbit leg.
6. **Verdict words spelled in full: passed in this report.**
7. **Certified-bracket functions fail loudly: not applicable to the frozen
   code.**  Its modular searches are exact and assert uniqueness.  The bad
   decimal is a prose calculation, independently bracketed below by exact
   integer powers.
8. **Harness leg with no failing input: passed.**  The independent leg names
   the depth word \((1,2)\), rational block \(0\), seed \(27\), both endpoint
   exponent-cycle boundaries, the two exact density brackets, and the frozen
   file inventory that make its respective checks red.

The dedupe-before-testing discipline is not applicable: the finite orbit
battery asserts exact identities and coverage counts, not statistical
significance.  Under the evidence-tests-its-own-clauses discipline, the
advertised second implementation has no committed leg at all, and neither
frozen driver checks the printed decimal or the universal closure sentence.

## (c) Weakest steps re-derived

**Earliest attainer, financing equality, and cancellation.**  Put
\(B_\rho=3d_\rho-2\rho\).  If \(\rho^\ast>e_i\) is the earliest anchor
attaining the closed L577(B) maximum, then
\(B_\rho\le B_{\rho^\ast}\) for every later anchor, so \(\rho^\ast\) is pd.
If a pd anchor \(\rho'\) lay strictly between \(e_i\) and \(\rho^\ast\), then
pd would give \(B_{\rho'}\ge B_{\rho^\ast}\), whereas earliest attainment
gives the strict reverse inequality.  Hence \(\rho^\ast=p_{i+1}\), with no
H1 input, and
\[
Q_i=3d_{i+1}-2\tau_i.
\]

Exact window transfer and the endpoint identity give
\[
x_{p_{i+1}}
=\frac{x_{e_i}3^{O_i}P_i}{2^{\tau_i}},\qquad
2^{d_{i+1}}m_{i+1}=x_{p_{i+1}}\Lambda_{i+1}.
\]
Cubing their product and using
\(3(d_{i+1}+\tau_i)=Q_i+5\tau_i\) proves Lemma 1.

For the initial run,
\[
x_{e_i}+1=3^{d_i}m_i,\qquad
\alpha_i:=\frac{x_{e_i}}{x_{e_i}+1},\qquad
R_i=\alpha_i\Lambda_i.
\]
Tiling \([p_0,p_N)\) therefore gives
\[
\prod_{i<N}\alpha_iP_i\Lambda_{i+1}
=P_{\rm all}\frac{\Lambda_N}{\Lambda_0}
=\frac{2^{p_N-p_0+d_N-d_0}m_N}{3^A m_0}.
\]
Substitution into the product of Lemma 1 cancels \(3^{3A}\), \(m_0,m_N\),
all interior mantissas, and every \(+1\) factor.  The aggregate identity
follows.  Directly summing \(Q_i=3d_{i+1}-2\tau_i\) yields the other two forms
and independently checks all endpoint coefficients.

**Binary family and NT threshold.**  Since
\[
S_i-S_{i+1}=5d_i+2-3d_{i+1},
\]
the minimum over \(\{1,2\}^2\) is \(1\), attained at
\((d_i,d_{i+1})=(1,2)\).  Thus the scores strictly descend, the first later
anchor is the unique maximum, and
\[
Q_i=3d_{i+1}-2\in\{1,4\}.
\]
The carry entry is at most
\(4-2(d_{i+1}+1)\le0\), so L577(C)'s inclusive maximum is satisfied by the
positive reset entry.  This also gives H2 at \(V=1\).

After \(n\) blocks the formal multiplicative growth factor is
\[
\frac{3^{D_n}}{2^{D_n+n}},
\]
whose base-2 logarithm is
\((\log_2 3-1)D_n-n\).  If the depth-one frequency has limsup \(r\), then
\(D_n/n\) has liminf \(2-r\); hence
\[
r<2-\frac1{\log_2 3-1}
\]
is a sufficient uniform positive-margin condition.  This proof supports the
symbolic threshold, not the page's decimal.

**Rational lift and honest completions.**  The rational recurrence is exactly
what results from \(d_i\) prescribed odd branches followed by one prescribed
even branch.  Positivity is immediate from its positive numerator, and each
block multiplies the previous \(x\) by at least
\(3^{d_i}/2^{d_i+1}\).  Thus the NT product supplies the stated lower growth
bound.  At the first block \(m_1=5/2\), so the orbit fence is live.

For a finite parity word \(w\) of length \(L\), containing \(O\) odd letters
and ending in an even letter, write
\[
T^L(x)=\frac{3^Ox+c}{2^L}.
\]
Its parity cylinder is \(x=r+2^Lq\), and its endpoints are
\(z_0+3^Oq\).  The terminal even letter makes \(z_0\) a unit modulo \(3\).
Because \(2\) generates \((\mathbb Z/3^O\mathbb Z)^\times\), choose \(K\)
with \(2^K\equiv z_0\pmod{3^O}\); adding multiples of
\(\varphi(3^O)\) makes
\[
q=\frac{2^K-z_0}{3^O}
\]
positive and arbitrarily large.  This yields the honest power-of-two
completion.  Strict score descent handles the scheduled anchors; all even-tail
scores are below the last scheduled score, so their pd status and clearances
are global, not merely prefix-relative.

## (d) Strongest attack

Four independent attacks landed.

1. **Exact numerical refutation.**  Let
   \[
   c_\ast=2-\frac1{\log_2 3-1}.
   \]
   The lower comparison
   \[
   c_\ast>\frac{3631}{12500}=0.29048
   \]
   is equivalent to
   \(\log_2 3>33869/21369\), certified by
   \(3^{21369}>2^{33869}\).  The upper comparison
   \[
   c_\ast<\frac{29049}{100000}=0.29049
   \]
   is equivalent to
   \(\log_2 3<270951/170951\), certified by
   \(3^{170951}<2^{270951}\).  Therefore frozen line 147's
   `= 0.29047…` is false.  The repair is `0.29048…`, or deletion of the
   parenthetical.
2. **Reproducibility refutation.**  The complete frozen evidence tree has only
   `_index.md`, `main.py`, `run.log`, `independent_completion.py`, and
   `independent_run.log`.  The latter driver reads the primary
   `results.json`, loops over its ten completion records, and performs six
   bounded full-orbit clearance replays.  It contains no seed-range,
   chain-range, aggregate-window, or 4096-row rational implementation.  Its
   fresh output agrees with that source.  Thus frozen page lines 199–203's
   second 20,200-seed / 105,792-chain / 433,757-window implementation is not
   present and cannot be rerun.  Repair requires committing and indexing that
   implementation with its command, or deleting the coverage sentence.
3. **Citation-discipline refutation.**  The page correctly derives the next
   pd witness from L577(A)/(B) and says never to cite L578(e).  Nevertheless,
   frozen `evidence/main.py:17` calls the unconditional cancellation
   “L578(e)'s ledger identity,” and line 297 tags the check
   `L578e-telescope`.  The independent seed-27 input gives
   \[
   (p,p_{\rm next},\tau,O,Q)=(26,33,4,2,10)
   \]
   on a convergent orbit that reaches \(1\) at time \(70\); its eventual
   \(1\leftrightarrow2\) tail makes H1 false.  The identity still holds there
   by the positional argument.  The mathematics survives, but the two evidence
   labels invoke an H1-scoped row outside its hypotheses.  Repair them to
   L577(B)/L578(b) or to the self-contained positional telescope.
4. **Literal closure-scope refutation.**  The family itself proves the
   non-pointwise ledger-only law \(\sum_{i<N}Q_i\le4N\).  Hence a model cannot
   close *every* non-pointwise budget from that input class.  What it closes is
   a budget incompatible with the model—most importantly, a law forcing
   \(o(\text{clock})\) clearance under NT and H2.  That qualifier is the repair.

The structurally disjoint harness imports none of the frozen code.  It computes
global suffix scores rather than replaying the author's local recurrence,
constructs completions from reverse symbolic endpoint equations and a full
exponent-cycle scan rather than the author's forward affine discrete-log lift
or reported-seed replay, and inspects the frozen inventory directly through
Git.  It therefore does not share the frozen drivers' coverage or citation
bug class.

Exact rerun command:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot5/verify_lot5.py
```

Printed output:

```text
LOT 5 INDEPENDENT SYMBOLIC/INVENTORY AUDIT -- exact integers/Fractions
PASS global-score grammar exhaustion: words=8188, blocks=81924; Q in {1,4}, aggregate identity exact
PASS reverse-symbolic honest completions: words=60, financing rows=392, two heights each; sample depths=(2, 1, 2, 1), low_bits=367, high_bits=853
PASS rational c=1 lift: blocks=128, first nonintegral mantissa=5/2; missing-gap mutation fires at block 0
PASS odd-containing honest window without H1: seed=27, p=26, next_pd=33, tau=4, O=2, Q=10, first_one=70; exact financing and positional attainment agree
REFUTATION wrong density decimal at frozen page lines 141-148: 2-1/(log2(3)-1) lies strictly between 0.29048 and 0.29049; exact certificates 3^21369 > 2^33869 and 3^170951 < 2^270951; it is not 0.29047...
REFUTATION H1-scoped citation leakage in frozen evidence/main.py lines 17 and 297: hits=2; the page itself correctly requires L577(B)/L578(b), never L578(e)
REFUTATION unreproducible coverage claim at frozen page lines 199-203: evidence_files=5; the only second driver reads completion records and checks 10 seeds/6 full replays, not 20,200 seeds, 105,792 chains, or 433,757 windows
SCOPE REFUTATION literal 'any non-pointwise budget': input law sum_{i<N} Q_i <= 4N is a non-pointwise ledger-only law satisfied by every displayed {1,2}-depth word; only laws incompatible with the countermodel (such as a sublinear injection-1 budget) are excluded
PASS red controls: coefficient 5->4 fails on depths (1,2); completion congruence scans a full order cycle; missing prescribed gap division fails at rational block 0; dropping either the odd product or terminal factor fails on seed 27
OVERALL REFUTATION -- Lot 5 is refuted as stated; aggregate identity, formal family, rational lift, and honest completion theorem survived
```

The frozen rerun commands were:

```sh
ulimit -t 900
python3 -u "$BASE/evidence/main.py" \
  .fractal/main.collatz.verify_carry_shelf/tmp/execute/author_lot5_output
ulimit -t 900
python3 -u "$BASE/evidence/independent_completion.py" \
  .fractal/main.collatz.verify_carry_shelf/tmp/execute/author_lot5_output
```

The primary driver printed the claimed 6,969 windows, 2,514 chains, 6,335
\(O=0\) windows, 4,096 grammar blocks, 4,096 rational rows, five completion
pairs, and 502 short words, then `OVERALL PASS`.  The second printed exactly:

```text
PASS independent reverse completion audit: records=10, full-clearance-replays=6; WROTE .fractal/main.collatz.verify_carry_shelf/tmp/execute/author_lot5_output/independent_results.json
```

Every keeper leg has a failing input.  The coefficient mutation \(5\mapsto4\)
fails on \((d_0,d_1)=(1,2)\); dropping either multiplicative factor fails on
seed 27; omitting the rational gap division fails at block \(0\); an incorrect
completion congruence fails its full order cycle; either false density bound
reverses its displayed integer-power comparison; and the missing second
implementation fails the five-file frozen inventory.

## (e) Dependency check

The sanctioned live read at this verdict used parent head
`91c1fca6f2386723ecd7151886b2c49aaa4deac2` and ledger blob
`1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`.  It printed:

- **L577 — tier 0:** load-bearing for the positional pd/clearance criterion and
  one-block grammar.
- **L578 — tier 0:** clause (b), not clause (e), is the page's stated
  unconditional financing identity.
- **L579 — tier 0 and L580 — tier 0:** named only as successor/reopening faces,
  not used to prove the countermodels.
- **L379 — tier 1:** the exact shortcut transfer vocabulary is consistent with
  the independently derived block identities; no unproved cycle conclusion is
  imported.
- **L11 — tier 1 and L35 — tier 1:** these are the live tiers of the page's
  repetition-mechanism sentence.
- **L428 — open, no tier:** provenance for the finite-cylinder mechanism; the
  completion argument is re-derived on the page and above, so no assertion of
  L428 is a load-bearing premise.
- **L527 — open, no tier:** identification target for the already-filed
  aggregate, not a premise; the identity is proved independently.
- **L325 — tier 1, L683 — tier 1, and L393 — tier 0:** not consumed by this
  lot.

No listed row carried `standing: stale`.  The page's explicit “tier 1
(L11(3), L35)” statement agrees with the live ledger.  It asserts no false
tier.

Under strict verify.md clause (e), load-bearing tier-0 L577/L578 hold any
promotion even if every page sentence were repaired.  Per this commission's
dependency discipline, that hold is reported at the live tiers and is not
misclassified as a page defect.  The `refuted-as-stated` verdict is independent
of those tiers: its exact decimal, frozen-inventory, citation-scope, and
consequence-scope witnesses require none of the tier-0 conclusions.

Batch order is acyclic.  Lots 1–4 were adjudicated first.  Lot 4's density-iff
sentence was refuted, but Lot 5 uses no such criterion; its own binary-family
density calculation is re-derived above.  Lot 2's \(c=2\) wording defect and
Lot 3's P/Z families are likewise not premises.

## Independence

Lot 5 uses the report-level four-check record, including the iteration-42.2
recheck.  The page, evidence index, primary driver, completion driver, and two
committed logs came from the pinned archive, with respective SHA-256 hashes
`267b314b6b85c6ce04eec6e54ff485b9fd0de5f66c3c4c96654477a9a3a0fc93`,
`6122510bfbc1f6c91c94f5046f5afad1e6df35748a7e29a1992fa7e1ec15c6f1`,
`e904f1732922f9d9afdf14cd71eb9db69c62984c6f407fd162684ee724a7acd3`,
`1770c672cf918b2f04074fcb920321051eba3d4aa2b5b9430ba8b1c3565710e6`,
`0e132e87850741eefd625b870e318fc320f358f57e714e3c5231982006cffd24`,
and
`bdecf03ce666591557eff8ce2cbd4748e1f9cdbee4558688989a8c015f19824c`.

One exploratory context query accidentally traversed seven worktree claim
files after the frozen Lot 5 page had already been read.  Its output was
discarded and supplies no verdict premise or finding.  The immediate audit
printed the Git blob id of every emitted file against
`c94a7329c1042d84e801c2b19aa64c3d75d83af3`; all seven printed `MATCH`,
including the Lot 5 page and evidence files.  Every adjudicative reread, the
inventory refutation, both frozen reruns, and all hashes above used
`git archive`/`git show` at the pin.  Thus no non-frozen byte entered the
verdict, while the accidental command is disclosed rather than erased.

No inbox body, subscription feed, author plan, or sibling result entered the
verdict.

**Lot 5 verdict: refuted-as-stated.**
