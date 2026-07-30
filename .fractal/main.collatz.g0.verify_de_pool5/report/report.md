# G0 depth-existence pooled verification report

**Vehicle:** `main.collatz.g0.verify_de_pool5` (isolated verify steward)  
**Commissioning branch:** `main.collatz.g0`  
**Frozen commit:** `89b835b86671272d3df6294079cd1d5f69274f8f`  
**Batch state:** pre-adjudication; one of six lots audited. No tier or door-bar
motion is asserted here.

The frozen artifact was extracted with:

```sh
mkdir -p .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
git archive 89b835b86671272d3df6294079cd1d5f69274f8f |
  tar -x -C .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The lot-1 read set, always under that extracted root, was:

- `wiki/nodes/verify.md`;
- `math/lemmas.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s1_size_lemma_check.py`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s2_exact_check.py`;
- `math/g0_cycles/L618_depth_m_collapse_identity/_index.md`;
- `math/g0_cycles/L618_depth_m_collapse_identity/_proof.md`.

The sole live-parent read was
`git show main.collatz.g0:math/lemmas.md`, for part (e). No live working tree
or other branch content was read.

## Independence

- **Committed-clean/no-merge check.** Before mission work,
  `git status --porcelain=v1` printed only
  `?? .fractal/main.collatz.g0.verify_de_pool5/`, the verifier's own seed
  directory. `git rev-parse -q --verify MERGE_HEAD` found no `MERGE_HEAD`;
  `git log --merges main.collatz.g0..HEAD` printed nothing. The same facts
  were re-read at verdict filing.
- **Invariant base.** `git merge-base HEAD main.collatz.g0` printed
  `89b835b86671272d3df6294079cd1d5f69274f8f` both before the audit and at
  verdict filing.
- **Pin.** `git cat-file -t
  89b835b86671272d3df6294079cd1d5f69274f8f` printed `commit`.
- **Committed-byte intake.** `git archive` extracted the pin. The check
  `git show <pin>:math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md
  | diff - <extracted-page>` printed nothing.
- **Subscriptions.** The first-plan check found two automatic subscriptions,
  `main.collatz.g0/public` and `main.collatz.g0/outbox`. Neither feed had been
  read. Both were removed; `fractal radio subs --json` then printed `[]` and
  still printed `[]` at verdict filing. This was caught-and-fixed auto-wiring,
  not consumed-message contamination. No subscription was added.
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
- **L618 consumption.** The verifier used only the recurrence explicitly
  defined again on the lot page and independently proved its matching
  expansion. It did not consume L618's transfer identity, gcd law, or size-law
  addendum. The external identification of this recurrence as the transfer
  cofactor remains candidate-dependent, as part (e) records.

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

## Lot 3 — frame-rule pair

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
