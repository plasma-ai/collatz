# G0 depth-existence pooled verification report

**Vehicle:** `main.collatz.g0.verify_de_pool5` (isolated verify steward)  
**Commissioning branch:** `main.collatz.g0`  
**Frozen commit:** `89b835b86671272d3df6294079cd1d5f69274f8f`  
**Batch state:** pre-adjudication; three of six lots audited. No tier or door-bar
motion is asserted here.

The frozen artifact was extracted with:

```sh
mkdir -p .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
git archive 89b835b86671272d3df6294079cd1d5f69274f8f |
  tar -x -C .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The frozen read set through lot 3, always under that extracted root, was:

- `wiki/nodes/verify.md`;
- `math/lemmas.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s1_size_lemma_check.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s2_exact_check.py`;
- `math/g0_cycles/L618_depth_m_collapse_identity/_index.md`;
- `math/g0_cycles/L618_depth_m_collapse_identity/_proof.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_reduction.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free.md`
  (candidate context, never support);
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_certify.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_reduction.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/de_b_certificate.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/j8_frame_rule.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/horizon_frame_rule.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/rule_certify_j8.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/horizon_rule_prove.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/_index.md`
  (consulted only to trace the commissioned checker count attribution); and
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/`
  as the frozen code tree used by the named drivers, including their imported
  `util/` modules.

The sole live-parent read was
`git show main.collatz.g0:math/lemmas.md`, for part (e). No live working tree
or other branch content was read.

## Independence

- **Committed-clean/no-merge check.** Before mission work,
  `git status --porcelain=v1` printed only
  `?? .fractal/main.collatz.g0.verify_de_pool5/`, the verifier's own seed
  directory. `git rev-parse -q --verify MERGE_HEAD` found no `MERGE_HEAD`;
  `git log --merges main.collatz.g0..HEAD` printed nothing. At iteration
  55.2 PREPARE, after the lot-1 commit, status printed nothing. At lot-2
  verdict filing it listed only the expected node-local 55.2 plan, harness,
  report work, and PREPARE memory; there was still no `MERGE_HEAD` and the
  merge log still printed nothing. At iteration 55.3 PREPARE and lot-3
  extraction it again listed only node-local verifier artifacts; there was no
  `MERGE_HEAD`, and `git log --merges main.collatz.g0..HEAD` again printed
  nothing.
- **Invariant base.** `git merge-base HEAD main.collatz.g0` printed
  `89b835b86671272d3df6294079cd1d5f69274f8f` both before the audit and at
  verdict filing.
- **Pin.** `git cat-file -t
  89b835b86671272d3df6294079cd1d5f69274f8f` printed `commit`.
- **Committed-byte intake.** `git archive` extracted the pin. The check
  `git show <pin>:math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md
  | diff - <extracted-page>` printed nothing. Lot 3 repeated the comparison
  for both frame-rule pages and both target checkers; all four printed
  `BYTES_MATCH`, with SHA-256 values preserved in
  `tmp/execute/isolation_and_extraction.txt`.
- **Subscriptions.** The first-plan check found two automatic subscriptions,
  `main.collatz.g0/public` and `main.collatz.g0/outbox`. Neither feed had been
  read. Both were removed; `fractal radio subs --json` then printed `[]` and
  the mandatory first PLAN for iteration 55.2 began with that table already
  empty. It still printed `[]` at the lot-2 verdict filing. This was
  caught-and-fixed auto-wiring in iteration 55.1, not consumed-message
  contamination. At iteration 55.3 PREPARE, extraction, and lot-3 filing it
  again printed `[]`. No subscription was added.
- **Inbox.** Passive listings printed `0 unread (0 total)` and `[]`. There
  were no arrival UUIDs. The inbox remained sealed.
- **Single-mind fence.** No NEW-1/NEW-3/NEW-4 page was read or consumed.
- **Disjoint reproduction.** The frozen S1 checker starts from a pinned CF
  prefix certified by power comparisons, uses cumulative products, and uses
  floating logarithms. The frozen S2 intake checker derives digits by an
  exponent-pair Euclidean process and decides 100th-power inequalities with a
  truncated integer mantissa. The verifier instead enclosed
  \(\log_2 3\) by exact rational atanh series, extracted only CF digits common
  to both endpoints, recursively enumerated matchings, and enclosed logarithms
  by directed rational atanh bounds. No author code or output was imported.
  For lot 2, the frozen checker instead gets its CF data by exact
  exponent-pair comparisons, constructs \(K\) by the two-term recurrence,
  compares maxima with \(p_j/q_j\), and samples configurations with an LCG.
  The verifier used rational atanh intervals, direct path-matching
  enumeration, mechanical-height construction, exhaustive rational
  endpoint scans, and direct numerator sums. The mathematical leg imports no
  frozen checker; the separate coverage leg intentionally invokes the frozen
  checker against mutations of its own claimed surface. For lot 3, the author
  checkers construct standard-word data and use the continuant recurrence plus
  their own endpoint/census routines. The verifier instead certified rational
  atanh bounds for \(\log_2 3\), formed heights mechanically from floors,
  enumerated \(K\) by direct path matchings, scanned exact monomial endpoints,
  and rebuilt the exceptional tie census independently. No target checker is
  imported by that mathematical leg. A separate source-coverage leg
  intentionally invokes `rule_certify_j8.py` against controlled dossier
  mutations.
- **L618 consumption.** Lot 1 used only the recurrence restated on its page.
  Lot 2's target proof does consume L618(i)'s transfer determinant and the
  recurrence/valuation consequences of L618(ii); those clauses remain tier-0
  candidate inputs and are explicitly flagged in part (e), not treated as
  support. The verifier independently checked the matching recurrence and a
  direct determinant instance at \(j=8\), but did not re-audit L618's
  universal identity or its size-law addendum. Lot 3 likewise makes no
  universal L618 claim: it directly recomputed every continuant, determinant,
  gcd, and valuation instance used at the five finite pairs. Its part (e)
  separately records the stricter proof-prose reading under which the
  page-level appeals to tier-0 L618/L337 remain load-bearing.

## Lot 1 — `s1_size_lemma`

**Verdict: refuted-as-stated.**

The mathematical S1/S2/Corollary-D package survived the attacks below. The
pinned page nevertheless falls as stated on its reproducibility-note surface:
it says the primary checker pins the exact horizon discrepancy interval, but
the checker computes with binary floating point and gates only the strictly
weaker interval \((-1,1)\). The exact witness and runnable exhibit are in
part (b). This is a report-contract refutation of the page, not a
counterexample to the three mathematical inequalities.

### (a) Restatement in the verifier's words

Let \(p_n/q_n\) be the convergents of
\(\alpha=\log_2 3\), let
\(\theta_n=q_n\alpha-p_n\), and define

\[
A_n=3^{q_{n-2}}\sum_{t=0}^{a_n-1}
3^{(a_n-1-t)q_{n-1}}2^{tp_{n-1}},\qquad
B_n=2^{a_np_{n-1}}.
\]

For fixed \(r\), the continuant \(K_{r,n}\) starts with
\(K_{r,r}=0,K_{r,r+1}=1\) and obeys
\(K_{r,n}=A_nK_{r,n-1}+B_nK_{r,n-2}\).
The page makes three principal claims.

1. For \(0\le r\le j-2\), \(K_{r,j}\) lies between the all-unmatched
   product \(\prod_{r+2}^jA_n\) and that product times
   \(\prod_{r+3}^j(1+x_n)\), where
   \(x_n=B_n/(A_{n-1}A_n)\le8/(a_{n-1}a_n)\). Consequently,
   with \(m=j-r\) and
   \(\varepsilon_r=4/q_{r+1}+4/q_{r+2}\),

   \[
   \begin{aligned}
   p_j-p_{r+1}+\log_2\frac{q_j}{q_{r+1}}-(m-1)-\varepsilon_r
   &\le \log_2K_{r,j},\\
   \log_2K_{r,j}
   &\le p_j-p_{r+1}+\log_2\frac{q_j}{q_{r+1}}
      +\log_2(9)(m-2)_++\varepsilon_r.
   \end{aligned}
   \]

2. For every \(j\ge2\), the conductor
   \(D_j=2^{p_j}-3^{q_j}\) satisfies

   \[
   p_j-\log_2(q_j+q_{j+1})-\frac{103}{100}
   <\log_2|D_j|<
   p_j-\log_2q_{j+1}-\frac3{100}.
   \]

3. Subtracting the S1 upper edge and \(b/2\), where
   \(b=p_{r+1}+p_r-2\), from the S2 lower edge gives the displayed
   lower bound on
   \(\Delta(r,j)=\log_2|D_j|-\log_2K_{r,j}-b/2\); using the opposite
   edges gives its symmetric upper bound. At \(r=j-2\), \(m=2\),
   \(K_{j-2,j}=A_j\), the \(\log_2 9\) term is zero, and
   \(\varepsilon_{j-2}<8\).

The page separately claims that its checker pins the exact finite-horizon
discrepancy
\(\alpha-2<E_s-\alpha s<\alpha-1\) for all interior seams through \(j=13\).

### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present. The all-\((r,j)\) S1 and all-\(j\) S2 statements have symbolic proofs; the finite sweeps are not their only warrant. |
| Induction presupposes termination | Not present. The \(K\)-induction has explicit bases \(r+1,r+2\) and strictly increasing finite index \(n\le j\). |
| Probabilistic/averaging heuristic as proof | Not present. All arguments are deterministic inequalities. |
| Circular use of a Collatz-equivalent statement | Not present. The core result concerns a positive recurrence and continued fractions only. |
| Exceptional sets dropped from density arguments | Not applicable; no density argument occurs. |
| 2-adic conjugacy misuse | Not applicable; no 2-adic transport proves the size bounds. |
| Finite verification presented as universal proof | The mathematical claims survive because the page supplies symbolic proofs. The separate `s2_exact_check.py` is only finite (`JMAX=12`, output `j_range=[2,12]`) and is treated here only as intake evidence. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Not applicable. The page explicitly fences its \(c\)-covariance from any cycle exclusion. |
| Infinite-family uniformity inferred from finite instances | Not present in S1/S2: constants are index-independent consequences of CF inequalities. The page also explicitly identifies the \(q_{j+1}\)-loaded obstruction to an unconditional all-level selector. |
| Consequence sentences | The algebraic Corollary D, five rounded rows, residual maximum, \(m=2\) specialization, and 429,614 seam inequalities all reproduced. The prose “window existence” is read only through its immediately stated \(\Delta>O(1)\) criterion and later irrationality-measure fence; an unconditional existence reading would be false, but the page expressly rejects it. The H4/glue discussion is batch-candidate context reserved for lot 2 and is not support for this verdict. |
| Sequence quantifiers lack an inventory bound | Not present. Quantifiers range over the explicitly defined CF ladder and \(0\le r\le j-2\). No realizability conclusion is inferred. |
| Reproducibility notes | **Refuted.** `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md:250-256` says the checker pins the exact interval \((\alpha-2,\alpha-1)\). The frozen checker instead sets `ALPHA = math.log2(3)` and gates only `-1.0 < mn and mx < 1.0` at `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s1_size_lemma_check.py:248-265`. Exact witness: \(d=9/10\) passes the implemented gate, while it violates \(d<\alpha-1\), because \(3^5<2^8\) implies \(\alpha-1<3/5<9/10\). `.fractal/main.collatz.g0.verify_de_pool5/harness/lot1/evidence_gate_gap.py` reads the frozen carrier and exhibits this mismatch. Its planted exact-gate repair removes the finding and makes the leg return nonzero. |
| Verdict words abbreviated | Not present in this report: the verdict is spelled `refuted-as-stated`. |
| Certified brackets fail silently | Not present in the verifier harness: undecided CF digits raise, and all directed log bounds are rational. The frozen S2 intake checker records `undecided` as failure; its clean run had none. |
| Harness leg is decorative | Not present. S1's false constant \(1\) fails first at \(n=4\); S2's false upper offset \(1\) fails first at \(j=2\); the false cap \(\varepsilon_{j-2}<5\) fails at \(j=2,\varepsilon_0=6\); and the planted exact-gate repair removes the evidence-gap finding. |

The neighbouring disciplines were also checked at their homes. Orbit-ensemble
deduplication is not applicable. The evidence-tests-its-own-clauses rule is
exactly where the pinned page fails: its exact discrepancy clause has only a
weaker exit-determining gate. The verifier's replacement leg does gate the
exact clause and passes on 429,614 seams.

Frozen author evidence was rerun, not trusted from committed output.
`s1_size_lemma_check.py` printed all sections and ended
`ALL SECTIONS PASSED`; its own prose discloses that the S1 log window is only a
floating consistency net. `s2_exact_check.py` printed `status: pass`,
`j_range: [2,12]`, no failures, and no undecided rows. Its two documented
mutations both printed `status: fail` and returned nonzero.

### (c) Three weakest steps re-derived

**1. Matching dominance and the explicit S1 constants.** Expand the recurrence
as matchings of the path on vertices \(r+2,\ldots,j\). If
\(W_0=\prod_{n=r+2}^jA_n\), then a matching \(M\) has weight

\[
\frac{w(M)}{W_0}
=\prod_{(n-1,n)\in M}\frac{B_n}{A_{n-1}A_n}
=\prod_{(n-1,n)\in M}x_n.
\]

The empty matching gives \(K/W_0\ge1\). Matchings are a subset of all edge
subsets, so

\[
\frac K{W_0}=\sum_M\prod_{e\in M}x_e
\le\prod_{n=r+3}^j(1+x_n).
\]

This is the matched-versus-unmatched comparison, independently of the author's
cumulative-product induction.

Writing

\[
G_n=\sum_{i=0}^{a_n-1}2^{i\theta_{n-1}}
\quad\text{gives}\quad
A_n=2^{p_n-p_{n-1}+\theta_{n-2}}G_n
\]

and
\(\lvert\log_2(G_n/a_n)\rvert\le
(a_n-1)|\theta_{n-1}|\).
Since \(q_{k+2}\ge2q_k\), the two parity tails give

\[
\sum_{k\ge r}\frac1{q_{k+1}}
\le\frac2{q_{r+1}}+\frac2{q_{r+2}}.
\]

The same bound applies to
\(\sum_{n\ge r+2}(a_n-1)|\theta_{n-1}|\), because
\((a_n-1)|\theta_{n-1}|<1/q_{n-1}\). Adding the two errors gives exactly
\(\varepsilon_r=4/q_{r+1}+4/q_{r+2}\).

Finally,

\[
x_n=\frac{2^{-(\theta_{n-3}+\theta_{n-2})}}{G_{n-1}G_n}
\le\frac{2^{e_n}}{a_{n-1}a_n},
\]

where
\[
e_n=|\theta_{n-3}|+a_{n-1}|\theta_{n-2}|
 +(a_n-1)|\theta_{n-1}|
<\frac2{q_{n-2}}+\frac1{q_{n-1}}\le3.
\]

Thus \(x_n\le8/(a_{n-1}a_n)\). Combining this with
\(\prod a_n\le q_j/q_{r+1}\le2^{m-1}\prod a_n\) yields the stated S1
window.

**2. S2's constants without decimal approximations.** The CF bracket gives

\[
\frac1{q_j+q_{j+1}}<|\theta_j|<\frac1{q_{j+1}}\le\frac15
\qquad(j\ge2).
\]

For \(y=|t|\ln2\),
\[
y e^{-y}<|e^{\pm y}-1|<y e^y,
\]
so
\[
\log_2|t|+\log_2\ln2-|t|
<\log_2|2^t-1|<
\log_2|t|+\log_2\ln2+|t|.
\]

The atanh series gives \(2/3<\ln2<3/4\), and
\(3^5<2^8\) gives \(\alpha<8/5\). Hence

\[
\log_2\ln2+\frac15
<\log_2\frac34+\frac15
=\alpha-\frac95<-\frac15<-\frac3{100},
\]

while

\[
\log_2\ln2-\frac15
>\log_2\frac23-\frac15
=\frac45-\alpha>-\frac45>-\frac{103}{100}.
\]

These stronger exact inequalities prove both advertised constants.

**3. Corollary D and \(m=2\).** Substituting the S2 lower edge and S1 upper
edge into \(\Delta\) cancels \(p_j\). The `+1` from
\(-\tfrac12(p_{r+1}+p_r-2)\) combines with \(-103/100\) to give
\(-3/100\), and the remaining \(p\)-term is
\((p_{r+1}-p_r)/2\). The opposite edges similarly give
\(+97/100\). At \(r=j-2\), the recurrence gives \(K_{j-2,j}=A_j\);
\((m-2)_+=0\); and

\[
\varepsilon_{j-2}=\frac4{q_{j-1}}+\frac4{q_j}\le4+2=6<8.
\]

### (d) Strongest attack and outcome

The strongest mathematical attack discarded the frozen CF digits and every
floating logarithm. It derived a rational interval for \(\alpha\), recovered
the common CF prefix, reconstructed \(A,B,K\), enumerated matchings in the
opposite direction, and used rational log enclosures on all 78 S1/Corollary-D
pairs and all 13 S2 rows \(j=2,\ldots,14\). No mathematical edge failed.
The unique S1 residual was certified in
\([0.7768937,0.7768938]\) at \((11,13)\), and all five displayed rows
reproduced.

The successful refutation attack then mutated the exact discrepancy clause
against the primary checker's actual gate. The checker accepts \(d=9/10\)
under \((-1,1)\), although the claimed exact upper edge rejects it. This is why
the mathematical counterexample attack failed but the pinned page is still
`refuted-as-stated`.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot1/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The preserved transcript
`.fractal/main.collatz.g0.verify_de_pool5/harness/lot1/transcripts/independent_run.txt`
ends:
`LOT1 HARNESS PASSED: 4/4 clean/finding legs passed and 4/4 planted
controls/repairs flipped to nonzero.`

### (e) Dependency check

At verdict filing, the sanctioned command
`git show main.collatz.g0:math/lemmas.md` reported L372 and L328 at tier 1,
L375 at tier 2, and L337 and L618 at tier 0, with no stale marker on these
rows.

- **Standalone size statements.** The lot page defines \(A_n,B_n,K_{r,n}\)
  itself. The proof above derives the matching formula from that definition, so
  L337(N1) is lineage only and its tier-0 row is not load-bearing. L328 is not
  used at all; in particular, no strengthening of its permitted
  \(q_{k+1}<360q_k^{133/10}\) interface occurs. L372, L375, L5, L118, and L167
  are contextual fences, not premises.
- **Transfer-cofactor interpretation.** Calling this recursively defined
  \(K\) the actual L618 transfer cofactor depends on L618's core identity,
  currently tier 0 and being graded by a separate pool. The page correctly
  calls that input candidate and never implies tier 1. Under the current-ledger
  reading this interpretation cannot support an external promotion. Under the
  pending-reading mitigation, it becomes available only if the separate L618
  core audit passes first. This lot does not grade that identity.
- **Selector consequence.** The “feasible iff \(\Delta>O(1)\)” application
  cites the tier-0 `selector_reduction` package, audited later in this batch.
  It is candidate context, not a premise for S1, S2, or the algebraic
  Corollary-D bounds. It may inform later lots but supports none until its own
  ordered verdict passes.

Thus the mathematical core has no undeclared tier-0 premise. The external
transfer and selector readings remain explicitly candidate-conditional. The
lot is `refuted-as-stated` independently, on the exact reproducibility-note
witness above.

Lot 1's mathematical survival informs lots 2 and 4; because this page is
`refuted-as-stated`, neither later lot may treat it as verified support.

## Lot 2 — selector theorem post-surgery and selector reduction

**Verdict: refuted-as-stated.**

Page-level disposition:

- `selector_theorem.md`: **refuted-as-stated.** The conditional selector
  mathematics survived the finite exact attacks, and the H4 deletion is
  sound on the audited surgery path. The page nevertheless says its exact
  direct tables have zero letter-valid hits in both census conventions and
  advertises a five-test battery against the precise statement. The frozen
  checker accepts a mutant saying *seven* hits just as readily.
- `selector_reduction.md`: **refuted-as-stated.** The repaired \(+3\)
  inequality is correct, and the exact 8--117 certificate reran cleanly. But
  the page says its driver validates every \(0\le r<j\le13\); the loops
  execute only 65 pairs, versus 91 literally claimed (78 even under the
  charitable \(r\le j-2\) size-lemma domain), and the same driver still
  computes the obsolete \(+2\) threshold predictor.

These are exact statement/evidence refutations. No counterexample was found
to the conditional selector implication itself. Moreover, that implication
still has load-bearing tier-0 candidate dependencies, so the mathematical
survival is not a promotion recommendation.

### (a) Restatement

For a convergent level \(j\ge8\) and depth \(3\le r\le j-2\), put
\[
m=j-r,\qquad b=p_{r+1}+p_r-2,\qquad K=K_{r,j}.
\]
The selector theorem assumes the cross-conductor condition
\(\gcd(D_r,D_j)=1\), the exact window (W), and the coefficient gap
\(q_j>2^{m+1}\). Cond\(_3(j)\)-failure only scopes the intended application
and is not used in the proof. It then chooses
\[
A=\min\{a\ge2:3^{a+1}|D_j|>2^{b+5}K\},\qquad B=2A,\quad C=3A.
\]
For any three distinct, interior, letter-valid seam moves, the four possible
trade frames \(F_0,\ldots,F_3\) normalize the collapsed numerator into four
terms. The claim is that every term has magnitude \(<|D_j|/4\), their sum
\(C'\) is nonzero, and an inverse-free congruence then gives
\(D_j\nmid\rho(w')\), for either sign \(3n\pm1\).

H4 is not a hypothesis. The theorem retains its notation only. The cited
level-free candidate is meant to provide exact \(2\)-valuations \(p_r\) and
\(2p_r\) when \(m\ge3\), or \(m=2,a_j\ge2\). In the remaining pattern
\(m=2,a_j=1\), H4 is explicitly false; the claim is that it is unnecessary
because at the only possible \(3\)-adic tie,
\[
u_3\le E_\tau<b,
\]
so the branch \(u_1=b\) is empty. The page also records five finite horizon
instances:
\[
(j,r,A)=(8,6,64),(10,8,678),(11,8,679),(12,8,680),(13,8,684),
\]
with \(B=2A,C=3A\), and makes separate exact base-census claims.

The reduction note isolates the size budget
\[
\Delta(r,j)=\log_2|D_j|-\log_2K_{r,j}-\frac b2.
\]
The exact \(F_0\) base condition is
\[
K\,2^{\,b-E_A+1}<\frac{|D_j|}{4},
\quad\text{equivalently}\quad
E_A>\log_2K+b+3-\log_2|D_j|.
\]
Together with the \(F_3\) endpoint and the size estimates (S1)/(S2), this
turns feasibility into a geometric-versus-logarithmic ladder comparison. The
note replaces its former floating \(j\le30\) existence census by a separate
exact certificate: every \(8\le j\le117\) has some
\(3\le r\le j-2\) satisfying both (W) and (G), including all 68
Cond\(_3\)-failing levels in that range.

### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present in the selector theorem: it is explicitly conditional and denies all-level depth existence. The reduction note's all-level sentence is instead filed under consequence/uniformity below. |
| Induction presupposes termination | Not present. The \(v_3(K)\) induction advances over the finite depth recurrence with bases \(K_{r,r}=0,K_{r,r+1}=1\). |
| Probabilistic/averaging heuristic as proof | Not present. The symbolic proof is deterministic; the LCG configurations are advertised controls, not the universal argument. |
| Circular use of a Collatz-equivalent statement | Not present. The conclusion follows from an explicit transfer identity, strict size bounds, valuations, and gcd hypotheses. |
| Exceptional sets dropped from density arguments | Not applicable; no density argument occurs. The \(m=2,a_j=1\) exception is named and treated separately. |
| 2-adic conjugacy misuse | Not present. The \(2\)-adic valuations occur in an ordinary integer numerator, and the final congruence clears units without transporting a shift-space assertion to integers. |
| Finite verification presented as universal proof | The theorem's uniform implication has a symbolic proof and the horizon table is only a corollary. The decided certificate is correctly fenced to \(8\le j\le117\). It does not prove the reduction note's unbounded “always exists” sentence. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Not present. No axiom-system or certificate-class analogy is used as an entailment. |
| Infinite-family uniformity inferred from finite instances | **Finding on the reduction note.** `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_reduction.md:85-87` says “So an admissible depth always exists” after only the asymptotic shape of (**). For a generic continued-fraction ladder, a sufficiently large next partial quotient can make the \(q_{j+1}\) term defeat every one of the finitely many depths at that level. For the fixed \(\log_2 3\) ladder, an all-level result would need an explicit L328 step plus finite bases; the page supplies only the 8--117 certificate. The selector theorem itself correctly states this limitation at `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem.md:663-668`. |
| Consequence sentences | **Finding.** The same “So” sentence is not entailed by (S1)/(S2) alone. The later conclusions at \(j\le30\) are finite measurements and are stated with their ranges. The selector theorem's divisibility consequence was independently rebuilt at \(j=8\) and survived. |
| Sequence quantifiers lack an inventory bound | The theorem inventories \(j,r\), three distinct interior seams, both signs, and letter validity. **The reduction sentence lacks the missing all-level depth-existence hypothesis**, while its decided replacement correctly inventories \(8\le j\le117\) and all \(3\le r\le j-2\). |
| Reproducibility notes | **Refuted on both pages.** First, `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem.md:235-245` claims zero letter-valid hits in both census conventions, while `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_certify.py:715-732` checks the formal counts and listed quotient strings but never the zero-hit clause. Replacing only “zero” by “seven” leaves exit 0, `SELECTOR CERTIFICATION PASSED`, `kill tests: 5/5 PASS`, and `failures=[]`. Second, `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_reduction.md:109-111,157-159` claims exact-`bit_length` validation for every \(0\le r<j\le13\), but `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_reduction.py:162-170` loops only over \(4\le j\le13\) and \(1\le r\le j-2\). Exact missing witness: \((r,j)=(0,2)\). The driver also retains the obsolete \(+2\) formula at `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_reduction.py:8-10,213` despite the page's repaired \(+3\) statement. |
| Verdict words abbreviated | Not present here: every disposition is spelled `refuted-as-stated`. |
| Certified brackets fail silently | Not observed on the decided certificate. The atanh tails are explicit rational upper bounds, CF digits are the Euclidean common prefix of both interval endpoints, (W) returns `None` when bit-length intervals overlap, and the output records every undecided row. The rerun had 120 certified digits and zero undecided levels. |
| Harness leg is decorative | **Present in the frozen checker on the zero-hit clause:** opposite claims both pass. The verifier harness is nondecorative: \(+2\), \(A=63\), and a uniform-H4 reading each fail; removing the three source findings makes the finding leg nonzero; and mutating a census count that the frozen checker really gates is rejected. |

The neighbouring disciplines were checked at their homes. Orbit-ensemble
deduplication is not applicable. The evidence-tests-its-own-clauses rule is
where `selector_theorem.md` fails: no exit-determining leg covers its exact
zero-hit clause. The replacement harness deliberately separates this
checker-coverage finding from the disjoint mathematical reproduction.

Frozen author evidence was rerun rather than trusted from committed output:

- `selector_certify.py` printed `SELECTOR CERTIFICATION PASSED`, all eleven
  families, 797/797 \(j=8\) controls, 120/120 at each of
  \(j=10,11,12,13\), `kill tests: 5/5 PASS`, and JSON `failures=[]`;
  its process exit code was 0. The exact command shape was:

  ```sh
  ROOT=$(git rev-parse --show-toplevel)
  NODE_DIR=.fractal/main.collatz.g0.verify_de_pool5
  EVIDENCE="$ROOT/$NODE_DIR/tmp/frozen/math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free"
  (cd "$EVIDENCE" &&
    "$ROOT/$NODE_DIR/tmp/venv/bin/python" selector_certify.py \
      --dossier ../../selector_theorem.md \
      --output "$ROOT/$NODE_DIR/tmp/execute/author_transcripts/selector_certify_output.json")
  ```

- `selector_reduction.py` ended `ALL SECTIONS PASSED`, notwithstanding the
  source-level coverage mismatches above;
- `de_b_certificate.py` printed `status=pass`, 120 certified digits, levels
  8--117 all certified, 68/68 Cond\(_3\)-failing levels covered, zero bad or
  undecided rows, and depth multiplicities 1--42.

### (c) Weakest steps re-derived

**1. H4 deletion and the false exceptional datum.** From
\(v_3(A_n)=q_{n-2}\), \(v_3(B_n)=0\), and the recurrence for \(K\), the two
summands have unequal \(3\)-valuations at every induction step. Hence
\[
v_3(K_{r,j})=
\begin{cases}
0,&m\text{ odd},\\
q_r,&m\text{ even}.
\end{cases}
\]
The \(F_1,F_2,F_3\) frames have a unique final defect at the minimum
\(3\)-valuation, so their normalized sums are nonzero modulo \(3\). In
\(F_0\), the defect valuations strictly decrease, and the only possible tie
with the base is \(S_3=\tau=q_j-1-v_3(K)\).

After that tie, order of letter-valid seams gives
\(u_1\le u_2\le u_3\). Equality \(u_1=u_2\) forces adjacent seams, signs
\((+1,-1)\), and an intervening letter \(1\); the two moves subtract two
from that letter, so this branch is letter-invalid. Thus only \(u_1=b\)
could create even multiplicity in the remaining \(2\)-adic comparison.
For \(m\ge3\), or \(m=2,a_j\ge2\), the cited level-free valuation lemma is
still the candidate input giving block valuations \(p_r,2p_r\) below the
last-term floor. But in the exceptional pattern \(m=2,a_j=1\), at
\(S_3=\tau\),
\[
u_3\le E_\tau<b,
\]
so \(u_1=b\) is impossible and no valuation datum is consumed. The
independent exact leg reproduced the live witness
\[
(r,j)=(13,15),\quad A=190555,\quad
E_\tau-1-b=-p_{13}=-301994.
\]
Every H4 textual occurrence was classified as deletion notation,
false-exception disclosure, or a checked instance; none says H4 holds
uniformly.

The commissioned nine-site hunt was conservatively expanded to every literal
`H4`/`h4_level_free` hit. The 12 hit lines group into seven semantic sites in
`math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem.md`:
the synopsis (`:9-12`), deleted-hypothesis block (`:101-120`), replacement
conclusion (`:152-173`), parity proof (`:565-576`), horizon-check description
(`:610-612`), former-data table (`:625-632`), and reuse fence (`:634-640`).
The proof site consumes the new level-free lemma at candidate standing; the
old finite H4 datum is nowhere consumed.

**2. The exact \(A\)-rule and the one-bit repair.** Write
\(\Delta=\log_2|D_j|-\log_2K-b/2\). Taking logarithms in (A) shows that
\[
A=\max\!\left(2,\left\lfloor
\frac{b/2-\Delta+5-\alpha}{\alpha}\right\rfloor+1\right).
\]
The height inequality
\[
E_A>\alpha(A+1)-2
\]
then turns \(3^{A+1}|D_j|>2^{b+5}K\) into
\[
E_A>\log_2K+b+3-\log_2|D_j|,
\]
which is exactly
\[
K2^{b-E_A+1}<|D_j|/4.
\]
Thus the cost is \(+3\), not \(+2\). The separating witness is wholly
integer:
\[
K=1,\ b=10,\ D=17,\ E_A=8:
\qquad 2^{12}=4096<17\cdot2^8=4352,
\]
but
\[
2^{13}=8192>4352.
\]
Using Corollary D only at candidate standing, (W) gives
\(4\Delta>b+19\); substituting the exact floor formula then yields the
\(F_3\) base bound, the crossing \(E_{C+1}\le b+1\), and
\(C\le q_j-2\).

**3. The eleven families and inverse-free finish.** Direct normalization of
the four frames gives respectively 2, 2, 3, and 4 endpoint families. Put
\[
U=\frac{K2^{b+3}}{3^{A+1}},\qquad V=K3^{3A+1}.
\]
The \(A\)-rule gives \(4U<|D_j|\); the \(\Delta\)-bound gives
\(4V<|D_j|\). The two opposite S1/S2 edges and (G) yield
\[
R_p=\frac{|D_r|2^{p_j}}{K2^{b+1}}<1,\qquad
R_\alpha=\frac{|D_r|3^{q_j}}{K2^{b+1}}<1.
\]
Every defect endpoint is its frame's base times a strict factor bounded by
\(R_p\) or \(R_\alpha\), so all four normalized terms are
\(<|D_j|/4\). The exact scan independently reproduced all eleven maxima at
each of the five horizon levels.

The valuation argument above gives \(C'\ne0\), while the trades preserve
\[
2^{m_2}C'\equiv3^{-m_3}D_r\rho(w')\pmod{D_j}.
\]
Since \(D_j\) is odd, \(3\nmid D_j\), and
\(\gcd(D_r,D_j)=1\), divisibility of \(\rho(w')\) would imply
\(D_j\mid C'\), contradicting \(0<|C'|<|D_j|\). The verifier rebuilt this
chain from direct numerator sums for representative valid configurations in
all four frames at \(j=8\).

### (d) Strongest attack

The strongest mathematical attack discarded the frozen CF construction,
continuant recurrence evaluation, endpoint maximizer, and random controls.
It certified \(\log_2 3\) by rational atanh intervals, accepted only CF
digits shared by both endpoints, constructed \(K\) by path-matchings,
constructed heights from the mechanical-word floor law, scanned every finite
endpoint family by exact rational comparison, and rebuilt selected numerators
from their defining sums. It reproduced:

- \(A=64,678,679,680,684\);
- all eleven strict endpoint bounds at each horizon level;
- the listed \(p_r,2p_r\) tie blocks and floors;
- all 275 equal-height pairs at \(j=8\), each the letter-invalid adjacent
  \((+1,-1)\) pattern;
- nine valid direct rebuild configurations covering \(F_0,F_1,F_2,F_3\);
- the false-H4 exceptional slice at \((13,15)\);
- both sides of the exact \(+3\) witness.

No mathematical counterexample was found on this surface.

The strongest evidence attack succeeded. A scratch mutant changed only
`zero letter-valid hits` to the incompatible `seven letter-valid hits`.
The frozen checker still returned 0, printed the same
`SELECTOR CERTIFICATION PASSED` and `kill tests: 5/5 PASS`, and wrote an
empty failure list. By contrast, changing the actually gated all-cyclic count
80 to 81 makes it return nonzero. The second successful attack counted the
reduction driver's loops: 91 literal claimed pairs, 78 on the charitable
size domain, only 65 executed, with \((0,2)\) an exact omitted witness.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot2/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The preserved transcript
`.fractal/main.collatz.g0.verify_de_pool5/harness/lot2/transcripts/independent_run.txt`
ends:
`LOT2 HARNESS PASSED: 3/3 clean/finding legs passed and 5/5 planted
controls/repairs flipped to nonzero.`

### (e) Dependency check

At verdict filing, the sole sanctioned live-parent command
`git show main.collatz.g0:math/lemmas.md` reported L328 and L372 at tier 1,
L375 at tier 2, and L337 and L618 at tier 0, with no stale marker on those
rows.

- **Selector theorem, current reading.** L618(i)'s universal transfer
  determinant and its recurrence/valuation consequences are load-bearing and
  stand at tier 0. The general \(p_r/2p_r\) block bound is supplied by
  `h4_level_free.md`, a lot-4 tier-0 candidate not yet audited. The
  S1/S2/Corollary-D edges come from lot 1; their mathematics survived
  re-derivation, but that page was `refuted-as-stated` and may inform, never
  support. Thus the theorem fails part (e) on the current-ledger reading.
  Its page does identify each of these dependencies as candidate/tier 0 or
  “recorded standing”; there is no silent promotion. Under the pending
  reading it could clear this dependency obstruction only if L618, the
  level-free H4 lemma, and the needed size fragments are independently
  accepted first. This verifier did not audit their universal statements
  here.
- **Other theorem citations.** L372/Theorem CG stands at tier 1 and L375(i)
  at tier 2. L337(N1/N6) is named at tier 0, but N1's recurrence is already
  carried by the explicitly candidate L618 input and N6 is not used to prove
  H2: cross-conductor coprimality is an explicit selector hypothesis.
  Accordingly L337 is lineage rather than an additional hidden premise.
  L328 appears only in the limitation paragraph; no measure or denominator
  consequence is consumed, let alone anything stronger than
  \(q_{k+1}<360q_k^{133/10}\).
- **Reduction note.** Its displayed reduction rides on L618(ii) and the lot-1
  size package, both currently tier-0/candidate for this purpose. The finite
  8--117 decision is an exact standalone computation from certified CF
  brackets; it does not upgrade those universal inputs. The link to the
  selector theorem identifies the construction built on the reduction and
  is not a premise proving the reduction.

The dependency failures independently prevent a passing verification. The
two pages are already `refuted-as-stated` on the exact evidence witnesses,
regardless of how the pending dependencies are later graded. This verdict is
pre-adjudication and moves no tier or door bar.

## Lot 3 — frame-rule pair

**Overall verdict: refuted-as-stated.**

- `j8_frame_rule.md`: **refuted-as-stated.** Candidate theorem \(R_8\)'s
  mathematics survived independent exact reproduction, but its named checker
  accepts a dossier in which the theorem's sharp \(F_0\) threshold is changed
  from \(64\) to the false value \(63\). This leaves a precise-statement clause
  unwatched and violates the evidence-tests-its-own-clauses discipline.
- `horizon_frame_rule.md`: **refuted-as-stated.** Candidate theorem H and its
  shared threshold triple survived independent exact reproduction, but the
  exact-data table labels two integer columns as logarithms even though the
  certificate computes their floors. The \(j=10\) determinant is an exact
  witness that the displayed \(50{,}490\) is not
  \(\log_2|D_{10}|\).

Both are pre-adjudication findings. They move no tier or door bar.

### (a) Restatement

#### `j8_frame_rule.md`

At the standard convergent cell
\((q_8,p_8)=(665,1054)\), choose three distinct interior seams
\(1\le S_1<S_2<S_3\le664\) and letter-valid signs \(d_i\). At depth
\(r=6\), set \(b=567\), \(u_i=E_{S_i}-[d_i=-1]\), and form the base and
three defect monomials

\[
T_0=-K_{6,8}2^b,\qquad
T_i=\operatorname{sgn}(D_6)d_i|D_6|2^{u_i}3^{664-S_i}.
\]

Each term may be traded once by
\((e_2,e_3)\mapsto(e_2+p_8,e_3-q_8)\). After fixing the redundant global
trade, the page chooses one of four staircase prefixes:

\[
\begin{array}{c|c|c}
F_0&S_1\ge64&(0,0,0,0)\\
F_3&S_1\le63,\ S_3\le293&(0,1,1,1)\\
F_2&S_1\le63,\ S_3\ge294,\ S_2\le229&(0,1,1,0)\\
F_1&S_1\le63,\ S_3\ge294,\ S_2\ge230&(0,1,0,0).
\end{array}
\]

The claim is that these cases are total and disjoint, every normalized
monomial is \(<|D_8|/4\), the normalized sum \(C'\) is nonzero, and the
inverse-free congruence
\[
2^{m_2}C'\equiv3^{-m_3}D_6\rho(w')\pmod{D_8}
\]
holds with \(m_2\ge0\), \(m_3\le0\). Thus
\(0<|C'|<|D_8|\) and \(D_8\nmid\rho(w')\). The scope is exactly the
finite, interior, standard-cut, three-unit \(j=8\) problem; no wrap,
semiconvergent, area-4, or descent conclusion is asserted.

#### `horizon_frame_rule.md`

The second page uses the same monomials and four staircase cases at fixed
depth \(r=8\), now for
\(j\in\{10,11,12,13\}\), and claims that one shared triple
\[
(A,B,C)=(683,8132,15581)
\]
certifies all four levels. Its three proof components are:

1. **Lemma E:** the eleven normalized-monomial families factor into constants
   and one-coordinate staircase maxima, reducing each rectangle to corners
   and prefix/suffix maxima of \(R_s=2^{E_s}/3^s\);
2. **Lemma R:** for \(1\le t<s\le q_j-1\),
   \[
   R_s>R_t\quad\Longleftrightarrow\quad
   (E_s-E_t)q_j>(s-t)p_j;
   \]
3. **Lemma V:** \(F_1,F_2,F_3\) have a unique 3-adically least term, while
   the single possible \(F_0\) tie slice is separated by parity,
   letter-validity, and finite exact 2-adic blocks.

Together with the four finite conductor gcds, these give the same strict
coefficient window, nonzero normalized sum, inverse-free congruence, and
divisibility exclusion as \(R_8\), only at the four named levels. The page
explicitly does not claim a fixed-depth/trade-free rule or a selector uniform
over all higher levels.

### (b) Audit-checklist verdicts

The following item-by-item dispositions apply to both pages unless a page is
named.

| Failure mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Absent. The finite seam inventory is explicit and the corner reduction is exact. |
| Induction presupposes termination | Absent. Prefix/suffix scans have the stated finite bounds; no Collatz-orbit induction occurs. |
| Probabilistic/averaging heuristic used as proof | Absent. The LCG and structured samples are controls only; the endpoint and valuation certificates are exact and total. |
| Circular use of a Collatz-equivalent statement | Absent. The conclusion is a finite determinant divisibility exclusion, not global termination. |
| Exceptional sets dropped from density reasoning | Absent. There is no density argument, and the \(F_0\) tie slice is handled explicitly. |
| 2-adic conjugacy misuse | Absent. The proof uses integer valuations and congruences only. |
| Finite verification cited beyond its scope | Absent. \(R_8\) claims only \(j=8\); H claims only \(j=10,\ldots,13\). The fixed-depth pessimism fence remains explicit. |
| Relaxed/averaged convergence substituted for an orbit | Absent. No convergence argument occurs. |
| Model-class transport instead of entailment | Absent. The \(3n-1\) twin and nonconvergent cells are fenced out; no syntactic analogy is used as an implication. |
| Infinite-family uniformity inferred from finite instances | Absent. Lemmas E and R are symbolic; the level-free part of Lemma V is proved algebraically for \(F_1,F_2,F_3\), while the \(F_0\) blocks and all Archimedean claims remain finite-level data. |
| Consequence sentences overstate the display | The mathematical consequences survived. The horizon table is nevertheless false as labeled: its integer “log2” entries are floors. |
| Sequence inventory not bounded in the claim | Absent. Every quantified seam lies in \(\{1,\ldots,q_j-1\}\), and every level is named. |
| Reproducibility-note mismatch | The target runs completed, but the commissioned `797/797` and `120/120` counts are not outputs of these target checkers; they belong to `selector_certify.py`. The target pages accurately state their own counts. Separately, the j8 checker fails to bind its sharp threshold back to the dossier. |
| Verdict words abbreviated | Absent: every disposition is spelled `refuted-as-stated`. |
| Certified bracket silently returned at a cap | Absent. The independent atanh/continued-fraction enclosure raises on exhaustion; the target decisions use exact integers and do not return a capped numerical enclosure. |
| Decorative harness leg | Absent. Seven controls or repairs return nonzero, including exact off-by-one thresholds, a false valuation cap, and a false Lemma-R slope. |

For the two neighbouring disciplines: dedupe-before-testing is not applicable
because neither page makes a statistical orbit-ensemble claim.
Evidence-tests-its-own-clauses **fails on `j8_frame_rule.md`**: changing the
precise theorem's \(F_0\) line from \(S_1\ge64\) to \(S_1\ge63\) leaves
`rule_certify_j8.py` green, although changing a genuinely gated census phrase
makes it fail. On `horizon_frame_rule.md`, the checker-to-prose comparison
catches the false exact-data headers directly.

### (c) Weakest steps re-derived

#### `j8_frame_rule.md`

1. **Corner reduction and sharp thresholds.** A traded defect has 2-exponent
   at least \(p_8-1>b\), so it cannot set \(m_2\); the last traded defect sets
   \(m_3\). Because the standard-word letters are \(1\) or \(2\),
   \(u_1\le u_2\le u_3\). Substitution gives exactly the page's four
   \(m_2,m_3\) rows and eleven monomial families. Direct matching enumeration
   of \(K_{6,8}\), independent mechanical heights, and exact integer
   comparisons reproduced the sharp selector triple
   \((64,229,293)\), the endpoint-row census
   \(599/27{,}342/84{,}588/291\), and all four stated worst endpoints.

2. **The \(F_0\) valuation exception.** The base has
   \(v_3(K_{6,8})=53\), so the only possible least-3-adic tie is
   \(S_3=611\). The independent slice census reproduced the sole \(u=b\)
   shape \((S_1,d_1)=(358,-1)\),
   \(v_2(X_0+X_1)=84\), worst block valuation \(168\), and last-defect
   valuation \(400\). It also found 626 potential tie rows and 297
   letter-valid even-minimum rows; every one retained a finite strict
   valuation witness. Thus \(C'\ne0\).

3. **Transfer and conductor step.** At the single finite pair \((6,8)\), direct
   integer reconstruction verified the transfer determinant, the no-inverse
   sign of \(m_2,m_3\), and \(\gcd(D_6,D_8)=1\). With each of four terms
   \(<|D_8|/4\), the strict triangle inequality gives
   \(0<|C'|<|D_8|\); the modular exclusion follows without a positivity
   assumption.

#### `horizon_frame_rule.md`

1. **Lemma E.** Replacing a sign-dependent minimum by
   \(\min(b,E_{\rm lo}-1)\) only enlarges each bound. The remaining seam
   variable occurs either as \(R_s=2^{E_s}/3^s\) or as
   \(2^{\max(0,E_s-b)}3^{-s}\); the latter is decreasing before its breakpoint
   and a scaled \(R_s\) after it. Thus corners plus one prefix/suffix maximum
   exhaust each family. Exact reconstruction gave the four feasible boxes
   \[
   \begin{array}{c|c}
   j&(A,B_{\min},B_{\max},C)\\ \hline
   10&(678,1354,14909,15587)\\
   11&(679,1357,14906,15585)\\
   12&(679,1358,14906,15585)\\
   13&(683,1366,14898,15581),
   \end{array}
   \]
   so the shared triple lies in all four boxes and clears all 44 decisive
   family inequalities.

2. **Lemma R.** Since
   \[
   \left|\alpha-\frac{p_j}{q_j}\right|
     <\frac1{q_jq_{j+1}}
   \]
   and \(0<s-t<q_j<q_{j+1}\), replacing \((s-t)\alpha\) by
   \((s-t)p_j/q_j\) changes it by \(<1/q_j\). The latter comparison lies on a
   \(1/q_j\) grid. Equality would force \(q_j\mid(s-t)\), impossible here.
   The integer staircase test therefore has the claimed sign. A second check
   against direct exact-power comparisons agreed on 800 fixed pairs; the
   planted slope perturbation failed at \((j,t,s)=(8,1,64)\).

3. **Lemma V.** In \(F_1,F_2,F_3\), the last traded defect is the unique term
   of normalized 3-exponent zero. In \(F_0\), the parity law gives
   \(v_3(K_{8,j})=q_8\) for even \(j-8\) and \(0\) for odd \(j-8\).
   On the corresponding tie slice, an even multiplicity at the least
   2-valuation forces \(u_1=b\); the apparent \(u_1=u_2\) alternative is
   letter-invalid. Independent exact blocks reproduced the level-invariant
   values \(p_8=1054\) and \(2p_8=2108\) and showed the last-defect valuation
   strictly larger at every named level. The control strengthening the block
   cap to \(p_8\) failed.

### (d) Strongest attack

The frozen author evidence was run from the archive with 300-second
command-line bounds:

```sh
REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT/.fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free"
timeout 300 \
  "$REPO_ROOT/.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python" \
  rule_certify_j8.py \
  --dossier ../../j8_frame_rule.md \
  --output output/rule_certify_j8_output.json
timeout 300 \
  "$REPO_ROOT/.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python" \
  horizon_rule_prove.py
```

Both returned zero. The first printed 5,049 certified full rebuilds:
600 LCG and 4,449 structured cases, plus exact endpoint rows. The second ended
`ALL SECTIONS PASSED` and printed 154, 146, 155, and 157 certified rows at
\(j=10,11,12,13\), respectively. These are not the commissioned
`797/797` and `120/120` counts; both of those strings occur in
`selector_certify.py`. This count attribution is an intake-brief finding, not
a false statement on either target page.

The disjoint reproduction is:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot3/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

Its preserved transcript is
`harness/lot3/transcripts/independent_run.txt`. It ended
`LOT3 HARNESS PASSED: 4/4 clean/finding legs passed and 7/7 planted
controls/repairs flipped to nonzero.` The exact threshold, corner, Lemma-R,
and valuation attacks all failed to refute the two mathematical frame rules.

Two source-surface attacks did refute the pinned pages:

1. **Unwatched j8 threshold.** Mutating only the precise-statement row
   \(F_0:S_1\ge64\) to \(S_1\ge63\) leaves the frozen checker at return code
   zero because the arithmetic implementation hard-codes 64 but never compares
   that value with the dossier. The mutation is genuinely false. At
   \((S_1,S_2,S_3)=(63,100,200)\) and
   \((d_1,d_2,d_3)=(-1,-1,-1)\), all three decremented letters are 2 and the
   moves are separated, so the configuration is letter-valid. Exact
   \(E_{63}=100\) gives \(m_2=99\), and the normalized base magnitude is
   \[
   M=K_{6,8}2^{567-99}=K_{6,8}2^{468},\qquad
   4M>2^{1054}-3^{665}=|D_8|.
   \]
   The control mutation of the genuinely gated census phrase is rejected.
   Thus the exhibit attacks source fidelity rather than merely observing that
   a program happens to accept all input.

2. **False horizon table headers.** The certificate assigns
   `bit_length()-1` to the columns labeled
   \(\log_2|D_j|\) and \(\log_2K_{8,j}\). At \(j=10\),
   \[
   D_{10}=2^{50508}-3^{31867}
   \]
   is odd and greater than one, hence is not a power of two. The exact integer
   comparison gives
   \(\lfloor\log_2|D_{10}|\rfloor=50490\), so the table's integer
   \(50{,}490\) cannot equal the logarithm its header asserts. Inserting floor
   operators removes the finding and makes the planted repair leg nonzero.

### (e) Dependency check

The sanctioned live-parent read at verdict filing showed L328 and L372 at
tier 1, L375 at tier 2, and L337 and L618 at tier 0, with no stale marker on
any of those rows.

#### `j8_frame_rule.md`

The page explicitly consumes L618(i)'s transfer determinant and names
L618(iii); L618 remains tier 0. On the strict proof-prose reading, part (e)
therefore **fails**, even though the page declares that candidate standing
honestly and makes no silent promotion. L372/Theorem CG stands at tier 1 and
L375(i) at tier 2. No L328 consequence is consumed. Under the pending reading,
an accepted L618 core identity would remove the external dependency failure.
Independently of that pending row, this lot directly reconstructed the one
finite transfer identity, continuant, valuation data, and conductor gcd, so
the mathematical \(j=8\) instance survived without assuming a universal
tier-0 statement.

#### `horizon_frame_rule.md`

The same strict reading **fails** on L618(i)/(iii), which are used for the
transfer and continuant recurrence at tier 0. L337 is named at tier 0 in the
standing paragraph but supplies no proof inference not already attributed to
L618; under the foundation's stipulated reading it is prior-occurrence
lineage, not an additional load-bearing premise. L372/Theorem CG and L375(i)
stand at adequate tiers. L328 is not consumed. The cross-reference to
`j8_frame_rule.md` supplies notation and trade conventions only; those
definitions were checked to be well-defined and independently reconstructed,
so it is not batch-internal mathematical support and does not promote the
refuted page.

Under a pending L618 acceptance, the cited external dependencies would clear.
Under the current ledger they do not. The independent finite route directly
verified all four continuants, transfer determinants, gcds, and valuation
instances, so theorem H's finite mathematics survived under that replacement
route. Neither replacement route constitutes a re-audit of L618's universal
identity or its size-law addendum. The two page verdicts remain
`refuted-as-stated` on their exact source witnesses regardless of the later
dependency grade.

## Lot 4 — DE dossier

**NOT YET AUDITED — no verdict.**

### `delta_adjacent_window.md`

#### (a) Restatement

NOT YET AUDITED.

#### (b) Audit-checklist verdicts

NOT YET AUDITED.

#### (c) Weakest steps re-derived

NOT YET AUDITED.

#### (d) Strongest attack

NOT YET AUDITED.

#### (e) Dependency check

NOT YET AUDITED.

### `fixed_horizon_selector.md`

#### (a) Restatement

NOT YET AUDITED.

#### (b) Audit-checklist verdicts

NOT YET AUDITED.

#### (c) Weakest steps re-derived

NOT YET AUDITED.

#### (d) Strongest attack

NOT YET AUDITED.

#### (e) Dependency check

NOT YET AUDITED.

### `h4_level_free.md`

#### (a) Restatement

NOT YET AUDITED.

#### (b) Audit-checklist verdicts

NOT YET AUDITED.

#### (c) Weakest steps re-derived

NOT YET AUDITED.

#### (d) Strongest attack

NOT YET AUDITED.

#### (e) Dependency check

NOT YET AUDITED.

### `selector_l328_obstruction.md`

#### (a) Restatement

NOT YET AUDITED.

#### (b) Audit-checklist verdicts

NOT YET AUDITED.

#### (c) Weakest steps re-derived

NOT YET AUDITED.

#### (d) Strongest attack

NOT YET AUDITED.

#### (e) Dependency check

NOT YET AUDITED.

### `renewal_reach.md`

#### (a) Restatement

NOT YET AUDITED.

#### (b) Audit-checklist verdicts

NOT YET AUDITED.

#### (c) Weakest steps re-derived

NOT YET AUDITED.

#### (d) Strongest attack

NOT YET AUDITED.

#### (e) Dependency check

NOT YET AUDITED.

## Lot 5 — adjacent-cluster transport

**NOT YET AUDITED — no verdict.**

### (a) Restatement

NOT YET AUDITED.

### (b) Audit-checklist verdicts

NOT YET AUDITED.

### (c) Weakest steps re-derived

NOT YET AUDITED.

### (d) Strongest attack

NOT YET AUDITED.

### (e) Dependency check

NOT YET AUDITED.

## Lot 6 — L618 size-law addendum

**NOT YET AUDITED — no verdict.**

### (a) Restatement

NOT YET AUDITED.

### (b) Audit-checklist verdicts

NOT YET AUDITED.

### (c) Weakest steps re-derived

NOT YET AUDITED.

### (d) Strongest attack

NOT YET AUDITED.

### (e) Dependency check

NOT YET AUDITED.
