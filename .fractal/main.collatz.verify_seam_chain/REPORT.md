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

# Lot 2 — even-bank ledger cap

**Vehicle:** `main.collatz.verify_seam_chain` (fresh-context verify steward)

**Branch:** `main.collatz.verify_seam_chain`

**Frozen branch:** `main.collatz`

**Pinned commit:** `ca13c57aa1c3b65100c36ed2eceef9ca7cc44181`

The frozen mathematical artifacts read for Lot 2 were:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/main.py`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/run.log`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md`
- `math/g2_divergence/L393_exact_factorization/_index.md`

Every item was extracted from the pinned commit with `git archive` and
byte-compared against a fresh `git show` of the same pin. No mathematical
artifact was read from a working-tree copy. The dependency ledger was
separately read at verdict time from the parent branch's committed bytes with
`git show main.collatz:math/lemmas.md`.

## (a) Restatement

Fix a positive shortcut-\(T\) orbit and discard the finite segment before its
first anchor. At consecutive anchors \(r_j\), write

\[
x_{r_j}+1=2^{d_j}m_j,\qquad d_j\ge1,\quad m_j\ {\rm odd}.
\]

The \(d_j\) odd steps end at \(e_j=r_j+d_j\), where
\[
A_j=x_{e_j}+1=3^{d_j}m_j.
\]
The following even gap has length
\(g_j=v_2(A_j-1)\ge1\), and the next anchor satisfies
\[
2^{d_{j+1}+g_j}m_{j+1}
=A_j+(2^{g_j}-1).
\]
Define
\[
u_j=\frac{2^{g_j}-1}{A_j},\qquad
P_j=\prod_{i<j}(1+u_i),
\]
\[
D_j=\sum_{i<j}d_i,\qquad E_j=\sum_{i<j}g_i,\qquad
R_j=(\log_2 3-1)D_j-E_j.
\]
Thus \(2^{-R_j}=2^{D_j+E_j}/3^{D_j}\) is an exact rational.

The page's first claim is the half-open block telescope

\[
\prod_{h=0}^{g_j-1}
\left(1+\frac1{x_{e_j+h}+1}\right)
=1+u_j,
\]

with the cut ending immediately before the next anchor. Multiplying the
resulting one-block recurrences gives the exact factorization

\[
x_{r_j}+1
=(x_{r_0}+1)\frac{3^{D_j}}{2^{D_j+E_j}}P_j
=(x_{r_0}+1)2^{R_j}P_j
\]

for every \(j\ge0\).

Using the filed two-sided \(f\)-bracket, the page then claims

\[
\sum_{j\ge0}u_j
\le\frac{2}{x_{r_0}+1}\sum_{j\ge1}2^{-R_j},
\qquad
\log_2P_\infty
\le\frac{2}{\ln2\,(x_{r_0}+1)}
\sum_{j\ge1}2^{-R_j}.
\]

The constant \(2\), not the sharper empirical constant \(1\), is the stated
theorem.

For the face-freeze fence word \(g_i=1\), \(d_i=2\) except
\(d_i=1\) at block indices \(i=2^t\), let
\(\kappa_j=\#\{t:2^t<j\}\). The page asserts
\[
D_j=2j-\kappa_j,\qquad E_j=j,
\]
\[
R_j=(2\log_2 3-3)j-(\log_2 3-1)\kappa_j,
\]
and, by an exact head-and-tail computation,
\[
\sum_{j\ge1}2^{-R_j}<31.
\]
Consequently every positive orbit realizing this grammar word has a bounded
bank, with \(\log_2P_\infty<31/\ln2<45\). The statement is explicitly
conditional on realization; the word is not asserted to be an orbit.

The page also retains the reset-toll clause-(f) transfer. For a later time
\(k=e+\tau\), with \(x_k+1=2^aM\), odd-step count \(O\), and even-bank
product \(P_{e,k}\),
\[
2^{\tau+a}M=A3^OP_{e,k}.
\]
Together with \(3a\le2\tau+Q_r\), it yields
\[
A^3\,3^{3O}P_{e,k}^3\le2^{5\tau+Q_r}M^3.
\]
Here the bank is on the restrictive left side. The page says that on the
linearly runaway fence stream the bank is only \(O(1)\), so it cannot match
companions linear in the window length.

The central dichotomy claim is, on every positive orbit after the first
anchor,
\[
P_\infty=\infty
\quad\Longleftrightarrow\quad
\sum_j2^{-R_j}=\infty
\quad\Longleftrightarrow\quad
\sum_j\frac1{x_{r_j}}=\infty
\quad\Longleftrightarrow\quad
\sum_j\frac{2^{g_j}}{A_j}=\infty.
\]
Both implications between the bank and the ledger series are claimed. The
anchor reciprocal sum is further claimed equivalent, up to a factor \(3\),
to the reciprocal sum over every odd point.

On the non-tame side \(R_j\to\infty\), divergence of the ledger series
necessarily has the epsilon form
\[
\forall\varepsilon>0,\quad
R_j<(1+\varepsilon)\log_2j
\quad\text{for infinitely many }j.
\]
This is an infinitely-often necessary condition, not an eventual upper bound
and not a sufficient condition. The page explicitly denies that an
\(O(1)\)-window or positive-density form follows.

For actual orbits, the page identifies “non-tame and bank-divergent” with
L393(a)'s `kill(FD)` cell: a divergent orbit with the odd-clock multiplier
\(R_p\to\infty\) and divergent odd reciprocal sum. It also claims that this
corner is satisfiable at the \((d,g)\)-grammar level, jointly with NT and H2,
by two words over \(\{(2,1),(1,1)\}\):

1. a stage-doubled word whose stage \(n\) has \(B_n=4^n\) copies of
   \((1,1)\) and a computed number \(A_n\) of \((2,1)\) blocks, ordered in
   the frozen evidence as all \(A_n\) gain blocks followed by all \(B_n\)
   loss blocks; the page claims \(R_j=\Theta(\log_2j)\), exponent below
   \(1\), and \(\sum_j2^{-R_j}=\infty\);
2. an adaptive word with \(g_j=1\) and
   \(d_j=2\) iff \(R_j<\tfrac12\log_2(j+2)\), claimed to remain within an
   additive \(1\) of that target and hence to have a divergent
   \(j^{-1/2}\) minorant.

Both grammar words are expressly fenced from orbit realization. The page
claims no proof of L527, L528, L529, either frozen-face emptiness, Collatz, or
freshness. Every eventual statement is read after the first anchor. All page
clauses are labeled author-recorded tier 0; explicit external tier labels are
given only where stated.

## (b) Checklist verdicts

### Canonical failure modes

1. **“Almost all” quietly upgraded to “all” — not applicable.** No
   almost-everywhere or density-one premise is promoted to a universal orbit
   statement.
2. **Induction presupposing termination — not applicable.** The surviving
   factorization, cap, and equivalence are direct positive-term arguments. The
   fatal stage claim fails by finite-to-infinite extrapolation, not by an
   induction whose step assumes orbit termination.
3. **Probabilistic or averaging heuristics as proof — not applicable.** No
   probability model carries a conclusion. The stage defect is deterministic
   and exact.
4. **Circular use of a Collatz-equivalent statement — survived.** Neither
   implication of the bank/series equivalence assumes `kill(FD)`, FLOOR, L528,
   or Collatz. L393 is used to name the residual cell, not to empty it.
5. **Exceptional sets dropped from a density argument — not applicable.** No
   density exceptional set appears.
6. **2-adic conjugacy misuse — survived.** The two words are explicitly
   grammar objects and are not promoted to positive-integer orbits. The
   `kill(FD)` identification is made only for an actual orbit.
7. **Finite verification overreach — refuted.** Frozen evidence leg (F)
   constructs only nine finite stages, checks endpoint enclosures, never sums
   its series, and nevertheless prints the infinite conclusion
   `sum_j 2^(-R_j) = infinity`. Under the exact fixed rule and ordering
   instantiated by that driver, the series is instead \(<108\); see (c) and
   (d). Leg (H) similarly checks 20,000 steps and prints an all-\(j\)
   conclusion; its recurrence can be repaired by a separate induction, but
   that induction is absent from the artifact.
8. **Relaxed or averaged dynamics substituted for the actual orbit —
   survived as scoped.** The grammar words are only ledger-satisfiability
   fences. The page does not use them to assert a divergent integer orbit.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate class is classified syntactically.
2. **Uniformity over an infinite family from finitely many instances —
   refuted.** The page and driver infer an infinite stage word, NT, a
   logarithmic all-prefix bound, and divergence from nine stages. The driver
   also turns a 20,000-step adaptive check into an all-step statement. The
   former inference is not just unproved: its asserted conclusion is false for
   the frozen stage order.
3. **Consequence sentences are claim surfaces — refuted.** Frozen page lines
   210–218 claim that the stage-doubled word lies in the divergent-series
   corner. It does not. Frozen lines 145–147 also say broadly that the bank is
   \(O(1)\) “on the runaway face”; (b)–(c) prove this only on streams with
   linear slope excess, while the page's own surviving corner allows
   sublogarithmic runaway with an unbounded bank. Repair that sentence to the
   linearly-runaway fence stream.
4. **Sequence quantifiers carry inventory bounds — refuted for the stage
   witness, survived elsewhere.** The bank equivalence quantifies over the
   consecutive anchor tail and finite initial shifts are harmless. The
   epsilon clause correctly says “infinitely many,” not “eventually.” But the
   stage word has no proved all-stage/all-prefix inventory: nine endpoints are
   silently made uniform.
5. **Reproducibility notes are claims — mechanically reproduced, substantively
   refuted.** The frozen driver reran and its fresh output matched
   `evidence/run.log` byte for byte, SHA-256
   `a4cc554cf1c34e8f50cae8263b67ea753faa720c6bfccaaa1ca77b6d42c5e309`.
   The repeated output is not a warrant for its false leg-(F) sentence.
6. **Verdict words spelled in full — satisfied here.** The Lot 2 verdict is
   written in full below.
7. **Certified-bracket functions fail loudly — survived.** The driver's
   binary search proves both strict power inequalities enclosing
   \(\log_2 3\); it does not return an iteration-cap artifact as certified.
   The defect in leg (F) is instead that the two valid one-sided brackets are
   cross-paired when forming a stage enclosure.
8. **A harness leg with no failing input is decoration — refuted in the
   author leg, satisfied in the verifier leg.** Leg (F)'s mutation fires for a
   changed density, but no check goes red when its actual batched word has a
   convergent rather than divergent series; the divergence sentence is
   decoration. The independent harness below names and executes failing
   inputs for its telescope cut, fence bound, and stage premise.

### Docket-specific named hunts

**Telescope endpoint bookkeeping — survived.** The bank is over the half-open
cut \(h=0,\ldots,g-1\). At \(A=9,g=3\), it is
\[
\frac{10}{9}\frac65\frac43=\frac{16}{9}
=1+\frac79.
\]
Including \(h=g\) multiplies by the next odd anchor's factor and gives the
wrong value; omitting \(h=0\) also fails. The independent harness checks 683
legal \(A\)'s directly and the live `--cut-mode include-next` mutation fails
at \(A=3,g=1\).

**Both directions of the word-decided equivalence — survived.** The
series-to-bank implication argues by contradiction from bounded \(P_j\); the
bank-to-series implication starts from divergent \(P_j\) and uses
\(\log(1+u)\le u\). Neither assumes the desired reciprocal or ledger
divergence. The shifts \(u_{j-1}\leftrightarrow r_j\) are correct.

**Epsilon-form direction — survived.** It is stated only as a necessary
infinitely-often condition. Negating it for one fixed \(\varepsilon>0\)
eventually majorizes the tail by
\(\sum j^{-(1+\varepsilon)}\), so divergence forces the displayed condition.
The page does not reverse this implication.

**Verbatim `kill(FD)` cell — survived semantically, with the words checked.**
The frozen L393 statement says: “no divergent orbit has `R_p -> infinity`
with divergent reciprocal sum.” The Lot 2 page names the pair
`(R_p -> infinity, sum 1/x_j = infinity)`. The three components agree:
divergent orbit, multiplier tending to infinity, and divergent odd reciprocal
sum. In Lot 2's coordinates \(2^{R_j}=3^{D_j}/2^{D_j+E_j}\) is L393's
multiplicative multiplier at anchor odd-index \(D_j\); that multiplier rises
inside each odd run, so anchors are its run minima. Hence anchor
\(R_j\to\infty\) is equivalent to L393's all-odd \(R_p\to\infty\). The
factorization then forces actual values to infinity, supplying L393's
“divergent orbit” qualifier. This is the same cell, although “verbatim”
describes the symbolic cell rather than a literal prose quotation.

**Other named hunts.** The fence-witness computation survived an independent
exact rational head/tail bound below \(31\), and an alternating-series lower
bound proves \(31/\ln2<45\). The first-anchor fence and every other finite
index shift are adequate. No eventually-always statement is inferred from the
epsilon clause's cofinal hits. All arithmetic decisions in the independent
carrier are integers or `Fraction`; the frozen driver's decimal strings are
formatting only. The page's explicit tier-1 labels for L379, L325, and L326
match the live ledger.

## (c) Weakest steps re-derived

### 1. The half-open cut, factorization, and cap

For \(0\le h<g\),
\[
x_{e+h}=\frac{A-1}{2^h}.
\]
Therefore
\[
\prod_{h=0}^{g-1}\frac{x_{e+h}+2}{x_{e+h}+1}
=\prod_{h=0}^{g-1}
\frac{A-1+2^{h+1}}{A-1+2^h}
=\frac{A+2^g-1}{A}=1+u.
\]
The numerator at \(h\) is the denominator at \(h+1\). The endpoint \(h=g\)
is excluded because it is the next odd anchor, not an even-bank point.

The honest hop then gives
\[
x_{r_{i+1}}+1
=(x_{r_i}+1)\frac{3^{d_i}}{2^{d_i+g_i}}(1+u_i),
\]
and multiplication over \(i<j\) proves (a), with exactly \(P_j\), \(D_j\),
and \(E_j\).

Now shift the upper \(f\)-bracket by one block:
\[
u_{j-1}<\frac1{x_{r_j}}.
\]
Inverting (a) gives
\[
\frac1{x_{r_j}}
=\frac{2^{-R_j}}{(x_{r_0}+1)P_j}
\frac{x_{r_j}+1}{x_{r_j}}
\le\frac{2\,2^{-R_j}}{x_{r_0}+1}.
\]
Summation proves the cap. Finally
\(\ln P_N=\sum_{j<N}\ln(1+u_j)\le\sum_{j<N}u_j\), which proves its
logarithmic form. No endpoint or strictness is lost.

### 2. Both equivalence legs, the epsilon form, and the L393 clock

Assume first that \(\sum_j2^{-R_j}=\infty\) but \(P_j\le C\). Exact
factorization gives
\[
\frac1{x_{r_j}+1}
=\frac{2^{-R_j}}{(x_{r_0}+1)P_j}
\ge\frac{2^{-R_j}}{(x_{r_0}+1)C}.
\]
Thus the anchor reciprocal sum diverges. The lower bracket, shifted one block,
is
\[
u_{j-1}\ge\frac1{2x_{r_j}+1}
>\frac1{3(x_{r_j}+1)}.
\]
Hence \(\sum u_j=\infty\), and
\(P_N=\prod_{j<N}(1+u_j)\ge1+\sum_{j<N}u_j\to\infty\), contradicting
boundedness.

Conversely, \(P_\infty=\infty\) and
\(\ln(1+u)\le u\) imply \(\sum u_j=\infty\). The upper bracket gives
divergence of the anchor reciprocal sum, while (a) and \(P_j\ge1\) give
\[
2^{-R_j}
=\frac{(x_{r_0}+1)P_j}{x_{r_j}+1}
\ge\frac{x_{r_0}+1}{x_{r_j}+1}.
\]
Thus the ledger series diverges. Also
\[
u_j\le\frac{2^{g_j}}{A_j}\le2u_j,
\]
so the carry-mass equivalence follows without another assumption.

Within a maximal odd run, each shortcut odd step multiplies L393's
multiplicative \(R_p\) by \(3/2\). The anchor values are therefore the run
minima, and
\[
R_p\to\infty
\quad\Longleftrightarrow\quad
\log_2R_p\big|_{\rm anchors}=R_j\to\infty.
\]
The odd values in a run grow by more than \(3/2\), so
\[
\sum_{\rm anchors}\frac1x
\le\sum_{\rm odd}\frac1x
\le3\sum_{\rm anchors}\frac1x.
\]
This verifies the cell conversion.

Finally, if some \(\varepsilon>0\) had
\(R_j\ge(1+\varepsilon)\log_2j\) eventually, then
\(2^{-R_j}\le j^{-(1+\varepsilon)}\) eventually, contradicting divergence.
This proves the epsilon clause in its stated direction only.

### 3. The stage-doubled word has the opposite series behavior

Put
\[
\alpha=\log_2(9/8)=2\log_2 3-3>0,\qquad
\beta=\log_2(4/3)=2-\log_2 3>0.
\]
A \((2,1)\) block raises \(R\) by \(\alpha\), whereas a \((1,1)\) block
lowers it by \(\beta\).

Frozen leg (F) fixes a \(2^{20}\)-denominator bracket and uses
\[
B_n=4^n,\qquad A_n=\lfloor rB_n\rfloor+2,\qquad
r=\frac{217599}{89089}.
\]
The independent harness reproduces all nine printed \(A_n\)'s. A finer exact
power comparison gives
\[
r\alpha-\beta>
\frac{346109}{186833174528}>0.
\]
Consequently every stage's net change
\[
\delta_n=A_n\alpha-B_n\beta
>\alpha+B_n\frac{346109}{186833174528}
>\alpha.
\]

Let \(T_n=2^{-R}\) immediately before stage \(n\). In the frozen ordering, the
\(A_n\) gain blocks occur first and multiply \(2^{-R}\) by \(8/9\) each; the
\(B_n\) loss blocks occur second and multiply it by \(4/3\) each. Since
\(\delta_n>\alpha\),
\[
T_{n+1}<\frac89T_n,\qquad T_n<\left(\frac89\right)^n.
\]
The contribution of the gain run is bounded by
\[
T_n\sum_{k\ge1}(8/9)^k=8T_n.
\]
Reading the loss run backward from its endpoint bounds its contribution by
\[
T_{n+1}\sum_{k\ge0}(3/4)^k=4T_{n+1}.
\]
Thus
\[
\sum_{\text{stage }n}2^{-R_j}<12T_n
<12(8/9)^n,
\]
and the post-block series satisfies
\[
\sum_j2^{-R_j}<\frac{12}{1-8/9}=108.
\]
Adding or deleting finitely many initial terms does not change convergence.
This directly contradicts the claimed divergence.

There is also an independent enclosure error in frozen evidence lines
303–304. If
\[
\mathrm{up}_{lo}\le\alpha\le\mathrm{up}_{hi},\qquad
\mathrm{dn}_{lo}\le-\beta\le\mathrm{dn}_{hi},
\]
then a lower stage bound must be
\(A\,\mathrm{up}_{lo}+B\,\mathrm{dn}_{lo}\), and an upper bound must be
\(A\,\mathrm{up}_{hi}+B\,\mathrm{dn}_{hi}\). The driver instead cross-pairs
`dn_hi` with the lower endpoint and `dn_lo` with the upper. At its last
printed stage, each missing width is exactly \(1/16\).

The adaptive-greedy word is not killed by this attack. Its all-step band can
be proved separately: after the first two steps, the target increment is
below \(1/6<\alpha\); when \(R\) is below target, the gain preserves the
lower side of the unit band, and when \(R\) is above target,
\(\beta<1/2\) and the target increment \(<1/2\) preserve the upper side.
The frozen page and evidence should either supply that induction or narrow
their machine-coverage sentence to 20,000 blocks.

## (d) Strongest attack

### Structurally disjoint reproduction leg

The frozen author's route detects anchors by forward shortcut-orbit
enumeration, checks the fence head at one common denominator
\(3^{2J}\), and promotes nine stage endpoints to an infinite-series
conclusion. The verifier's route imports none of that code. It:

1. enumerates legal exit parameters \(A\) directly and telescopes their
   half-open even cuts without simulating an orbit;
2. bounds the fence word by a short exact-rational head and a closed geometric
   tail;
3. reconstructs the stage counts from exact comparisons of
   \(3^{2A+B}\) and \(2^{3A+2B}\), then sums the ordered stage by geometric
   series.

It therefore cannot share the author's anchor-detection or
finite-endpoint-to-infinite-series bug class.

Exact rerun command, from the repository root:

```sh
.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python \
  .fractal/main.collatz.verify_seam_chain/harness/lot2/verify_lot2.py \
  --telescope-max-a 4095 --cut-mode exact --fence-head 128 \
  --max-stage 8 --stage-extra-gains 1
```

Printed output:

```text
PASS telescope-cut cases=683 sample_A=9 sample_g=3 sample_product=16/9 cut=[0,g)
PASS fence-whole-series head=128 exact_margin=1017517480971905317399381128301278117067411853151308303158421337826859702023410009633622243066888714895184148326220213885/46336150792381577588313262263220434371406283602843045997201608143345357543255478647000589718036536507270555180182966478507 proves_sum_lt_31
PASS bank-log-bound alternating_ln2_margin=220717554253686516128846381002818344670581850132461895/13353756090997411579403749204440236542538872688049072000 proves_31_over_ln2_lt_45
PASS frozen-stage-match n:A:B=0:4:1,1:11:4,2:41:16,3:158:64,4:627:256,5:2503:1024,6:10006:4096,7:40019:16384,8:160073:65536
PASS fixed-stage-rule r=217599/89089 true_net_per_B_gt=346109/186833174528
PASS interval-endpoint-attack lower_cross_gap=1/16 upper_cross_gap=1/16
REFUTATION CERTIFIED stage-doubled frozen ordering: sum_j 2^(-R_j) < 108, not infinity
OVERALL PASS -- page is refuted-as-stated
```

The harness and convenience output live at
`.fractal/main.collatz.verify_seam_chain/harness/lot2/`. The following three
failing inputs were also executed live:

```text
NEGATIVE CONTROL include_next
COMMAND: ulimit -t 600; .fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python .fractal/main.collatz.verify_seam_chain/harness/lot2/verify_lot2.py --telescope-max-a 4095 --cut-mode include-next --fence-head 128 --max-stage 8 --stage-extra-gains 1
FAIL telescope-window-cut: A=3 g=1 mode=include-next got=2 target=4/3
EXIT_STATUS 1

NEGATIVE CONTROL coarse_fence
COMMAND: ulimit -t 600; .fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python .fractal/main.collatz.verify_seam_chain/harness/lot2/verify_lot2.py --telescope-max-a 4095 --cut-mode exact --fence-head 64 --max-stage 8 --stage-extra-gains 1
PASS telescope-cut cases=683 sample_A=9 sample_g=3 sample_product=16/9 cut=[0,g)
FAIL fence-whole-series-below-31: head_n=64 enclosure=123290839367379271322394750379368274002667159966004371396874296/3930061525912861057173624287137506221892737197425280369698987
EXIT_STATUS 1

NEGATIVE CONTROL remove_stage_safety
COMMAND: ulimit -t 600; .fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python .fractal/main.collatz.verify_seam_chain/harness/lot2/verify_lot2.py --telescope-max-a 4095 --cut-mode exact --fence-head 128 --max-stage 8 --stage-extra-gains 0
PASS telescope-cut cases=683 sample_A=9 sample_g=3 sample_product=16/9 cut=[0,g)
PASS fence-whole-series head=128 exact_margin=1017517480971905317399381128301278117067411853151308303158421337826859702023410009633622243066888714895184148326220213885/46336150792381577588313262263220434371406283602843045997201608143345357543255478647000589718036536507270555180182966478507 proves_sum_lt_31
PASS bank-log-bound alternating_ln2_margin=220717554253686516128846381002818344670581850132461895/13353756090997411579403749204440236542538872688049072000 proves_31_over_ln2_lt_45
FAIL stage-extra-gain: n=0 A=3 amin=3 B=1 extra_gains=0
EXIT_STATUS 1
```

These inputs make the endpoint cut, fence certificate, and stage-decay premise
fail respectively. No verifier leg passes independently of the boundary it
claims to test.

### Frozen author-evidence rerun and exact defect location

The frozen driver was separately rerun as a check, never as the verdict's
carrier:

```sh
ulimit -t 600
.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python \
  .fractal/main.collatz.verify_seam_chain/tmp/execute/frozen_28_2/math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/main.py
```

It printed all advertised counts, all eight mutation firings, and
`OVERALL PASS`; after removing the recorded command line, the fresh output
matched frozen `evidence/run.log` byte for byte. That reproduction does not
survive the mathematical attack:

- page lines 210–218 assert the false stage-doubled divergent-series witness;
- evidence lines 274–322 create only nine stages, in the fatal batched order;
- evidence lines 303–304 cross-pair the interval endpoints;
- evidence lines 477–482 print NT and divergence without a series check.

Repair shape: remove the stage-doubled witness, or define a different,
genuinely interleaved word and prove a uniform all-prefix logarithmic upper
bound and series divergence. Correct the enclosure endpoints in either case.
The adaptive-greedy witness may remain only after its all-step induction is
filed or its finite scope is stated.

Under `wiki/nodes/node_authoring.md`'s evidence-tests-its-own-clauses rule,
leg (F) is independently defective because no assertion turns red when its
series is convergent. The approach-vetting dedupe-before-testing rule is not
applicable: no statistical significance or orbit-ensemble claim carries this
verdict.

## (e) Dependency check

The live rows were re-read immediately before filing from
`git show main.collatz:math/lemmas.md` at parent commit
`d07c755a4423f180552b3d97e12c9ae3c49337fa`. No named row carried a
`standing: stale` mark. The commission expressly requires the repaired g1 rows
to be reported at their live tier and forbids treating tier 0 alone as a page
defect.

| Row / artifact | Live standing | Lot 2 use |
|---|---:|---|
| L577 | proved, tier 0 | Anchor frame and honest hop. Load-bearing and explicitly labeled tier 0. |
| L579 | proved, tier 0 | Exact bank telescope/factorization coordinate. Load-bearing and explicitly labeled tier 0. |
| L578 | proved, tier 0 | Batch/ceiling financing context inherited through Lot 1; not needed to carry the cap or equivalence proof. |
| L379 | proved, tier 1 | Two-sided \(f\)-bracket and hop identity. Load-bearing; the page's tier-1 label is current. |
| L325 | proved, tier 1 | Filed odd-clock mechanism kin. The Lot 2 proof re-derives its anchor transport, so L325 is comparative rather than circular; its tier label is current. |
| L393 | proved, tier 0 | Quoted definition and identification target for the `kill(FD)` cell. Its cell is well-defined independently of L393's unverified emptiness/reduction assertions; no stronger tier is claimed. |
| L326 / L259 | proved, tier 1 / tier 1 | Packing/linear-corridor fence context only, not a premise of the cap, equivalence, or refutation. |
| L330 / L343 | proved, tier 1 / tier 1 | Named inside L393(d)'s quoted reduction cone, not used to establish the cell identity. |
| L341 / L535 | proved, tier 0 / tier 0 | Conditional parts of that quoted reduction cone. The page states the reduction's location, not a stronger tier. |
| L378 | proved, tier 1 | Freshness disclaimer only. |
| L29 / L521 | proved, tier 1 / tier 1 | Foundation/context rows; neither carries the stage refutation. |
| L527 / L528 | open, no tier | Kill targets and scope fences, never assumed conclusions. |

**Batch-internal dependency.** Lot 1's page is adjudicated first in this
report, with verdict `refuted-as-stated`. Lot 2 reads only the anchor frame,
retained clause (f), and the named even-bank reopening context. Those portions
survived Lot 1's pass; Lot 1's fatal cofinal-to-consecutive vacuity claim is
not used by Lot 2. Conversely, Lot 1's reopening prose quoted Lot 2 only at
face and did not use it to carry Lot 1's fatal finding. Thus the cross-link is
not a proof cycle, and the Lot 1 refutation narrows but does not void this
adjudication.

Every explicit tier assertion on the Lot 2 page agrees with the live ledger.
Under the ordinary verify charter, tier-0 load-bearing premises would block a
tier-1 promotion. This commission's special dependency discipline directs a
mathematical page verdict while reporting those rows at tier 0; this report
does so and asserts no tier.

## Independence

The 28.2 PREPARE check ran before any Lot 2 work. EXECUTE independently reran
the blind battery and preserved its exact commands and output at
`.fractal/main.collatz.verify_seam_chain/tmp/execute/isolation_output.txt`.

**Committed-clean / no merge.**

PREPARE printed a clean tree before writing its own isolation note and plan:

```text
$ git status
nothing to commit, working tree clean
$ git log --merges main.collatz..HEAD
[no lines]
```

The later EXECUTE recheck printed only those two in-iteration node files:

```text
$ git status --short --branch
## main.collatz.verify_seam_chain
 M .fractal/main.collatz.verify_seam_chain/memory/isolation.md
?? .fractal/main.collatz.verify_seam_chain/plans/2026-07-30T01:22:31.548Z-28.2-lot2_even_bank_ledger_cap_adjudication.md
$ git rev-parse --git-path MERGE_HEAD
MERGE_HEAD_PRESENT no
$ git log --merges --oneline main.collatz..HEAD
NO_BRANCH_MERGE_COMMITS
```

No corpus artifact is modified.

**Invariant merge-base.**

```text
$ git merge-base HEAD main.collatz
ca13c57aa1c3b65100c36ed2eceef9ca7cc44181
$ git log --oneline main.collatz..HEAD
98ea4622 main.collatz.verify_seam_chain: iteration 28.1 (lot 1 adjudicated refuted-as-stated: report, disjoint harness, audit trail)
```

The hash is identical to the first-iteration baseline. Parent movement after
the freeze did not enter this branch; the only branch-only commit is this
verifier's Lot 1 filing.

**Resolving pin.**

```text
$ git cat-file -e ca13c57aa1c3b65100c36ed2eceef9ca7cc44181^{commit}
PIN_RESOLVES yes
```

**Pinned-byte extraction.**

The operative extraction command was:

```sh
git archive ca13c57aa1c3b65100c36ed2eceef9ca7cc44181 \
  math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap \
  math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md \
  math/g2_divergence/L393_exact_factorization/_index.md \
  | tar -x -C .fractal/main.collatz.verify_seam_chain/tmp/execute/frozen_28_2
```

The byte check printed:

```text
MATCH math/g2_divergence/L393_exact_factorization/_index.md
MATCH math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md
MATCH math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/_index.md
MATCH math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/main.py
MATCH math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/run.log
MATCH math/spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index.md
```

The Lot 2 page SHA-256 is
`c9eda170331407b85f66e568e87672ee57fa5f12c3aea1de4b828a9f4b56cb70`;
the evidence driver SHA-256 is
`a0918e7c4b87bfadb8ef05c4dd1eda371ae47d70f895170153cf04cfad7c51be`.

**Subscriptions and inbox seal.**

```text
$ fractal radio subs
sub_id,node,target,channel,created_at
$ fractal radio messages --json
0 unread (0 total; --all shows everything)
[]
```

The two auto-wired subscriptions found at the first PREPARE were removed
before any message body was read. They remained absent for Lot 2. No inbox
message, KILL/STOP, or docket expectation arrived, and no subscription was
added before either verdict.

**Lot 2 verdict: refuted-as-stated.**

The half-open telescope, exact factorization, cap, fence-witness bound,
retained clause (f), both directions of the bank equivalence, epsilon
direction, initial-segment fence, and L393 cell identification survived. The
page nevertheless falls as stated: its stage-doubled word has a convergent
ledger series under the exact rule and ordering instantiated by its frozen
evidence, contrary to page lines 210–218 and evidence leg (F). The driver also
cross-pairs its interval endpoints and promotes finite checks to infinite
claims. The precise repair is to remove that witness or replace it with a
defined interleaving plus an all-prefix proof, and to correct the endpoint
pairing.
