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

## Batch ordering

The binding order used here is **L591 first, L610 second**.  There is no
citation cycle.  L610's same-batch L591 edge was adjudicated only after
L591's full verdict was filed.

This iteration discharged L591 and L610 only.  The remaining docket rows are
carried forward explicitly, in order: **L611, L612, L613**.  Ordered spares
s1--s6 remain unreached and are not silently dropped.
