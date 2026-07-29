# Corner rows verification report

## Header

- **Verify vehicle:** `main.collatz.g0.verify_corner_rows`.
- **Author branch judged:** `main.collatz.g0`.
- **Pinned commit:** `92e35f094817736fc7c8477bb1625e92b324b4b0`.
- **Frozen archive root:** `tmp/frozen_92e35f0/`, created only by
  `git archive 92e35f094817736fc7c8477bb1625e92b324b4b0 | tar -xf - -C
  tmp/frozen_92e35f0`. No claim artifact was read from a working tree.
- **L575 rooted reads:**
  `tmp/frozen_92e35f0/math/g0_cycles/L575_corner_deviation_gap_fence/_index.md`,
  `tmp/frozen_92e35f0/math/g0_cycles/L575_corner_deviation_gap_fence/_proof.md`,
  and the complete code tree
  `tmp/frozen_92e35f0/math/g0_cycles/L575_corner_deviation_gap_fence/evidence/`.
- **L573 rooted reads:**
  `tmp/frozen_92e35f0/math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index.md`,
  `tmp/frozen_92e35f0/math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_proof.md`,
  and the complete code tree
  `tmp/frozen_92e35f0/math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/`.
- **L574 rooted reads:**
  `tmp/frozen_92e35f0/math/g0_cycles/L574_corner_unit_interval_certificate/_index.md`,
  `tmp/frozen_92e35f0/math/g0_cycles/L574_corner_unit_interval_certificate/_proof.md`,
  and the complete code tree
  `tmp/frozen_92e35f0/math/g0_cycles/L574_corner_unit_interval_certificate/evidence/`.
- **L576 rooted reads:**
  `tmp/frozen_92e35f0/math/g0_cycles/L576_uniform_area2_exclusion/_index.md`,
  `tmp/frozen_92e35f0/math/g0_cycles/L576_uniform_area2_exclusion/_proof.md`,
  and the complete code tree
  `tmp/frozen_92e35f0/math/g0_cycles/L576_uniform_area2_exclusion/evidence/`.
  Its imported facts were checked at
  `tmp/frozen_92e35f0/math/g0_cycles/L372_area1_shell/` and
  `tmp/frozen_92e35f0/math/g1_tower/L328_rhin87_effective_measure/`.
- **Ledger context:** the pinned `tmp/frozen_92e35f0/math/lemmas.md`; the
  clause-(e) filing read instead used the parent branch's committed bytes,
  `git show main.collatz.g0:math/lemmas.md`.
- **Author reruns:** complete printed logs are
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/run_logs/12.2-L575-main.log`,
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/run_logs/12.2-L573-main.log`,
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/run_logs/12.2-L574-main.log`,
  and
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/run_logs/12.3-L576-main.log`.
  All four author entry points printed their advertised final all-pass line
  and recorded author and pipeline exit code 0. L573's three newly generated
  tables were byte-identical to the pinned snapshots. L576 printed exact
  closure at levels 5 through 8, but no level-3 or level-4 census.
- **Independent harness:**
  `.fractal/main.collatz.g0.verify_corner_rows/harness/`, with exact bounded
  rerun commands and failure inputs in `harness/README.md`. Its aggregate log
  is
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/run_logs/12.3-independent-harness.log`.
  It uses integers and `fractions.Fraction` only and recorded exit code 0.

## Independence

- **Committed-clean and no verifier-side merge:** at PREPARE,
  `git status` printed a clean worktree, `.git/MERGE_HEAD` was absent, and
  `git log --merges main.collatz.g0..HEAD` printed nothing. The verifier branch
  has not merged upstream. The later diff consists only of this node's report,
  harness, records, and memory.
- **Merge-base history:** the first check recorded
  `92e35f094817736fc7c8477bb1625e92b324b4b0`. The parent later merged this
  node's own initialization commit outward, moving the graph-theoretic
  merge-base to `6b82e35420571a4c8d0253e04c83dffd267b504e`. Cause probes found no
  upstream commit entering this worktree and no merge commit on this branch.
  Under NODE.md's standing pre-adjudication term, the latter hash became the
  re-based baseline. Fresh EXECUTE output again printed
  `6b82e35420571a4c8d0253e04c83dffd267b504e`; it was unmoved.
- **Pin resolution:** `git cat-file -t
  92e35f094817736fc7c8477bb1625e92b324b4b0` printed `commit`, and
  `git rev-parse <pin>^{commit}` printed the literal pin.
- **Archive fact:** the fresh archive extraction printed 3,908 regular files;
  the L576 manifest and SHA-256 hashes of all six L576 source files were
  printed and read, as were the earlier docket manifests. All mathematical
  and author-code reads came from fresh pinned extractions.
- **Subscriptions:** the first-plan record found two automatically wired
  parent subscriptions and removed them before any feed was listed or read.
  Subsequent checks, including the fresh EXECUTE check, printed `[]`.
  Nothing was subscribed before these verdicts were filed.
- **Sealed inbox:** one arrival was listed by metadata only:
  UUID `07A6E4EA`, priority 8, subject
  `SEED REPAIRED MID-RUN — pre-repair EXECUTE product VOID; re-run under the
  repaired seed before ANY verdict files`. It was not a KILL/STOP directive,
  so its body remains unread. There were no other arrivals.
- **Disjoint reproduction:** L573's author used baby-step/giant-step and nested
  range summation. The verifier built the complete 17,218,216-element forward
  logarithm permutation in a packed array and used a closed arithmetic-series
  family count, recovering all 337,650 classes and exact totals. L575 uses
  direct bit-length caps rather than exponent-increment searches. L574
  enumerates pairs in the reverse direction and applies an actual non-liveness
  predicate absent from the author's census. For L576 the author uses
  Wronskian collapse and normalized size/residue certificates; the verifier
  instead trapped \(\log_2 3\) between exact rational endpoints, built each
  perturbed letter sequence, and recomputed the defining \(\rho\)-sum for
  every rotation, seam pair, and sign pair through level 6.

## L575 (a) Restatement

For an odd Syracuse orbit, L575 identifies letters equal to one with the
\(3\bmod4\) state, converts trailing ones of \(x\) into the run length before
the next deviation, and bounds the orbit element after the \(m\)-th deviation.
It then specializes those laws to the corner window \(n\le X^*\), obtaining
\(s_1\le73\), \(s_2\le114\) for \(s_1\le26\), \(s_2\le190\) in general, and
the sparse-comb caps \(r\le114,h\le138\). It additionally claims as an
equivalent unconditional cell formula that
\[
v_2\!\left(n(2^A-3^K)-3^K\right)=v_2(n+1)
\]
for every cell and every odd \(n\), and packages the bounds as a design fence.

The orbit laws and corner constants survive the independent re-derivation. The
unconditional cell formula does not.

## L575 (b) Checklist

- **"almost all" quietly upgraded to "all": not applicable.** No density or
  almost-everywhere premise occurs. The false quantifier is instead an
  explicitly universal cell assertion.
- **induction that presupposes termination: passed.** The run-law induction
  strictly lowers the nonnegative integer \(v_2(x+1)\) until it reaches one.
- **probabilistic or averaging heuristics presented as proofs: not
  applicable.** The proof and checks are deterministic.
- **circular use of a statement equivalent to Collatz: passed.** The orbit
  identities and conditional corner specialization do not assume absence of
  cycles.
- **exceptional sets dropped from density arguments: not applicable.** No
  density argument is used.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  passed.** No 2-adic conjugacy supplies the disputed cell identity.
- **finite verification (~2^71) cited as more than base-case coverage: hit.**
  Author check 1c samples small odd orbits, then describes that result as “the
  identity \(v_2(n\Delta-3^K)=v_2(n+1)\).” It never varies a cell and cannot
  establish the stated every-cell/every-\(n\) quantifier.
- **convergence of a relaxed or averaged system standing in for the actual orbit:
  not applicable.**
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system extension is classified.
- **Uniformity over an infinite family asserted from finitely many instances:
  hit.** The proof silently inserts \(\log_2(n+1)<A\), absent from the
  every-odd-\(n\) statement, and the evidence samples only small \(n\).
- **Consequence sentences are claim surfaces: hit.** The sentence calling the
  cell formula “equivalent” is independently false even though the preceding
  orbit identity \(s_1=v_2(n+1)\) is true.
- **Sequence quantifiers carry inventory bounds in the claim text: hit.** The
  cell quantifier omits the necessary inventory/domain bound
  \(v_2(n+1)<A\) (for example \(n+1<2^A\)).
- **Reproducibility notes are claims: hit.** The card, evidence index, and
  entry point advertise 15 checks in `gap_bound.py`; the fresh log has exactly
  14 PASS rows. The second leg has its advertised 12.
- **Verdict words spelled in full: passed in this report.** The verdict below
  is written `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** The cap legs
  use exact finite integer searches, not capped bracket routines.
- **A harness leg with no failing input is decoration: hit in the author
  evidence.** Check 1c has no \((K,A)\) input and therefore passes whether or
  not the quantified cell formula is true. The verifier's counterexample leg
  fails if its input is moved back inside the missing condition.

## L575 (c) Weakest steps

1. **Valuation transfer.** Write
   \[
   n\Delta-3^K=n2^A-(n+1)3^K.
   \]
   If \(t=v_2(n+1)<A\), the two terms have distinct valuations \(A\) and
   \(t\), so their difference has valuation \(t\). This proves the formula
   only under \(t<A\). At \(t\ge A\), cancellation is possible and the proof's
   minimum-valuation argument is unavailable.
2. **Element bound.** At the cut \(s=s_m\), write \(c_j=j+d_j\) and
   \(d=d_s\ge m\). Since \(d_j\le d\),
   \[
   \rho_s\le2^d(3^s-2^s),
   \quad
   x_{s+1}<\frac{3^s(n+2^m)}{2^{s+m}}.
   \]
   This step is sound.
3. **Corner constants.** Direct bit-length evaluation of the exact integer
   comparisons gives maxima 114 and 190, first \(t\) reaching 150 equal to
   49, comb gap 138, and \(2397\cdot137=328389\). These constants survived a
   route different from both author legs.

## L575 (d) Strongest attack

Take \(K=1,A=3,\Delta=2^3-3=5\), and the odd integer \(n=7\). Then
\[
n\Delta-3^K=7\cdot5-3=32,
\qquad
v_2(32)=5,
\qquad
v_2(n+1)=v_2(8)=3.
\]
This is inside the literal “any cell/every odd \(n\)” quantifier and refutes
the displayed equality. The proof's defense fails exactly at its unrecorded
line \(\log_2(n+1)<A\): here \(v_2(n+1)=A\). The attack succeeded; it did not
disturb the corner-window fragment because there \(n+1<2^{74}\ll2^A\).

## L575 (e) Dependencies

The sanctioned live-ledger read found L2 at tier 2 and L45 and L229 at tier 1,
all proved and unmarked by `standing: stale`. The composition wording also
names L119 and L183; both were proved at tier 1 and unmarked. Thus no external
dependency-grade defect was found. The refutation is internal to L575 and
requires none of those rows.

## L575 Verdict

**refuted-as-stated.** The unconditional cell valuation formula is false, and
the 15-check reproducibility note is also false. The orbit laws and corner
caps form a surviving, strictly narrower fragment requiring
\(v_2(n+1)<A\); this report does not promote or re-grade that fragment.

## L573 (a) Restatement

L573 defines a \(69{,}431{,}718{,}702{,}602{,}833{,}040{,}578{,}557\)-word
sparse-comb family at the corner cell. A conductor prime reduces each
\((h,t)\) slice to one residue class in \(r\bmod(p-1)\). Nonexceptional
classes are nonintegral modulo \(p\); exceptional progressions begin at
\(r\ge154\) and are placed inside a one-cent perturbation of one of 25
certified bases, hence are also nonintegral. The statement then claims that
**every** member's fixed point lies in one of those 25 unit intervals.

The count, modular sieve, first exceptional representative, liveness window,
and exceptional-progression nonintegrality survived independent attack. The
all-member unit-interval consequence does not.

## L573 (b) Checklist

- **"almost all" quietly upgraded to "all": hit.** The interval enclosure is
  proved for the exceptional progressions and then stated for every family
  member.
- **induction that presupposes termination: not applicable.**
- **probabilistic or averaging heuristics presented as proofs: passed.** The
  count and residue computations are exact.
- **circular use of a statement equivalent to Collatz: passed.** The
  divisibility test is a necessary cycle condition, not an assumed cycle kill.
- **exceptional sets dropped from density arguments: hit in the analogous
  finite-set form.** The nonexceptional members with small \(r\), which never
  enter the one-cent tail argument, disappear from the final interval claim.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  passed.** The sign site is the integer demand \(\Delta\mid S(w)\), and the
  saturation control correctly disables it at \(c=\Delta\).
- **finite verification (~2^71) cited as more than base-case coverage:
  passed for the primary theorem.** The residue-class argument is uniform;
  the controls are not used as its proof.
- **convergence of a relaxed or averaged system standing in for the actual orbit:
  not applicable.**
- **Model-class transport instead of entailment: not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances:
  hit.** The uniform tail estimate has the explicit hypothesis \(r\ge145\);
  the concluding all-member interval sentence drops it.
- **Consequence sentences are claim surfaces: hit.** “Every member's \(x\)
  therefore lies in one of 25 unit intervals” is false independently of the
  preceding nonintegrality theorem.
- **Sequence quantifiers carry inventory bounds in the claim text: passed.**
  The \((h,t,r)\) box and residue period are explicit; the defect is the
  dropped tail condition, not an unstated infinite inventory.
- **Reproducibility notes are claims: passed for the fresh entry point.** It
  printed 337,650 classes and the exact pinned totals; all three fresh output
  files were byte-identical to the committed snapshots.
- **Verdict words spelled in full: passed in this report.**
- **Certified-bracket functions fail loudly: passed.** The fixed directed
  series raises on a failed lambda sandwich and all claimed base margins enter
  an exit-determining check.
- **A harness leg with no failing input is decoration: hit for the final
  consequence.** The author checks exceptional bases and zero integral
  survivors, but no exit-determining condition asks whether a nonexceptional
  small-\(r\) member lies in the 25 intervals. Thus the reported all-pass line
  is insensitive to that false clause.

## L573 (c) Weakest steps

1. **Crossing expansion.** Relative to the all-one word, a surplus at level
   \(s\) contributes \(G(s)=2^s3^{K-s}-2^K\), doubled by each earlier surplus.
   For the 91 nonfinal simple surpluses this gives
   \[
   \frac{S}{3^K}
   =1+q^t+2q^r\sum_{j=0}^{89}(2q^h)^j-2^{91}q^K.
   \]
   Direct small-word calculation and modular checks support this identity.
2. **Residue completeness.** With \(p\mid\Delta\), primitive
   \(z=2/3\bmod p\), and \(D_h\ne0\), \(p\mid S\) is one class in
   \(r\bmod(p-1)\). The verifier's full forward-log permutation recovered all
   337,650 classes, minimum first representative 154 at \((5846,11)\), and
   the exact exceptional total. This load-bearing step survived.
3. **Exceptional enclosure.** Only exceptional progressions use
   \(r\ge154\), hence have rear tail \(<1/100\). Combined with
   \(b_t\in(n_t+1/100,n_t+99/100)\), they lie in
   \((n_t,n_t+1)\). Nothing in this argument encloses a nonexceptional member
   with \(r<145\).

## L573 (d) Strongest attack

Choose the admissible member \((h,t,r)=(2,2,16)\). Its positive rear tail is
\[
R=2Tq^{16}\sum_{j=0}^{89}(2q^2)^j
  >2\lfloor T\rfloor q^{16}
  =\frac{1472594141654944482236956672}{43046721}>1.
\]
The certified base satisfies \(b_2>n_2+1/100\), so
\(x=b_2+R>n_2+1\). Since \(b_t\) strictly decreases with \(t\), \(n_2+1\)
is the largest upper endpoint of the 25 listed base intervals. This member is
in none of them. The attack succeeds against the exact consequence sentence;
it fails to refute the narrower primary conclusion “every member is
nonintegral,” whose two-part modular/Archimedean proof survived.

## L573 (e) Dependencies

The primary fixed-cell theorem consumes L2, live at tier 2, for the closure
identity and L370, live at tier 1, for word-rung terminology; the composition
clause consumes L229, live at tier 1. L119 and L183, named inside that
composition, were live at tier 1. No row was stale.

The page-level candidate-relevance clause cites L575 batch-internally. Under
the strict batch rule this citation does **not** pass, because L575 is
refuted-as-stated in the prior verdict. Under the fragment reading, the corner
caps actually consumed by that clause were independently re-derived and are
not touched by L575's counterexample. The strict reading governs promotion;
the fragment reading merely records why the primary fixed-cell proof does not
collapse. L573 is independently refuted in either reading.

## L573 Verdict

**refuted-as-stated.** The primary nonintegrality theorem survived the strongest
attacks, but the statement's all-member 25-unit-interval consequence is false.
Its page-level L575 citation also cannot clear the strict batch dependency rule
after L575's verdict.

## L574 (a) Restatement

L574 expands any word by the multiset of its deviation levels. Theorem G
isolates a simple first level \(t\), certifies
\(T(1+q^t)\) off the integers, and budgets all later levels plus the terminal
correction inside that unit interval. It supplies a depth-1 staircase and
large combinatorial lower bound. Corollary G2 moves the second simple level
into the base \(T(1+q^t+2q^{t'})\), claims liveness forces \(t\le28\), and
calls all 10,395 pairs \(2\le t<t'\le400\) live, certified, and complete.

Theorem G, its depth-1 staircase, and its coverage count survived. The claim
that all 10,395 depth-2 pairs are live is false.

## L574 (b) Checklist

- **"almost all" quietly upgraded to "all": not applicable in the density
  sense.** The relevant over-upgrade is a necessary liveness cap turned into
  an exact finite inventory.
- **induction that presupposes termination: not applicable.**
- **probabilistic or averaging heuristics presented as proofs: passed.** All
  intended comparisons are deterministic.
- **circular use of a statement equivalent to Collatz: passed.**
- **exceptional sets dropped from density arguments: not applicable.**
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  passed.** The saturation base becomes an exact integer, so the certificate
  correctly does not transport.
- **finite verification (~2^71) cited as more than base-case coverage:
  passed as a category.** The depth-2 target is itself finite; its error is
  testing the wrong predicate, not extrapolating beyond a checked range.
- **convergence of a relaxed or averaged system standing in for the actual orbit:
  not applicable.**
- **Model-class transport instead of entailment: not applicable.**
- **Uniformity over an infinite family asserted from finitely many instances:
  passed for Theorem G.** Its word-uniform conclusion follows algebraically
  from stated hypotheses. The depth-2 count is finite.
- **Consequence sentences are claim surfaces: hit.** “Exactly 10395 pairs are
  live,” “complete,” and “10395 unit intervals” are separately false
  consequence surfaces.
- **Sequence quantifiers carry inventory bounds in the claim text: hit.** The
  inventory \(t\le28,t'\le400\) is only a necessary outer box. The text omits
  the realizability/liveness predicate when converting that box into an exact
  live count.
- **Reproducibility notes are claims: hit.** Theorem-G documentation advertises
  25 checks, but its fresh log has 24 PASS rows. More importantly, the
  depth-2 rerun reproduces 10,395 only because it labels every pair in the
  outer box live without testing liveness.
- **Verdict words spelled in full: passed in this report.**
- **Certified-bracket functions fail loudly: hit.** `depth2.py` records
  straddling intervals instead of failing the leg, uses an `assert` for the
  floor certificate, and has no final condition requiring zero straddles or
  any claimed census value.
- **A harness leg with no failing input is decoration: hit.** The source says
  verbatim `Exits 0 always`. It emits zero PASS/FAIL assertions and cannot fail
  if the pair count, worst pair, distance floor, or staircase endpoints differ
  from the statement.

## L574 (c) Weakest steps

1. **Theorem-G interval decomposition.**
   \[
   x=T\!\left(1+\sum_{m=1}^J2^{m-1}q^{s_m}-2^Jq^K\right)
     =b_t+\text{tail}-\text{corr}.
   \]
   G2 gives tail \(<1/100\); G3 gives
   \(\text{corr}\le2^{-90}(1+T)<2^{-15}<1/100\). The certified base margins
   then imply \(n_t<x<n_t+1\). This step survived.
2. **Depth-1 staircase and count.** Exact binary-search thresholds reproduce
   \(P_2=150,P_{91}=302\). The gap-removal bijection gives
   \(25\binom{K-489}{90}\), a 1,692-digit integer. This step survived.
3. **Depth-2 liveness classification.** From \(t'>t\), one gets the necessary
   upper envelope \(q^t+2q^{t'}\le(7/3)q^t\), hence \(t\le28\).
   Necessity does not make every \(t'\le400\) live. The author performs no
   second test and this is the earliest unsupported implication.

## L574 (d) Strongest attack

For any Corollary-G2 covered word, its positive tail is
\(<\operatorname{dist}(b,\mathbb Z)\le1/2\), while the correction is
subtracted. Using only the proved coarse bound \(T<2^{74}\),
\[
x-F
<2^{74}\!\left(q^{28}+2q^{400}\right)+\frac12
<221648310657874608
<2^{58}.
\]
Thus \((t,t')=(28,400)\), which the 10,395-row inventory calls live, cannot be
live. With the sharp certified upper \(T<\lfloor T\rfloor+1\), reverse exact
enumeration rules out 741 of the 10,395 pairs; even the coarse \(2^{74}\)
bound rules out 368. The attack succeeds. It does not refute the base
off-integer calculation for the outer-box pairs or Theorem G at depth 1.

## L574 (e) Dependencies

The fixed-cell identity consumes L2, live at tier 2. Word-rung and population
terminology use L370, live at tier 1. The conditional 92-cycle reading uses
L229, live at tier 1, with its named L119/L183 inputs also live at tier 1. No
consumed row was stale.

The page's candidate-vacuity discussion cites L575 batch-internally. Strictly,
that citation fails because L575 did not pass this report. The narrower corner
cap it uses survived independent recomputation, but fragment survival is not a
same-batch pass. L574 is independently refuted by its own depth-2 count under
either reading.

## L574 Verdict

**refuted-as-stated.** The depth-2 “exactly 10395 live pairs” clause and its
complete/10,395-interval consequences are false, and the load-bearing census
leg is explicitly non-failing decoration. The depth-1 theorem remains a
surviving fragment only.

## L576 (a) Restatement

For each continued-fraction convergent \((q_j,p_j)\) of \(\log_2 3\), L576
starts from the standard cyclic word \(s_j\). A defect transfers one unit
between the two letters adjacent to a seam, so two defects at distinct seams
change exactly two cyclic height coordinates while preserving length and total
weight. The claim says that no such formal two-defect sequence has
\(D_j=2^{p_j}-3^{q_j}\) dividing its Bohm--Sontacchi numerator at any
\(j\ge4\), without requiring the changed letters to stay positive. At \(j=3\)
it asserts only the letter-valid version and identifies four formal,
letter-invalid hits. The cycle corollary uses divisibility necessity and
rotation transport; the magnitude-two, one-seam part of metric area two is
expressly outside scope.

The dossier tries to prove this by collapsing the two perturbation monomials
against either \(D_{j-1}\) or, when \(a_j=1\), \(D_{j-2}\); normalizing the
result in three staircase frames; bounding each of its three monomials below a
quarter of \(|D_j|\); and certifying nonzero residue modulo \(2,3,\) or \(4\).
Finite levels close by scan, while Lemmas SZ and CV are intended to make this
uniform.

## L576 (b) Checklist

- **"almost all" quietly upgraded to "all": not applicable.** No density or
  almost-everywhere premise appears.
- **induction that presupposes termination: passed.** The standard-word
  recursion is finite at each fixed level, and the EIM tail's discrete
  \(t\)-argument has an explicit base and positive step margin.
- **probabilistic or averaging heuristics presented as proofs: not
  applicable.** Every claimed mechanism is deterministic.
- **circular use of a statement equivalent to Collatz: passed.** The
  divisibility obstruction and continued-fraction estimates do not assume
  cycle exclusion.
- **exceptional sets dropped from density arguments: not applicable.** There
  is no density argument or exceptional set.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  not applicable.** The cycle corollary uses the exact integer
  Bohm--Sontacchi equation, not a shift conjugacy.
- **finite verification (~2^71) cited as more than base-case coverage: hit.**
  The only machine validation of the SZ/CV case tree is finite
  (\(j=6,7,8\)), while the proof invokes SZ uniformly for every higher level.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not applicable.** No relaxed dynamics is used.
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system or certificate-class extension is classified.
- **Uniformity over an infinite family asserted from finitely many instances:
  hit.** Lemma SZ is the all-level bridge, but its conditions are stated
  without proof and checked only at finite levels. The stated imported
  \(\theta\)-bound does not even supply one displayed constant.
- **Consequence sentences are claim surfaces: hit.** The cycle corollary's
  transport is sound conditional on Theorem A2, but Theorem A2 is not proved
  by the dossier, so the unconditional “no integer periodic orbit” sentence
  is likewise unsupported.
- **Sequence quantifiers carry inventory bounds in the claim text: passed.**
  Levels \(j\ge4\), distinct cyclic seams, both signs, the \(j=3\)
  letter-valid exception, and the omitted magnitude-two component are all
  stated explicitly.
- **Reproducibility notes are claims: hit.** The proof relies on exhaustive
  \(j=3,4\) scans, but `evidence/main.py` begins at \(j=5\).
  `cond_check()` only prints values and its return is not incorporated into
  the driver verdict. The claimed “verbatim” analytic implementation replaces
  the displayed margins by the stronger common threshold
  \(3^x\ge49q_{j+1}\).
- **Verdict words spelled in full: passed in this report.** The dossier
  verdict below is written `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** No capped
  enclosure routine supplies the proof; the continued-fraction and tail checks
  use exact, terminating integer comparisons.
- **A harness leg with no failing input is decoration: hit in the author
  evidence.** `cond_check()` cannot turn the aggregate result red, and the
  entry point has no \(j=3,4\) leg. The verifier legs fail on any hit at
  \(j=4,5,6\), on a letter-valid \(j=3\) hit, or when the 3.47 margin is
  repaired to a value that actually clears the coarse bound.

## L576 (c) Weakest steps

1. **Collapse and normalization.** A seam move changes one height and hence one
   summand of \(\rho\). Rotation transport gives
   \(2^{h_i}\rho(\operatorname{rot}_i w)\equiv3^i\rho(w)\pmod D\);
   multiplication by \(D_{j-1}\), followed by L372's Wronskian, yields the
   stated three-monomial collapse. The two-step identity follows by expanding
   \(s_j=s_{j-1}^{a_j}s_{j-2}\); at \(a_j=1\),
   \(\gcd(D_j,D_{j-2})=1\). These exact steps survived direct reconstruction.
2. **SZ's dominant H2a term.** In the H2 frame the Wronskian monomial's
   certificate term is
   \[
   4\,2^{p'-2-V_1}3^{s_2+1}.
   \]
   From only the dossier's declared
   \(V_1\ge s_1\alpha-2.1\), \(p'=q'\alpha+\theta'\),
   \(|\theta'|\le1/12\), and
   \(|D|>0.3\,3^q/q_{j+1}\), the margin
   \(g\le q-q'-\log_3q_{j+1}-c\) proves this term at most \(|D|\)
   only if
   \[
   c\ge 1+\log_3(40/3)+(11/60)\log_3 2
     =3.473433\ldots.
   \]
   The dossier uses \(c=3.47\). Exactly,
   \(40^{300}2^{55}>3^{1041}\). No sharper imported \(\theta\)-fact or
   replacement estimate is proved. The same deficit appears at the 2.47
   D-double-prime margin.
3. **The other named seams.** The \(a_j=1\) lambda tie can only occur at
   seams \((q-1,q)\); its four sign cases reduce to W2 or W3 and term bounds
   \(24\,3^{q''},24|D''|,32|D''|\), so this attack did not produce a
   counterexample. The \(j-2\) instance of (S) is a legal re-indexing and
   already holds at the first boundary \(D_4=-7153\). Four EIM applications
   are also the correct count. However the displayed coefficients
   \(31290.07\) and \(13660.35\) are both rounded down from
   \(31290.0721\) and \(13660.35099\); the subsequent ceilings 93871 and
   40994 are large enough, so that bad line is repairable.

## L576 (d) Strongest attack

The counterexample search itself failed: a definition-first enumeration,
sharing neither collapse nor certificate code with the author, exhausted every
rotation, unordered pair of distinct seams, and sign pair through \(j=6\).
It found 20 rotation-labelled hits at \(j=3\), four per fixed rotation and all
letter-invalid, and zero hits among 3,168, 134,480, and 292,136 configurations
at \(j=4,5,6\).

The proof attack succeeded. Lemma SZ contains no derivation at all; the exact
calculation in part (c) shows that its advertised inputs fall short of its
3.47 condition. The author's code evades that boundary by using
\(\log_3 49\approx3.543\) and tests only finitely many levels. Thus neither the
page nor its evidence proves the uniform implication that carries every
\(j\ge9\). The preserved attack is
`harness/l576/proof_gap.py`; `harness/l576/check.py` is the structurally
disjoint finite reproduction. Each has a planted input described in the
README that reverses its verdict.

## L576 (e) Dependencies

At verdict filing, the sanctioned read
`git show main.collatz.g0:math/lemmas.md` showed L328 and L372 proved at tier
1, with no `standing: stale` mark. L372 supplies the Wronskian, size,
balanced-height, rotation, and Bohm--Sontacchi facts; L328 supplies the
CF-denominator bound. The first legal \(j-2\) use of (S) is valid by
re-indexing L372. L576 has no batch-internal dependency and consumes no other
claim. Clause (e) passes; the failure is internal to the new SZ bridge.

## L576 Verdict

**refuted-as-stated (dossier verdict).** The pinned `_proof.md` does not prove
the uniform statement: a load-bearing all-level lemma is unsupported, one of
its declared constants does not follow from its declared inputs, and finite
checks cannot close the missing quantifier. This verdict is not a
counterexample to the underlying mathematical proposition, which remains open;
it answers the commissioned question whether this dossier proves it.

## Batch ordering

The binding order is L575 before L573 and L574, then L576. L575 was audited
first and is **refuted-as-stated**. L573 and L574 were then audited and are
each independently **refuted-as-stated**; neither can use L575 as a passing
batch-internal dependency. The narrower corner-cap fragment was recomputed only
to localize blast radius, not to alter the strict batch ruling. L576 was
audited last and is **refuted-as-stated on its dossier**; it cites only the
external L328/L372 rows and therefore has no batch-internal ordering edge.
All four docket rows now have parts (a)–(e) and a filed verdict in the binding
order.
