---
name: report
desc: Verdict-bearing report for the frozen L594-L596 verification docket.
tags: []
sources: []
created: 2026-07-30T03:44:55Z
updated: 2026-07-30T03:44:55Z
---

# report

## Header

**Status:** FILED — per-claim verdicts below use the filing-time parent-ledger
bytes identified in the dependency sections.

- Verify vehicle: `main.collatz.g1.verify_mint_wave_b`.
- Author branch: `main.collatz.g1`.
- Pinned commit:
  `70354aa19b6aa4987e52373e1a79f5f6dce4df49`.
- Rooted frozen paths read:
  - `math/g1_tower/L594_exit_regime_r1_r2/_index.md`
  - `math/g1_tower/L594_exit_regime_r1_r2/_proof.md`
  - `math/g1_tower/L594_exit_regime_r1_r2/evidence/`
  - `math/g1_tower/L595_pd_pair_three_log_exclusion/_index.md`
  - `math/g1_tower/L595_pd_pair_three_log_exclusion/_proof.md`
  - `math/g1_tower/L595_pd_pair_three_log_exclusion/evidence/`
  - `math/g1_tower/L596_coset_minimum_duality_lemma/_index.md`
  - `math/g1_tower/L596_coset_minimum_duality_lemma/evidence/`
- Preserved verifier harness: `harness/`, with exact rerun instructions in
  `harness/README.md`.
- Fresh author outputs:
  `harness/logs/L594_author_main.log`,
  `harness/logs/L595_author_main.log`, and
  `harness/logs/L596_author_main.log`.
- Structurally disjoint verifier outputs:
  `harness/logs/L594_direct_census.log`,
  `harness/logs/L595_delta_star.log`,
  `harness/logs/L595_pd_pairs.log`, and
  `harness/logs/L596_duality_scan.log`, with corresponding RED controls.

## Independence

- Inbox arrival UUID `8CCBCD98` was listed passively in both boundaries and at
  EXECUTE opening and final filing, but never opened, replied to, or acted on.
  Its metadata identifies a priority-6 commissioning message from
  `main.collatz.g1`; its subject is not KILL/STOP. No other inbox UUID arrived
  before filing.
- `fractal radio subs --json` printed `[]` at EXECUTE opening and final filing,
  agreeing with PREPARE's empty table. No channel was subscribed before filing.
- PREPARE's `git status --porcelain` printed nothing. At filing, `git status
  --short --branch` names only this node's report/harness/plan files; no
  claim-bearing path is changed. `MERGE_HEAD` is absent, and
  `git log --merges --format='%H' main.collatz.g1..HEAD` prints zero hashes.
- `git merge-base HEAD main.collatz.g1` printed
  `70354aa19b6aa4987e52373e1a79f5f6dce4df49`, identical to the recorded
  first-boundary baseline and the pin. Current HEAD is
  `256215a65b2c1097a852179b4e38cdd360c186c8`; the parent tip is
  `50899090312dc8f9b7c58a5a8370ece59bca76c8`. The invariant merge-base and
  zero merge-commit count show that no parent byte entered this branch.
- `git rev-parse --verify
  70354aa19b6aa4987e52373e1a79f5f6dce4df49^{commit}` printed the pinned hash.
- A fresh full artifact was read through `git archive` from that pin into
  `tmp/artifact_37_2/`, never from a claim working tree. The tar contained
  7,172 entries and 4,494 regular files and had SHA-256
  `07792a07d490397282b03c4509ab1272eb6861986453d226c50adbc36123069c`.
  The earlier 4,495 scratch count included an extraction-local `.pin` marker;
  it was not a tar member.
- L591 is outside this docket. Its ledger interface will be adjudicated only
  under L595(e); a parallel steward audits its fidelity. This vehicle did not
  wait on, read, or contact that steward.
- Outbound findings/calibration UUIDs are `D9FC74A6`, `469272FB`,
  `1600E686`, `BD5B73D0`, `FB035E55`, `EE1406E3`, and `CA82D75B`.
  `CA82D75B` expressly withdraws the two preceding L596 false-start radios;
  outbound sends do not open the sealed inbox.
- **Isolation disclosure for grading:** after the verdict text had been filed,
  an overbroad frozen-tree grep for the literal token \(c''\) printed one line
  from the sibling L428 pd-pair route (the same displayed \(\phi\) formula)
  and unrelated uses of that token elsewhere. No sibling narrative or proof
  was opened, and no verdict inference uses that output: the permitted L595
  card/proof search had already shown the undefined symbol and missing
  inversion. Nevertheless, the no-route/sibling rule is hard, so the
  command-level breach is disclosed, not waived. It was radioed as
  `DBF63484`; the commissioner decides whether this report must be rerun.

## L594 (a) Restatement

**Status:** FILED.

For consecutive plus-lane anchors, write the source and target as
\(x+1=2^d m\) and \(x'+1=2^{d'}m'\), with odd mantissas. If the intervening
halving gap is \(g\), THEOREM U gives
\[
  m'2^{d'+g}=3^d m+(2^g-1).
\]
L594 has two asserted parts.

First, at \(g=1\), any common divisor of \(m,m'\) divides the carry \(1\);
therefore consecutive gap-1 mantissas are coprime. The card then says that
adding this cofactor-divisibility condition locally cannot rescue the
near-critical cost laws killed by its gap-1 witness families. Beside this
mathematical assertion it records a finite census: 1,888,645 full-corpus anchor
hops with no cofactor failure, and a separately disclosed wild-subcorpus
stratification whose generator is not committed.

Second, the specified near-critical witnesses have \(g=1\), landing depth
\(d'=\lceil d\log_2 3\rceil\), and exact bank bracket
\(m'<m<4m'\). More generally, the near-critical regime itself requires
\(g=1\) and \(m'\le m\). If a divergent orbit eventually stayed in that
regime, its gaps would be bounded by \(1\) and its positive-integer mantissas
by the bank at the start of the tail. L579(iv) is invoked to exclude such a
tail. Hence the claim concludes that every divergent orbit has infinitely many
complement hops, while expressly making no density claim.

## L594 (b) Checklist

**Status:** FILED.

Canonical modes:

1. **“almost all” quietly upgraded to “all”: not found in the internal
   derivation.** The finite census remains explicitly finite. The all-divergent
   conclusion is obtained only by invoking the universal L579(iv), whose
   admissibility is separately failed under (e), not by upgrading the census.
2. **induction that presupposes termination: not applicable.** Neither part
   uses induction.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** The decisive comparisons are algebraic; the census is not
   used as proof of an infinite-orbit assertion.
4. **circular use of a statement equivalent to Collatz: not found.** R-2 is a
   conditional exclusion on already-assumed divergent orbits and does not
   infer the Collatz conclusion.
5. **exceptional sets dropped from density arguments: not applicable.** The
   card loudly disclaims exit density and concludes only infinitely many exits.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not applicable.** No shift-to-integer transport
   occurs.
7. **finite verification (~2^71) cited as more than base-case coverage: not
   found.** The proof and the census are separated, and the unreproducible wild
   subcorpus is disclosed rather than promoted into a machine-verified count.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** The asserted hop identities are for actual
   shortcut-\(T\) anchors.

Named patterns:

1. **Model-class transport instead of entailment: not applicable.** No axiom
   extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not found in the bracket derivation.** The executable witnesses are finite
   checks, but the bracket follows symbolically for every landing satisfying
   \(2^{d'-1}<3^d\le2^{d'}\). The divergent-tail conclusion is not supported
   by finite instances; it is supported only through L579(iv), which fails (e)
   in the current live read.
3. **Consequence sentences are claim surfaces: finding.** The narrow
   consequence “appending the cofactor divisibility hypothesis does not remove
   these witnesses” follows. The pinned statement's broader sentence “no
   cofactor-conditioned local law can price” the regime does not define the
   quantified class of laws or the price currency and is not entailed without
   restricting it to that narrow appending-hypothesis operation.
4. **Sequence quantifiers carry inventory bounds in the claim text: no drift
   found in R-2.** The inventory is an infinite tail of consecutive anchors on
   one divergent orbit. If it begins at \(N\), its bounds are explicitly
   \(G=1\) and \(M=m_N\); neither is claimed uniform across orbits.
5. **Reproducibility notes are claims: reproduced where reproducible.** The
   author driver printed the five pinned full-corpus totals exactly and every
   named check green. A direct-anchor reproduction independently obtained the
   same totals. The 16,632-of-152,980 wild-subcorpus count is expressly
   disclosed at `_index.md` lines 102–104 as not generated by committed code
   and was not falsely “reproduced.”
6. **Verdict words spelled in full: satisfied in this filed report.** Only
   `refutation-failed` and `refuted-as-stated` are used as verdict words.
7. **Certified-bracket functions fail loudly: no cap-artifact defect found.**
   The author's displayed logarithm brackets are decided by exact integer
   inequalities and have no iteration-cap return path; floats only render the
   already-certified endpoints. The verifier's reverse construction checks
   both sides of the landing-depth boundary by integers.
8. **A harness leg with no failing input is decoration: satisfied.** The direct
   census goes red at expected count 1,888,644; the gap-1 leg goes red when the
   forbidden hypothetical pair \((3,3)\) is injected; the reverse witness leg
   goes red when the landing target is shifted by \(+1\). The corresponding
   red logs are preserved.

## L594 (c) Weakest steps

**Status:** FILED.

1. **Cofactor extraction.** Put \(s=\gcd(m,m')\), \(m=sa\), and \(m'=sb\),
   with \(\gcd(a,b)=1\). Substitution into THEOREM U gives
   \[
     s\bigl(b2^{d'+g}-a3^d\bigr)=2^g-1.
   \]
   Thus \(s\mid 2^g-1\), and \(g=1\) gives \(s=1\). This proves coprimality.
   It also proves that merely appending this divisibility hypothesis cannot
   exclude a gap-1 witness. It does not, without a definition, quantify over
   every possible “cofactor-conditioned local law.”
2. **Witness bracket.** At the near-critical landing,
   \(2^{d'-1}<3^d<2^{d'}\); equality at the upper endpoint is impossible by
   unique factorization. With \(g=1\),
   \[
     m'=\frac{3^d m+1}{2^{d'+1}}<m,\qquad
     m=\frac{2^{d'+1}m'-1}{3^d}<4m'.
   \]
   The verifier reconstructed these witnesses in the reverse direction by
   choosing \(m'\bmod 3^d\), and the two neighboring landing levels break the
   corresponding two sides of the bracket.
3. **From no eventual tail to infinitely many exits.** If a divergent orbit
   had only finitely many exits, then after some anchor \(N\) every hop would
   have \(g_n=1\) and \(m_{n+1}\le m_n\). Hence
   \(g_n\le1\) and \(m_n\le m_N\) throughout that tail. Instantiating the
   stated universal L579(iv) with \((G,M)=(1,m_N)\) gives a contradiction.
   This quantifier step is valid conditional on L579(iv); its problem is the
   dependency warrant in (e), not the orbit-dependent choice of \(M\).

## L594 (d) Strongest attack

**Status:** FILED.

The strongest attack is the dependency-warrant attack. R-2 explicitly
consumes L579(iv), and the sanctioned parent-branch ledger read currently
records L579 with tier cell `0` — the freeze state the commissioning terms
disclose, unmoved at this read. Under a strict standalone reading of clause
(e), a tier-0 load-bearing citation fails the audit; the commissioning terms
route exactly this state to a dual (e) reading that the commissioner
classifies at filing, after the wave's cited-before-citing grading order
resolves. The attack therefore stands as a warrant-state finding on the only
step carrying the all-divergent tail exclusion — not as a mathematical
defect found in R-2's composition, and not by itself as a fall of the pinned
statement.

A second consequence-sentence attack also found a scope defect. The two-line
substitution supports the narrow “adding this hypothesis does not remove the
recorded witnesses” conclusion, but not the statement's undefined universal
over all cofactor-conditioned local laws. Both findings were radioed to the
commissioning parent.

The main attempted counterattack that failed was the concern that
\(M=m_N\) depends on the hypothetical orbit and so cannot instantiate L579.
That concern fails: L579(iv) is universally quantified over each fixed positive
integer \(M\), and after \(N\) is chosen, \(m_N\) is one such integer. A second
attack on “infinitely often” also failed conditionally: on an infinite anchor
stream, finitely many complement hops is exactly eventual residence in the
regime. Neither conditional success cures the dependency defect.

The home-page disciplines were checked outside the checklist line items.
Merged-orbit deduplication is irrelevant to a significance claim here: the card
reports a precisely specified per-seed/hop census and draws no statistical
inference. Evidence-clause coverage is adequate for the exact finite counts and
bracket examples, but no executable leg can supply the missing warrant for
L579(iv), and the broad local-law consequence has no independently falsifiable
definition.

## L594 (e) Dependencies

**Status:** FILED against parent-ledger blob
`359bff8a3ee398034daff54aa31a64a61fc5b632`.

- L379 is consumed for THEOREM U. The current sanctioned read records
  `status=proved`, tier cell `1`, and no stale mark.
- L579 is consumed for the only exclusion yielding R-2. The same read records
  `status=proved`, tier cell `0`, and no stale mark. Under a strict standalone
  application of report-contract clause (e), this is a load-bearing
  dependency failure. Under the commissioning terms' disclosed-wave reading,
  R-2 remains a conditional composition awaiting cited-before-citing
  classification. Both readings are filed; this verifier does not classify
  the wave.
- L577 supplies anchor terminology and the infinite-anchor frame; its current
  row also has tier cell `0`. To the extent its substantive block-tiling or
  recurrence assertions, rather than only well-defined terminology, are
  required, this is a second (e) failure. The elementary odd-run argument can
  supply the recurrence directly, but the card declares L577 in
  `depends_on`.
- L428 is open and is cited as the location of machinery, not needed as a
  premise: the cofactor formula is re-derived from L379 in L594's own proof.
  It therefore need not be classified as a consumed dependency for the
  elementary R-1 conclusion.

There is no batch-internal citation from L594 to L595 or L596. No outside row
moved between the freeze and this filing-time read.

## L594 Verdict

**Verdict: refutation-failed.**

Dual reading, per the commissioning terms (the consumed spine rows were
disclosed at tier 0 as of the freeze; the (e) read repeats at filing and the
commissioner classifies):

- **Mathematics:** the refutation attacks failed. R-1 is proved outright by
  the substitution; R-2 is a valid composition conditional on L579(iv); the
  strongest counterattacks (the orbit-dependent choice \(M=m_N\), the
  infinitely-often quantifier) failed.
- **Warrant state:** the sanctioned parent-branch ledger read records the
  consumed L579 at tier cell `0`, the unmoved freeze state. Under a strict
  standalone reading of clause (e) this fails the claim's audit until L579
  is promoted; the dual reading is filed for the commissioner to classify at
  filing against the wave's cited-before-citing grading order.
- **Scope finding:** the pre-colon universal "no cofactor-conditioned local
  law can price" is filed as a consequence-sentence finding; the card's own
  colon clause supplies the narrow appending-hypothesis reading, which the
  substitution does entail.

The two findings remain fully exhibited, but neither is a counterexample to the
pinned mathematical statement under its narrow colon-clause reading. This
vehicle makes no promotion.

## L595 (a) Restatement

**Status:** FILED.

Assume the archimedean C1 bound quoted in the statement from L591. For a
positive-clearance pd anchor \(p_n\), the next pd anchor is the canonical
clearance witness. Its pair-window exponents
\[
 O_n^w=\delta_n+O_n,\qquad \nu_n=\tau_n+\delta_{n+1}
\]
therefore obey the clearance and coefficient budgets. The pair ledger makes
\[
 \Lambda_n=O_n^w\ln3-\nu_n\ln2-\ln(m_{n+1}/m_n)
          =-\epsilon_n\ln2\ne0.
\]
If both endpoint mantissas are at most \(M\), C1 supplies the
polynomial-in-coefficient lower bound
\(\epsilon_n>(eB_n)^{-C_M}\), while the orbit-side financing rows supply the
exponentially small upper bound
\(\epsilon_n<1.74t_n2^{-0.4t_n}\). The displayed crossing definition of
\(\delta^*(M)\) makes those inequalities incompatible once
\(\delta_n\ge\delta^*(M)\). On the slice \(m_n=m_{n+1}\), C1 is not used:
L328 applied to \((p,q)=(\nu_n,O_n^w)\) gives
\(\epsilon_n>1/(360(O_n^w)^{13.3})\).

Under H1, \(Q_n\to\infty\) at every late pd anchor and
\(\delta_n\ge Q_n/5\), so for each fixed \(M\) two consecutive low mantissas
eventually cannot occur. The full pinned statement additionally advertises an
explicit quantitative lower rate
\[
 \max(\log_2m_n,\log_2m_{n+1})
 \ge \phi(Q_n),\qquad
 \phi(Q)=c''\,\frac{Q/5}{C\log_2(Q/5)}.
\]
It fences this as pair-max/density-one-half information about bank levels, not
per-anchor growth or increments.

## L595 (b) Checklist

**Status:** FILED.

Canonical modes:

1. **“almost all” quietly upgraded to “all”: not found in the collision
   engine.** Its universal conclusion is derived from the assumed C1
   inequality and per-anchor budgets, not from the finite harness.
2. **induction that presupposes termination: not applicable.** No induction on
   orbit termination appears.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** The pair argument is deterministic. “Density \(1/2\)” is the
   deterministic consequence that high-bank indices have gaps at most two.
4. **circular use of a statement equivalent to Collatz: not found.** H1 is an
   explicit hypothesis for the corollary, not inferred from this claim.
5. **exceptional sets dropped from density arguments: not applicable.** No
   measure-density exceptional set is discarded.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not applicable.** The proof uses actual integer
   anchor windows.
7. **finite verification (~2^71) cited as more than base-case coverage: not
   found as a proof step.** The finite evidence checks budget identities; the
   infinite exclusion is the analytic collision. The evidence-coverage wording
   is separately overbroad below.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** Every budget is stated on the actual
   shortcut-\(T\) window.

Named patterns:

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not found in the \(\delta^*(M)\) definition.** The verifier certified its
   real-function crossing, rather than extrapolating samples. The separate
   \(\phi\)-inversion gap is a missing derivation, not a finite-sample
   extrapolation.
3. **Consequence sentences are claim surfaces: finding.** The asserted
   “explicit” \(\phi\) contains an undefined, unquantified \(c''\), while the
   proof merely says “invert the monotone \(\delta^*(M)\).” The qualitative
   no-consecutive-low-pair consequence is proved; the displayed quantitative
   consequence is not. Also, the Significance sentence at pinned lines 96–100
   states the kill without its required Conditional qualifier.
4. **Sequence quantifiers carry inventory bounds in the claim text: no
   inventory drift found.** The sequence is the pd-anchor stream of one
   divergent orbit; \(M\) is fixed before \(\delta^*(M)\), and H1 supplies the
   eventually-always \(Q_n\to\infty\) quantifier. The defective \(\phi\) is
   not rescued by these correct quantifiers.
5. **Reproducibility notes are claims: one scope finding, no output
   mismatch.** The fresh author run reproduced all 12 checks, four mutation
   controls, 551,420 anchors, 76,196 positive-clearance pairs, and the
   72-block escape schedule. But “checks every budget leg the claim composes”
   is too broad: the author driver contains no \(\delta^*\) evaluation or
   \(\phi\)-inversion check.
6. **Verdict words spelled in full: satisfied.** The filed word appears below.
7. **Certified-bracket functions fail loudly: satisfied by the verifier
   reproduction.** `l595_delta_star.py` refuses undecided rational-log
   intervals; it does not return a bisection-cap artifact.
8. **A harness leg with no failing input is decoration: satisfied.** Shifting
   the certified \(\delta^*(3)\) target by \(+1\) produces RED; changing the
   pair-search threshold to \(1\) produces RED on
   \((7,0,4,3,1,7)\).

Commission-specific pins:

- **Conditionality:** the description, statement heading, and standing section
  say Conditional on C1, but the unqualified Significance sentence is
  stronger and is a finding.
- **Novelty embargo:** the literal no-novelty-language pin fails. The card has
  `External novelty` at line 135 and further `novelty` occurrences at lines
  141 and 148. These are cautionary rather than positive priority claims, but
  the commission forbids the language itself.

## L595 (c) Weakest steps

**Status:** FILED.

1. **Archimedean hypotheses.** On \(u=b/a\ne1\), reduction to lowest terms
   gives coprime positive odd \(a,b\), \(a\ne b\), and \(a,b\le M\).
   The coefficients are
   \((O_n^w,-\nu_n,1)\), all nonzero, with
   \(B=\max(O_n^w,\nu_n)\). The algebraic numbers
   \(3,2,a/b\) are positive rationals in degree-one field
   \(\mathbb Q\), none equal to \(0\) or \(1\). Their real natural-log
   branches and height
   \(h(a/b)=\ln\max(a,b)\le\ln M\) meet C1. The positive odd carry gives
   \(2^{\nu_n}m_{n+1}>3^{O_n^w}m_n\), so the linear form is nonzero.
   Thus the imported inequality applies with exactly the displayed \(C_M\).
   No missing multiplicative-independence hypothesis exists in this
   archimedean interface.
2. **The collision and threshold.** From the budgets,
   \[
     B_n<240\delta_n+150\log_2M+284,\qquad
     t_n<1.585\delta_n+\log_2M+1,
   \]
   while \(0.4t_n>(19/30)\delta_n\). Combining upper and lower
   \(\epsilon_n\)-bounds forces
   \[
   \frac{19}{30}\delta_n<
   \log_2(1.74(1.585\delta_n+\log_2M+1))
   +C_M\log_2(e(240\delta_n+150\log_2M+284)),
   \]
   contradicting the definition past \(\delta^*(M)\). Exact rational
   log intervals certify
   \(\delta^*(1)=35{,}951{,}313{,}184{,}772\),
   \(\delta^*(3)=259{,}805{,}692{,}301{,}158\), and
   \(\delta^*(9)=528{,}922{,}733{,}917{,}028\). The right derivative is
   decreasing and below \(19/30\) at each crossing, so the all-later
   quantifier is certified. On \(u=1\),
   L328 gives
   \[
     \epsilon_n=|O_n^w\log_2 3-\nu_n|
     >\frac1{360(O_n^w)^{13.3}},
   \]
   and only L328 supplies this Diophantine lower bound.
3. **H1 inversion.** For each fixed \(M\), H1 and
   \(\delta_n\ge Q_n/5\) eventually put every pair beyond
   \(\delta^*(M)\). This proves the qualitative pair-max divergence and the
   gaps-at-most-two statement. To prove the displayed rate one must set
   \(M=2^{\phi(Q)}\) and exhibit a numerical \(c''>0\) for which
   \(\delta^*(2^{\phi(Q)})\le Q/5\) beyond an explicit onset. Neither the
   value, its quantifier, the onset, nor the inequality is supplied. This is
   the earliest unsupported implication.

## L595 (d) Strongest attack

**Status:** FILED.

The strongest attack succeeded on the exact statement's quantitative
consequence. A full-card search finds \(c''\) only in the formula that calls
\(\phi\) explicit; `_proof.md` has only “invert the monotone
\(\delta^*(M)\).” Since changing \(c''\) changes both the truth range and the
onset, an unnamed symbol is not an explicit constant and the missing inversion
is load-bearing. The weaker qualitative consequence does not repair the
stronger displayed claim. This finding was sent to the commissioning parent as
UUID `BD5B73D0`.

The strongest mathematical attacks on the preceding engine failed:

- every C1/Matveev hypothesis checks under the actual instantiation;
- the \(u=1\) slice follows from L328 alone as its Diophantine input;
- the certified crossing exists and is unique, with the three exact minima
  above;
- the direct-anchor search found no failed prerequisite in 11,250
  positive-clearance pd pairs and includes all standing saturation skeletons.

Those finite checks are not offered as proof of the infinite claim. The
structurally disjoint route is named precisely: author evidence uses pointwise
orbit lists, per-time depth arrays, and suffix arrays and never evaluates the
threshold; the verifier uses direct anchor jumps plus a separate exact
rational-interval bisection. Pointwise-orbit, horizon, floating-log, and
threshold-search bugs cannot be shared.

The two home-page disciplines were also checked. No statistical significance
claim invokes merged-orbit data, so deduplication is inapplicable. Evidence
tests every listed local budget clause, and the new verifier leg tests
\(\delta^*\); the \(\phi\) clause still has no author leg and is exactly where
the proof gap lies.

## L595 (e) Dependencies

**Status:** FILED against parent-ledger blob
`359bff8a3ee398034daff54aa31a64a61fc5b632`.

- L328 supplies the \(u=1\) measure, L379 the hop/f-bracket, and L381 the pair
  ledger. The sanctioned read records each as `status=proved`, tier cell `1`,
  with no stale status.
- L577(B)/(E), L578(a)/(c)/(d), and L579(vi) are load-bearing. The read records
  each as `status=proved`, tier cell `0`, with no stale status. Under a strict
  standalone application of clause (e), these citations fail the dependency
  condition. Under the commission's disclosed-wave reading, the mathematical
  composition remains conditional on those interfaces and the commissioner
  classifies the cited-before-citing order. Both readings are filed.
- L591 is outside this docket and supplies C1. The same read records
  `status=proved`, tier cell `0`, with no stale status. The row is treated only
  as this live-ledger interface read; a parallel steward audits its fidelity,
  and this verifier neither waited on nor contacted that steward. Even if C1
  is read purely as the antecedent of a conditional theorem, the undefined
  \(c''\) gap remains.
- L580 and L428 are respectively comparison/route targets, not premises.

There is no citation from L595 to L594 or L596. No cited row moved between the
freeze and filing.

## L595 Verdict

**Verdict: refuted-as-stated.**

The decisive defect is not the disclosed conditional import or the
filing-order question. It is internal to the pinned statement: the claimed
explicit H1 rate uses an undefined \(c''\), and the proof omits the
load-bearing inversion. The conditional pairwise exclusion and the qualitative
no-consecutive-low-pair corollary survived the attacks, but they are proper
fragments of the stronger statement. The conditionality-body and literal
novelty-embargo defects are additional findings.

## L596 (a) Restatement

**Status:** FILED.

At a gap-1 anchor hop, THEOREM U is
\[
 2^{d'+1}m'=1+3^dm.
\]
L561(e) has the same integer-equation template
\(2^eM_n(k)=1+3^nt\) on its own face \(n\ge2,e=3k+1\). Under
\((e,n,M,t)=(d'+1,d,m',m)\), the current mantissa represents the negative
\(3^{-d}\) address modulo \(2^{d'+1}\), and the next mantissa represents
\(2^{-(d'+1)}\) modulo \(3^d\); if \(m'<3^d\), it is the least positive
representative.

On actual hops, the plus congruence together with failure at the next modulus
records the exact gap, and on the identically-one \(g\equiv1\) face the minus
congruence together with failure at the next modulus records the exact next
depth. Here the unmodulated \(\equiv\) denotes identity with the constant
function, not congruence modulo an omitted modulus. The card exhibits two
shared solutions, including
\(2^{13}59=3^6\cdot663+1\), while fencing off three invalid transports:
crossing conductor families, taking a raw converse across disjoint domains,
and moving facts among the three named conductor faces.

## L596 (b) Checklist

**Status:** FILED.

Canonical modes:

1. **“almost all” quietly upgraded to “all”: not applicable.** The identity is
   per hop; the finite scans are not promoted to an asymptotic claim.
2. **induction that presupposes termination: not applicable.** No induction is
   used.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** Every assertion is an integer identity, congruence, or domain
   fence.
4. **circular use of a statement equivalent to Collatz: not found.** The claim
   proves no orbit termination or divergence conclusion.
5. **exceptional sets dropped from density arguments: not applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not found.** The congruences are derived from the
   ordinary-integer hop identity and checked on integer anchor coordinates.
7. **finite verification (~2^71) cited as more than base-case coverage: not
   found.** The two displays are examples; the general content is algebraic.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.**

Named patterns:

1. **Model-class transport instead of entailment: not applicable.** No axiom
   extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   not found.** The verifier grid attacks the formula but is not used to infer
   universality; the equation supplies that.
3. **Consequence sentences are claim surfaces: no unfenced consequence found.**
   “One object” is used only for the shared address equation; no coset lower
   bound or conductor-family theorem is transported.
4. **Sequence quantifiers carry inventory bounds in the claim text:
   satisfied.** The unmodulated \(g\equiv1\) denotes the identically-one face,
   matching the opening gap-1 setting and the author's `if ga == 1` evidence
   branch. It does not denote a parity class. L561's separate
   \(n\ge2,e=3k+1\) domain is correctly protected by the raw-converse fence.
5. **Reproducibility notes are claims: reproduced.** The fresh author run
   printed all six passes and exactly 187,088 two-sign hops, of which 180,452
   were gap-1. The two displays and representative minima agree exactly.
6. **Verdict words spelled in full: satisfied.**
7. **Certified-bracket functions fail loudly: not applicable.** No numeric
   bracket or iteration-capped enclosure occurs.
8. **A harness leg with no failing input is decoration: satisfied.** Deleting
   the disjoint-domain fence with `--require-all-l561` produces RED on
   \((d,m,g,d',m')=(1,1,1,1,1)\); the genuine nontrivial hop
   \((3,1,1,1,7)\) is another excluded-face witness.

## L596 (c) Weakest steps

**Status:** FILED.

1. **Slot identity and representatives.** The gap-1 equation immediately gives
   \[
   3^dm\equiv-1\pmod{2^{d'+1}},\qquad
   2^{d'+1}m'\equiv1\pmod{3^d}.
   \]
   Invertibility of \(3^d\) modulo the power of two and of
   \(2^{d'+1}\) modulo the power of three gives both address statements.
   Positivity and \(m'<3^d\) then make \(m'\) the unique least positive
   representative. No converse is used.
2. **Face conditioning.** In general
   \(g=v_2(3^dm-1)\), so the exact plus event includes congruence modulo
   \(2^g\) and noncongruence modulo \(2^{g+1}\). If \(g=1\), then
   \[
     x'=\frac{3^dm-1}{2},\qquad
     d'=v_2(x'+1)=v_2(3^dm+1)-1.
   \]
   Thus the minus congruence is on precisely the \(g=1\) face, with exactness
   at the next modulus. The author's evidence conditions it with
   `if ga == 1`; the verifier checked all 32,768 gap-1 cases in its rectangle.
   The attempted parity reading of unmodulated \(g\equiv1\) was rejected:
   identity notation here means \(g\) is constantly equal to \(1\), exactly
   the evidence branch.
3. **Transport fence.** L561(e) additionally requires \(n\ge2\) and
   \(e=3k+1\). A gap-1 hop need not satisfy either slot restriction:
   \(7\to13\) gives \(e=2\). The card uses L561 only as the same equation on
   its own domain and for shared realizers, expressly disclaims the raw
   converse, invokes L557(c) to block family crossing, and draws no fact from
   one of the three named conductor faces into another.

## L596 (d) Strongest attack

**Status:** FILED.

The face-conditioning attack first tried to read unmodulated
\(g\equiv1\) as a parity congruence. That attack failed: \(\equiv\) without a
modulus is identity notation here, “face” means \(g\) is identically one, and
the surrounding opening and evidence both say \(g=1\). The false-start
finding radios `FB035E55` and `EE1406E3` were expressly withdrawn by
calibration UUID `CA82D75B`.

The strongest mathematical attack tried to force the slot renaming into a
bijection of quantifier domains. It also failed. The exact grid contains
28,232 gap-1 tuples outside L561(e)'s
\(n\ge2,e=3k+1\) face, including the nontrivial actual hop
\[
 (d,m,g,d',m')=(3,1,1,1,7),\qquad 7\longmapsto13.
\]
But the pinned statement expressly says the raw converse dies on disjoint
quantifier domains and asserts only a one-way least-representative floor.
Turning on `--require-all-l561` deletes that fence and makes the verifier leg
RED, demonstrating that the fence is load-bearing rather than decorative.

The remaining algebraic attacks also failed. A quotient recurrence, rather
than modular inversion, reproduced \(M_6(4)=59\) as the unique minimum of
\([365,319,131,472,59]\) and \(M_{16}(9)=1768513\); a forward scan found
\(R2(6,1,12)=663\); both shared identities held. The algebraic grid found no
two-sign error in 65,536 anchors, and the 12 saturation skeletons contributed
768 checked hops. This is structurally disjoint from the author's modular
inverse plus pointwise-orbit route, so the routes do not share inverse,
anchor-recognition, time-horizon, or orbit-stepping bugs.

The home-page disciplines were checked. No statistical ensemble is used, so
merged-orbit deduplication is inapplicable. Each positive clause has a leg that
can turn red, and the fence-deletion control specifically tests the principal
negative clause.

## L596 (e) Dependencies

**Status:** FILED against parent-ledger blob
`359bff8a3ee398034daff54aa31a64a61fc5b632`.

- L379 supplies THEOREM U, L561(e) supplies the second identity on its stated
  face, and L557(c) supplies the conductor-family wall. The sanctioned read
  records all three as `status=proved`, tier cell `1`, with no stale status.
- L568 labels the S-unit \(s=2\) face. L596 uses only the well-defined
  conductor terminology and explicitly transports no assertion from that row;
  it is not a validity premise under clause (e). The live row's tier cell is
  `0`, recorded here for the dual reading if the commissioner classifies that
  label as substantive.
- L579 is the identification target whose two surviving cells motivate the
  address language; no exclusion theorem from L579 proves the identity. It is
  not a premise. Its live row likewise has tier cell `0` and no stale status.

There is no citation from L596 to L594 or L595, and no cited row moved between
freeze and filing.

## L596 Verdict

**Verdict: refutation-failed.**

The face condition matches the evidence once the unmodulated identity notation
is read correctly, all three transport prohibitions are respected by the
claim's own uses, and the strongest domain and exactness attacks failed. No
promotion is asserted here.

## Batch ordering

The docket was adjudicated in the binding order L594, L595, L596. There is no
citation among these three rows, hence no batch-internal dependency and no
cycle. The filing-time dependency read is the parent branch's committed ledger
blob `359bff8a3ee398034daff54aa31a64a61fc5b632`, which matches the sanctioned
`git show` bytes saved in node scratch. No row relevant to the docket moved from
the freeze state. No finding touches L577(C)'s max entries or L577(D)'s hop
form, so the L577 tripwire is not triggered. The report-ready signal is
reserved for COMMIT after the independent AUDIT and gates.
