---
name: report
desc: Draft verdict-bearing report for the frozen L594-L596 verification docket.
tags: []
sources: []
created: 2026-07-30T03:44:55Z
updated: 2026-07-30T03:44:55Z
---

# report

## Header

**Status:** DRAFT — no verdict in this document is filed until the live-ledger
dependency read is repeated at batch filing.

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

## Independence

- Inbox arrival UUID `8CCBCD98` was listed passively but never opened, replied
  to, or acted on. Its metadata identifies a priority-6 commissioning message
  from `main.collatz.g1`; it is not a KILL/STOP directive.
- `fractal radio subs --json` printed `[]` at the first check and again after
  the L594 work. No channel was subscribed.
- `git status --porcelain` at the boundary printed only
  `?? .fractal/main.collatz.g1.verify_mint_wave_b/`, the commissioned
  verifier seed before its first baseline commit. No tracked claim-bearing
  byte differed from HEAD; a corrected conflict-marker scan printed nothing;
  `MERGE_HEAD` was absent; and
  `git log --merges main.collatz.g1..HEAD` printed nothing. This exact
  first-pass state is disclosed rather than mislabeled as a literally empty
  status.
- `git merge-base HEAD main.collatz.g1` printed
  `70354aa19b6aa4987e52373e1a79f5f6dce4df49`, identical to the recorded
  baseline. The parent tip moved outward, but no parent byte entered this
  branch and the merge-base did not move.
- `git rev-parse --verify
  70354aa19b6aa4987e52373e1a79f5f6dce4df49^{commit}` printed the pinned hash.
- The full artifact was read through `git archive` from that pin, not from a
  claim working tree. The tar contained 7,172 entries, extracted to 4,495
  regular files, and had SHA-256
  `07792a07d490397282b03c4509ab1272eb6861986453d226c50adbc36123069c`;
  `tmp/artifact/.pin` contains the same hash.
- L591 is outside this docket. Its ledger interface will be adjudicated only
  under L595(e); a parallel steward audits its fidelity. This vehicle neither
  waits on, reads messages from, nor contacts that steward.

## L594 (a) Restatement

**Status:** DRAFT.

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

**Status:** DRAFT.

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
6. **Verdict words spelled in full: satisfied in this draft.** Only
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

**Status:** DRAFT.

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

**Status:** DRAFT.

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

**Status:** DRAFT — repeat from the parent branch's committed ledger at filing.

- L379 is consumed for THEOREM U. The current sanctioned read records
  `status=proved`, tier cell `1`, and no stale mark.
- L579 is consumed for the only exclusion yielding R-2. The same read records
  `status=proved`, tier cell `0`, and no stale mark. Under report-contract
  clause (e), this is a fatal load-bearing dependency failure.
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

There is no batch-internal citation from L594 to L595 or L596. If an outside
dependency's ledger state changes before filing, the final report will give
both readings and the commissioner will classify the live one.

## L594 Verdict

**Status:** DRAFT — not filed; the verdict word is chosen at filing time.

Dual reading, per the commissioning terms (the consumed spine rows were
disclosed at tier 0 as of the freeze; the (e) read repeats at filing and the
commissioner classifies):

- **Mathematics:** the refutation attacks failed. R-1 is proved outright by
  the substitution; R-2 is a valid composition conditional on L579(iv); the
  strongest counterattacks (the orbit-dependent choice \(M=m_N\), the
  infinitely-often quantifier) failed. On the mathematical surface the draft
  trend is refutation-failed.
- **Warrant state:** the sanctioned parent-branch ledger read records the
  consumed L579 at tier cell `0`, the unmoved freeze state. Under a strict
  standalone reading of clause (e) this fails the claim's audit until L579
  is promoted; the dual reading is filed for the commissioner to classify at
  filing against the wave's cited-before-citing grading order.
- **Scope finding:** the pre-colon universal "no cofactor-conditioned local
  law can price" is filed as a consequence-sentence finding; the card's own
  colon clause supplies the narrow appending-hypothesis reading, which the
  substitution does entail.

This is a verdict-bearing section only at filing; this vehicle asserts no
verification tier.

## L595 (a) Restatement

Pending in docket order. No L595 adjudication is performed in this draft pass.

## L595 (b) Checklist

Pending in docket order.

## L595 (c) Weakest steps

Pending in docket order.

## L595 (d) Strongest attack

Pending in docket order.

## L595 (e) Dependencies

Pending in docket order. L591 is outside the docket and will be read only from
the parent branch's committed ledger at filing.

## L595 Verdict

Pending; no verdict is filed.

## L596 (a) Restatement

Pending in docket order. No L596 adjudication is performed in this draft pass.

## L596 (b) Checklist

Pending in docket order.

## L596 (c) Weakest steps

Pending in docket order.

## L596 (d) Strongest attack

Pending in docket order.

## L596 (e) Dependencies

Pending in docket order.

## L596 Verdict

Pending; no verdict is filed.

## Batch ordering

The binding order is L594, then L595, then L596. This draft completes the L594
attack only. The docket contains no citation among these three rows. Final
dependency checks use the parent branch's committed ledger and are repeated at
verdict filing; the report-ready priority-7 signal is withheld until all three
rows are discharged.
