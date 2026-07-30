# Fresh-context verification report: carry shelf

## Vehicle and frozen artifact

- **Verify vehicle:** `main.collatz.verify_carry_shelf`
- **Vehicle branch:** `main.collatz.verify_carry_shelf`
- **Pinned commit:** `c94a7329c1042d84e801c2b19aa64c3d75d83af3`
- **Artifact access:** committed bytes extracted with `git archive`, or read
  with `git show`, from the pinned commit. No claim text or evidence was read
  from a working tree.
- **Frozen claim/lead pages read:**
  - `math/spine_potential/L528_g2_prime_top_density_kill/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md`
- **Frozen supporting page read:** after verdict filing, the page that Lot 2
  itself names for the full \(c=2\) band proof was read from the same pin:
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md`.
  It was used only to adversarially check the defect's repair shape, not as a
  verdict premise.
- **Frozen code/evidence trees read:**
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/`
- **Sanctioned live input:** `math/lemmas.md` from the committed bytes of
  parent branch `main.collatz`, using `git show main.collatz:math/lemmas.md`.
  At the dependency read, the parent head was
  `91c1fca6f2386723ecd7151886b2c49aaa4deac2` and the ledger blob was
  `1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`.
- **Independent keeper legs:**
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot1/verify_lot1.py`
  - `.fractal/main.collatz.verify_carry_shelf/harness/lot2/verify_lot2.py`

The page hashes from the frozen extraction were
`858dd73b12f486f7856ef5ba40d296f632d58dfea3e83178ebfbd25a26ba2b89`
for Lot 1 and
`daff25594797aa4f0c508afd472b00fa96954ef464d96bf72986cc13723b0f38`
for Lot 2. The post-verdict supporting-page hash was
`90e56494a1625d7167997b65960b8b3be2acd00e92a174938b342c0b6a72a742`.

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
artifact read in this report uses the mission pin.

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
