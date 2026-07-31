# G0 depth-existence pooled verification report

**Vehicle:** `main.collatz.g0.verify_de_pool5` (isolated verify steward)  
**Commissioning branch:** `main.collatz.g0`  
**Frozen commit:** `89b835b86671272d3df6294079cd1d5f69274f8f`  
**Batch state:** pre-adjudication; all six lots audited. No tier or door-bar
motion is asserted here.

The frozen artifact was extracted with:

```sh
mkdir -p .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
git archive 89b835b86671272d3df6294079cd1d5f69274f8f |
  tar -x -C .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The frozen read set through lot 6, always under that extracted root, was:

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
  (consulted in lot 3 to trace checker-count attribution and in lot 4 to audit
  the commissioned NEW-4 residue consequence);
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/delta_adjacent_window.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/fixed_horizon_selector.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_l328_obstruction.md`;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/renewal_reach.md`;
- the lot-4 target drivers `adjacent_selector_check.py`,
  `de_b_certificate.py`, `delta_bound_check.py`,
  `fixed_horizon_selector_check.py`, `h4_level_free_check.py`,
  `renewal_reach.py`, `residue_shape.py`, `s2_exact_check.py`, and
  `two_step_selector_check.py`; and
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/`
  as the frozen code tree used by the named drivers, including their imported
  `util/` modules;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/_index.md`;
- that lead's complete `evidence/` directory, including
  `new_adjacent_cluster.py`, `new_cluster_envelope.py`, and both frozen logs;
- `math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/mixed_rung.md`,
  read because the lead expressly delegates its proof to sections 2--3; and
- `math/g0_cycles/L372_area1_shell/_proof.md`, at the named (S), (V), and
  Cond+ carrier sites consumed by lot 5;
- `math/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum.md`; and
- the complete frozen
  `math/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/`
  directory: `_index.md`, `probe.py`, `pairs.tsv`, `result.json`, and
  `SHA256SUMS.txt`.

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
  nothing. At iteration 55.4 extraction, status listed only the expected
  node-local PREPARE memory edit and 55.4 plan; `MERGE_HEAD` was absent and no
  merge commit had appeared. The lot-4 final gate listed only the node-local
  record, report, memory, plan, and `harness/lot4/` paths; its path assertion
  printed `ALL_CHANGED_PATHS_NODE_LOCAL`, `NO_MERGE_HEAD`, and
  `NO_NEW_MERGE_COMMITS`. At iteration 55.5 PREPARE the worktree was clean.
  Lot-5 extraction then listed only the expected node-local PREPARE memory edit
  and 55.5 plan; `MERGE_HEAD` was absent and
  `git log --merges main.collatz.g0..HEAD` again printed nothing. Iteration
  55.6 PREPARE began from a clean worktree; lot-6 extraction then listed only
  the expected node-local PREPARE memory edit, plan, and new harness. No
  `MERGE_HEAD` or new merge commit appeared.
- **Invariant base.** `git merge-base HEAD main.collatz.g0` printed
  `89b835b86671272d3df6294079cd1d5f69274f8f` both before the audit and at
  each verdict filing, including the lot-6 PREPARE and extraction checks.
- **Pin.** `git cat-file -t
  89b835b86671272d3df6294079cd1d5f69274f8f` printed `commit`.
- **Committed-byte intake.** `git archive` extracted the pin. The check
  `git show <pin>:math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma.md
  | diff - <extracted-page>` printed nothing. Lot 3 repeated the comparison
  for both frame-rule pages and both target checkers; all four printed
  `BYTES_MATCH`, with SHA-256 values preserved in
  `tmp/execute/isolation_and_extraction.txt`. Lot 4 recreated the extraction
  and recorded the line count and SHA-256 digest of each of its five pages and
  `de_b_certificate.py` in that same transcript. The final gate independently
  compared each extraction digest with `git show <pin>:<path>` and printed six
  `BYTES_MATCH` rows. Lot 5 made a fresh whole-commit extraction under
  `tmp/frozen/lot5/`; its transcript records the complete six-file lead
  inventory, exact line counts, and SHA-256 digests. Lot 6 freshly extracted
  the complete L618 claim subtree. A corrected blob-fidelity loop printed
  `BYTE_MATCH` for the addendum and all five `size_law_135` files; its first
  attempt is also recorded because a zsh variable shadowed `PATH` before any
  comparison was made.
- **Subscriptions.** The first-plan check found two automatic subscriptions,
  `main.collatz.g0/public` and `main.collatz.g0/outbox`. Neither feed had been
  read. Both were removed; `fractal radio subs --json` then printed `[]` and
  the mandatory first PLAN for iteration 55.2 began with that table already
  empty. It still printed `[]` at the lot-2 verdict filing. This was
  caught-and-fixed auto-wiring in iteration 55.1, not consumed-message
  contamination. At iteration 55.3 PREPARE, extraction, and lot-3 filing it
  again printed `[]`. At the first 55.4 PLAN and lot-4 extraction it again
  printed `[]`; the final lot-4 gate did too. It printed `[]` again at 55.5
  PREPARE and lot-5 extraction. The mandatory 55.6 first-PLAN and lot-6
  extraction checks again printed `[]`. No subscription was added.
- **Inbox.** Passive listings printed `0 unread (0 total)` and `[]`. There
  were no arrival UUIDs, including at the final 55.4 gate and at lot-5
  extraction. Iteration 55.6 again printed `0 unread (0 total)`, so there are
  no lot-6 arrival UUIDs to record. The inbox remained sealed.
- **Single-mind fence.** Lots 1--3 neither read nor consumed NEW-1/NEW-3/NEW-4.
  Lot 4 necessarily read those commissioned target surfaces and attacked them
  first, but no leg consumed any of them as support. The NEW-4 consequence was
  instead refuted by an exact periodic matrix witness, and NEW-3's unqualified
  generalization was rejected at its first unsupported quantifier. Lot 5's
  target, evidence, and independent legs contain no reference to NEW-1,
  NEW-3, NEW-4, `renewal_reach`, the obstruction generalization, or the
  residue-shape/1-heavy-run material. Lot 6 likewise uses only the L618
  addendum, elementary continued-fraction facts, and its own frozen evidence;
  it neither reads nor consumes any single-mind lot-4 material.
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
  mutations. For lot 4, the author programs use atanh CF brackets, their own
  W/G scans, standard-word recursion, the two-term continuant recurrence, and
  checker-local threshold loops. The verifier instead used positive Mercator
  series for \(\ln 2\) and \(\ln(3/2)\), exact common-endpoint CF digits,
  bidirectional shifted-integer comparisons, mechanical floor heights, direct
  path-matching enumeration, closed geometric-series forms, and tridiagonal
  determinants expanded by permutations. The mathematical legs import no
  target checker. Two separate behavioral legs intentionally invoke or inspect
  the frozen sources to test their claimed evidence surfaces. For lot 5, the
  author programs use scalar CF recurrence, recursive word concatenation, a
  hard-coded coefficient expression, and Horner `rho`. The verifier instead
  formed convergents by \(2\times2\) matrix products, generated phased upper
  mechanical words, obtained the table from direct full-carry differences,
  and evaluated finite sites by changed-monomial modular sums and exact power
  comparisons. The mathematical leg imports no target source. Separate
  behavioral legs intentionally mutate or inspect the frozen programs to test
  exit and coverage claims. For lot 6, the frozen program starts from a
  hard-coded digit list, builds convergents and \(K\) by scalar recurrences,
  and evaluates \(H_n\) by quotient. The verifier instead enclosed
  \(\log_2 3\) by rational atanh series with proved tails, extracted the common
  interval-Euclid prefix, formed convergents by matrix products, formed
  moderate \(H_n\) by a binary geometric-polynomial identity, and formed
  \(K\) by transfer-matrix action. Integers and rational intervals alone
  decide that leg. `evidence_attack.py` intentionally executes or mutates the
  frozen source only for separate coverage, exit-policy, and receipt attacks.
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
  page-level appeals to tier-0 L618/L337 remain load-bearing. In lot 4,
  `h4_level_free.md` and `fixed_horizon_selector.md` consume L618 at candidate
  standing, and `delta_adjacent_window.md` names L618 only in its explanatory
  sign-site paragraph. The independent H4 leg directly enumerates finite
  matchings but does not re-audit L618's universal identity; every such
  consumption is flagged in the corresponding part (e). Lot 5 does not cite
  or consume L618. Lot 6 audits only the addendum's size law. Its independent
  finite leg consumes the recurrence and coefficient definitions restated on
  the addendum and reconstructs their 135 instances; the prose derivation
  separately proves the matching expansion from that recurrence. It does not
  re-audit L618(i)'s transfer determinant, L618(iii)'s gcd law, or any other
  core-identity clause. The target page's own express appeal to tier-0
  L618(ii) is nevertheless load-bearing under the strict part-(e) reading and
  is flagged there rather than silently promoted.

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

The five required page dispositions, in dossier order, are:

- `delta_adjacent_window.md`: **refutation-failed** for its explicitly
  conditional theorem;
- `fixed_horizon_selector.md`: **refutation-failed** for its explicitly
  conditional theorem;
- `h4_level_free.md`: **refuted-as-stated** on an exact checker-description
  mismatch;
- `selector_l328_obstruction.md`: **refuted-as-stated** on its unqualified
  finite-prefix quantifier and certified-cap behavior; and
- `renewal_reach.md`: **refuted-as-stated** on its certified-cap behavior.

Separately, the shared `de_b_certificate.py` evidence carrier is
**refuted-as-stated** as a certificate driver: erasing all 110 central
certificates leaves its zero exit unchanged, and cap-truncating its CF
certificate to 12 digits silently shrinks the claimed 110-level sweep to two
levels. These carrier findings do not manufacture a counterexample to the clean
finite data: the disjoint reproduction found all 110 levels and all 68
Cond\(_3\)-failing levels exactly.

### `delta_adjacent_window.md`

#### (a) Restatement

**Verdict: refutation-failed.**

Condition on the candidate adjacent-depth Corollary D, but use only L328's
denominator interface and the page's self-contained S2 proof. For every
\(j\ge28\), with \(r=j-2\) and
\(d=p_{j-1}-p_{j-2}\), the page claims
\[
\Delta(r,j)>
f(d)=\frac d2-\frac{2516227}{1000}\log_2d
       -\frac{203863}{100}>20000.
\]
It then constructs
\[
x=\frac{b/2+5-\alpha-\Delta}{\alpha},\quad
A=\max(2,\lceil x\rceil),\qquad
u=\frac{b/2+\Delta-2}{\alpha},\quad C=\lceil u\rceil-2
\]
and proves \(2\le A<C\le q_j-3\), both exact raw \(F_0,F_3\)
base inequalities, and \(C-A>9996\). Thus DE(a), and only DE(a), closes
conditionally with \(j_0=28,c_{\rm sel}=20000,w_{\min}=9996\).

#### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present. The all-\(j\ge28\) claim is a conditional symbolic inequality, not an extrapolation from sampled digits. |
| Induction presupposes termination | Not present. Fibonacci domination has an explicit base and strictly increasing integer index. |
| Probabilistic/averaging heuristic as proof | Not present. Every bound is deterministic. |
| Circular use of a Collatz-equivalent statement | Not present. The result is expressly only an Archimedean size leg. |
| Exceptional sets dropped from density arguments | Not applicable; no density argument occurs. |
| 2-adic conjugacy misuse | Not applicable. The page does not infer an integer orbit from a 2-adic model. |
| Finite verification presented as universal proof | Not present. The checker verifies constants; the universal implication is proved algebraically. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Not present. |
| Infinite-family uniformity from finite instances | Not present. \(j_0\) comes from monotonicity and Fibonacci growth, with constants independent of \(j\). |
| Consequence sentences | Survived. The page fences DE(a) from Theorem DE, W/G, H4, and coprimality. Its exact \(+3\) endpoint corrects rather than consumes the obsolete \(+2\) prose. |
| Sequence quantifier inventory | Passed. The inventory is the convergent ladder, \(j\ge28\), \(r=j-2\). |
| Reproducibility notes | Passed. Both cited frozen drivers reran; the delta controls and S2 strengthening controls returned nonzero. |
| Verdict words | This report spells `refutation-failed` in full. |
| Certified brackets fail loudly | Passed on the cited S2 driver: every directed comparison is `lt`, `gt`, or `undecided`, and `undecided` makes its clean run nonzero. |
| Decorative harness | Not present. Targets \(21000\) and obsolete \(+2\) each make the independent leg fail. |

The neighbouring evidence-tests-its-own-clauses discipline also passed for
this page: `delta_bound_check.py` gates each constant it advertises and its two
controls reach those gates. No orbit-ensemble statistic occurs.

#### (c) Weakest steps re-derived

**1. Race constants.** With \(\gamma=133/10\), two L328 steps give
\[
L<1+(2+\gamma)\log_2 360+
  \bigl(\gamma(1+\gamma)-1\bigr)\log_2q_{j-1}.
\]
The coefficient is \(18919/100\). If \(a_{j-1}\ge2\), then
\(q_{j-1}\le2d\); if \(a_{j-1}=1\), then \(d=p_{j-3}\) and
\[
p_{j-2}<2q_{j-2}<720q_{j-3}^{\gamma}\le720d^\gamma,
\quad q_{j-1}<721d^\gamma.
\]
Using \(360<2^9\) and \(721<2^{10}\) therefore gives
\[
L<\frac{10153}{5}
  +\frac{2516227}{1000}\log_2d.
\]
Subtracting \(\varepsilon_{j-2}<8\) and \(3/100\) produces exactly
\(203863/100\).

**2. Endpoint and monotonicity.** Since
\(d\ge p_{j-3}\ge F_{j-1}\), \(j\ge28\) gives
\(d\ge F_{27}=196418>2^{17}\). From \(\ln 2>1/2\),
\[
f'(d)>\frac12-\frac{2(2516227/1000)}d>0
\]
because \(4(2516227/1000)<2^{17}\). Hence
\[
f(d)>f(2^{17})
=\frac{20721511}{1000}>20000.
\]
All equalities and strict comparisons reproduced with `Fraction`.

**3. Exact S2 and seam endpoints.** Instead of the page's displayed decimal,
\(2/3<\ln 2<3/4\) and \(3^5<2^8\) give
\[
\log_2(\ln 2)+\frac15
<\log_2\frac34+\frac15
=\alpha-\frac95<-\frac15<-\frac3{100},
\]
\[
\log_2(\ln 2)-\frac15
>\log_2\frac23-\frac15
=\frac45-\alpha>-\frac45>-\frac{103}{100}.
\]
For \(F_0\), the normalized inequality is exactly
\(K2^{b-E_A+1}<|D_j|/4\), hence the three-bit edge in the definition
of \(A\). The witness \(K=1,b=10,E_A=8,D=17\) gives \(16<17\) under
obsolete \(+2\) but \(32\not<17\) under the exact normalization. For
\(F_3\), \(C+1<u\) gives the other strict edge. Finally
\(|\theta_j|\le1/5\) and \(\alpha<8/5\) imply
\(u<q_j-9/8\), hence \(C\le q_j-3\); the two cases \(x\ge1,x<1\)
give widths \(>19993\) and \(>9996\), respectively.

#### (d) Strongest attack

The attack removed both imported numerical routes: it certified the CF head by
positive Mercator series, replaced the decimal S2 line by rational
inequalities, and recomputed every constant and endpoint. It then strengthened
the endpoint target to \(21000\), which fails at the exact witness
\(20721511/1000\), and deliberately treated obsolete \(+2\) as exact, which
fails at \(32\ge17\). No flaw in the stated conditional implication remained.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/delta_exact.py
```

Both controls are exercised by `harness/lot4/run_all.py`; the preserved
transcript records nonzero returns.

#### (e) Dependency check

The sanctioned parent-ledger read reports L328 at tier 1, L372 at tier 1,
L375 at tier 2, and L337/L618 at tier 0.

L328 is used only through
\(q_{k+1}<360q_k^{133/10}\), exactly its permitted interface. Corollary D/S1
is a batch-internal tier-0 candidate; lot 1's page was
`refuted-as-stated`, although its mathematical inequalities survived. The page
does not silently promote that input: its title block, statement, and
conditionality section all make the assumption explicit. Thus the implication
was what this page's `refutation-failed` verdict audited; it is not available as
an unconditional tier-1 consequence. Under the contract's strict
proof-prose/promotion reading, part (e) **fails** until an accepted S1/Corollary
D carrier exists. Under the pending reading, that dependency would clear if
the surviving fragment is adopted and reverified first.

L618(i) occurs only in the explanatory sign-site paragraph and supplies no
inference in the DE(a) inequality. L337, L372, and L375 are not load-bearing.
No premise is silently upgraded.

### `fixed_horizon_selector.md`

#### (a) Restatement

**Verdict: refutation-failed.**

The page proves three conditional selector implications. At \(m=2\), a
renewal digit \(a_{j-1}\ge3\) and \(j\ge28\) gives W/G; if
\(a_j\in\{1,2,3\}\), the determinant-power gcd is one and the full repaired
selector follows. At \(m=3\), \(j\ge36\) and tail
\((a_{j-1},a_j)\in\{1,2\}^2\) similarly close the full conditional selector.
For each fixed \(m\ge2\), define
\[
S_t=\frac{\gamma^t-1}{\gamma-1},\quad
T_m=\gamma^{m-1}+\gamma^m-1,\quad B_m=\gamma T_m,
\]
\[
C_m=1+4(m-2)+9(S_{m-1}+S_m)+12T_m.
\]
The least \(k_m,J_m\) satisfying the two displayed endpoint and Fibonacci
conditions exist and obey \(k_m\le4m+10,J_m\le7m+15\). A renewal digit at
\(r+1=j-m+1\) then gives W/G and the repaired valuation conclusion; the full
selector additionally requires
\(\gcd(2^d-1,3^d-1)=1\) at the tail continuant \(d\).

#### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present. Each result is a digit-pattern implication; infinite occurrence is expressly disclaimed. |
| Induction presupposes termination | Not present. The Fibonacci induction has base \(m=2\) and increments \(m\) by one. |
| Probabilistic/averaging heuristic as proof | Not present. |
| Circular use of a Collatz-equivalent statement | Not present in the conditional arithmetic. The full selector conclusion remains an explicit imported hypothesis. |
| Exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse | Not applicable. |
| Finite verification presented as universal proof | Not present. The \(m\le200\) sweep corroborates a symbolic envelope proof; it is not cited for all \(m\). |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Not present. |
| Infinite-family uniformity from finite instances | Survived. The page proves \(B_m,C_m\) bounds, an endpoint inequality, and a Fibonacci induction for every \(m\ge2\). |
| Consequence sentences | Survived. “No fixed length” is fenced from any bound on actual run length, and the tail-gcd condition is explicitly nonautomatic. |
| Sequence quantifier inventory | Passed. Quantifiers specify \(m,j\), the renewal location, tail digits, and the extra gcd inventory. |
| Reproducibility notes | Passed. All three cited checkers reran and all six author controls returned nonzero. |
| Verdict words | This report spells `refutation-failed` in full. |
| Certified brackets fail loudly | Not applicable to the symbolic constants. The two actual-prefix rows are corroborative and the verifier regenerated their digits independently. |
| Decorative harness | Not present. Undercutting \(k_3\) to 21 and demanding 62/62 tail gcds both fail. |

The 41/62 census was checked under the evidence-tests-its-own-clauses rule.
No ensemble statistic occurs.

#### (c) Weakest steps re-derived

**1. Adjacent and two-step endpoints.** At \(m=2\),
\[
(T_2,B_2,C_2)=
\left(\frac{18919}{100},\frac{2516227}{1000},
      \frac{120449}{50}\right),
\]
so the exact monotone endpoint is
\[
F_{27}-21-4C_2-4(18)B_2=\frac{699092}{125}>0.
\]
At \(m=3\),
\[
(T_3,B_3,C_3)=
\left(\frac{2528527}{1000},\frac{336294091}{10000},
      \frac{16098367}{500}\right),
\]
and
\[
2^{22}-21-4C_3-4(22)B_3
=\frac{1382635079}{1250}>0.
\]
These are exactly the C5/C6 specializations, not nearby rounded values.

**2. Uniform envelopes.** From \(\gamma<14\) and \(\gamma-1>12\),
\[
B_m<210\,14^{m-1},\qquad C_m<4m+192\,14^{m-1}.
\]
At \(k=4m+10\), both defining strict inequalities reduce to the displayed
integer endpoint. The exponential term's relative ratio is
\[
\frac78\,\frac{3360m+12528}{3360m+9168}<1\quad(m\ge5),
\]
after direct bases \(m=2,3,4,5\). Also
\[
F_{n+6}=8F_{n+1}+5F_n\ge17F_n
\]
for the relevant \(n\), and \(F_{28}=317811>2^{18}\), so
\[
F_{6m+16}>2^{4m+10}.
\]
Taking \(j=7m+15\) proves both Fibonacci conditions and hence
\(J_m\le7m+15\). The independent exact sweep found no failure for
\(2\le m\le200\).

**3. Conductor gcd interface.** The slope determinant is
\(a_j\in\{1,2,3\}\) in the adjacent case and
\(a_{j-1}a_j+1\in\{2,3,5\}\) in the two-step case. Directly,
\[
\gcd(2^d-1,3^d-1)=1
\]
at each of those values. For general fixed tails, the verifier computed the
continuant as a tridiagonal determinant, not by the target recurrence:
exactly 41 of the 62 words of lengths at most five pass. The advertised
failure witnesses reproduce as
\((1,2,1)\mapsto(d,g)=(4,5)\),
\((2,2,2)\mapsto(12,455)\), and
\((1,2,1,2)\mapsto(11,23)\).

#### (d) Strongest attack

The attack targeted the two places an overclaim would hide: the all-\(m\)
envelope and the tail gcd. It recomputed \(S_t\) by its closed form, found the
least \(k_m,J_m\) in fixed bounded ranges, tested the analytic candidate
\((4m+10,7m+15)\) through \(m=200\), and rebuilt all 62 continuants by
determinants. The non-coprime 21 tails did not refute the page because it names
them as failures of a sufficient condition. The undercut-\(k_3\) and
all-tails-coprime controls both returned nonzero. No unacknowledged
mathematical failure was found.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/fixed_exact.py
```

#### (e) Dependency check

L328 stands at tier 1 and is used only through its exact denominator
interface. The page openly assumes the candidate S1/S2, selector, L618, and H4
packages. There is no silent promotion: the standing paragraph, each theorem
label, and the inheritance paragraph say `candidate` or `assume`.

Under the strict promotion reading, part (e) **fails**: L618 remains tier 0,
the selector pages in lot 2 were `refuted-as-stated`, and the H4 carrier below
is `refuted-as-stated`. Under a pending reading in which repaired versions of
those inputs are accepted first, the page's conditional implication is the
content that survived here. The cross-power gcd step itself was independently
derived and needs no L337 theorem; L337 is not load-bearing. L372/L375 are
contextual and no stronger L328 consequence appears.

### `h4_level_free.md`

#### (a) Restatement

**Verdict: refuted-as-stated.**

Assume W1 at \(r\ge3,j\ge r+2\). If \(m=j-r\ge3\), or if
\(m=2,a_j\ge2\), the page claims TieOK for every \(A\ge2\): the two
defect blocks have exact valuations \(p_r,2p_r\), while the last term has
higher valuation. The remaining pattern \(m=2,a_j=1\) genuinely makes printed
H4 false once \(3A\le q_j-2\), but the desired selector nonvanishing still
holds because \(E_\tau<b\) makes the \(u_1=b\) branch vacuous and every
\(u_1=u_2\) tie is letter-invalid. Thus H4 is to be deleted, not asserted in
that slice.

The mathematics survived. The page falls because its exact-check paragraph
attributes finite rows to a checker that does not carry them.

#### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present in the symbolic case split; all \(m\) are covered by the automatic and low-slice branches. |
| Induction presupposes termination | Not present. Standard-word prefix facts use finite recursion. |
| Probabilistic/averaging heuristic as proof | Not present. |
| Circular use of a Collatz-equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable. The exceptional pattern is stated and repaired. |
| 2-adic conjugacy misuse | Not present. The proof is an exact finite valuation calculation. |
| Finite verification presented as universal proof | Not present mathematically; the finite rows are presented as confirmation, not the universal proof. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Not present. |
| Infinite-family uniformity from finite instances | Not present; the uniformity comes from the word shapes and congruence. |
| Consequence sentences | Survived. The page never says H4 holds in the low slice; it says exactly the opposite and repairs only nonvanishing. |
| Sequence quantifier inventory | Passed. \(r,j,m,A\), W1, and the two cases are explicit. |
| Reproducibility notes | **Refuted.** The page's six valuation pairs and literal 498/1200 census are absent from the cited checker. |
| Verdict words | This report spells `refuted-as-stated` in full. |
| Certified brackets fail loudly | Not applicable to the frozen H4 driver; its arithmetic is integer/modular. |
| Decorative harness | Not present. Wrong sign changes \(2p_r\) to \(p_r+1\), false uniformity fails at \((13,15)\), and admitting invalid ties produces 498 hits. |

The checker does gate its own four valuation rows and synthetic 40-tie census;
the failure is the page's attribution of different rows to it.

#### (c) Weakest steps re-derived

**1. Congruence.** Modulo \(2^{p_{r+1}}\), every
\(B_n=2^{a_np_{n-1}}\) vanishes for \(n\ge r+2\), and every \(t>0\)
term of \(A_n\) vanishes. The surviving term is
\[
A_n\equiv3^{(a_n-1)q_{n-1}+q_{n-2}}
=3^{q_n-q_{n-1}}.
\]
Starting from \(K_{r,r+1}=1\), the product telescopes:
\[
K_{r,j}\equiv3^{q_j-q_{r+1}}\pmod {2^{p_{r+1}}}.
\]
The verifier reconstructed \(K\) by enumerating path matchings modulo the
full modulus and confirmed this at all six page-listed pairs.

**2. Shapes and valuations.** The mechanical height formula gives unique
solutions
\[
(s,d)=(q_{r+1}+q_r-1,(-1)^{r+1})
\]
at height \(b\), and
\[
(t,d)=(q_{r+1}+2q_r-1,(-1)^{r+1})
\]
at height \(b+p_r\) in the automatic cases. Writing
\[
X=\sigma\!\left(K-3^{q_j-q_{r+1}}
2^{p_r}3^{Q_1}\right)
\]
shows \(v_2(X)=p_r\). Adding the second block cancels the two
\(2^{p_r}3^{Q_1}\) terms because \(q_r+Q_2=Q_1\), leaving valuation
\(2p_r\); W1 gives \(p_{r+1}>2p_r\), so no hidden higher-modulus term changes
it. Exact values were \(84,168\) at \(r=6\) and \(1054,2108\) at \(r=8\).
All six exact last-term floors exceeded \(2p_r\).

**3. Low slice.** At the live exception \((r,j)=(13,15)\), exact integer
comparison gives minimal \(A=190555\),
\[
3A=571665\le q_{15}-2=10781272,\qquad
E_\tau-1-b=-p_{13}=-301994,
\]
with W and G both true. Thus H4 is false there. Independently constructing the
first 1,200 mechanical seams of level 9 gives exactly 498 formal
\(u_1=u_2\) ties. Each is adjacent with signs \((+1,-1)\) and subtracts two
from a middle letter 1, so all 498 are letter-invalid. Also
\(E_\tau=16785920<b=17087913\), making \(u_1=b\) vacuous.

#### (d) Strongest attack

The mathematical attack used neither the target K recurrence nor standard
words. It generated heights mechanically from a Mercator-certified interval,
enumerated matchings modulo powers of two, checked all six page-listed
valuation/shape rows, materialized the exact \((13,15)\) threshold, and
enumerated the literal 1,200-seam census. Every mathematical statement
survived.

The source-fidelity attack succeeded. At
`h4_level_free.md:83-91`, the page says the checker confirms valuations at
\((6,8),(6,9),(8,10),(8,11),(8,12),(8,13)\) and 498 ties in 1,200 seams.
The frozen `h4_level_free_check.py` instead defines valuation pairs
\((6,8),(8,11),(8,12),(13,16)\) and emits a 51-seam synthetic census with
40 formal ties. It contains neither `498` nor `1200`. A planted source repair
replaces the page's false attribution by that actual four-pair and 40-of-51
scope; the finding then disappears and the leg returns nonzero.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/h4_exact.py
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/source_fidelity.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

#### (e) Dependency check

The page explicitly consumes L618's continuant recurrence and S1/S2 at
tier-0 candidate standing. No silent promotion occurs, but under the strict
ledger rule part (e) **fails** because L618 remains tier 0 and lot 1's carrier
was `refuted-as-stated`. The finite verifier replacement proves the six named
instances directly; it is not a proof of L618's universal identity and cannot
repair the page's all-\(r,j\) import.

The selector theorem is used for notation and for identifying the exact
nonvanishing obligation; its conclusion is not assumed to prove the valuation
lemmas. L328 is not consumed. L337 is not load-bearing. Under a pending
accepted L618/S1 reading, the mathematical H4 deletion would survive, but the
exact reproducibility-note refutation remains.

### `selector_l328_obstruction.md`

#### (a) Restatement

**Verdict: refuted-as-stated.**

The precise construction starts with a finite CF prefix of \(\log_2 3\) whose
digits are at most 358 and appends the periodic tail
\(\overline2\). The resulting \(\beta_n\) has bounded partial quotients and
therefore satisfies a stronger irrationality inequality than L328. Every
tail depth fails W1; the finitely many prefix depths eventually all fail W2
because their left sides are fixed while the right sides grow; and
Cond\(_3\)'s first disjunct fails throughout the 2-tail. Hence, for each such
prefix, L328 plus that finite data cannot force an eventually available
W-depth. The ten-digit example first dies at \(j^*(10)=950\).

That qualified construction is correct. The page's leading theorem,
however, removes the `digits <= 358` qualifier and asserts the meta-obstruction
for *every* finite prefix. No argument on the page bridges that quantifier.

#### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | **Refuted.** The unqualified “finite prefix” theorem is followed by a proof only for prefixes with every digit at most 358. |
| Induction presupposes termination | Not present. |
| Probabilistic/averaging heuristic as proof | Not present. |
| Circular use of a Collatz-equivalent statement | Not present; the target is an inference limitation, not Collatz itself. |
| Exceptional sets dropped from density arguments | Not a density argument, but the analogous exceptional-prefix class is dropped in the headline quantifier and is the refutation. |
| 2-adic conjugacy misuse | Not applicable. |
| Finite verification presented as universal proof | The table is finite and the qualified 2-tail proof is symbolic. It cannot support the broader every-prefix sentence. |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | **Refuted at scope.** The \(\beta_n\) model argument is valid only after proving that the model satisfies the stated input theory; the supplied domination proves that only under \(A+2\le360\). |
| Infinite-family uniformity from finite instances | **Refuted.** Rows \(n=10,\ldots,120\) do not establish the missing all-\(n\) qualifier. |
| Consequence sentences | The qualified conclusion survives. The unqualified “any finite prefix” and “missing input exactly” sentences do not follow from it. |
| Sequence quantifier inventory | **Refuted.** The leading inventory omits the digit bound carried by the construction. |
| Reproducibility notes | The clean 120-digit rows and \(j^*=950\) reproduced, but the cited driver's cap behavior is refuted below. |
| Verdict words | This report spells `refuted-as-stated` in full. |
| Certified brackets fail loudly | **Refuted.** `certified_cf(120)` may return a shorter common prefix and the driver has no 120-digit gate. |
| Decorative harness | Not present. \(j^*=949\), the added prefix qualifier, and a 120-digit length-gate repair all flip their legs. |

The obstruction-specific fields in the frozen driver are gated and survived.
The separate missing central DE(b) gate is a lot-level carrier finding, not a
counterexample to the 2-tail construction.

#### (c) Weakest steps re-derived

**1. Cylinder and irrationality bound.** Positive Mercator bounds for
\(\ln2\) and \(\ln(3/2)\) independently certify the first 120 CF digits and
in particular the ten-digit cylinder
\([1;1,1,2,2,3,1,5,2,23]\). If all partial quotients of
\(\beta_n\) are at most \(A\), the standard convergent bound gives, for every
rational \(p/q\),
\[
\left|\beta_n-\frac pq\right|>
\frac1{(A+2)q^2}.
\]
When \(A+2\le360\) and \(q\ge1\), this is at least
\[
\frac1{360q^{143/10}}.
\]
The corresponding denominator inequality is also weaker than bounded-type
growth. This proves exactly the qualified L328-model claim.

**2. Tail kill and finiteness.** For \(a_{r+1}=2\),
\[
N_r=p_{r+1}-3p_r-21
=-p_r+p_{r-1}-21<0.
\]
Thus every admissible \(r\) precedes the tail. There are finitely many such
depths. For fixed \(r\), the W2 left side
\(2^{N_r}q_{r+1}^4\) is constant while
\[
\bigl(q_j(q_j+q_{j+1})9^{j-r-2}\bigr)^4
\]
is strictly increasing and unbounded. Taking the maximum of finitely many
individual death levels produces a finite \(j^*(n)\).

**3. Exact tail and killing level.** The tail recurrence gives
\[
q_j-3q_{j-1}=q_{j-2}-q_{j-1}<0,
\]
so Cond\(_3\) fails by its first disjunct. For \(n=10\), the only W1
depths are \(r=6,8\). A direct scan bounded at \(j=1100\) finds the first
common death at 950. At \(r=8,j=950\), the exact two sides have bit lengths
21600 and 21609, respectively, and the right side wins. The same direct
construction reproduced admissible-depth counts \(2,2,3,5,11,23,44\) for
prefix lengths \(10,12,15,20,30,60,120\).

#### (d) Strongest attack

The exact mathematical attack did not find a flaw under the stated
\(\max a_i\le358\) hypothesis. It rebuilt every \(\beta_n\), decided W in
both directions, and found \(j^*(10)=950\).

The quantifier attack succeeded. `selector_l328_obstruction.md:32-35` says
“finite prefix” without restriction; lines 37--58 prove only prefixes whose
digits are at most 358. The proof's own uniform chain cannot be extended by
deleting the condition: at \(A=359,q=1\),
\[
\frac1{(A+2)q^2}=\frac1{361}<\frac1{360}
=\frac1{360q^{143/10}}.
\]
This is an exact witness to the failed implication, not a claim that an
actual early digit of \(\log_2 3\) equals 359. The broader meta-theorem may be
true by a different model construction, but that is an unresolved proof
obligation.

The evidence attack also succeeded. Reducing only the checker's atanh series
cap made its CF routine return 12 requested digits; the driver then tested only
\(j=8,9\), printed `status: pass`, and returned zero. Adding a
`len(cf)==120` gate makes the same run nonzero. This violates the binding
fail-loud bracket rule.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/renewal_obstruction.py
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/certified_cap.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

#### (e) Dependency check

L328 is tier 1 and is consumed in precisely its stated measure and denominator
forms; no stronger property of \(\log_2 3\) is used. The W/G/Cond\(_3\)
expressions are quoted definitions confirmed to be well-defined; the
candidate selector theorem's implication is not assumed. L618 appears only in
the sign-site fence explaining where a later transfer would occur and is not
load-bearing. L337, L372, and L375 are not consumed.

Thus the qualified obstruction has adequate external standing. Its
`refuted-as-stated` verdict comes from the page's own missing quantifier and
evidence behavior, not a tier promotion.

### `renewal_reach.md`

#### (a) Restatement

**Verdict: refuted-as-stated.**

Let \(r\ge3\), \(m=j-r\ge2\), \(a_{r+1}\ge3\), and suppose every
subsequent digit through \(a_j\) is at most 2. With
\[
N=p_{r+1}-3p_r-21,\qquad\gamma=\frac{133}{10},
\]
the page claims W2 whenever
\[
N>4\left(
\gamma\log_2q_{r+1}
+\frac85(1+\gamma)(m-1)+4m+2
\right).
\]
Only the final unknown digit uses L328; the intervening low run uses
elementary factor-3 growth. On the 120-digit live prefix, the displayed W2/G
reach pairs at \(r=8,13,19,23,30,35\) are
\[
(194,38),(147681,69),(73654234,99),(5019736367,121),
(63388013653003,164),(44960941142528001,195).
\]
The theorem is a sufficient size statement and proves no actual run-length
bound.

The theorem and all six numbers survived. The cited checker nevertheless
violates the certified-cap rule and can silently shrink its sweep.

#### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | Not present in Theorem R: every digit in the stated finite run is quantified. |
| Induction presupposes termination | Not present. |
| Probabilistic/averaging heuristic as proof | Not present in Theorem R. The neighbouring residue measurement is explicitly empirical. |
| Circular use of a Collatz-equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse | Not applicable. |
| Finite verification presented as universal proof | The symbolic inequality is universal under its digit hypotheses; the 120-digit sweep is only the measured effect. |
| Relaxed/averaged convergence substituted for an orbit | Not present. The page explicitly proves nothing about actual run lengths. |
| Model-class transport instead of entailment | Not present. |
| Infinite-family uniformity from finite instances | Not present in Theorem R. Its constants are symbolic and index-independent. |
| Consequence sentences | The page's statement that G becomes binding on its six rows reproduced. The stronger door-map phrase “enemy exactly the 1-heavy runs” is false and is filed below as a collateral dossier finding. |
| Sequence quantifier inventory | Passed. The run starts after \(r+1\), ends at \(j\), and every intervening digit is bounded by 2. |
| Reproducibility notes | Clean output reproduces all rows and no unsound level, but the driver can return zero after silently shortening its requested CF prefix. |
| Verdict words | This report spells `refuted-as-stated` in full. |
| Certified brackets fail loudly | **Refuted.** A 74/120 common prefix is accepted, with the level sweep shortened from 110 to 64. |
| Decorative harness | Not present. Raising the first W2 reach to 195, dropping level 8, and installing the missing length gate all flip. |

The shared `residue_shape.py` has no assertion gate or control; it is a
measurement, not certificate evidence for the exact residue characterization.

#### (c) Weakest steps re-derived

**1. Low-run growth.** For \(a_i\le2\),
\[
q_i=a_iq_{i-1}+q_{i-2}\le3q_{i-1}.
\]
Thus
\[
q_j<3^{m-1}q_{r+1},\qquad
\log_2q_j<\log_2q_{r+1}+\frac85(m-1),
\]
using the exact power comparison \(3^5<2^8\).

**2. One L328 application and the absorbed constant.** Apply L328 only to
\(q_{j+1}\):
\[
\log_2q_{j+1}<9+\gamma\log_2q_j.
\]
Since \(q_j+q_{j+1}<2q_{j+1}\) and \(\log_2 9<4\),
\[
\begin{aligned}
L&=\log_2\frac{q_j(q_j+q_{j+1})9^{m-2}}{q_{r+1}}\\
&<\gamma\log_2q_{r+1}
+\frac85(1+\gamma)(m-1)+4m+2.
\end{aligned}
\]
W2 is exactly \(N>4L\). The coefficient of \(m\) after expansion is
\[
\frac85(1+\gamma)+4=\frac{672}{25}.
\]

**3. Exact rows and soundness.** Directed rational bounds on
\(\log_2q_{r+1}\) determine the six largest strict W2 integers uniquely;
they reproduce every displayed value. The all-ones lower growth
\(q_j>q_{r+1}F_m\) independently gives the six G reaches. On all
\(8\le j\le117\), an exact bidirectional W comparison found 67 natural-depth
Theorem-R certificates and 68 exact W/G successes, with no theorem
certificate among the refusals.

#### (d) Strongest attack

The mathematical refutation attempt rebuilt 120 CF digits by a disjoint
Mercator route, bounded \(\log_2q\) rationally rather than by floating point or
bit-length ceilings, recomputed all six strict endpoints, and compared every
natural-depth theorem certificate against exact W/G. It found no mathematical
witness.

The evidence attack succeeded. Changing only the cited checker's series cap
from 900 to 75 terms makes its request for 120 digits return 74. The driver
then reports 64 rather than 110 levels, still prints all six headline rows,
prints `status: pass`, and returns zero. A planted exact-length gate returns
one and names `certified only 74/120 digits`. This is the page's
`refuted-as-stated` witness.

The commissioned single-mind residue claim also fell, although it lives on the
door map rather than in Theorem R. For the periodic digit word
\[
w=(1,2,1,2,1,2,2),
\]
the average is \(11/7>3/2\). Its denominator transfer matrix is
\[
M_w=\begin{pmatrix}97&71\\41&30\end{pmatrix},
\quad \operatorname{tr}M_w=127,\quad\det M_w=-1.
\]
If \(\lambda\) is its Perron root, then
\[
\lambda^2-127\lambda-1=0,\qquad
128^2-127\cdot128-1=127>0,
\]
so \(\lambda<128=2^7\). Repeating \(w\) eventually fails G despite average
greater than \(3/2\). Hence `_index.md:257-259`'s “enemy is exactly” threshold
is false; average below \(3/2\) is sufficient for sub-\(2\) growth, not a
necessary characterization.

Rerun:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/renewal_obstruction.py
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/renewal_cap.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/residue_rate.py
```

#### (e) Dependency check

Theorem R consumes L328 at tier 1 exactly once and only through
\(q_{j+1}<360q_j^{133/10}\). W and G are quoted definitions; their candidate
selector consequence is not used to prove the size inequality. S1/S2 and the
selector are mentioned at candidate standing in the fence and in the
interpretation of why G matters; no such page supports Theorem R itself.
L618, L337, L372, and L375 are not load-bearing.

Thus the mathematical theorem's external dependency check passes. Its page
remains `refuted-as-stated` on the independent evidence witness, and the
single-mind residue map sentence remains refuted separately.

### Shared `de_b_certificate.py` carrier

**Carrier verdict: refuted-as-stated.** The clean frozen run returned zero and
printed 120 certified digits, 110 tested levels \(8,\ldots,117\), no missing
or undecided level, 68 Cond\(_3\)-failing levels, and coverage of all 68.
The verifier's disjoint Mercator route independently reproduced those values,
including certificate multiplicity \(1,\ldots,42\).

The author's atanh tail bound itself is sound: after the first omitted odd
power it replaces later reciprocal odd indices by the first omitted one and
sums a geometric series. Running Euclid on both ordered rational endpoints and
retaining only equal digits is also a valid common-cylinder certificate.
The defects are in the driver's gates:

1. Replacing the sole `if w and g: cert.append(r)` by a false condition erases
   every certificate. The driver then prints
   `levels_with_a_certifying_depth: 0`, all 110 levels in `NONE`,
   `all_levels_certified: false`, and
   `uncovered_levels_all_certified: false`, but still prints
   `status: pass`, `failures: []`, and returns zero. Its exit status depends
   only on the later obstruction-side checks.
2. Reducing the series cap so that only 12 of 120 requested digits are common
   makes the driver silently test only \(j=8,9\), again print pass, and return
   zero. A bracket routine under a cap must fail loudly on this shortfall.

The planted central-result gate and exact-length gate each make the
corresponding mutant return nonzero. Rerun the full carrier attack through:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot4/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The preserved transcript ends:

```text
LOT4 HARNESS PASSED: 9/9 independent/finding legs passed and 16/16 planted controls/repairs flipped to nonzero.
HARNESS_COMMAND_RETURN=0
```

## Lot 5 — adjacent-cluster transport

**Verdict: refuted-as-stated.**

The exact three-consecutive-unit instantiation survived an independent
reconstruction: all 32 coefficient cells, all 1,960 fixed-cut interior
coalescence identities, both \(j=7,8\) certificate populations, and all seven
finite envelopes agree. The page nevertheless falls on a load-bearing
mathematical step and on its evidence surface. Its arbitrary-width candidate
proof silently retains the three-move identities \(q-B=r+3\) and
\(V\le E_r+2\). Exact wider, letter-valid clusters satisfying every hypothesis
violate both the stated \(\delta\le3\) step and the final H envelope. In
addition, the cited envelope program exits zero after a planted central
failure, and the per-site program's own coverage note claims levels its loop
never enters. The exhibited wider clusters happen not to be divisibility hits:
this verdict refutes the pinned candidate proof and reproducibility surfaces,
not the still-unproved general conclusion.

### (a) Restatement

For a standard word \(s_j\), make unit seam moves at consecutive seams
\(r,\ldots,r+k\). A seam move changes only the carry monomial at its own height,
so the \(k+1\) carry increments have a common 2-power and 3-power. After
extracting them, their sum is
\[
 \rho(w')-\rho(s_j)=\eta c'2^V3^B,
\]
where \(c'\) is odd and prime to \(3\).

The page's general candidate statement says that, whenever
\[
 |c'|\,|D_{j-1}|<3^{q_{j-1}},\qquad A-V\ge1,
\]
and L372's Cond+\((j)\) holds, the mixed-rung T/H normalization proves
\(D_j\nmid\rho(w')\). It derives the budget from
\[
 |D_{j-1}|<\frac45\frac{3^{q_{j-1}}}{q_j},
 \qquad |c'|<\frac54q_j.
\]

Its concrete application is exactly three consecutive unit moves. The page
claims that the resulting 32 sign/letter cells are all nonzero, have
\(\max|c|=74\) and \(\max|c'|=47\); that the direct fixed-cut interior
coalescence test has 1,960 rows through \(j=8\); that the exact T/H certificate
closes 558 rows at \(j=7\) and 1,224 at \(j=8\); and that the four envelope
predicates hold at every \(j=7,\ldots,13\). It then invokes L372/L328 for
Cond+ from \(j=14\) onward.

The scope fence excludes non-adjacent support, where three independent
monomials remain. The page labels itself a tier-0 candidate lead and expressly
disclaims any tier or L526 consequence.

### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | The finite identity bullet correctly says “interior,” but the next bullet calls the same 558/1,224 rows “every site.” Exact cyclic totals are 566 and 1,230. This is a source-scope finding, not an almost-all density argument. |
| Induction presupposes termination | Absent. The standard-word recursion and finite seam loops have explicit index bounds; no orbit-termination induction occurs. |
| Probabilistic/averaging heuristic as proof | Absent. All target and verifier computations are deterministic exact-integer checks. |
| Circular use of a Collatz-equivalent statement | Absent. The intended mechanism is a conductor-size and valuation exclusion, not global Collatz termination. |
| Exceptional sets dropped from density reasoning | Not applicable; no density argument occurs. Letter-invalid rows are explicitly excluded. |
| 2-adic conjugacy misuse | Absent. Powers of two are ordinary integer factors or units modulo the odd conductor. |
| Finite verification cited beyond its scope | **Finding.** The exact \(j=7,\ldots,13\) envelopes verify only the three-move cap 47. L328 supplies Cond+ at later levels; it does not repair the arbitrary-width H inequalities. The per-site script's docstring also says its coalesced route runs through \(j=13\), while the executable loop breaks before \(j=9\). |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Absent. The argument uses the exact carry identity; the non-adjacent and L526 scopes are fenced out. |
| Infinite-family uniformity inferred from finite instances | **Finding.** The proof takes the width-three relations \(q-B=r+3\) and \(V\le E_r+2\) as width-independent. A nine-move \(j=8\) witness below satisfies the stated coefficient budget and Cond+ but violates the claimed common H envelope. |
| Consequence sentences | **Refuted.** The sentence \(q-B=r+\delta,\ \delta\le3\) and the resulting \(3^{r+3}\) first-term bound are false for wider consecutive clusters. The “every site” count is also false on the natural cyclic inventory. The non-adjacent fence itself is honest and survived. |
| Sequence quantifiers lack an inventory bound | **Finding.** The statement quantifies over \(r,\ldots,r+k\) without bounding \(k\), but its proof carries only constants for \(k=2\). A width-dependent hypothesis or a new lemma controlling \(k\) from \(c'\) is missing from the claim text. |
| Reproducibility notes | **Refuted.** `new_cluster_envelope.py` prints a central failure yet exits zero under the coefficient mutation below. `new_adjacent_cluster.py:22-26` says the coalesced formula is checked at all \(j=3,\ldots,13\), while lines 89--94 stop before \(j=9\). |
| Verdict words abbreviated | Absent. This verdict is spelled `refuted-as-stated`. |
| Certified bracket silently returned at a cap | Not applicable. These two target scripts use exact integers and no capped enclosure routine. |
| Decorative harness leg | **Present in the frozen envelope leg.** Changing `CMAX` from 47 to 1,000,000 makes every printed budget false and the final line say `FAILURE`, but the process still returns zero. The verifier harness is nondecorative: all seven planted controls return nonzero. |

The neighbouring disciplines were checked at their homes.
Deduplication-before-testing is not applicable. Evidence-tests-its-own-clauses
fails twice: the envelope's central boolean is not exit-determining, and the
per-site source does not execute its own advertised \(j=9,\ldots,13\) scope.

### (c) Weakest steps re-derived

1. **Coalescence and the role of letter validity.** If
   \(\sigma_i\in\{\pm1\}\) is the move at seam \(r+i\), then only height
   \(E_{r+i}\) changes, so
   \[
   \rho(w')-\rho(s_j)
    =\sum_{i=0}^k3^{q-1-r-i}2^{E_{r+i}}
      (2^{\sigma_i}-1).
   \]
   Put \(a_i=2\) for \(\sigma_i=+1\) and \(a_i=-1\) for
   \(\sigma_i=-1\). Factoring the minimum monomial gives
   \[
   \rho(w')-\rho(s_j)
    =2^{E_r-1}3^{q-r-k-1}
      \sum_{i=0}^ka_i2^{E_{r+i}-E_r}3^{k-i}.                 \tag{12}
   \]
   The final summand is nonzero modulo \(3\), so the displayed coefficient is
   automatically prime to \(3\); stripping its 2-adic valuation only raises
   \(V\). Letter validity is not needed for (12). It is needed to keep \(w'\)
   a positive-letter word and, with base letters in \(\{1,2\}\), to obtain
   the local height bounds used later.

2. **The budget and the three-move table.** Let \(U=D_{j-1}\) and
   \(q'=q_{j-1}\). L372(S) gives
   \[
   |c'U|<|c'|\frac45\frac{3^{q'}}{q_j}<3^{q'}
   \]
   exactly when \(|c'|<5q_j/4\); both inequalities are strict. Direct
   full-carry differences, rather than the frozen coefficient formula,
   reproduced all 32 cells. Every coefficient is nonzero,
   \(\max|c|=74\), and \(\max|c'|=47\). At the first analytic level,
   \(47(4/5)/306=94/765<1\), so the coefficient budget is valid for every
   \(j\ge7\).

3. **Why the H constants work only for three moves.** For exactly three
   seams, \(k=2\), (12) has \(B=q-r-3\), and the table gives
   \(v_2(c)\le3\), hence \(V\le E_r+2\). In frame T, increasing \(V\)
   decreases \(2^{A-V}\), so the old lower-bound argument is unchanged.
   In frame H, the two normalized cases have first terms bounded by
   \(3^{q'+4}\) and \(3^{r+3}\), respectively; the second case's other
   term is \(<3^{r+6}\). Since H means \(r<q'+Q+4\), all terms are
   \(<3^{q'+Q+10}\). Cond+ then gives
   \[
   q-Q-(q'+Q+10)
      \ge \frac65Q+2>2,
   \]
   enough to absorb the factor \(2\) against L372(S)'s \(3/10\) lower
   bound for \(|D_j|\).

   For \(k>2\), however, (12) gives \(q-B=r+k+1\), and no width-independent
   \(v_2(c)\le3\) follows. Thus the two constants the page says are the only
   ones that move are precisely the constants that acquire width dependence.

### (d) Strongest attack

The frozen programs were run from the archive under 300-second command-line
bounds:

```sh
/opt/homebrew/bin/timeout 300 \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot5/math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/evidence/new_adjacent_cluster.py
/opt/homebrew/bin/timeout 300 \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot5/math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/evidence/new_cluster_envelope.py
```

Both clean runs returned zero and reproduced their frozen logs. The first
printed the 32 cells, 1,960 interior rows, the \(444/114\) and \(636/588\)
T/H splits, and `ALL CLOSED IN CLAIMED SCOPE`. The second printed all four
predicates true at all seven levels and `ALL OK`.

The disjoint reproduction and attacks are:

```sh
/opt/homebrew/bin/timeout 900 \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot5/run_all.py \
  --frozen-root \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot5
```

The preserved transcript is
`harness/lot5/transcripts/independent_run.txt`; it ends:

```text
LOT5 HARNESS PASSED: 5/5 independent/finding legs passed and 7/7 planted controls/repairs flipped to nonzero.
HARNESS_COMMAND_RETURN=0
```

The strongest mathematical attacks are exact:

- At \(j=7,r=52\), take four consecutive \(+1\) seam moves. The local
  letters change
  \([2,1,2,1,2]\mapsto[3,1,2,1,1]\), so the perturbation is
  letter-valid. Direct carry summation gives
  \[
  c=170,\quad c'=85,\quad V=83,\quad B=250,\quad q-B=56.
  \]
  It satisfies \(85|D_6|<3^{53}\), \(85<5(306)/4\),
  \(A-V=484\), and Cond+. It lies in case (10), but
  \(3^{q-B}=3^{56}>3^{55}=3^{r+3}\), contradicting the page's
  \(\delta\le3\) step.
- At \(j=8,r=317\), take signs
  \((-,-,-,-,-,-,+,+,+)\). The local change is
  \[
  [2,1,2,1,2,1,2,2,1,2]\mapsto
  [1,1,2,1,2,1,4,2,1,1].
  \]
  Here
  \[
  c'=401,\quad V=502,\quad B=339,\quad q-B=326,\quad A-V=1035.
  \]
  Again letter-validity, the exact coefficient budget,
  \(401<5(665)/4\), and Cond+ all hold. Yet the first H term violates the
  claimed final envelope:
  \[
  3^{326}>3^{306+10}\,15601
       =3^{q'+Q+10},
  \]
  because \(3^{10}=59049>15601=q^+\).

Direct modular evaluation shows both wider witnesses are non-hits, and their
actual normalized sums are still smaller than \(|D_j|\). They therefore locate
the earliest unsupported implication without pretending to disprove the
candidate conclusion.

The source attacks are independently decisive:

- `new_cluster_envelope.py:31-48` accumulates `allok` and prints it but never
  uses it as an exit condition. Changing only `CMAX` to 1,000,000 makes all
  seven budget rows false and prints `ENVELOPE CLOSURE ... FAILURE`; the
  process still returns zero. Appending the one-line exit gate makes that same
  input return nonzero.
- `new_adjacent_cluster.py:22-26` says its coalesced route checks every level
  \(3\le j\le13\); lines 89--94 break before \(j=9\).
- Cyclic enumeration gives 566/1,230 valid rows. The first omitted
  \(j=7\) witness is \(r=0\), signs \((+,+,+)\), with local change
  \([2,2,1,2]\mapsto[3,2,1,1]\). Thus 558/1,224 are the fixed-cut
  interior counts already named in the preceding bullet, not cyclic “every
  site” totals.

### (e) Dependency check

The sanctioned live-parent read shows L372 and L328 at tier 1, with no stale
mark. L372 supplies (W), (S), (V), and Cond+ at exactly the strengths used.
The only L328 use is the declared CF-denominator interface already consumed
inside L372's all-\(j\) Cond+ closure; no stronger irrationality statement is
used.

Strict part (e) nevertheless **fails**. The lead says its proof is
“the mixed rung's sections 2--3,” and `mixed_rung.md:22-23` identifies that
carrier as an author-recorded tier-0 candidate whose non-author audit is still
open. It is not a separately passing lot in this batch, so it cannot satisfy
the batch-internal rule. The lead labels this standing honestly—there is no
silent tier promotion—but an honest tier-0 premise remains non-load-bearing.
The independent route above replaces it for the exact three-move
instantiation; it does not repair the arbitrary-width theorem, which is where
the proof broke.

L526 is only a disclaimed target, not a premise. L618, L337, and the
single-mind lot-4 material are neither cited nor consumed. Lots 1--4 inform
the docket order only; this verdict uses none of their candidate content as
support.

## Lot 6 — L618 size-law addendum

**Verdict: refuted-as-stated.**

The central Dirichlet-only size law and the exact valuation law survived
independent derivation. The filed page nevertheless contains an exact false
consequence: its claimed empty \(j=5\) base window contains \(r=3\), since
\[
 K_{3,5}=203132346531219,\qquad
 4K_{3,5}=812529386124876
 <|D_5|=420491770248316829.
\]
Its valuation proof also identifies the wrong matching as the unique odd term.
The evidence surface independently falls: the cited checker tests the c=4
sandwich on only 75 of 135 rows, none of its three exception lists determines
its exit status, and its checksum receipt names three absent files. These are
pre-adjudication findings on the addendum only; they neither re-audit nor move
the standing of L618's core identity.

### (a) Restatement

Put \(\alpha=\log_2 3\), let \(p_n/q_n\) be its convergents, and put
\(\delta_n=p_n-\alpha q_n\). For \(0\le r<j\), the page uses
\[
 K_{r,r}=0,\quad K_{r,r+1}=1,\quad
 K_{r,n}=A_nK_{r,n-1}+B_nK_{r,n-2},
\]
where
\[
\begin{aligned}
A_n&=3^{q_{n-2}}\sum_{t=0}^{a_n-1}
       3^{(a_n-1-t)q_{n-1}}2^{tp_{n-1}},\\
B_n&=2^{a_np_{n-1}}.
\end{aligned}
\]
Let \(N_{r,j}\) be the ordinary continuant of
\((a_{r+2},\ldots,a_j)\), so that
\[
q_j=N_{r,j}q_{r+1}+N'_{r,j}q_r,\qquad
\frac{q_j}{q_{r+1}+q_r}\le N_{r,j}\le\frac{q_j}{q_{r+1}}.
\]
With the intended finite-window meaning
\[
c_{r,j}=\sum_{n=r+2}^{j}a_n|\delta_{n-1}|,
\]
the statement of record is
\[
3^{q_j-q_{r+1}}2^{-c_{r,j}}
\le K_{r,j}\le
N_{r,j}2^{c_{r,j}}3^{q_j-q_{r+1}},
\qquad c_{r,j}\le4.                                      \tag{20}
\]
It also claims
\[
v_2(K_{r,j})=0,\qquad
v_3(K_{r,j})=
\begin{cases}
q_r,&j-r\ \text{even},\\
0,&j-r\ \text{odd}.
\end{cases}                                               \tag{21}
\]
The corresponding valuation-stripped cofactor is
\(T_{r,j}=K_{r,j}/3^{q_r[j-r\ {\rm even}]}\).

The conductor estimate on the page is
\[
\log_2|D_j|=\alpha q_j-\log_2q_{j+1}+\theta_j,
\qquad -2.6<\theta_j<0.                                  \tag{22}
\]
It gives sufficient pass and fail conditions for \(4K_{r,j}<|D_j|\),
claims that the passing \(r\)'s form an upper interval ending at \(j-2\),
and asserts that the \(j=4,5\) base windows are empty.

The proposed dual rescales
\(\kappa_{r,j}=K_{r,j}2^{p_{r+1}-p_j}\) and claims
\[
\log_2K_{r,j}
=(p_j-p_{r+1})+\log_2\frac{q_j}{q_{r+1}}+\vartheta,
\qquad
|\vartheta|\le1+\frac7{q_{r+1}\ln2}.                      \tag{23}
\]
The page then introduces a depth-free “configuration,” common mass
\(F=m_2+\alpha m_3\), and asserts \(F\le b_r=p_{r+1}+p_r-2\), followed by
the two-column display
\[
M(r,j)=\operatorname{bits}(2^{b_r}K_{r,j})
       -\operatorname{bits}|D_j|
=p_r+\log_2q_j-\log_2q_{r+1}+\log_2q_{j+1}+O(3).          \tag{24}
\]

Finally, the page records the valuation-stripped \(j=11\) slack ladder
\[
24706,\ 1514,\ 459,\ 120,\ 36,\ -4
\]
for depths \(3,\ldots,8\), the raw-\(K\) m=8 slack \(-14\), and the
\((r,j)=(11,14)\) wall with shifted excess \(125771\) bits. It says its
checker verifies the factor-two rescaled bracket, splitting, sandwich, and
valuation predicates with zero exceptions on all 135 pairs
\(0\le r<j\le16,\ j\ge2\).

### (b) Audit-checklist verdicts

| Failure mode | Verdict |
| --- | --- |
| “Almost all” upgraded to “all” | No density argument occurs. There is, however, a literal finite all-row overclaim: only 75 of the advertised 135 rows execute the sandwich predicate. |
| Induction presupposes termination | Absent. Both continuant and valuation inductions have explicit bases and advance through a finite index interval. |
| Probabilistic/averaging heuristic as proof | Absent. The mathematical argument is deterministic and positive-term. |
| Circular use of a Collatz-equivalent statement | Absent. The size and valuation laws concern continued fractions and a specified recurrence. |
| Exceptional sets dropped from density reasoning | Not applicable; there is no density reasoning. |
| 2-adic conjugacy misuse | Absent. The 2-adic statements are ordinary integer valuations and powers of two modulo an odd conductor. |
| Finite verification cited beyond its scope | The symbolic proof, not the 135 rows, is offered for the universal law. **Finding on the evidence scope:** `probe.py` evaluates its sandwich only when \(j\in\{6,8,10,11,12,13,15\}\), hence on 75 rows, while the page expressly says “all 135 rows.” |
| Relaxed/averaged convergence substituted for an orbit | Not applicable. |
| Model-class transport instead of entailment | Absent. No certificate-class classification is used. |
| Infinite-family uniformity inferred from finite instances | The \(c\le4\) bound is a genuine summable-tail argument, not finite extrapolation. The separate \(F\)-cap says “every configuration” without defining its inventory or proving the bound; it is unsupported rather than a valid uniformity argument. |
| Consequence sentences | **Refuted.** `size_law_addendum.md:113-115` says the \(j=4,5\) windows are empty. The exact \(j=5,r=3\) witness above satisfies the page's raw clause \(4K<|D_5|\); under the page's stripped convention, \(j=4,r=2\) also passes because \(T_{2,4}=499\) and \(4T_{2,4}=1996<7153=|D_4|\). Failure of a sufficient pass condition cannot be reversed to infer failure of the clause. |
| Sequence quantifiers lack an inventory bound | **Finding.** The intended range of \(\sum_na_n|\delta_{n-1}|\) can be recovered as \(r+2\le n\le j\), but “every configuration,” \(m_2\), \(m_3\), admissibility, and the ledger's shift inventory are not defined anywhere in the frozen L618 subtree. Thus the displayed \(F\le b_r\) is not a checkable quantified claim as filed. |
| Reproducibility notes | **Refuted.** The all-135 sandwich sentence is false; the three computed exception lists do not control process status; and `SHA256SUMS.txt` lists absent `SUMMARY.md`, `run.stdout`, and `run.stderr`. The three present targets do hash correctly. |
| Verdict words abbreviated | Absent. This report spells `refuted-as-stated`. |
| Certified bracket silently returned at a cap | Absent in the verifier leg: interval endpoints must share all 18 requested CF digits or the leg raises. The frozen default run checks the exact sign and unimodularity conditions through its advertised index 17. |
| Decorative harness leg | **Present in the frozen evidence policy.** A temporary source mutant produced 135 split, 75 sandwich, and 135 valuation exceptions while still returning zero/status complete. The verifier harness is nondecorative: all five planted controls or repairs returned nonzero. |

The neighbouring disciplines were checked at their homes. Ensemble
deduplication is not applicable. Evidence-tests-its-own-clauses fails: the
factor-two bracket is protected by an assertion, but the splitting, sandwich,
and valuation exception lists are merely serialized.

### (c) Weakest steps re-derived

1. **T-form matching law and the constant.** Expanding an unmatched \(A_n\)
   term at index \(t\) gives exactly
   \[
   3^{q_{n-2}+(a_n-1-t)q_{n-1}}2^{tp_{n-1}}
   =3^{q_n-q_{n-1}}2^{t\delta_{n-1}}.                    \tag{25}
   \]
   A matched edge \((n-1,n)\) contributes
   \[
   B_n=3^{q_n-q_{n-2}}2^{a_n\delta_{n-1}}.               \tag{26}
   \]
   Any partition of the path into unmatched vertices and matched adjacent
   pairs makes the 3-exponents in (25)--(26) telescope to
   \(q_j-q_{r+1}\). Its total 2-slip has absolute value at most
   \(c_{r,j}\). The number of fully expanded positive terms satisfies the
   ordinary continuant recurrence and is exactly \(N_{r,j}\). In fact this
   proves the stronger lower edge
   \[
   N_{r,j}3^{q_j-q_{r+1}}2^{-c_{r,j}}
   \le K_{r,j}
   \le N_{r,j}3^{q_j-q_{r+1}}2^{c_{r,j}},
   \]
   so (20) follows.

   The only analytic input is
   \[
   a_n|\delta_{n-1}|<\frac{a_n}{q_n}<\frac1{q_{n-1}}.
   \]
   Since \(q_{k+2}\ge2q_k\), the two parity tails give
   \(\sum_{k\ge1}q_k^{-1}\le3\). Hence every window has
   \(c_{r,j}<3\), stronger than both the page's 3.3 display and its safe
   integer slot 4. This derivation survives.

2. **Rescaled dual, and where the claimed equivalence stops.** Directly
   rescaling the recurrence gives
   \[
   \kappa_{r,n}=a_n^*\kappa_{r,n-1}+\kappa_{r,n-2},
   \quad
   a_n^*=2^{\delta_{n-1}-\delta_n}
          \sum_{t=0}^{a_n-1}2^{t\delta_{n-1}}.            \tag{27}
   \]
   Therefore
   \[
   \left|\log_2\frac{a_n^*}{a_n}\right|
   \le|\delta_n|+a_n|\delta_{n-1}|.
   \]
   Summing from \(r+2\) onward and again splitting the reciprocal-denominator
   tail by parity gives a bound \(<6/q_{r+1}<7/q_{r+1}\). Comparing
   corresponding positive continuant monomials yields
   \[
   2^{-7/q_{r+1}}N_{r,j}\le\kappa_{r,j}
   \le2^{7/q_{r+1}}N_{r,j}.                              \tag{28}
   \]
   Combining (28) with the displayed bounds on \(N_{r,j}\) proves (23),
   with the slightly stronger error \(1+7/q_{r+1}\). Thus the rescaled
   continuant and its conversion survive.

   They do not imply the filed \(F\)-cap. No definition relates
   \(m_2,m_3\), a “configuration,” or admissible lattice shifts to the
   monomials in (25)--(28), and no argument for \(F\le b_r\) is supplied.
   Likewise, if \(O(3)\) in (24) is intended as a hard three-bit error, it
   is false: at \((r,j)=(11,13)\), \(M=125764\), while
   \[
   2^{24}q_{12}<q_{13}q_{14}<2^{25}q_{12}
   \]
   and \(p_{11}-M=-21\), so the main term in (24) exceeds \(M\) by strictly
   between 3 and 4 bits. If `O(3)` is only informal scale notation, it supplies
   no certificate constant. The weaker \(O(1)\) asymptotic follows from
   (22)--(23).

3. **Valuations.** Each \(A_n\) is odd with exact
   \(v_3(A_n)=q_{n-2}\), while each \(B_n\) is even and prime to 3.
   Induction in the recurrence therefore makes every \(K_{r,n}\) odd:
   \(A_nK_{r,n-1}\) is odd and \(B_nK_{r,n-2}\) is even. For 3-adic
   valuation, the bases are \(v_3(K_{r,r+1})=0\) and
   \(v_3(K_{r,r+2})=q_r\). At odd depth the \(B_nK_{r,n-2}\) term has
   valuation 0 and the \(A_nK_{r,n-1}\) term has positive valuation; at even
   depth the respective valuations are \(q_r\) and \(q_{n-2}>q_r\).
   Strict minima prevent cancellation and prove (21).

   The page's matching sentence is nevertheless false. At the smallest odd
   depth \((r,j,m)=(0,3,3)\), the unique perfect matching contributes
   \(B_3=64\), which is even. The unique odd term is instead the all-unmatched
   term \(A_3A_2=51\cdot3=153\), and \(K_{0,3}=217\). The perfect matching is
   separately the unique 3-adic-minimal term. The conclusions survive only
   after separating those two arguments.

### (d) Strongest attack

The frozen checker was rerun from the archive under its printed finite bounds:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot6/math/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/probe.py \
  --max-j 16 --certify-through 17 --sign-through 16 \
  --timeout-seconds 600 \
  --out .fractal/main.collatz.g0.verify_de_pool5/tmp/execute/author_probe_out
```

After installing the scratch-only pinned dependency `gmpy2==2.2.1`, it printed
17 certified conductors, `pair_count: 135`, empty reported exception lists,
the stated fixtures, and returned zero. That clean result is true for the
predicates the script actually evaluates; it does not cure the coverage and
exit-policy findings.

The disjoint reconstruction and attacks are preserved at
`.fractal/main.collatz.g0.verify_de_pool5/harness/lot6/`. The aggregate rerun
is:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot6/run_all.py \
  --frozen-root \
  .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen/lot6
```

The complete read output is preserved at
`.fractal/main.collatz.g0.verify_de_pool5/harness/lot6/transcripts/independent_run.txt`.
Its printed terminal line was:

```text
LOT6 HARNESS PASSED: 5/5 independent/finding legs passed and 5/5 planted controls/repairs flipped to nonzero.
```

The mathematical leg certified 18 CF digits from rational atanh intervals,
formed convergents and continuants by matrices, and checked all 135 pairs. It
found no factor-two, c=4, splitting, or valuation failure and independently
reproduced the exact maximum-deviation location \((11,13)\), all TSV
bit-length rows, the six-entry \(j=11\) ladder, and
\[
\begin{array}{c|r}
\operatorname{bits}K_{11,14}&16609676\\
b_{11}&301992\\
\operatorname{bits}(2^{b_{11}}K_{11,14})&16911668\\
\operatorname{bits}|D_{14}|&16785897\\
\text{excess}&125771\\
\text{unit-depth excess at }r=2&46.
\end{array}
\]
The planted factor-one strengthening fails immediately, proving that this
leg is sensitive at the actual factor-two boundary.

The strongest attack on the core law therefore failed, but the consequence
attack on the page succeeded. Exact enumeration gives the passing sets
\[
\begin{array}{c|c|c}
j&\{r:4K_{r,j}<|D_j|\}&
\{r:4T_{r,j}<|D_j|\}\\ \hline
4&\varnothing&\{2\}\\
5&\{3\}&\{3\}.
\end{array}
\]
The \(j=5\) values in the verdict are a direct counterexample to the page's
base sentence under even its raw-\(K\) reading. The page obtained emptiness by
noting that a sufficient pass inequality fails; that converse is invalid.

Three independent evidence attacks also succeeded:

- `probe.py:14,88-92` restricts the sandwich to seven \(j\)-levels. Exactly
  75 TSV rows carry a Boolean `sandwich_checked` value and 60 are blank.
  Expanding the target set to all \(2\le j\le16\) removes the finding and
  makes the planted-control leg return nonzero.
- `probe.py:78,92,96,137-148` accumulates split, sandwich, and valuation
  exceptions but never gates them. A temporary computation mutant that made
  those predicates fail produced exception counts \(135,75,135\) and still
  returned zero/status complete. Installing the missing exit gate makes that
  same input return nonzero.
- Standard SHA-256 verification returned nonzero: `probe.py`, `pairs.tsv`, and
  `result.json` match their recorded hashes, but `SUMMARY.md`, `run.stdout`,
  and `run.stderr` are absent. A temporary present-files-only receipt validates
  and flips the finding leg.

### (e) Dependency check

The frozen and sanctioned live-parent ledgers agree on the relevant standings:
L375 is tier 2; L372, L328, L5, L118, and L167 are tier 1; L337 and L618 are
tier 0. No relevant row is marked stale. L328 is expressly not consumed by
this page. L5/L118/L167 are fence checks, not proof premises. L337 is lineage,
not load-bearing. The standard CF facts used above need no stronger
irrationality input than the page declares.

Under the **current strict reading, part (e) fails**. The page explicitly
derives (20) from L618(ii)'s universal positive matching expansion, and the
live parent ledger still records L618 at tier 0. The page labels that standing
honestly; there is no silent promotion. Honesty does not make a tier-0 premise
load-bearing under the verification contract.

Under the seed's **pending same-filing reading**, if the separate pool-4
verifier's audit of L618's core identity is graded first and L618 is promoted
to tier 1, the dependency condition for this addendum would pass. The
commissioner must use that ordering if it applies. It cannot rescue this
page's independent mathematical, proof-sentence, and reproducibility
refutations.

No lot-1--5 candidate result and no single-mind NEW-1/NEW-3/NEW-4 material is
consumed as support. This verifier reconstructed the recurrence's finite
instances and proved its elementary matching expansion, but did not re-audit
L618's transfer determinant or gcd identity.
