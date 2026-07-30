# Independent verification report

**Vehicle:** `main.collatz.verify_seam_chain` (fresh-context verify steward)  
**Branch:** `main.collatz.verify_seam_chain`  
**Frozen branch:** `main.collatz`  
**Pinned commit:** `ca13c57aa1c3b65100c36ed2eceef9ca7cc44181`

The frozen mathematical artifacts read for Lot 1 were:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/main.py`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/output`
- `math/g1_tower/L577_anchor_clearance_reduction/_index.md`
- `math/g1_tower/L577_anchor_clearance_reduction/_proof.md`
- `math/g1_tower/L578_clearance_financing_cap/_index.md`
- `math/g1_tower/L578_clearance_financing_cap/_proof.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md`,
  read only at the clauses Lot 1's reopening item 2 expressly imports. No Lot 2
  evidence was opened and no Lot 2 verdict was formed in this iteration.

Every item above was extracted from the pinned commit by `git archive`, never
read from a working-tree copy. The dependency ledger was separately read at
verdict time from the parent branch's committed bytes with
`git show main.collatz:math/lemmas.md`, as the commission requires.

# Lot 1 — reset-toll ceiling

## (a) Restatement

Fix a positive shortcut-\(T\) orbit, where \(T(x)=(3x+1)/2\) for odd \(x\)
and \(T(x)=x/2\) for even \(x\). From the first anchor onward, an anchor \(r\)
starts a maximal odd run of depth \(d=v_2(x_r+1)\). Writing
\(x_r+1=2^dm\), its even exit is \(e=r+d\) and

\[
A=x_e+1=3^dm.
\]

The next consecutive anchor is \(r'=e+g\), where
\(g=v_2(A-1)\ge1\), and, with
\(x_{r'}+1=2^{d'}m'\),

\[
B:=A+(2^g-1)=2^{d'+g}m'.
\]

The clearance at the source exit is

\[
Q_r=\max_{h\ge0}\bigl(3v_2(x_{e+h}+1)-2h\bigr),
\]

and the immediate local demand is \(q_r=\max(0,3d'-2g)\).

The page asserts the following toll package.

1. For every consecutive hop,
   \(q_r\le Q_r\) and
   \(3d'\le2g+q_r\le2g+Q_r\).
2. For every consecutive hop,
   \(A^3<2^{5g+q_r}(m')^3\).
3. With
   \(\theta_r=2g+q_r-3d'\ge0\),

   \[
   2^{5g+q_r}(m')^3=2^{\theta_r}B^3,
   \qquad
   \theta_r=0\iff3d'\ge2g.
   \]

   Thus on the inclusive branch \(3d'\ge2g\), the preceding strict
   inequality is only \(A^3<B^3\), the cubed hop identity.
4. On that same inclusive branch, for every pair of bounds \(V,M\) satisfying
   \(q_r\le5V\) and \(m'\le M\),

   \[
   \frac35\log_2B-\frac35\log_2M-V
   \le g\le\frac35\log_2B.
   \]

5. On a divergent orbit, for every infinite anchor subsequence on which one
   fixed \(V\) satisfies \(Q_{r_j}\le5V\), if
   \(g_j=o(\log A_j)\), then
   \(\log_2m'_j/\log_2A_j\to1\). Independently of divergence,
   \(m'<A/2\) at every hop.
6. For every later time \(k=e+\tau>e\), writing
   \(x_k+1=2^aM\), and letting \(O,E\) count odd and even steps in
   \([e,k)\), the exact transfer is

   \[
   2^{\tau+a}M=A3^OP_{e,k},\qquad
   P_{e,k}=\prod_{\substack{e\le t<k\\x_t\ {\rm even}}}
   \left(1+\frac1{x_t+1}\right)>1.
   \]

   Together with \(3a\le2\tau+Q_r\), this yields the retained-bank display

   \[
   A^3\,3^{3O}P_{e,k}^3\le2^{5\tau+Q_r}M^3,
   \]

   equivalently

   \[
   5E+(5-3\log_2 3)O
   \ge3\log_2(A/M)-Q_r+3\log_2P_{e,k}.
   \]

   Dropping \(P>1\) gives the stated strict weaker forms. In particular,
   bounded \(M\) cannot recur at distance \(o(\log x_e)\) from exits whose
   \(Q_r\) stays bounded.
7. For every later anchor \(\rho_i\), if \(G_i\) is the accumulated even-gap
   length and \(D_{i-1}\) the accumulated intervening anchor depth, then

   \[
   3d_i\le2(G_i+D_{i-1})+Q_r.
   \]

For a window of consecutive anchors, the page then multiplies the local tolls.
If \(O=\sum_{i=1}^n d_i\), \(E=\sum_{i=1}^n g_i\), and

\[
S_1=3O-2E+3d_{n+1}-3d_1
   =\sum_{i=1}^n(3d_{i+1}-2g_i),
\]

its exact endpoint transfer makes the window slack

\[
\frac{2^{5E+\sum_iQ_i}m_{n+1}^3}{27^Om_1^3}
=2^{\sum_iQ_i-S_1}P^3.
\]

The page further claims that, after summing the global slope-excess form over
an anchor subsequence, the resulting telescope is vacuous whenever it is not
the \(V=0\) trivial case: under bounded endpoint-bank data,
pointwise \(Q_{r_j}\le5V\), and slope runaway, a kill would require average
sampled depth above
\(5V/(5-2\log_2 3)\), while L577(C) summed allegedly forces the same average
below that constant. At \(V=0\), it claims \(Q\equiv0\) forces enough even
steps to contradict slope runaway directly.

The four stated reopening items are:

1. a genuinely non-pointwise clearance budget such as
   \(\sum_{j\le n}Q_{r_j}=o(n)\);
2. the even-bank lane, now declared closed at this level: the lower bound has
   the nonrestrictive sign in the ceiling, the bank is capped by a pure
   \((d,g)\)-series, and its divergence is equivalent in both directions to
   divergence of that series and of the anchor reciprocal sum; the surviving
   NT corner is identified with L393(a)'s `kill(FD)` cell;
3. a cofactor constraint tying the endpoint mantissa to the window's
   \((d,g)\) data;
4. a still-author-side, explicitly unverified S-unit finiteness candidate for
   fixed endpoint-mantissa and hop-count bounds.

Finally, the page states the H2 bridge existentially and cofinally:

\[
H2\iff
\text{there exists }V\text{ and cofinally many pd anchors }r
\text{ with }Q_r\le5V.
\]

All eventual statements are fenced past the first anchor; the opening even
segment of an even seed is not silently assigned to an anchor block. The page
claims no kill of L527, L528, L529, or Collatz, and scopes its grammar words as
non-orbit objects.

## (b) Checklist verdicts

### Canonical failure modes

1. **“Almost all” upgraded to “all” — not applicable.** No measure-one or
   density statement is used to prove a universal orbit statement.
2. **Induction presupposing termination — not applicable.** The prose
   derivations are algebraic. The finite author harness searches terminating
   seeds, but its final line expressly limits that computation to finite
   identities and asymptotically proves nothing.
3. **Probabilistic or averaging heuristics as proof — not applicable.** The
   problematic average-depth sentence is intended as exact deterministic
   accounting, not a probabilistic heuristic; it fails instead by an index-set
   substitution described below.
4. **Circular use of a Collatz-equivalent statement — not applicable.** The
   page does not assume L528 or the conjecture. Its H2 statement is a
   reformulation of the horn's inventory, not a purported proof that the
   inventory is empty.
5. **Exceptional sets dropped from a density argument — not applicable.** No
   density exceptional set is used. The defect is that skipped anchors in a
   cofinal subsequence are dropped from a deterministic ledger sum.
6. **2-adic conjugacy misuse — not applicable.** Grammar/max-plus words are
   explicitly fenced from positive-orbit realizability. The independent
   countermodel below is likewise used only to refute an asserted entailment
   from L577(C), not as a positive-integer orbit.
7. **Finite verification overreach — survived as written, with an evidence
   gap elsewhere.** The author driver prints that it cannot verify divergence,
   slope runaway, true infinite clearance, or any asymptotic quantifier.
   However, the central asymptotic absorption sentence has no executable leg;
   that separate defect is filed in (d) under the evidence-own-clauses law.
8. **Relaxed or averaged dynamics substituted for the actual orbit — not
   applicable to the surviving local clauses.** The local identities were
   re-derived on exact shortcut-\(T\) arithmetic. The max-plus word below is a
   logical countermodel to a claimed ledger implication, not a claimed orbit
   disproof.

### Named patterns and docket-specific named check

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system extension is classified by syntax or model class.
2. **Infinite-family uniformity from finitely many instances — no such
   promotion in the driver, but the page's asymptotic sentence remains
   unsupported.** All finite counts are scoped. The fatal issue is algebraic
   quantifier drift, not extrapolation from those counts.
3. **Consequence sentences are claim surfaces — refuted.** The consequence at
   frozen page lines 133–146, “the telescope is vacuous everywhere it is not
   trivial,” does not follow for the H2-supplied cofinal inventory. L577(C) at
   a selected anchor controls the *immediately next* anchor, not the selected
   source depth or the blocks skipped before the next selected anchor. The
   repair is either:

   - narrow the entire obstruction to a **consecutive anchor tail** with
     \(Q\le5V\) at every anchor, while stating that H2 does not supply this; or
   - retain a cofinal selected subsequence but add and prove an inventory law
     controlling all skipped blocks/charges, then redo the threshold.

   Reopening item 1 at lines 153–155 must be narrowed in the same edit.
4. **Sequence quantifiers carry inventory bounds — refuted.** The page itself
   correctly obtains only *cofinally many* bounded-clearance pd anchors at
   lines 201–219, but the absorption at lines 139–144 sums as if bounded
   clearance held eventually at every consecutive anchor. No bounded-gap,
   positive-density, or intervening-inventory hypothesis is stated. This is the
   precise cofinal-versus-eventually-always defect.
5. **Reproducibility notes are claims — survived.** The frozen author script was
   rerun from the archived bytes. It printed 48,028 complete hops, 36,059
   identity-branch hops, 11,493 consecutive windows, 25,496 stride
   subsequences, and `OVERALL PASS`. Its fresh output is byte-identical to the
   frozen convenience output, both with SHA-256
   `6f5c8c1946e04594ce3531ecf5e69da84e0e2113093e96a1f70437a4b947a0a8`.
6. **Verdict words spelled in full — satisfied here.** The Lot 1 verdict is
   written in full below.
7. **Certified-bracket functions fail loudly — satisfied.** No numerical
   bracket routine supplies the verdict. In the author driver, a seed that
   exhausts the orbit cap fails the checked cycle premise and makes the overall
   run fail rather than returning a certified clearance.
8. **Harness legs have failing inputs — satisfied.** Every verifier leg prints
   its exact failing mutation or input; the negative `--actual-max-seed 62`
   control was also executed and exited 1.
9. **NAMED CHECK — tie-INCLUSIVE one-block recursion — survived.** The actual
   L577(C) tie at seed 27, anchor 18 has
   \((d,g,d',Q,Q')=(4,1,1,1,5)\), so reset and carry both equal 1. The page
   never needs them to be exclusive. Its only binary split is
   \(3d'\ge2g\) versus \(3d'<2g\), with equality correctly assigned to the
   identity side. The independent harness rejects the mutation
   `reset > carry`.

**Other named hunts.** The local and global displayed identities are exact,
and the first-anchor fence is adequate. The eventual/cofinal hunt is the fatal
finding above. A second, nonfatal but real inference error occurs at frozen
lines 126–127: from
\(\sum Q>S_1-3\log_2P\) with \(P>1\), one cannot obtain
\(\sum Q\ge S_1\) by “dropping” the bank; the sign is opposite. The latter
inequality is true only because L577(C) is summed independently. Repair those
lines to say exactly that.

## (c) Weakest steps re-derived

### 1. The one-hop cube and the inclusive tie

The hop gives \(B=2^{d'+g}m'>A\). Since
\(q=\max(0,3d'-2g)\),

\[
3(d'+g)\le5g+q.
\]

Cubing the hop therefore gives

\[
A^3<B^3=2^{3(d'+g)}(m')^3
\le2^{5g+q}(m')^3.
\]

Moreover
\(\theta=5g+q-3(d'+g)=2g+q-3d'\), so
\(\theta=0\) exactly when \(3d'\ge2g\). This derivation is independent of
which term attains L577(C)'s maximum. At the reset/carry tie, the same formulas
remain exact. Clauses (a)–(d) therefore survive the named tie attack.

### 2. The exact ceiling identity and its sign

For consecutive anchors, the exact endpoint transfer is

\[
\log_2m_{n+1}
=d_1+\log_2m_1+(\log_2 3-1)O-E+\log_2P-d_{n+1}.
\]

Substitution into the window toll gives exactly

\[
\frac{2^{5E+\sum Q}m_{n+1}^3}{27^Om_1^3}
=2^{\sum Q-S_1}P^3.
\]

Thus the toll alone says
\(\sum Q>S_1-3\log_2P\). It is L577(C), separately summed, that says
\(\sum Q\ge S_1\). The exact verifier counterinput
\((S_1,\sum Q,P)=(1,0,4/3)\) has ratio \(32/27>1\) while
\(\sum Q\ge S_1\) is false, proving that the page's “dropping” sentence has
the wrong logical direction.

### 3. The failed absorption

Let \(s_j\) index selected anchors. Applying global clause (f) from the exit of
\(s_j\) to \(s_{j+1}\) and summing validly yields

\[
\sum_jd_{s_j}
<
\frac c5O+E+\frac35\log_2\frac{m_{s_{n+1}}}{m_{s_1}}
+\frac15\sum_jQ_{s_j},
\]

where \(O,E\) count all steps, including skipped blocks. But the local entry
at \(s_j\) is only

\[
3d_{s_j+1}\le2g_{s_j}+Q_{s_j};
\]

it controls the immediately following anchor. Unless \(s_{j+1}=s_j+1\) for
every \(j\), its sum controls neither the displayed left side nor the
intervening \(O,E\). H2 supplies a cofinal set of \(s_j\), not this
consecutiveness. This is the first unsupported implication and it invalidates
the vacuity obstruction as stated.

The H2 bridge itself survives: positive-depth pd times pull back to pd anchors
with \(Q\le5a\), and depth-zero pd times force a previous anchor with \(Q=0\).
Conversely \(0<Q\le5V\) supplies a pd run depth \(\lceil Q/5\rceil\le V\);
when \(Q=0\), use the pd even exit of depth zero. The page's phrase “run point
of depth \(\le V\)” needs this \(Q=V=0\) wording repair, but the existential
equivalence remains valid.

## (d) Strongest attack

### Structurally disjoint reproduction leg

The author's route enumerates positive shortcut-\(T\) orbits forward, scans
their anchors, and computes clearance by a forward-tail maximum. The verifier's
load-bearing route does not generate an orbit: it generates admissible hops
backwards from the Diophantine hop equation and computes infinite clearances
directly on periodic max-plus anchor words. Therefore an orbit-enumeration,
anchor-detection, or finite-tail bug in the author's route cannot be shared by
the verdict carrier. A small independent forward scan is included only as
corroboration.

Exact rerun command, from the repository root:

```sh
VENV_PY="$PWD/.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python"
"$VENV_PY" \
  .fractal/main.collatz.verify_seam_chain/harness/lot1/verify_lot1.py \
  --max-depth 10 --max-gap 12 --max-next-depth 10 --max-mantissa 255 \
  --actual-max-seed 2000 --step-cap 20000
```

Printed output:

```text
LOT 1 INDEPENDENT ATTACK -- exact integers/Fraction only
bounds d<=10 g<=12 d'<=10 odd_m'<=255 actual_seeds=1..2000 step_cap=20000
PASS reverse-hop leg admissible=7680 identity_branch=4858 strict_branch=2822
  FAIL_INPUT reverse-hop: accepting exponent 4g+q at (d,m,g,d',m')=(3,1,1,1,7) would fail this leg
PASS tie-inclusive leg seed=27 anchor=18 d=4 g=1 d'=1 Q=1 Q'=5 reset=1 carry=1 theta=0
  FAIL_INPUT tie-inclusive: the mutation `reset > carry` rejects this actual equality case and would fail this leg
COUNTEREXAMPLE quantifier seam V=1 d=(9, 2, 2, 2, 2) g=(1, 1, 1, 1, 1) Q=(4, 7, 13, 19, 25) selected_phase=0 sampled_depth=9 O=17 E=5
  exact slope certificate 3^17=129140163 > 2^22=4194304
  exact cap refutation 2^40=1099511627776 > 3^18=387420489; hence 9 > 5/(5-2log2(3))
COUNTEREXAMPLE quantifier seam V=0 d=(9, 1, 2, 2, 2, 2) g=(2, 1, 1, 1, 1, 1) Q=(0, 4, 7, 13, 19, 25) selected_phase=0 O=18 E=7; 2E=14 < 3(O-d_selected)=27
  FAIL_INPUT quantifier seam: removing one depth-2 filler gives selected Q=7 (>5) in the V=1 word and Q=1 (>0) in the V=0 word; either mutation must fail this leg
COUNTEREXAMPLE bank-sign inference S1=1 sumQ=0 P=4/3 2^(sumQ-S1)P^3=32/27>1 but sumQ>=S1 is false
  FAIL_INPUT bank-sign: setting P=1 gives ratio=1/2, so the window toll fails; the leg is sensitive to the sign of the bank slack
PASS actual corroboration seeds=1..2000 step_cap=20000 witnesses=[(63, 0, 6, 0), (126, 1, 6, 0), (127, 0, 7, 1), (169, 2, 7, 1), (191, 0, 6, 1)]
COUNTEREXAMPLE actual finite selected window seed=63 selected_anchors=(0,16) source_d=6 Q_source=0 O=11 E=5 3^O=177147>2^(O+E)=65536 but 2E=10<3(O-d_source)=15
  FAIL_INPUT actual corroboration: --actual-max-seed 62 contains no depth>=6,Q<=5 witness and must fail this five-witness leg
OVERALL PASS -- both counterexamples and all mutation controls reproduced
SCOPE: the max-plus countermodel refutes the cofinal-to-consecutive absorption step; it does not claim realization by a positive integer orbit or decide Collatz.
```

For the \(V=1\) periodic word, phase 0 repeats cofinally with \(Q=4\le5\)
and is pd because \(5d=45\ge4\). Yet the skipped phases carry
\(Q=7,13,19,25\). Exact slope runaway is
\(3^{17}>2^{22}\), while
\(2^{40}>3^{18}\) proves the selected average \(9\) exceeds the page's alleged
cap. The \(V=0\) word similarly repeats pd phases with \(Q=0\), while skipped
phases carry all the clearance; it has positive slope excess but violates the
claimed even-step conclusion.

The actual seed-63 window is a finite exhibit of the same index error on the
genuine map: selected source \(Q=0\) does not permit summing a \(Q=0\) toll
across skipped anchors. The periodic words are not asserted to be
positive-integer orbits; they refute the narrower and load-bearing claim that
L577(C) itself absorbs the cofinal-subsequence telescope.

### Author-evidence rerun

Exact rerun command:

```sh
ROOT="$PWD"
VENV_PY="$ROOT/.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python"
cd "$ROOT/.fractal/main.collatz.verify_seam_chain/tmp/execute/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence"
"$VENV_PY" main.py
```

The run printed all advertised finite counts and `OVERALL PASS`; its output
matched the frozen convenience output byte for byte. This does not answer the
attack: the driver labels the absorption “arithmetic, not a check,” and its
scope line disclaims asymptotic quantifiers.

Under `wiki/nodes/node_authoring.md`'s evidence-tests-its-own-clauses rule,
that is an additional defect: the page's central vacuity clause has no leg that
turns red when “cofinal selected anchors” is mutated into “consecutive anchor
tail.” The verifier harness supplies such a leg, but the verifier reports it;
it does not repair the author's evidence.

The approach-vetting dedupe-before-testing rule is not applicable: no
significance claim or orbit-ensemble statistic carries the verdict.

## (e) Dependency check

The live rows were read from
`git show main.collatz:math/lemmas.md` immediately before filing.
The commission expressly requires reporting L577/L578 at their live tier and
forbids treating their tier-0 status alone as a Lot 1 defect.

| Row / artifact | Live standing | Lot 1 use |
|---|---:|---|
| L577 | proved, tier 0 | Anchor frame, inclusive recursion, closed cone, H2 bridge. Load-bearing and honestly labeled tier 0. |
| L578 | proved, tier 0 | Financing/SEAM context. Honestly labeled tier 0. |
| L29 | proved, tier 1 | Divergent values tend to infinity in sparse clause (e). |
| L379 | proved, tier 1 | Hop identity and the two-sided \(f\)-bracket used in reopening item 2. The page's explicit tier-1 label is current. |
| L325 | proved, tier 1 | Mechanism kin for the bank/reciprocal-sum equivalence. The explicit tier-1 label is current. |
| L326 | proved, tier 1 | Foundation pointer only; not a load-bearing premise of the Lot 1 proof. |
| L579 | proved, tier 0 | Face-value anchor factorisation imported through the frozen Lot 2 cross-reference in reopening item 2. |
| L393 | proved, tier 0 | Identification target for `kill(FD)`, not a premise whose unproved assertion is used to derive the toll. No stronger tier is claimed. |
| L428 | open, no tier | Cofactor lane/reopening target, not asserted as held mathematics. |
| L527 / L528 | open, no tier | Horn/kill targets and definitions, not assumed conclusions. |

The frozen `even_bank_ledger_cap` lead is an author-recorded batch artifact, not
a live ledger claim. Lot 1's reopening item 2 reads its clauses at face value;
that imported face remains pending the separately ordered Lot 2 adjudication
and is not used to carry the fatal Lot 1 finding. No page sentence asserts a
tier that disagrees with the live ledger.

Under the ordinary verify charter, tier-0 load-bearing premises cannot support
a tier-1 promotion. The special dependency discipline of this commission
explicitly pre-adjudicates that issue: it asks for a mathematical verdict on
these tier-0 pages without treating L577/L578's present tier as their defect.
This report follows that instruction and makes no tier assertion.

## Independence

The following results were read from fresh command output during iteration
28.1 and preserved at
`.fractal/main.collatz.verify_seam_chain/tmp/execute/isolation_output.txt`.

**Committed-clean / no merge.**

```text
$ git status --porcelain=v1
?? .fractal/main.collatz.verify_seam_chain/
$ test ! -e .git/MERGE_HEAD (resolved through git rev-parse --git-path MERGE_HEAD)
NO_MERGE_HEAD
$ git log --merges main.collatz..HEAD --oneline
[no lines above]
```

The sole status row is this verifier's node scaffold; no tracked frozen
artifact is modified.

**Invariant merge-base.**

```text
$ git merge-base HEAD main.collatz
ca13c57aa1c3b65100c36ed2eceef9ca7cc44181
```

This equals the first-iteration hash recorded in
`.fractal/main.collatz.verify_seam_chain/memory/isolation.md`.

**Resolving pin.**

```text
$ git cat-file -e ca13c57aa1c3b65100c36ed2eceef9ca7cc44181^{commit}
PIN_RESOLVES
```

**Pinned-byte extraction.** The operative command was:

```sh
git archive ca13c57aa1c3b65100c36ed2eceef9ca7cc44181 \
  math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling \
  math/g1_tower/L577_anchor_clearance_reduction \
  math/g1_tower/L578_clearance_financing_cap \
  | tar -xvf - -C .fractal/main.collatz.verify_seam_chain/tmp/execute/frozen
```

Its printed members included the Lot 1 page and all three evidence files, plus
the pinned L577/L578 pages and proofs. Lot 1's forced Lot 2 cross-reference was
then extracted by a separate `git archive` command. File digests are preserved
at `.fractal/main.collatz.verify_seam_chain/tmp/execute/frozen_sha256.txt`.

**Subscriptions and inbox seal.**

```text
$ fractal radio subs
sub_id,node,target,channel,created_at
$ fractal radio messages --json
0 unread (0 total; --all shows everything)
[]
```

PREPARE found two auto-wired parent subscriptions and removed them before any
message body was read. Its metadata-only feed listing contained no expectation
about this docket. No inbox message or KILL/STOP arrived, and no subscription
was added before this verdict.

**Lot 1 verdict: refuted-as-stated.**

The local tolls, retained clause (f), exact window identity, tie-inclusive
reading, H2 bridge, and initial-segment fence survived. The advertised vacuity
obstruction and reopening item 1 did not: they silently strengthen a cofinal
bounded-clearance inventory to a consecutive bounded-clearance tail. Frozen
lines 126–127 also state the bank-slack inference in the wrong direction.
