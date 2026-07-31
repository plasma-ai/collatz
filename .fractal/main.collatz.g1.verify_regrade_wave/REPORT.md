# Docket 7 verification report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_regrade_wave`
- **Frozen branch:** `main.collatz.g1`
- **Pinned commit:** `73184abac139bc17170eb233fae1fc499986b086`
- **Read discipline:** the corpus subjects below were extracted with
  `git archive 73184abac139bc17170eb233fae1fc499986b086` into this
  vehicle's `tmp/pin/`; no subject was read from a working-tree copy.
- **L591 subject:** `math/g1_tower/L591_linear_forms_import_row/_index.md`
  and the complete
  `math/g1_tower/L591_linear_forms_import_row/evidence/` tree.  The
  frozen row has no `_proof.md`.
- **L610 subject:** `math/g1_tower/L610_two_run_hop_ceiling/_index.md`
  and the complete
  `math/g1_tower/L610_two_run_hop_ceiling/evidence/` tree, including
  `evidence/verify/`.  The frozen row has no `_proof.md`.
- **L611 subject:**
  `math/g1_tower/L611_ess_uniform_count_import_row/_index.md` and the
  complete `math/g1_tower/L611_ess_uniform_count_import_row/evidence/`
  tree, including `evidence/verify/`.  The frozen row has no
  `_proof.md`.
- **L612 subject:** `math/g1_tower/L612_low_low_hop_census/_index.md`,
  `math/g1_tower/L612_low_low_hop_census/_proof.md`, and the complete
  `math/g1_tower/L612_low_low_hop_census/evidence/` tree, including
  `evidence/verify/`.
- **L613 subject:**
  `math/g1_tower/L613_pair_uniform_census_rate/_index.md`,
  `math/g1_tower/L613_pair_uniform_census_rate/_proof.md`, and the
  complete `math/g1_tower/L613_pair_uniform_census_rate/evidence/` tree,
  including `evidence/verify/`.
- **Repair records read:**
  `.fractal/main.collatz.g1.verify_supply_package/REPORT.md` and
  `.fractal/main.collatz.g1.verify_repair_wave/REPORT.md`.
- **Ledger context:** the pinned `math/lemmas.md`; at verdict filing, the
  single sanctioned live read was
  `git show main.collatz.g1:math/lemmas.md`.
- **Published carriers checked:** Ddamulira--Luca--Rakotomalala,
  arXiv `1707.07229v1`, PDF p. 2; de Weger, *Algorithms for
  Diophantine Equations*, CWI Tract 65, printed pp. 31--32; and
  Bugeaud--Laurent, *Journal of Number Theory* 61 (1996), Theorem 3.
  The first two retrieved files had exactly the card's SHA-256 values.
  The currently served Bugeaud--Laurent author PDF was used only for
  semantic fidelity because its bytes do not equal the card's historical
  pin.
- **L611 published carriers checked:** Evertse--Schlickewei--Schmidt,
  *Annals of Mathematics* 155 (2002), Theorem 1.1;
  Evertse--Győry, *Compositio Mathematica* 66 (1988), Theorem 1; and
  Evertse, arXiv `math/0312235v1`, pp. 1--3.  Freshly obtained bytes of
  all three had exactly the card's SHA-256 values.
- **Independent harness:** all preserved programs and rerun instructions
  are under
  `.fractal/main.collatz.g1.verify_regrade_wave/harness/`.

## Independence

- At first PREPARE, command output showed a committed-clean worktree, no
  `MERGE_HEAD`, no conflicts, and no merge commit in
  `main.collatz.g1..HEAD`.
- The first merge-base output was the pin
  `73184abac139bc17170eb233fae1fc499986b086`.  At EXECUTE it had moved
  outward to `feb09986867711b084c04919f66299d232593df0`, this vehicle's
  unchanged sole post-pin seed commit.  Its sole parent is the pin, its
  diff adds only this verifier's
  `.fractal/main.collatz.g1.verify_regrade_wave/` seed, and the parent
  branch had incorporated that seed.  No parent commit entered this
  worktree.  This is the standing pre-adjudicated outward-integration
  case, not an upstream merge.
- `git cat-file` printed that the pin still resolves as a commit.
- `git archive` printed success and the extraction contained 65 regular
  files.  All subject reads named in the Header came from that extraction.
- The first subscription check found two late auto-wired subscriptions:
  IDs `241` (`outbox`) and `242` (`public`), both to
  `main.collatz.g1`.  Both were removed before any feed read.  The
  post-removal and final pre-verdict subscription commands printed `[]`.
- Inbox metadata printed zero unread and zero total at both the opening
  and final pre-verdict checks.  **Inbox-arrival UUIDs: none.**  No inbox
  body or feed was opened.
- Finding radio UUID `6074226C` was outbound only and did not alter the
  sealed-inbox facts.
- At the L611 filing check, the merge-base remained
  `feb09986867711b084c04919f66299d232593df0`, the pin still resolved as
  a commit, a fresh archive extraction of all three remaining rows and
  both repair reports compared byte-identically with `tmp/pin/`, the
  subscription command printed `[]`, and inbox metadata again printed
  zero total.
- L612 finding radio UUID `C372B548` was outbound only.  Immediately
  before the L612 verdict, inbox metadata still printed zero total and
  the subscription command still printed `[]`.
- L613 finding radio UUID `37E61C1C` was outbound only.  Immediately
  before the L613 verdict, the merge-base was still
  `feb09986867711b084c04919f66299d232593df0`, the pin still resolved as
  a commit, no merge was present above the parent branch, inbox metadata
  printed zero total, and the subscription command printed `[]`.
- Report-ready radio UUID `A09A3071` was sent to the commissioning parent
  only after all five verdicts and the explicit spare hand-up were filed.
  It was outbound only.

## L591 (a) Restatement

L591 imports three explicit lower-bound carriers and exposes their usable
specializations.

1. Its archimedean block quotes the displayed Matveev-lineage theorem with
   the carrier's literal positive-integer \(A_j\) convention, derives an
   additive lower bound with first-power \(\log(eB)\), and specializes it
   to two logarithms and to
   \[
   |r\log 3-s\log 2-\log(b/a)|
   \]
   for coprime unequal positive odd \(a,b\).
2. Its Yu/de Weger block states the complete hypotheses and constants of
   Lemma 2.6, including the \(n\leq7\) versus \(n\geq8\) constant seam,
   and records the \(p=2\) specialization only under the printed Kummer
   and coefficient-order hypotheses.
3. Its Bugeaud--Laurent block states the two-log \(p\)-adic theorem,
   specializes it to \(v_2(3^d m-1)\) when \(m\) is not a power of \(3\),
   and closes the dependent power-of-three face by exact LTE.
4. Interfaces C1--C3 package the consecutive-endpoint form, demanded
   valuations, and an effective ceiling for each fixed positive type
   \(2^a\mu=3^b\mu'+c\).
5. The degenerate ledger excludes vanishing forms and, in repaired item 5,
   says a fixed \(c=0\) type has at most one exponent pair.
6. The card also carries source pins, two annotations, significance,
   verification, standing, and roadmap notes.  Those notes are part of
   this verification subject.

## L591 (b) Checklist

The checklist labels below are copied from
`wiki/nodes/verify.md`, section “Audit checklist — the canonical failure
modes.”

1. **"almost all" quietly upgraded to "all";** — **not applicable.**
   The imported universal statements retain every printed hypothesis.
2. **induction that presupposes termination;** — **not applicable.**
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**
4. **circular use of a statement equivalent to Collatz;** — **passes.**
   L381 is used only for the explicitly declared bridge sign-site, and no
   Collatz conclusion is imported.
5. **exceptional sets dropped from density arguments;** — **not
   applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes for the mathematical imports.**  The card correctly says
   the finite driver does not prove the imported theorems.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes.**  Uniformity comes from the published quantified
    theorems and symbolic specialization, not the finite batteries.
11. **Consequence sentences are claim surfaces** — **fails.**  The
    Significance consequence denies every corpus dependency, while
    statement item 3, `depends_on`, and Current standing all declare the
    L381 consumption.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  The fixed-type quantifier fixes
    \((\mu,\mu',c)\), and repaired item 5 proves rather than assumes
    uniqueness.
13. **Reproducibility notes are claims** — **fails.**  The documented
    default evidence run records source-byte checking as skipped but
    emits a scope sentence claiming that source bytes were certified.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **passes.**  The
    logarithm routines use explicit remainder bounds and do not return a
    cap artifact.
16. **A harness leg with no failing input is decoration** — **passes.**
    The four independent mutations fail respectively at
    \((a,b,r,s)=(1,3,1,1)\), \(m=5\), \(d+r=2\), and
    \((\mu,\mu',a,b)=(3,2,2,2)\).

Under the two pointed-to home disciplines, deduplication is not applicable.
The evidence-tests-its-own-clauses discipline fails at the same two surfaces:
the author evidence tests neither the contradictory dependency sentence nor
the truth of its own unconditional scope string.

## L591 (c) Weakest steps

1. **Archimedean specialization.**  For (A.4), choose
   \((\eta_1,\eta_2,\eta_3)=(3,2,a/b)\) and exponents
   \((r,-s,1)\).  Thus
   \[
   \log(\eta_1^r\eta_2^{-s}\eta_3)
     =r\log3-s\log2-\log(b/a),
   \]
   so the sign is correct.  The literal integer choices
   \(A_1=2,A_2=1,A_3=\lceil\log\max(a,b)\rceil\) dominate all three
   printed height quantities.  Since \(\max(a,b)\geq3\),
   \(2A_3<4\log\max(a,b)\); and
   \(24\log3\log2>16\), which absorbs the displayed specialization
   constant.  The source carrier itself prints positive integers for
   \(A_j\).  The additive derivation retains first-power \(\log(eB)\).
2. **Independent/dependent \(2\)-adic split.**  The pair \(3,1/m\) is
   multiplicatively independent exactly when the positive odd \(m\) is
   not a power of \(3\).  Substitution
   \(p=2,D=f=g=1,b_1=d,b_2=1\) in the source theorem gives the displayed
   coefficient \(48/(\log2)^4\).  If \(m=3^r\), exact LTE gives
   \[
   v_2(3^{d+r}-1)=
   \begin{cases}
   1,&d+r\ \text{odd},\\
   2+v_2(d+r),&d+r\ \text{even}.
   \end{cases}
   \]
3. **Fixed \(c=0\) type.**  Two solutions for fixed
   \((\mu,\mu')\) would divide to
   \(2^{a-a'}=3^{b-b'}\).  Unique factorization forces both exponent
   differences to vanish.  Thus repaired item 5 is correct; no affine
   family remains.

The source-fidelity read matched the A, B, and C theorem hypotheses,
factors, and branch conditions on the rendered primary carrier pages.

## L591 (d) Strongest attack

The import mathematics survived the source comparison, hand derivation, and
the independent arithmetic leg.  The claim nevertheless fell on two literal
surfaces.

First, the card says, “The row consumes no corpus claim.”  But its own
degenerate-ledger item 3 consumes L381, its frontmatter declares L381, and
Current standing calls L381 the statement's real consumption.  Both cannot be
true.  This is not an inferred dependency: it is an internal contradiction in
the frozen card.

Second, the fresh documented author command

```sh
python3 .fractal/main.collatz.g1.verify_regrade_wave/tmp/author_runs/L591_73_1/main.py \
  --output .fractal/main.collatz.g1.verify_regrade_wave/tmp/author_runs/L591_73_1/fresh_results.json
```

printed 23 `PASS` lines.  Reading its JSON printed
`source_bytes_verified = SKIPPED: frozen PDFs not supplied`, while the same
payload's unconditional scope string says the finite checks certify source
bytes.  The page's prose correctly distinguishes manifest checking from
`--frozen`; the generated reproducibility note does not.

The preserved reproducer
`harness/audit_l591_surface.py` printed both contradictions as
`REFUTATION_REPRODUCED`.  The independent mathematical leg
`harness/verify_l591_math.py` printed ten `PASS` checks using Darboux
integral bounds and a positive exponential series, structurally disjoint from
the author's atanh route.  Each of its four mutations printed `RESULT FAIL`
and exited 1.

## L591 (e) Dependencies

The sanctioned live-ledger read at verdict filing found L381 and L328 meeting
the external-premise threshold with blank stale fields.  L381 is genuinely
consumed in degenerate-ledger item 3; L328 serves the equal-ratio
archimedean slice.  The Ddamulira--Luca--Rakotomalala, de Weger, and
Bugeaud--Laurent imports are cited published sources, not ledger rows; their
statements and specialization hypotheses were checked directly.

Thus part (e) does not independently fail L591.  It does, however, confirm
that the card's sentence denying all corpus consumption is false.

## L591 Verdict

**refuted-as-stated.**

The imported theorems, their danger-site specializations, consumer
interfaces, and repaired degenerate item 5 survived.  The full frozen subject
did not: it contains a direct dependency contradiction and a fresh generated
reproducibility note that claims source-byte certification on a run that
explicitly skipped it.

## L610 (a) Restatement

L610 starts from the exact plus-lane anchor-hop identity
\[
m'2^{d'+g}=3^dm+(2^g-1),\qquad A=d'+g,
\]
and derives the positive real linear form and the binary block identity for
\(3^dm\).  For endpoint mantissas \(m,m'\leq M\), it combines:

1. an L591(C.2)/(C.3) cap for the carry exponent \(g\);
2. an unequal reduced-ratio pinch from L591(A.4), with L328 on the equal
   face;
3. a monotone envelope \(R_M\), a universal explicit fixpoint ceiling
   \(\Psi_0(M)\), and the range-specific bound
   \(d\leq9.4\cdot10^{13}\lambda_M\) for \(M\leq10^{100}\);
4. a monotone refinement toward the envelope crossover;
5. a C-to-T value-transfer lemma, an orbit count and value threshold; and
6. a single-sided low-landing floor with first-power logarithmic loss.

The repaired notes expressly limit the old `c_hi`/`c1_hi` author legs to
upper-enclosure claims, point to the adopted Leg A for the needed lower
enclosures, and state all L591-consuming conclusions as conditionals on
repaired (A.4), (C.2), and (C.3).

## L610 (b) Checklist

1. **"almost all" quietly upgraded to "all";** — **passes.**  Every
   unequal/dependent/equal face is retained.
2. **induction that presupposes termination;** — **passes.**  The C-to-T
   indexing induction is finite at each \(k\) and assumes no orbit
   termination.
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**
4. **circular use of a statement equivalent to Collatz;** — **passes.**
   Divergence is a stated hypothesis only for the orbit consequence; no
   recurrence conclusion is smuggled in.
5. **exceptional sets dropped from density arguments;** — **not
   applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**  The bit and valuation identities are direct
   integer identities.
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes for the mathematical proof.**  The universal ceiling comes
   from the imported bounds and exact endpoint/slope proof; the finite
   sweep is explicitly a falsifier battery.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes.**  The \(M\)-uniform linear bound is certified by endpoint
    monotonicity and a global slope bound, not the eight displayed sample
    conductors.
11. **Consequence sentences are claim surfaces** — **passes on the repaired
    mathematical surfaces.**  No surviving consequence reasserts the old
    upper-enclosure certification.  Part (e), separately, fails.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  The \(M\leq10^{100}\), \(d\leq10^{100}\), tested-conductor,
    bounded-bank, and divergent-orbit scopes are stated where used.
13. **Reproducibility notes are claims** — **passes.**  All four documented
    author/keeper entry points were rerun; their printed counts and
    limitations matched the repaired notes.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **passes.**  The
    adopted lower-enclosure implementation raises on invalid domains and
    carries directed rational intervals; the repair no longer uses an
    upper endpoint as a lower certificate.
16. **A harness leg with no failing input is decoration** — **passes.**
    The verifier's `carry-minus` mutation fails identity (0.1) first at
    \(2^4-1\), tuple \((d,m,d',m',g)=(4,1,1,3,4)\).  The adopted keeper's
    three mutations also fired.

Under the two pointed-to home disciplines, deduplication is not applicable.
The evidence-tests-its-own-clauses discipline passes for the repaired
interval-direction and conditionality surfaces.

## L610 (c) Weakest steps

1. **The two-sided pinch.**  Dividing
   \(h=\gcd(m,m')\), \(a=m/h\), \(b=m'/h\), the carry is divisible by
   \(h\).  On \(a\ne b\),
   \[
   -\log f=d\log3-A\log2-\log(b/a),
   \]
   so repaired L591(A.4), \(H(a,b)\leq\lambda_M\), and
   \(\max(d,A)<B_M(d)\) give (2.2).  On \(a=b\), necessarily \(m=m'\);
   multiplying L328's rational approximation bound by \(d\log2\)
   gives the exponent \(133/10\) in (2.3).  L591(C.2) covers precisely
   non-powers of \(3\), while (C.3) covers powers of \(3\), so no face is
   dropped.
2. **The fixpoint and linear ceiling.**  From
   \(t<c(A+\log t)^2\), the function
   \(t/(A+\log t)^2\) is increasing on the relevant domain.  At
   \(4c(A+\log c)^2\), the inequality
   \(v\geq\log4+2\log v\) with \(v=A+\log c\geq21\) closes the
   contradiction.  The adopted keeper computes \(c\) from lower
   enclosures, proving \(\log c\geq11\); this is exactly the direction
   missing from the old author legs.  For the linear ceiling, increasing
   \(\lambda\)-pieces are bounded at \(\log10^{100}\), decreasing pieces
   at \(\log2\), and the exact upper-right slope beyond
   \(9.4\cdot10^{13}\lambda\) is below \(\log3\).
3. **The source floor and orbit bridge.**  If
   \(y=\log\max(m,2)\leq d\), then \(\max(d,A)<6d\); combining the
   common carry cap with (A.4) yields \(y\geq Z/C\).  If \(y>d\), the
   same conclusion follows from \(C>\log3\) and \(Z\leq d\log3\).
   Endpoint monotonicity gives the filed epsilon and tail constants.
   Independently, the explicit index \(j(k)\) proves that every T value
   is a C-subsequence value and every skipped C value is \(3t_k+1\);
   boundedness and distinctness therefore transfer exactly.

## L610 (d) Strongest attack

The direct repair attack did **not** reproduce the docket-5
interval-direction defect.  The frozen author `main.py` and
`resolve_recheck.py` still compute `c_hi_at_1`/`c1_hi`, but the repaired
card now says exactly that those upper enclosures cannot prove a lower
threshold.  The adopted `evidence/verify/main.py` independently proves the
needed lower thresholds with lower enclosures.

Fresh printed results were:

- `main.py`: all 15 named checks `PASS`; least certified
  \(5\cdot10^{11}\)-grid coefficient \(9.4\cdot10^{13}\); the
  \(7.5\cdot10^{13}\) control false; `RESULT PASS`.
- `two_run_sweep.py --seed-max 100000 --step-cap 500000`: 100,554
  seeds, 1,888,645 anchor hops, 695,100 eligible hops, both mutation
  counts exactly as stated, `RESULT PASS`.
- `resolve_recheck.py`: `36/36 certificates hold`, `RESULT PASS`.
- `verify/main.py --leg all --mutation none --small-seed-max 750
  --saturation-max-n 2000 --max-raw-steps 50000
  --max-anchor-hops 300`: 27 Leg-A, five Leg-B, and five Leg-C passes,
  including all three saturation families, `RESULT PASS`.  Its three
  assigned mutation commands each exited 1.

The verifier's structurally disjoint
`harness/verify_l610_inverse.py` generated 1,557 tuples backwards from
landing data and 759 saturation tuples algebraically from source-bank
parameters.  The author's route walks T forward from seeds; the verifier's
route factors the landing-side integer and cannot share a forward-transition
or orbit-deduplication bug.  Every exact identity, bit-run, valuation, gcd,
and face check passed.

The strongest successful attack is instead the binding dependency attack:
L591 is earlier in this batch and is **refuted-as-stated** above.  L610 cites
L591 as a load-bearing batch-internal premise.  The batch rule admits that
edge if and only if L591 passes.  It did not.

## L610 (e) Dependencies

The live-ledger read found external rows L29, L328, and L379 meeting the
external-premise threshold with blank stale fields.  Their hypotheses were
also checked at the use sites:

- L379 supplies only the exact anchor-hop identity;
- L328 supplies the equal-face approximation bound with the required
  \(d\geq1\);
- L29 supplies distinctness and escape only after the explicit C-to-T
  bridge and the divergent-orbit hypothesis.

L591 is batch-internal and was verified first.  Although the exact fragments
(A.4), (C.2), and (C.3) survived this verifier's mathematical attacks, the
frozen L591 claim itself did not pass.  The contract says a same-batch
citation satisfies part (e) **if and only if the cited claim itself passes**.
Therefore L610 fails part (e).  Fragment survival is recorded above but does
not rewrite the frozen dependency edge.

## L610 Verdict

**refuted-as-stated.**

**Fleet-critical repaired-card finding:** the old interval-direction defect
does not reproduce, the Leg-A lower route stands, the L591 conditionals are
stated, and the mathematical two-run ceiling survived.  Nevertheless the
full claim fails the mandatory batch-internal dependency check because its
earlier cited row L591 is refuted-as-stated in this same report.

## L611 (a) Restatement

For an algebraically closed characteristic-zero field \(K\), an integer
\(n\geq1\), a rank-\(r\) subgroup
\(\Gamma\leq(K^\times)^n\), and nonzero coefficients \(a_i\), L611 imports
the Evertse--Schlickewei--Schmidt estimate
\[
 \#\left\{x\in\Gamma:\sum_{i=1}^n a_i x_i=1,\ 
   \sum_{i\in I}a_i x_i\ne0\ 
   (\varnothing\ne I\subseteq\{1,\ldots,n\})\right\}
 \leq \exp\!\left((6n)^{3n}(r+1)\right).
\]
The estimate is uniform in the coefficient tuple, not in \(n\) or \(r\).

Separately, for a finitely generated extension \(F/\mathbb Q\) and a
finitely generated subgroup \(G\leq F^\times\), the row imports the
Evertse--Győry coefficient-uniform qualitative bound \(C_1(n,G)\) for
nondegenerate weighted unit-equation solutions in \(G^n\), expressly
recording that the general \(n>2\) bound is not explicit.

For an endpoint-only \(W\)-hop consumer it supplies only the substitution
\[
 n=r=2W+1,\qquad
 B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),
\]
so \(B_1=\exp(4\cdot18^9)\).  The consumer still owes a fixed group of
rank at most \(2W+1\), exact ESS nondegeneracy, and word injection.  Neither
import bounds heights, positions, a last solution, or an onset index.

The accompanying card notes additionally assert that:

- the three source pins identify the Annals primary, the 1988 precursor,
  and the 2004 self-citation carrier;
- the Annals primary uses \(\{1,\ldots,n\}\), while the carrier literally
  prints \(\{1,\ldots,r\}\) in equation (1.3); the repaired card discloses
  that typo and takes its convention only from the primary;
- passing to an algebraic closure does not lose a solution or enlarge the
  required rank bound;
- the default evidence authenticates the shelved ESS bytes and reports the
  two optional files skipped, while `--frozen` authenticates all three;
- finite evidence checks identity, algebraic specialization, and controls,
  not the published proofs;
- L591 is only a provenance-discipline comparison, not a premise;
- the cited lower bounds retain rank dependence, the named Rémond
  improvement is not imported, no novelty is claimed, and no cycle-side
  emptiness or location conclusion is drawn.

## L611 (b) Checklist

1. **"almost all" quietly upgraded to "all";** — **passes.**  ESS
   Theorem 1.1 is universal in the nonzero coefficients at fixed
   \((n,r)\).  The carrier's separate outside-finitely-many-classes result
   is described but never substituted for ESS.
2. **induction that presupposes termination;** — **not applicable.**
   There is no orbit-termination induction.
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**  The bounds are cited deterministic theorems and
   the specialization is exact algebra.
4. **circular use of a statement equivalent to Collatz;** — **not
   applicable.**  The row is a Diophantine count interface.
5. **exceptional sets dropped from density arguments;** — **not
   applicable.**  No density claim appears, and the row explicitly
   refuses to locate counted solutions.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes.**  The card says the finite batteries do not prove the
   imported theorems.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes.**  Coefficient-uniformity is source-literal; dependence on
    \(n,r\), or \(G\) is retained.  The \(W\)-formula is symbolic, not an
    extrapolation from four computed values.
11. **Consequence sentences are claim surfaces** — **passes.**  The
    pre-repair false “same convention” sentence is gone.  The repaired
    consequence names both index sets, calls the difference a carrier
    typo, and makes the Annals primary alone authoritative.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  The consumer obligations and every dependence on
    \(n,r,G,W\) are explicit.
13. **Reproducibility notes are claims** — **passes.**  The documented
    default run printed nine `PASS` lines, a literal optional-source
    `SKIPPED`, 3,106 hops, and
    \(\log B_1=793437161472\).  The complete frozen run printed ten
    `PASS` lines, including all-source authentication.  The adopted
    verifier printed `checks: 9/9` and all three documented mutations
    printed `RESULT FAIL`.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **not applicable.**
    The row uses exact integers and rationals, with no capped bracket
    routine.
16. **A harness leg with no failing input is decoration** — **passes.**
    The new independent leg fails when the seam disclosure is removed,
    when \(r+1=4\) is mutated to \(3\), and when the carry sign is
    reversed; the last mutation first fails on \(2^{64}-1\).

Under the two pointed-to home disciplines, merged-orbit deduplication is not
applicable to this import row.  The evidence-tests-its-own-clauses discipline
is met for the repair surface by
`harness/verify_l611_repair.py`: changing the disclosed seam makes that leg
red, while digest checks bind its semantic read to all three cited files.

## L611 (c) Weakest steps

1. **Source transcription and repaired seam.**  The authenticated Annals
   text defines nondegeneracy using every nonempty
   \(I\subseteq\{1,\ldots,n\}\), then states
   \(A(n,r)=\exp((6n)^{3n}(r+1))\) and says the bound depends only on
   \(n,r\).  The authenticated 2004 carrier instead literally prints
   \(\{1,\ldots,r\}\).  Since an \(n\)-term sum cannot be indexed beyond
   \(n\), this is a carrier typo; the repaired card now says exactly that
   and does not use the carrier as its convention.  The 1988 primary
   separately gives \(C_1(n,G)\), coefficient independence, and the
   stated nonexplicit \(n>2\) qualification.
2. **Specialization.**  Substituting \(n=r=2W+1\) into the ESS exponent
   gives the displayed \(B_W\).  At \(W=1\),
   \(4\cdot18^9=793437161472\).  A rank at most \(2W+1\) suffices because
   the displayed bound is increasing in the rank parameter; the card
   correctly leaves rank, group membership, nondegeneracy, and injection
   to its consumer.
3. **Count-only scope.**  A finite number of solutions supplies neither
   their heights nor their ordinal locations.  The lower-bound examples
   cited on the card are compatible with fixed-\((n,r)\)
   coefficient-uniformity, and the Rémond sentence is explicitly a named
   possible substitute rather than a consumed theorem.

## L611 (d) Strongest attack

The strongest attack was to replay the exact pre-repair source-fidelity
refutation against the repaired bytes.  All three source files were obtained
independently and matched their manifest digests.  Independent text extraction
found \(\{1,\ldots,n\}\) in the Annals primary and the literal
\(\{1,\ldots,r\}\) in carrier equation (1.3).  Unlike the earlier card, the
frozen repaired card prominently states both facts, explains why the latter
is a typo, and takes the convention from the former alone.  The old
refutation therefore does not reproduce.

I also attacked the default evidence's “source identity” scope sentence as a
possible hidden all-source claim.  It does not survive as a refutation:
the card, evidence index, JSON details, and terminal output all distinguish
the always-checked ESS source from the two optional files and print
`SKIPPED` when those files are absent.  Supplying the complete authenticated
directory makes the extra check pass.

The structurally disjoint leg is
`harness/verify_l611_repair.py`.  The author's route uses a direct power and
walks shortcut orbits forward; this leg authenticates and semantically reads
the sources, uses repeated multiplication for \(B_1\), and generates twelve
boundary hops by closed-form anchor jumps.  It printed `checks: 9/9`,
`RESULT PASS`.  The three named mutations each exited 1, so the leg is not
decoration.

## L611 (e) Dependencies

At filing time,
`git show main.collatz.g1:math/lemmas.md` was captured with SHA-256
`21b45b3a080e4f8c2bac1cc8f4ab3a0470c1c8e7d2ec4431bbddee066bcbef13`.
L611's `depends_on` field is empty.  ESS, Evertse--Győry, and the 2004
carrier are published sources, not ledger rows; their statements and
hypotheses were checked directly.

L591 is expressly a discipline comparison only, while L580 and L5 occur only
in contextual source/wall notes.  No assertion from any of them bears the
imported count.  Thus there is no external or batch-internal premise to fail
part (e).

## L611 Verdict

**refutation-failed.**

The repaired carrier-seam disclosure matches the authenticated sources, the
ESS and Evertse--Győry transcriptions and specialization survived, all
reproducibility notes reran as stated, and no load-bearing dependency was
found.

## L612 (a) Restatement

Fix a divergent positive shortcut-\(T\) orbit, enumerate its L379 anchors
in all-anchor order, and write \(m_k\) for the odd mantissa at anchor \(k\).
For integers \(M,K\geq1\), L612 sets
\[
 q_M=\left\lceil\frac M2\right\rceil,\qquad
 B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right),
\]
\[
 C_M(K)=q_M^2\sum_{W=1}^{K}B_W.
\]
Conditional on L580(b)'s endpoint-only bridge, nondegeneracy, ratio
recovery, and visit-once assembly, and on L611's repaired ESS import:

1. for each fixed \(W\), at most \(q_M^2B_W\) whole-orbit pairs
   \((k,k+W)\) have both endpoint mantissas at most \(M\), hence at most
   \(C_M(K)\) such pairs have span at most \(K\);
2. every length-\(N\) anchor window, regardless of starting index, has
   at most \(C_M(K)\) close low-low pairs and at most
   \(\lceil N/(K+1)\rceil+C_M(K)\) low anchors;
3. for \(0<\epsilon\leq1\),
   \[
   K_\epsilon=\lceil2/\epsilon\rceil,\qquad
   N_\epsilon=\left\lceil
     2(C_M(K_\epsilon)+1)/\epsilon
   \right\rceil
   \]
   is an explicit uniform-window modulus for low-bank fraction
   \(<\epsilon\); and
4. among the first \(R\) consecutive low-bank return gaps, at most
   \(C_M(K)\) are at most \(K\).  The associated quantile threshold
   tends to infinity if low-bank anchors occur infinitely often.

The row consumes divergence only for visit-once injection, uses no H1
hypothesis, and claims no coordinate height, effective last exception,
pointwise onset index, moving-bank result, or pd-substream transfer.

The repaired significance note correctly says the density modulus is on the
\(B_{K_\epsilon}\) scale, never the \(B_1\) scale: even at
\(\epsilon=1\), \(K_\epsilon=2\), so \(B_2\) occurs.  The card also says,
as literal current-standing facts, that its two carriers are “both tier 0”
when read live and that L580 is an out-of-batch “tier-0 carrier.”  Those
sentences are part of the frozen subject.

## L612 (b) Checklist

1. **"almost all" quietly upgraded to "all";** — **passes for the
   mathematics.**  ESS counts all nondegenerate tuples for each endpoint
   pair, and the whole global exception budget is retained.
2. **induction that presupposes termination;** — **not applicable.**
   Only a prescribed finite \(W\)-hop identity is iterated.
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**
4. **circular use of a statement equivalent to Collatz;** — **passes.**
   Divergence is an explicit hypothesis, not a derived conclusion.
5. **exceptional sets dropped from density arguments;** — **passes.**
   All close-pair exceptions remain in \(C_M(K)\), which is carried into
   every window and return-gap inequality.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**  The bridge is an integer anchor identity.
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes.**  Both evidence pages say the finite batteries prove
   neither ESS nor a divergent-orbit quantifier.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes.**  The proof is symbolic in \(W\), with \(B_W\)'s
    dependence explicit; finite \(W\leq4\) checks are only falsifiers.
11. **Consequence sentences are claim surfaces** — **fails.**  The
    frozen statement says both cited carriers are “both tier 0” when
    read live, and the dependency note again calls L580 a tier-0
    carrier.  Both the frozen ledger at the same pin and the filing-time
    parent ledger print tier column `1` for L580, with no stale mark.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  \(M\) is fixed before the density limit; every start
    position follows the modulus; the return-gap limit requires an
    infinite low-bank inventory.
13. **Reproducibility notes are claims** — **passes.**  The author driver
    printed all twelve named `PASS` lines, 8,000 windows at each of four
    widths, subsum totals \(5000,5000,1000,500\), and late-exception
    index 1000.  The adopted verifier printed `checks: 12/12`,
    `RESULT PASS`; all four documented mutations exited nonzero.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **not applicable.**
    All decisions use exact integers or `Fraction`.
16. **A harness leg with no failing input is decoration** — **passes.**
    The verdict leg turns red when the stale standing sentences are
    reconciled; its modulus and carry mutations also turn red, with the
    carry first failing at \(2^{64}-1\).  The adopted verifier's four
    independent mutations also fire.

Under the two pointed-to home disciplines, merged-orbit deduplication is not
applicable: this is a deterministic occurrence injection, not a hypothesis
test over seed ensembles.  The author and adopted evidence watch every
algebraic/combinatorial seam they claim to check, but do not read the live
ledger; `harness/audit_l612_repair.py` supplies the missing red-on-false
standing-sentence check and reproduces the defect.

## L612 (c) Weakest steps

1. **Fixed group, rank, and injection.**  Dividing L580(b)'s
   \(2W+2\)-term identity by \(m_03^{D_0}\) gives \(2W+1\) ESS
   variables \(x_*,x_i^+,x_i^-\).  Their valuation exponents are linear
   in the \(2W+1\) word parameters, and
   \[
   x_0^+=3^{-d_0},\quad
   x_i^-/x_i^+=2^{g_i},\quad
   x_{i+1}^+/x_i^-=(2/3)^{d_{i+1}},\quad
   x_*/x_{W-1}^-=2^{d_W}
   \]
   recover the word.  Thus the image group has the advertised rank and
   words inject into ESS tuples.  A vanishing subset containing the
   normalized-away term has a nonempty vanishing complement, so L580
   nondegeneracy transfers in both directions.  There are exactly
   \(q_M^2\) ordered odd endpoint pairs, and word plus source mantissa
   fixes the source integer; visit-once then bounds occurrences.
2. **Uniform window modulus.**  Partition a window into
   \(\lceil N/(K+1)\rceil\) blocks.  If block \(b\) contains \(r_b\)
   low anchors, all its \(\binom{r_b}{2}\) pairs have distance at most
   \(K\), and
   \(r_b\leq{\bf1}_{r_b>0}+\binom{r_b}{2}\).  Summation gives the
   displayed window bound.  With \(K_\epsilon=\lceil2/\epsilon\rceil\),
   \(1/(K_\epsilon+1)<\epsilon/2\); the stated \(N_\epsilon\) makes the
   remaining term at most \(\epsilon/2\).  The repaired scale note is
   exact: \(K_1=2\) and
   \(\log B_2=6\cdot30^{15}
     =86093442000000000000000\).
3. **Return gaps do not locate exceptions.**  Each short consecutive
   return is a distinct globally counted pair, so only finitely many
   occur for fixed \(K\).  This proves the qualitative gap limit, but a
   pattern of arbitrarily many gaps \(3\) followed by one gap \(1\)
   places the sole exception arbitrarily late.  The no-effective-onset
   scope is therefore correct.

## L612 (d) Strongest attack

The docket-5 \(B_1\)-scale refutation does **not** reproduce.  The repaired
card explicitly computes \(K_\epsilon\geq2\), states that every modulus
contains \(B_2\), gives both exact logarithmic exponents, and retains the
\(q_M^2\) dependence.  The fixed-group normalization, complement-side
nondegeneracy, word injection, window quantifier order, and return-gap
scope also survived hand derivation and both fresh evidence routes.

A different card-surface attack succeeds.  The subject twice claims that
L580 is on the tier-0 rung “read live.”  Direct parsing of the ledger row at
the frozen pin and at verdict filing returns `1` in that column both times.
This is not a pending-grade dual reading and not a historical quotation; one
false occurrence is in the statement itself and the other is in the current
dependency disclosure.

The verdict-bearing reproducer is `harness/audit_l612_repair.py`.  It reads
the card and both ledgers directly, rederives \(K_1=2\), checks twelve exact
modulus inequalities, and generates all twelve standing boundary hops by
closed-form endpoints.  It printed `checks: 4/4` and
`REFUTATION_REPRODUCED`.  Its `reconcile-standing` input removes exactly
the false surface and makes the leg fail; `shrink-modulus` and `carry-sign`
also fail.

The lot's structurally disjoint mathematical reproduction is additionally
the adopted `evidence/verify/main.py`: unlike the author's forward
shortcut-orbit walk, rational Gaussian elimination, and bit-mask
enumeration, it uses closed endpoint jumps, a valuation left inverse, and
subset-by-cardinality enumeration.  It printed 12/12 on 48 prefixes and
131,064 packing cases.

## L612 (e) Dependencies

The filing-time sanctioned command was
`git show main.collatz.g1:math/lemmas.md`; its snapshot has SHA-256
`21b45b3a080e4f8c2bac1cc8f4ab3a0470c1c8e7d2ec4431bbddee066bcbef13`.
L612 declares `[L29, L379, L580, L611]`.

- L29 supplies visit-once distinctness and L379 supplies the anchor
  convention and hop identity.  Their live rows meet the external-premise
  threshold with blank standing fields.
- L580 supplies the bridge identity, nondegeneracy, ratio recovery, and
  visit-once assembly.  Contrary to L612's prose, its pinned and live rows
  meet the external-premise threshold with blank standing fields.
- L611 supplies ESS and \(B_W\).  It is batch-internal, was verified before
  L612, and has a `refutation-failed` verdict above, so the batch rule
  admits that edge.

L610 is positioning context, L591 is expressly disclaimed, and L600 names
an obstruction-class comparison; none is a hidden premise.  Therefore the
load-bearing conditional edges themselves satisfy part (e).  The verdict
comes from the card's false description of one edge's standing, not from a
failed mathematical premise.

## L612 Verdict

**refuted-as-stated.**

The repaired \(B_{K_\epsilon}\) modulus, fixed-span count, uniform window
law, return-gap quantile, and explicit conditional edges survived.  The full
frozen subject nevertheless falls on its twice-stated, ledger-contradicted
description of L580's standing.

## L613 (a) Restatement

Conditional on the expressly named L580(b), L611, and L612 carriers, L613
asserts the following six-part package.

1. For every \(W\geq1\) and every ordered odd endpoint pair \((a,b)\),
   at most
   \[
   B_W=\exp\!\left((6(2W+1))^{3(2W+1)}(2W+2)\right)
   \]
   positive exponent words satisfy the endpoint-only bridge identity.
   Equivalently, at most \(B_W\) depths in the vertical family
   \(2^d a-1\) land at \(b\) after \(W\) hops, and summing over
   \(b\leq M\) gives the factor \(\lceil M/2\rceil B_W\).
2. On a divergent orbit, each ordered mantissa pair occurs at separation
   \(W\) at most \(B_W\) times; divergence is consumed only to make source
   anchors visit-once.
3. If \(D\) values occur among any \(N+W\) consecutive mantissas, then
   \(N\leq D^2B_W\), and the \(W=1\) subwindow gives
   \(D\geq\sqrt{N/B_1}\).
4. Therefore every \(N+1\) anchor window contains a mantissa at least
   \(2\lceil\sqrt{N/B_1}\rceil-1\).
5. For every \(D,B\geq1\), an Eulerian circuit supplies a finite word of
   length \(D^2B+1\) in which every ordered pair occurs exactly \(B\)
   times.  The card uses this to show that pair multiplicity alone cannot
   improve the square-root record rate.  It additionally claims that the
   finite word's symbol multiplicities may be equal, while expressly
   denying any infinite-sequence onset or rarity conclusion.
6. It gives
   \(\log B_1=4\cdot18^9=793437161472\), and says the record exceeds \(M\)
   exactly when
   \[
   N/B_1>\left\lfloor\frac{M+1}{2}\right\rfloor^2.
   \]
   In particular, for even \(M=2h\) the repaired exact threshold is
   \(N/B_1>h^2\), not \(N/B_1>(h+\tfrac12)^2\).

The statement's carrier-standing sentence, all card notes, proof, evidence
notes, repair record, scope declarations, and roadmap are also within the
frozen subject.

## L613 (b) Checklist

1. **"almost all" quietly upgraded to "all";** — **passes for the
   mathematics.**  ESS uniformity and the bridge-word injection are
   universal at fixed \(W,a,b\); no exceptional coefficient set is
   suppressed.
2. **induction that presupposes termination;** — **not applicable.**
   No termination induction appears.
3. **probabilistic or averaging heuristics presented as proofs;** —
   **not applicable.**  The census is deterministic counting.
4. **circular use of a statement equivalent to Collatz;** — **passes.**
   The orbit clauses are conditional on divergence and prove only census
   and record bounds.
5. **exceptional sets dropped from density arguments;** — **not
   applicable.**  No density conclusion is taken from the finite
   Eulerian object after the repair.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   — **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;**
   — **passes.**  The evidence page confines its batteries to finite
   algebraic and combinatorial seams.
8. **convergence of a relaxed or averaged system standing in for the actual orbit.**
   — **not applicable.**
9. **Model-class transport instead of entailment** — **passes after the
   finite-scope repair.**  The card now says explicitly that a rotated
   finite circuit is not an infinite-sequence model.
10. **Uniformity over an infinite family asserted from finitely many instances**
    — **passes for (a)--(d).**  The infinite uniformity is inherited from
    the coefficient-uniform ESS carrier and exact injection, not from
    the sampled grids.
11. **Consequence sentences are claim surfaces** — **fails.**  Clause
    (e) and the proof both assert that the extremal linear word's symbol
    multiplicities may be equal.  Its length is \(D^2B+1\), which is not
    divisible by \(D\) for any \(D>1\).  The statement and Current
    standing also say that all three carriers are on ledger column `0`
    read live, while L580's pinned and live row has `1`.
12. **Sequence quantifiers carry inventory bounds in the claim text** —
    **passes.**  \(W,N,D,B,M,t\), the finite-word scope, and every
    multiplicity budget are quantified in the statement.
13. **Reproducibility notes are claims** — **fails.**  The fresh author
    run did print fourteen PASS lines and the adopted verifier did print
    24/24, as documented.  But the card's statement-fidelity note says
    every quantifier and constant was traced with “no orphan claims,”
    while neither route checks equal symbol multiplicities; both check
    pair counts only.
14. **Verdict words spelled in full** — **passes in this report.**
15. **Certified-bracket functions fail loudly** — **passes.**  The
    decimal price is explicitly separated from the exact rational
    enclosure, whose keeper check fails rather than returning a cap.
16. **A harness leg with no failing input is decoration** — **passes.**
    The verdict leg fails on the exact `near-equal` repair, on the old
    even-\(M\) threshold at \(M=2\), on removal of the finite-only scope,
    and on the wrong carry sign at \(2^{64}-1\).

Merged-orbit deduplication is not applicable: the only orbit assembly uses
L29 visit-once explicitly.  The evidence-tests-its-own-clauses discipline
fails on the equal-multiplicity sentence.  Both frozen evidence routes can
remain green when that false sentence is present.

## L613 (c) Weakest steps

1. **From words to a coefficient-uniform pair count.**  For fixed endpoint
   mantissas, L612's normalized \(2W+1\)-tuple belongs to a fixed group of
   rank \(2W+1\), and the coefficients alone carry the endpoints.
   L580(b)'s valuation ladder rules out every proper vanishing subsum.
   ESS therefore gives at most \(B_W\) normalized tuples.  The adjacent
   ratios
   \[
   N_i/P_i=2^{g_i},\qquad
   P_{i+1}/N_i=(2/3)^{d_{i+1}}
   \]
   and the two endpoint ratios recover the entire exponent word, so no
   extra multiplicity is lost.  Distinct source depths give distinct
   words.  On an orbit, L29 visit-once makes occurrences inject into
   those words.
2. **Diversity, record, and repaired price.**  The \(N\) pairs
   \((m_i,m_{i+W})\) inside an \(N+W\) window use at most \(D^2\) pair
   types, each at most \(B_W\) times, proving \(N\leq D^2B_W\).  The
   advertised \(B_1\) inequality is not an invalid comparison
   \(B_W\leq B_1\): apply the already proved \(W=1\) count to any
   \(N+1\) subwindow.  The \(D\) distinct odd values have maximum at
   least \(2D-1\).  Finally
   \[
   2\lceil\sqrt{N/B_1}\rceil-1>M
   \iff
   N/B_1>\lfloor(M+1)/2\rfloor^2,
   \]
   so the repaired even-\(M=2h\) threshold \(h^2\) is exact.
3. **Eulerian saturation and its endpoint imbalance.**  The complete
   directed multigraph with \(B\) copies of every edge has balanced
   degree \(DB\), so an Euler circuit gives the claimed pair inventory
   and length.  But in any such *linear* vertex word, each symbol occurs
   \(DB\) times among positions \(0,\ldots,L-2\), by outgoing-edge
   counts, and \(DB\) times among positions \(1,\ldots,L-1\), by
   incoming-edge counts.  Hence the first and last symbols coincide.
   The repeated endpoint occurs \(DB+1\) times in the full word and
   every other symbol occurs \(DB\) times.  Equality is impossible for
   every \(D>1\).  The repaired finite-versus-infinite scope otherwise
   says exactly what the construction proves.

## L613 (d) Strongest attack

The docket-5 defects do **not** reproduce: direct algebra confirms the new
even-\(M\) threshold, and the card no longer treats a rotated finite circuit
as an infinite sequence.  The author evidence freshly printed fourteen PASS
lines, including 7,020 bridge words, 260 vertical trials, 4,680 full
proper-subsum scans, 108 windows, and the finite Eulerian pair inventory.
The adopted structurally disjoint verifier freshly printed 24/24 using FKM
Lyndon concatenation rather than the author's Hierholzer walk; all six of
its documented mutations exited 1.

A stronger finite-object attack refutes the repaired card.  Clause (e) and
the proof assert equal symbol multiplicities for a word of length
\(D^2B+1\).  For \(D>1\),
\[
D^2B+1\equiv1\pmod D,
\]
so equality is impossible even before using the pair inventory.  The
edge-incidence argument above sharpens the contradiction to the forced
inventory \((DB+1,DB,\ldots,DB)\).  The smallest case \(D=2,B=1\) has
length five; exhaustive enumeration finds four admissible words, the first
being \(00110\), with symbol counts \(3\) and \(2\).

The verdict-bearing program is `harness/audit_l613_repair.py`.  Its route is
structurally disjoint from both frozen generators: a general incidence
invariant and lexicographic enumeration of all 32 binary length-five words,
plus exact rational threshold witnesses and closed-form boundary endpoints.
It printed `checks: 4/4` and `REFUTATION_REPRODUCED`.  The exact
`near-equal` repair makes the refutation leg red.  The independent
`old-even-threshold`, `infinite-overreach`, and `carry-sign` inputs also exit
1, with first witnesses \(M=2\), the missing finite-only sentence, and
\(2^{64}-1\), respectively.

Exact rerun commands and all mutation commands are in `harness/README.md`;
printed transcripts are preserved under `tmp/author_runs/L613_73_2/` and
`tmp/harness_runs/L613_73_2/`.

## L613 (e) Dependencies

The filing-time sanctioned command was
`git show main.collatz.g1:math/lemmas.md`; its snapshot has SHA-256
`21b45b3a080e4f8c2bac1cc8f4ab3a0470c1c8e7d2ec4431bbddee066bcbef13`.
L613 declares `[L29, L379, L580, L611, L612]`.

- L29 supplies visit-once distinctness, L379 supplies the anchor
  convention and hop identity, and L580 supplies the endpoint-only bridge
  carrier.  Their live rows meet the external-premise threshold.  The
  card's separate assertion that L580 has ledger column `0` is false.
- L611 is batch-internal, was verified before L613, and has a
  `refutation-failed` verdict above; that edge is admitted.
- L612 is batch-internal, was verified before L613, and has a
  `refuted-as-stated` verdict above.  Under the binding batch rule, this
  edge does not pass part (e), even though the fixed-group normalization,
  rank, nondegeneracy, and visit-once components that L613 names survived
  L612's mathematical audit.

Thus L613 has both a failed batch dependency and two independent defects in
its own frozen subject: the false equal-multiplicity sentence and the false
live-standing description.

## L613 Verdict

**refuted-as-stated.**

The repaired even-\(M\) threshold and finite/infinite scoping survive, as do
the conditional pair count, diversity, record law, and Eulerian pair
inventory.  The full subject is nevertheless false: its finite extremal word
cannot have equal symbol multiplicities for any \(D>1\).  Its L612 dependency
also fails the stated batch rule.

## Batch ordering

The binding order used here is **L591 first, L610 second, L611 third,
L612 fourth, L613 fifth**.  There is no citation cycle.  L610's same-batch
L591 edge was adjudicated only after L591's full verdict was filed.  L611
has no batch-internal premise; L612's L611 edge was adjudicated only after
L611's verdict; L613's L611/L612 edges were adjudicated only after both
earlier verdicts.

All five docket rows are discharged.  Capacity did not reach the ordered
spares, which are handed up explicitly rather than silently dropped:

1. `post_tape_entry_theorem`;
2. `clearance_conditioned_wall`;
3. `whole_history_weld_escape` (Proposition \(\Delta\));
4. `collision_firing_boundary`;
5. `undercut_clearance_dictionary`;
6. L614 `supply_side_positional_saturation`.
