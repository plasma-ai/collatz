---
name: report
desc: |
  Filed fresh-context refutation report on the frozen WELD, PERTIF, and
  MINGAP packages.
tags: []
sources: []
created: 2026-07-31T00:49:02Z
updated: 2026-07-31T01:42:27Z
---

# report

[[_index|..]]

***

## Header block

- Verify vehicle: `main.collatz.research.verify_weld_wave_2`.
- Vehicle branch: `main.collatz.research.verify_weld_wave_2`.
- Frozen source branch: `main.collatz.research`.
- Frozen commit:
  `225143173acd75c6a26938345b88c5fa1f6f7bd4`.
- Report status: **FILED** as a three-lot candidate-verdict docket; no tier
  move is asserted here.
- Claim pages read from the frozen archive:
  `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index.md`
  `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index.md`,
  and
  `math/models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/_index.md`.

- Code trees read and rerun from the frozen archive:
  `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/`
  `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/`,
  and
  `math/models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/`.

- Frozen context pages read only for definitions:
  `math/spine_potential/L527_g1_tower_kill/_index.md`,
  `math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `math/g1_tower/L601_tape_infinitude_form/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`,
  and
  `math/models_computation/L19_immortal_tag_configurations/_index.md`.
- There are no separate proof pages for these packages; each proof is on its
  lead `_index.md`.

## Independence

- Before first-iteration claim work, `git status --short --branch` showed the
  vehicle branch and only this vehicle's untracked seed. Before iteration
  74.2, PREPARE printed `nothing to commit, working tree clean` at
  `ccf5f47ba2af6358acd246efe40a253c44d44f3e`; at the filing snapshot the only
  changes were this node's report/harness work and its expected plan file.
  `git rev-parse -q --verify MERGE_HEAD` printed nothing,
  `git log --oneline --merges main.collatz.research..HEAD` printed nothing,
  and the PREPARE conflict scan found no residue outside a documentation line
  that quotes the scan command. No foreign project edit or merge was present.
- `git merge-base HEAD main.collatz.research` printed
  `225143173acd75c6a26938345b88c5fa1f6f7bd4`, exactly the first recorded
  baseline and the frozen pin. The parent later advanced, but this literal
  merge-base did not move and no parent bytes were merged.
- `git cat-file -t 225143173acd75c6a26938345b88c5fa1f6f7bd4`
  printed `commit`.
- Every docket path was extracted by
  `git archive 225143173acd75c6a26938345b88c5fa1f6f7bd4 ... | tar -x`
  into node scratch, never read from a working tree. The frozen page SHA-256
  values printed as WELD
  `9162c2bb6d3cd986658e3cf915e160919a7e6407ee1913a657264d42d07faa29`,
  PERTIF
  `415e023a38f57b47bb26d6d574122e17b60a6870eb505630a659b3ba685b7b77`, and
  MINGAP
  `925f8dd0bf0ca3d3b73b4dfea73a979eb805daadbc3ab57f232e7b22ee142494`.
  MINGAP's `main.py` and \(U_2\) JSON hashes were respectively
  `d96457aba77ecbfc99945d8342a26dc070205821b4458bd75fac64587ac37804`
  and
  `349bf830b9d27b89800f1f9b680c0078c6d2a5ccdddca7b1b0cd301f015dada2`.

- `fractal radio subs --json` printed `[]` before first claim work, at
  iteration-74.2 PREPARE, and at the 2026-07-31T01:42:27Z filing snapshot.
  Nothing was unsubscribed because no row existed, and no subscription was
  created.
- `fractal radio messages --json` printed `[]` with `0 unread (0 total; --all
  shows everything)` at all three snapshots. There are no inbox-arrival UUIDs
  to log and no KILL/STOP. The inbox was never opened, replied to, or acted on.
- The node's configured depth, child, and descendant limits were each zero.
  No node was spawned, minted, or consulted.
- The only post-freeze repository-branch read beyond the frozen artifacts was
  the sanctioned dependency read
  `git show main.collatz.research:math/lemmas.md`. For this pass it resolved
  parent commit `b7e5352f2cd0b6cdd85c019cf711bbe3b8a8d083`; it was read-only
  and was not merged.
- A supplementary primary-source check downloaded Ivanov's 2015 thesis and
  Korec's 1996 article directly, without receiving any agent communication.
  It did not replace frozen claim bytes or supply a missing proof premise.
- Verification ordering is A/WELD, then B/PERTIF, then C/MINGAP. The lots are
  mutually independent; this is docket order, not a dependency edge. Facts
  mentioned on more than one page were independently derived in the
  corresponding audit, so no lot relies on another lot's verdict.

## Lot A claim WELD — (a)–(e)

### (a) Restatement in the verifier's words

Fix a convergent rung with odd
\(D=\lvert 2^A-3^K\rvert\), \(1<D<2^A\). The inverse parity-cylinder residue
\(R_A(w)\) bijects the \(A\)-bit parity prefixes with
\(\mathbb Z/2^A\), and the canonical numerator
\(\widehat X=R_A D\bmod 2^A\) is therefore another such bijection. WELD packages
the following assertions.

1. Every canonical numerator has arbitrary CRT lifts modulo \(D\), and all
   such lifts have the same first \(A\) 2-adic quotient digits. Canonical
   numerators are marginally equidistributed modulo \(D\); the seed-1 prefix
   has \(\widehat X=D\), refuting a canonical-unit weld.
2. The repaired dichotomy is deliberately limited to the existential and
   canonical rules. A displayed omitted rule, and then the lift-freedom
   theorem, show that every prefix predicate can be encoded in a chosen
   \(D\)-residue. Height-\(H\) rules reach exactly \(\min(H,D)\) residues, so
   unconstrained freedom starts at \(H\ge D\).
3. Finite changes of a parity word preserve `DIV*` and `H1`; hence a nonempty
   `DIV* ∧ H1` class realizes every finite prefix.
4. For \(b/D\), the longest zero run in the periodic part is governed by the
   \(\langle2\rangle\)-orbit of \(-b\), not \(b\), and equals
   \(\lfloor\log_2(D/m)\rfloor\). The pre-period is explicitly excluded.
5. At \((19,12)\), the exact family count is 249,944 of 524,288 and the 256
   all-zero-band prefixes split as 0 principal, 182 negated-principal, and 74
   nonunits. The package then claims that the principal-sheet words are forced
   from the next rung onward by the periodic zero-run law.
6. The all-zero band is exactly the inequality
   \(\nu\bmod2^{A_j}<2^{A_{j-1}}\). Integer candidates therefore have all
   sufficiently high bands zero, making infinitely many forced bands a
   restatement of L527 rather than a reduction; the candidate slice is
   word-Haar-null, so almost-every-word arguments do not settle it.

Part-by-part findings:

- Lemmas 0 and 1, clauses (a)–(d), the narrowed clause (e), and the omitted-rule
  countermodel survived direct algebra.
- Clause (g)'s subsequence proof survived; its false predecessor dichotomy is
  not used.
- Lemma 2 survived with both load-bearing qualifiers. Directly,
  \(4/7\) begins with two pre-period zeroes while its periodic cycle has maximum
  one, and the state recursion gives the orbit of \(-b\).
- The 249,944 count, 0/182/74 census, and sheet minima 1 and 11 at \((19,12)\)
  were independently reproduced exactly.
- Lift freedom, the \(H\ge D\) boundary, band vacuity, the integer-slice
  restatement, and the null-set fence survived.
- The claimed extension of the forced/escaping sheet classification beyond
  \((19,12)\) is false. This partial fall refutes the single package as filed.

### (b) Item-by-item audit-checklist verdicts

1. **“almost all” quietly upgraded to “all”:** no such upgrade in the
   null-set argument; it correctly says almost-all information misses the
   candidate slice.
2. **induction that presupposes termination:** not applicable; no induction on
   orbit termination occurs.
3. **probabilistic or averaging heuristics presented as proofs:** survived.
   The page now limits marginal equidistribution to a count and does not infer
   independence or zero yield.
4. **circular use of a statement equivalent to Collatz:** survived in the band
   vacuity theorem because it explicitly calls the resulting criterion a
   restatement, not a reduction.
5. **exceptional sets dropped from density arguments:** survived. The
   integer-candidate null set is retained and is the point of the fence.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
   survived on the repaired core. Prefix residues and the integer slice are
   distinguished.
7. **finite verification (~2^71) cited as more than base-case coverage:**
   finding. Forty sampled pre-periods per rung are promoted to a universal
   from-rung-5 sheet-forcing sentence, which an exact counterexample refutes.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit:** not applicable.
9. **Model-class transport instead of entailment:** not applicable.
10. **Uniformity over an infinite family asserted from finitely many
    instances:** finding. The S6 sample does not warrant the universal band
    statement; no family parameter bound is proved.
11. **Consequence sentences are claim surfaces:** finding. The
    “plus/principal-sheet words are the forced ones ... from rung 5 on”
    consequence is false.
12. **Sequence quantifiers carry inventory bounds in the claim text:** finding.
    The claimed from-rung-5 conclusion ranges beyond the only exhaustive rung
    without a proved pre-period/minimum inventory bound.
13. **Reproducibility notes are claims:** finding. Fresh runs do print 41/41,
    but the evidence page calls the checks exit-determining while several
    asserted literals are only printed. V4 also prints zero after floating
    underflow while its label says the exact density is never zero.
14. **Verdict words spelled in full:** satisfied here; the candidate verdict
    below is `refuted-as-stated`.
15. **Certified-bracket functions fail loudly:** not applicable to the
    mathematical package. The orbit helpers used here either close or fail;
    no capped enclosure is returned as certified.
16. **A harness leg with no failing input is decoration:** finding.
    `weld_dichotomy.py` compares the 249,944 count with the identical function
    call that created it; N3(ii) is literally `check(True, ...)`; N3(iv) gates
    only positivity rather than its printed minima; S4 gates only
    `zb_minus > 0` rather than 182/74; and V4 gates only positive band lengths.
    None of the seven author mutations touches these sites.

### (c) Weakest steps re-derived

1. **Periodic zero-run sign.** In the recurrence
   \(n_{i+1}=(n_i-d_iD)/2\), the eventual cycle lies in \((-D,0)\).
   Its absolute states are precisely the canonical representatives of the
   orbit of \(-b\). A zero run starting at a cycle state has length
   \(v_2(n_i)\). The least orbit representative \(m\) is odd; otherwise
   \(m/2\) is a smaller representative. Doubling \(m\) without wrap realizes
   every exponent \(t\) with \(2^tm<D\), while dividing the powers of two out
   of any state bounds its valuation by the same threshold. Hence the cycle
   maximum is \(\lfloor\log_2(D/m)\rfloor\). This proves Lemma 2 but gives no
   information before the cycle begins.
2. **Finite-prefix invariance of `DIV*`.** If the prefix change alters the
   one-count by \(c\), write the old and new prefix sums as \(E,E'\) and the
   unchanged old tail as \(T_N=S_N-E\ge0\). Then
   \(P'_N=3^cP_N\), \(S'_N=E'+3^{-c}T_N\), and
   \[
   P'_N(1+S'_N)=3^cP_N(1+E')+P_NT_N.
   \]
   If the left side were bounded on a subsequence, both nonnegative summands
   would be bounded, hence so would
   \(P_N(1+S_N)=P_N(1+E)+P_NT_N\), a contradiction. Swapping the two words
   gives equivalence. For `H1`, all depth/run data and all pd anchors starting
   after the altered prefix use the unchanged suffix, so its
   eventually-always quantifier is unchanged.
3. **Lift freedom and band vacuity.** Since \(2^A\) is a unit modulo odd \(D\),
   \[
   m(w)=(\phi(w)-\widehat X(w))(2^A)^{-1}\pmod D,\qquad
   \Lambda=\widehat X+2^Am
   \]
   realizes every \(\phi\). Consecutive allowed \(m=0,\ldots,H-1\) give
   \(\min(H,D)\) distinct residues. Separately, the inverse residue bijection
   makes an all-zero band exactly the interval
   \(0\le\nu\bmod2^{A_j}<2^{A_{j-1}}\), with exactly
   \(2^{A_{j-1}}\) prefixes. A fixed nonnegative integer lies in that interval
   at every sufficiently high rung. These conclusions survive the refutation.

### (d) Strongest attack attempted

The strongest attack succeeded. At
\((A,K,A_{\mathrm{prev}})=(65,41,19)\), let
\[
D=420491770248316829,\qquad \nu\bmod2^{65}=5704.
\]
The corresponding canonical numerator is
\[
\widehat X=5704D\bmod2^{65}=408327914157482536.
\]
It lies in the principal sheet because the exact certificate
\[
2^{2401340274730607}\equiv408327914157482536\pmod D
\]
holds. Yet \(5704<2^{19}\), so its entire band \([19,65)\) is zero. Direct
digit recursion enters \((-D,0)\) after four digits and has state
\[
n_{19}=-4573968371548160=-65\cdot2^{46}.
\]
Thus the governing negated orbit contains 65 and
\(65\cdot2^{46}<D\); its minimum fails the forcing threshold. This is a
principal-sheet word at the first claimed post-census rung with an all-zero
band, contradicting the page's consequence sentence exactly. The preserved
harness verifies every integer in this certificate.

### (e) Dependency check

The live parent ledger was read from parent commit
`b7e5352f2cd0b6cdd85c019cf711bbe3b8a8d083`.

- L527 is open and is the target shell, not a premise.
- L568 is `proved`, tier 0, with no stale mark in the ledger. The page says its
  band import consumes the zero-run and twin clauses even though Lemma 2
  independently reproves the local form. Required dual reading:
  **at current tier 0**, any reading that treats those imported clauses as
  load-bearing fails (e) outright; **at pending tier at least 1 with no stale
  mark**, that reading passes (e). The exact counterexample makes the WELD
  verdict `refuted-as-stated` under either dependency reading.
- L601 is `proved`, tier 0. On the definitional reading, it supplies notation
  only: the finite-support criterion and `H1` tail invariance were re-derived
  above, so no unproved L601 assertion is consumed. On the stricter reading of
  clause (g)'s phrase “conditional on L601's positionality inventory,” current
  tier 0 independently fails (e); a later tier-at-least-1 reading would pass.
  The commissioner can classify this dual reading without affecting the
  mathematical refutation.
- L600 (tier 0), L580 (tier 0), L379 (tier 1), L683 (tier 1), L302
  (`proved (stale)`, tier 0), L419 (refuted), and L529 (open) occur only as
  definitions, route-status context, examples, or refutation targets. No
  surviving proof step here rides on their unverified assertions.
- The \(H\ge D\) reopening condition and null-set fence are WELD's own claim
  text, not external premises. There is no batch-internal dependency.

## Lot A — disjoint reproduction leg

Preserved leg:
`.fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_a_disjoint.py`.

Rerun:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_a_disjoint.py`

It printed seven exact-integer checks, zero failures, and `RESULT PASS`.
The author's route generates parity prefixes with the cylinder-carry recurrence
and samples pre-periods. The verifier route enumerates canonical numerator
representatives and inverse residues directly at \((19,12)\), then checks the
\((65,41)\) refutation with one modular-exponent and digit-state certificate.
The two routes cannot share a carry-recursion or random-sampling bug.

Inputs that make it fail were exhibited, not merely named:
`--expect-counter-x 408327914157482537` prints `FAIL A4` and exits 1;
`--expect-family 249943` independently falsifies the census boundary.

The author evidence was also rerun from the frozen extraction. `main.py`
printed check counts \(8/6/4/5/18\), zero failures, and `PASS`; all five
scripts printed 41/41 when run separately. `mutation_audit.py` printed seven
killed mutations and `PASS`. Those green outputs do not detect the defect
above.

## Lot A — verdicts

- Weld clauses (a)–(g), narrowed quantifiers, and subsequence repair:
  refutation-failed.
- Lemma 2 with periodic-part and negated-orbit qualifiers:
  refutation-failed.
- Exact \((19,12)\) 249,944 and 0/182/74 inventories:
  refutation-failed.
- Lift freedom and height-\(H\) reopening law: refutation-failed.
- Band vacuity, restatement conclusion, and null-set fence:
  refutation-failed.
- Post-\((19,12)\) principal-sheet forcing consequence and associated
  reproducibility coverage: refuted-as-stated.
- Candidate verdict on the single WELD package as filed:
  **refuted-as-stated**.

## Lot B claim PERTIF — (a)–(e)

### (a) Restatement in the verifier's words

An eventually periodic parity word consists of a prefix of length \(L\) and a
period of length \(p\) containing \(k\) ones. Repeating the period has linear
multiplier \(3^k/2^p\), so `DIV*` holds exactly when \(3^k>2^p\). In that
regime, with \(D=3^k-2^p\), the pure-period 2-adic seed is
\(-C_p/D<0\), and a prefixed seed is
\[
-\frac{2^LC_p+DC_L}{D3^{O_L}}<0.
\]
Finite 2-adic binary support is equivalent to being a nonnegative ordinary
integer; hence these negative rationals have infinitely many nonzero bits.
Thus eventually periodic words cannot be TIF* counterexamples, even without
`H1`, and every TIF* counterexample word is aperiodic.

The structured-numerator consequence is explicitly one-way. Eventually
periodic parity implies rational seed; the rational-to-eventually-periodic
converse is the named-open Periodicity Conjecture. The pure period `1110`
has \(C_p=19\), \(D=11\), and seed \(-19/11\), so rational tapes overlap
TIF*-satisfying tapes. Only conditional on the open converse does the exclusion
extend to every rational parity seed in the divergent regime.

Part-by-part findings:

- Part (1) survived an exact affine block derivation.
- Part (2), including every sign and prefix factor, survived inverse-branch
  construction and exact forward iteration.
- Part (3) is self-contained and survived; no L601 assertion is needed.
- The `1110` witness is exact, and the conditionality sentence does not consume
  the open conjecture as an unconditional premise.

### (b) Item-by-item audit-checklist verdicts

1. **“almost all” quietly upgraded to “all”:** not applicable.
2. **induction that presupposes termination:** not applicable.
3. **probabilistic or averaging heuristics presented as proofs:** not
   applicable; the block multiplier and fixed point are exact.
4. **circular use of a statement equivalent to Collatz:** survived. PERTIF is a
   class exclusion and does not assume TIF* or L527.
5. **exceptional sets dropped from density arguments:** not applicable.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
   survived. The proof concerns odd-denominator 2-adic rationals and uses the
   nonnegative-integer criterion only for finite support.
7. **finite verification (~2^71) cited as more than base-case coverage:**
   survived on the claim page. Its six-word computations are described as
   measurements; the general result is supplied by the affine proof. The
   checker label alone is broader than its sample, but no theorem depends on
   that sample.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit:** survived. Exact branch composition is the actual shortcut dynamics
   on odd-denominator rationals.
9. **Model-class transport instead of entailment:** not applicable.
10. **Uniformity over an infinite family asserted from finitely many
    instances:** survived because the constants are the explicit period data
    \(p,k,C_p\), and the proof is symbolic. The evidence's finite cases are not
    presented as the proof.
11. **Consequence sentences are claim surfaces:** survived attack. The bare
    disjointness sentence was removed; the remaining rational extension is
    explicitly conditional. The \(-19/11\) witness confirms the overlap.
12. **Sequence quantifiers carry inventory bounds in the claim text:** survived.
    The inventory is exactly finite prefix \(L\), period length \(p\), and
    period one-count \(k\).
13. **Reproducibility notes are claims:** survived. Fresh `main.py` printed
    5/5 and 3/3, zero failures, `PASS`; the scripts and all three mutations
    reproduced their stated outputs.
14. **Verdict words spelled in full:** satisfied here; the candidate verdict
    below is `refutation-failed`.
15. **Certified-bracket functions fail loudly:** not applicable to the author
    package. The verifier's independent Brent routine raises on cap exhaustion.
16. **A harness leg with no failing input is decoration:** survived. The author
    mutations kill the conductor sign, reversed implication, and witness
    numerator. The verifier leg was additionally run with an incorrect expected
    period and exited 1 at its period check.

### (c) Weakest steps re-derived

1. **`DIV*` criterion.** A period block acts on the real affine quantity
   \(y=P_N(1+S_N)\) as \(y\mapsto ay+b\), with
   \(a=3^k/2^p\) and \(b\ge0\). If \(a>1\), its iterates tend to infinity;
   if \(a<1\), they remain bounded and converge along block boundaries.
   The finitely many within-block phases and any finite prefix change neither
   conclusion. Equality \(a=1\) is impossible for \(p>0\). Therefore `DIV*`
   is equivalent to \(3^k>2^p\).
2. **Prefixed negative seed.** The pure tail fixed point solves
   \(2^p x=3^k x+C_p\), hence \(x=-C_p/D\). Reversing a prefix branch sends
   a tail value \(x\) to \(2x\) for bit 0 and \((2x-1)/3\) for bit 1. Both
   preserve strict negativity. Composing gives exactly
   \(-(2^LC_p+DC_L)/(D3^{O_L})\).
3. **Termination and the witness.** A finite least-significant-first 2-adic
   binary expansion is a finite sum of nonnegative powers of two, hence a
   nonnegative integer, and conversely. The `1110` affine block is
   \(x\mapsto(27/16)x+19/16\), whose fixed point is \(-19/11\). Exact shortcut
   iteration cycles through
   \(-19/11,-23/11,-29/11,-38/11\) with parity `1110`; since \(27>16\) and
   the seed is negative, it lies in the claimed overlap.

### (d) Strongest attack attempted

The strongest attack was to force the repaired consequence back into an
unconditional rational classification. It failed because the page keeps the
directions separate: the algebra proves eventually-periodic \(\Rightarrow\)
rational, while rational \(\Rightarrow\) eventually-periodic appears only
under the named-open Periodicity Conjecture. The exact \(-19/11\) orbit is a
counterexample to the *former* disjointness claim, not to the repaired package.

Boundary attacks also failed. An all-zero period has \(k=0\) and is outside the
divergent regime; any divergent period has \(k>0\), so \(C_p>0\) and the
negative sign is strict. Arbitrary finite prefixes preserve that sign under
the exact inverse branches above.

### (e) Dependency check

The same live parent ledger at
`b7e5352f2cd0b6cdd85c019cf711bbe3b8a8d083` was used.

- L527 is the target shell and not a premise.
- L601 is `proved`, tier 0, but its only cited digit criterion is proved
  directly in PERTIF. It is terminology/definitional context, not a consumed
  tier claim.
- L568 is `proved`, tier 0, but appears only to identify the structured-rational
  currency whose unconditional weld is denied. No L568 theorem supports
  PERTIF.
- L337 appears only in the kill-test vocabulary and is not consumed.
- The Periodicity Conjecture is a named open condition. It is not a consumed
  premise of parts (1)–(3), the eventual-periodic theorem, the witness, or the
  unconditional narrower consequence. The conditional extension remains
  conditional.
- No outside or batch-internal tier dependency remains. PERTIF passes (e).

## Lot B — disjoint reproduction leg

Preserved leg:
`.fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_b_disjoint.py`.

Rerun:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_b_disjoint.py`

It printed five exact-rational checks, zero failures, and `RESULT PASS`.
The author's route uses cylinder carries and 2-adic residue windows. The
verifier route composes exact affine shortcut branches, constructs prefixes
with inverse branches, and applies Brent cycle detection to the exact rational
orbit. These routes cannot share a cylinder-carry or residue-window bug.

Failing input was run:
`--expect-period 5` prints `FAIL B2` and exits 1. The default run checked the
4-cycle, all 502 nonzero binary blocks of lengths at most eight, and five
eventually-periodic inverse-prefix constructions using integers and
`fractions.Fraction` only.

From the frozen author tree, `main.py`, `periodic_tif.py`,
`consequence_check.py`, and `mutation_audit.py` were rerun. They printed 8/8,
zero failures, three killed mutations, and `PASS`.

## Lot B — verdicts

- Parts (1)–(3), including all boundary cases attacked:
  refutation-failed.
- Eventual-periodic TIF* theorem and aperiodicity consequence:
  refutation-failed.
- Exact \(-19/11\) witness and rejection of bare disjointness:
  refutation-failed.
- Repaired structured-numerator consequence, conditional on the named-open
  Periodicity Conjecture:
  refutation-failed.
- Candidate verdict on the single PERTIF package as filed:
  **refutation-failed**.

## Lot C claim MINGAP — (a)–(e)

### (a) Restatement in the verifier's words

MINGAP is a scoped bundle about total-positive generalized Collatz functions
and one particular separable two-counter encoding. Its assertions are not a
global minimum for every programmable GCF.

1. For modulus one, integrality makes the single affine rule
   \(g(n)=an+b\) integral-coefficient and positivity gives \(a\ge0\) and
   \(a+b\ge1\). For \(a\ge2\),
   \[
   g(n)-n=(a-1)(n-1)+(a+b-1).
   \]
   This makes reachability decidable. At \(g(n)=2n,n=2\), the corrected
   right-hand side is \(1+1=2\), whereas the omitted-term predecessor gave
   \(1\).
2. The exact map belongs to every even-modulus GCF class, so a decider there
   would decide exact-map reachability. Modulus \(3\) is only the least
   modulus *greater than one* that does not contain the modulus-2 class.
   Kaščák's 396 construction is only a partial-OLOA comparison: no same-modulus
   total-positive reachability-preserving totalization is supplied or claimed.
3. In the fixed full-configuration discipline
   \[
   E(s,x,y)=Q(C+2^x3^y)+\ell_s,\qquad m=6Q,
   \]
   congruent labels modulo \(Q\) must denote bisimilar machine states. Thus
   \(Q\ge b(P)\), where \(b(P)\) is the number of instruction-labelled
   bisimulation classes. The quotient compiler attains \(Q=b(P)\), so the
   least modulus *inside this coupled discipline* is exactly \(6b(P)\).
4. Ivanov's 278-state \(U_2\) table has \(b(U_2)=270\), with four
   nonsingleton triples. Every weakly universal elementary two-counter machine
   has \(b(P)\ge6\). Consequently the explicit \(U_2\) route prices at
   \(1620>396\), while any compatible route strictly below 396 would require
   \(6\le b(P)\le65\). The comparison is explicitly cross-format.
5. A branch slope denominator divides the GCF modulus, and a composition of at
   most \(L\) branches has denominator dividing \(m^L\). The masking lemma then
   yields Theorem T: at prime-power modulus, a bounded-microcode,
   full-configuration, injective separable encoding cannot zero-test both
   counters.
6. For general \(m\), Theorem T-prime (the page's T′) gives
   \(\operatorname{rad}(AB)\mid\operatorname{rad}(m)\). Its repaired threshold
   is
   \[
   h_A(u)=\max_{q\mid u}
   \left\lceil\frac{v_q(u)}{v_q(A)}\right\rceil.
   \]
   In particular, \(2^{100}\nmid6^{39}\) because
   \(v_2(6^{39})=39\); the correct threshold is 100.
7. With unbounded microcode lengths, Corollary G asserts only
   \[
   \#\{x:\lambda(x)\le\Lambda\}
      \le e\Lambda(\Lambda+1)/2+\Lambda.
   \]
   This gives an \(\Omega(\sqrt N)\) lower bound for the \(N\)-th order
   statistic, not for each \(\lambda(x)\). The assignment
   \(\lambda(4^k)=k,\lambda(x)=x+1\) otherwise obeys the count while
   \(k/2^k\to0\).

Part-by-part findings:

- The repaired modulus-1 identity, the \(g(n)=2n,n=2\) diagnostic, the
  modulus-3 noncontainment witness, the 396 totalization fence, and both
  uses of “least” survived.
- The mod-\(Q\) DEC invariant and the exact coupled-\(6Q\) closure survived.
  The orbit-grade modulus-6 witness is not a counterexample because the
  theorem requires correctness on every configuration.
- A reverse-preimage minimization independently gave \(b(U_2)=270\), the
  four asserted triples, and \(6b(U_2)=1620>396\). The five-class
  case analysis establishing \(b(P)\ge6\) also survived.
- Theorem T, T-prime's valuation threshold, its
  \(2^{100}\nmid6^{39}\) countermodel, and Corollary G's demotion all survived
  symbolic attack.
- A package-level claim did not survive: the frozen evidence page says
  “exact integers and `Fraction` throughout,” but
  `checks/bounded_microcode_repair_check.py` uses Python true division at
  line 119 (`ratios = [k / (2**k) for k in range(1, 21)]`), producing
  `float` values that feed the T3 check predicate; the file's only other
  AST division node, line 129, is a `pathlib` path join, not arithmetic.
  This is a false reproducibility statement. Separately, `five_class_floor_check.py` still emits the stale
  weaker endpoint \(b(P)\ge5\); that inequality is true, but that helper no
  longer states the package's current \(b(P)\ge6\) endpoint.

### (b) Item-by-item audit-checklist verdicts

1. **“almost all” quietly upgraded to “all”:** not applicable. MINGAP uses no
   density-one premise.
2. **induction that presupposes termination:** survived. The masking induction
   has the fixed finite bound \(L\); the five-state proof assumes an infinite
   run only to derive a replay certificate and does not assume that the run
   terminates.
3. **probabilistic or averaging heuristics presented as proofs:** survived.
   The finite screens are labelled corroboration; the carriers are symbolic
   identities, exhaustive finite partitions, and a complete infinite-run case
   split.
4. **circular use of a statement equivalent to Collatz:** survived. The
   even-modulus observation is filed only as an obstruction to a decider, not
   as an undecidability theorem or a premise.
5. **exceptional sets dropped from density arguments:** not applicable. The
   full-configuration and reachable-orbit grades are separated explicitly.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
   survived. The power-of-two masking argument is ordinary divisibility on
   encoded integers, and its orbit-only corollary names the actual orbit that
   supplies infinitely many exponents.
7. **finite verification (~2^71) cited as more than base-case coverage:**
   survived mathematically. The \(U_2\) result is an exhaustive finite
   minimization of the named 278-state table; \(b(P)\ge6\), Theorem T, T-prime,
   and G have general proofs independent of their bounded probes.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit:** not applicable.
9. **Model-class transport instead of entailment:** survived because the 396
   number is repeatedly marked partial-OLOA and cross-format. The missing
   total-positive totalization is an open obligation, not silently imported.
   Projection to a bisimulation quotient preserves the counters and each
   instruction step, so the \(U_2\) quotient claim is entailment rather than
   analogy.
10. **Uniformity over an infinite family asserted from finitely many
    instances:** survived. The full-configuration phase argument is symbolic
    in \(Q\), the five-class inventory is finite and exhaustive, and the
    masking proofs quantify algebraically over all fixed \(L\).
11. **Consequence sentences are claim surfaces:** survived on the mathematical
    conclusions. The page says the \(U_2\) route is dead, not the entire
    residual window; G says order statistic, not pointwise rate; and 396 is
    qualified.
12. **Sequence quantifiers carry inventory bounds in the claim text:**
    survived. Theorem T fixes \(L\), the orbit corollary names the infinite
    fixture orbit, and G quantifies each sublevel \(\Lambda\) separately.
13. **Reproducibility notes are claims:** finding. The evidence page's literal
    “exact integers and `Fraction` throughout” claim is false:
    `bounded_microcode_repair_check.py:119` forms
    `ratios = [k / (2**k) for k in range(1, 21)]`, which Python evaluates as
    binary `float` values feeding the T3 check predicate. (The file's only
    other AST division node, line 129, is a `pathlib` path join, not
    arithmetic.) The stale
    `B_MIN = 5` helper is also not the current endpoint carrier.
14. **Verdict words spelled in full:** satisfied here; the candidate package
    verdict below is `refuted-as-stated`.
15. **Certified-bracket functions fail loudly:** not applicable. No capped
    numerical enclosure carries a MINGAP theorem.
16. **A harness leg with no failing input is decoration:** survived. The
    author's fault twins exit nonzero at their planted faults. The verifier
    leg was run with expected class count 269 and expected height 99; each
    printed its named `FAIL`, printed `RESULT FAIL`, and exited 1.

Pointed audit disciplines:

- **Merged-orbit samples must be deduplicated:** no orbit-sample count carries
  a docket conclusion. The \(U_2\) computation partitions the 278 distinct
  control states once each; the four nonsingleton blocks are reported as
  sets, not multiply seeded orbit hits.
- **Evidence scripts must test their own prose clauses:** finding. The
  conductor prints green despite the false all-exact-arithmetic sentence,
  because no check asserts that its arithmetic objects are `int` or
  `Fraction`. The legacy floor helper also continues to print
  \([5,65]\) beside the separately established current window \([6,65]\).

### (c) Weakest steps re-derived

1. **The mod-\(Q\) DEC invariant and exact coupled floor.** For product
   residues \(0,2,3,4\bmod6\), independent exponent pairs force the slope
   table
   \[
   \begin{array}{c|cccc}
   H&1&1&1&1\\
   I_0&2&2&2&2\\
   I_1&3&3&3&3\\
   D_0&1/2&1/2&1&1/2\\
   D_1&1/3&1&1/3&1 .
   \end{array}
   \]
   If \(\ell_t-\ell_s=Qh\), shifted-residue comparison permits \(D_0\) only
   at \(h\equiv0,2,4\pmod6\) and \(D_1\) only at
   \(h\equiv0,3\pmod6\); every cross-instruction pairing fails. For an
   `INC` target the label difference is \(A_iQh\). For a DEC nonzero target
   it is \(Qh/A_i\), still a multiple of \(Q\) because the permitted phases
   make \(2\mid h\) or \(3\mid h\). Zero-target differences remain \(Qh\).
   Thus label congruence is a bisimulation and \(Q\ge b(P)\). Conversely,
   applying the displayed compiler to the bisimulation quotient at
   \(Q=b(P)\) and labelling each original state by its class gives
   step-exactness for the original program. Therefore the minimum is
   exactly \(6b(P)\), but only in the stated coupled, every-configuration
   discipline.
2. **The class floor and the \(U_2\) endpoint.** Universality requires all five
   observations \(I_0,I_1,D_0,D_1,H\); omitting one leaves a total nonhalting
   machine or a decidable one-counter/passenger case. If \(b(P)=5\), its
   quotient has one state of each observation and six targets, hence exactly
   \(5^6=15{,}625\) shapes. A revisit with each counter unchanged, or grown
   without an intervening zero branch on that counter, replays forever.
   On an infinite run: if neither zero branch is eventually used, a tail
   control cycle has nonnegative counter deltas; if exactly one is used
   infinitely, the other counter's values at repeated zero events would have
   to decrease forever to avoid replay; if both are used infinitely, both
   increment states recur, so a reachable `HALT` must lie on a nonzero DEC
   branch, which freezes that counter and contradicts that recurrence.
   Hence every five-class shape has decidable halting and \(b(P)\ge6\).
   Separately, queued reverse-preimage splitters on the frozen \(U_2\) table
   made 265 splits and left 270 stable blocks, with precisely
   \[
   \{45,150,270\},\ \{46,151,271\},\
   \{200,230,256\},\ \{201,231,257\}
   \]
   nonsingleton. Therefore \(6b(U_2)=1620>396\).
3. **Bounded masking, repaired valuation height, and G.** Integrality on a
   residue class gives \(m a_r=g(n+m)-g(n)\in\mathbb Z\), so a reduced branch
   slope denominator divides \(m\). Starting with a difference divisible by
   \(m^L\), each of at most \(L\) common branches removes at most one factor
   \(m\); the itinerary is therefore shared. At prime-power modulus,
   infinitely many congruent exponent sources and a pigeonhole over the
   finitely many lengths force a composed slope \(1/B\), and the mirror forces
   \(1/A\). Thus \(A,B\) are powers of the same prime, contradicting
   injectivity. For general \(m^L=uv\), with \(u\) supported on primes of
   \(A\) and \((v,A)=1\), exponents divisible by
   \(\operatorname{ord}_v(A)\) and at least
   \(h_A(u)\) make every pairwise difference divisible by \(m^L\).
   Hence \(B\mid m^L\), and symmetrically \(A\mid m^L\), proving the radical
   inclusion. For fixed length \(\lambda\), at most one exponent above its
   masking threshold and at most \(e\lambda\) below it are possible; summing
   through \(\Lambda\) gives G's bound. Inverting that count gives only the
   sorted \(\Omega(\sqrt N)\) statement, and the exact fractions
   \(k/2^k\) in the sparse assignment tend to zero.

### (d) Strongest attack attempted

The strongest mathematical attack was to use the page's own modulus-6
two-state fixture against the assertion \(m\ge6b(P)\). It really has
\(b(P)=2\) and compiles its six designated reachable configurations at
\(m=6<12\). The attack fails against Fence 3 because the theorem requires
step-exactness on every configuration. The same table fails at the explicitly
named off-orbit configuration \((0,0,1)\); the page uses this witness to mark
the grade boundary rather than hiding it.

The next attack tried to evade the \(b(P)\ge6\) proof with an infinite
five-state run on which both zero branches fire. It also failed: repeated zero
events force both opposite counter values unbounded unless a replay
certificate already fires, so both increment states recur. Any reachable
`HALT` then has to occupy a nonzero DEC target and prevents the corresponding
increment recurrence. The exhaustive \(5^6\) structural inventory leaves no
HALT-reachable shape satisfying those necessary conditions.

A different attack on the package as filed succeeded. The AST of the frozen
masking checker has true-division nodes at lines 119 and 129, and direct
evaluation gives `type(20 / (2**20)) is float`. This contradicts the evidence
page's all-exact-arithmetic reproducibility sentence. It does not invalidate
Theorem T-prime or G—the verifier rechecked those with integers and
`Fraction`—but it refutes the one package's literal evidence surface.

### (e) Dependency check

The filing-time live parent ledger was read from parent commit
`b7e5352f2cd0b6cdd85c019cf711bbe3b8a8d083`.

- L19 is `proved`, tier 1. It is MINGAP's tag-system shell and supplies
  context only; no L19 theorem is consumed.
- L582 is `proved`, tier 1, with no stale mark. The docket describes
  T-prime as citing L582(ii). Under that reading, the cited primitive-root
  clause meets the required standing. In the frozen proof itself, T-prime
  needs only the elementary existence of multiplicative order for a unit
  modulo finite \(v\), and never mentions L582; the argument above is
  self-contained. Thus (e) passes on either reading.
- L315 (tier 2), L527 (open), L568 (tier 0), and L601 (tier 0) are unrelated
  shell or vocabulary rows for the other lots and are not MINGAP premises.
- Fence 3's phase table, target propagation, quotient, \(b(P)\) floor, and
  finite \(U_2\) minimization consume only objects and proofs on the MINGAP
  page plus the frozen table. The 396 comparison is explicitly conditioned
  on a cross-format benchmark, not transported as a total-positive GCF
  theorem.
- Ivanov's published weak universality of \(U_2\) is an explicitly imported
  external theorem. Its 2015 primary thesis was checked for the 278-command
  program and universality statement; the finite claim \(b(U_2)=270\) does
  not depend on universality, while the phrase “published-\(U_2\) route” does.
  Korec's weak-universality definition and its total encoder/decoder
  convention were also checked in the 1996 primary article.
- There is no batch-internal dependency. A/WELD, B/PERTIF, and C/MINGAP were
  verified in docket order, and none consumes another lot's candidate
  verdict. MINGAP passes (e); its package refutation is independent of every
  dual reading above.

## Lot C — disjoint reproduction leg

Preserved leg:
`.fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_c_disjoint.py`.

Rerun:

`python3 .fractal/main.collatz.research.verify_weld_wave_2/memory/harness/lot_c_disjoint.py`

It reads the \(U_2\) table directly from the frozen commit through an in-memory
`git archive`, checks its SHA-256, and ignores the supplied `block` field. It
printed twelve named checks, zero failures, and `RESULT PASS`.

The author's two \(U_2\) algorithms use forward full-signature refinement and
all-pairs greatest-fixed-point deletion. The verifier constructs reverse
transition indices and propagates queued predecessor splitters. A
forward-signature update bug or pair-deletion bug cannot be shared with this
reverse-preimage algorithm. As a supplementary transcription check, an
independent regex parse of Ivanov's primary appendix found 112 decrements, 165
increments, one halt, and exact equality with all 278 frozen JSON commands
after dropping the nonsemantic `block` field. The preserved optional rerun is
the same command above with `--ivanov-text PATH`, where `PATH` is
`pdftotext -layout` output of the thesis; it printed
`PASS C7P Ivanov primary-table transcription`.

The same leg expands the modulus-1 identity as a multivariate integer
polynomial, generates phase slopes from exponent points rather than a stored
table, checks DEC divisibility, enumerates all \(5^6\) quotient target
inventories, derives height 100, and checks the sparse countermodel using
`fractions.Fraction`. Its mathematical route uses only exact integers and
fractions. C11 deliberately evaluates one Python `/` expression solely to
exhibit the frozen author's `float` bug; no mathematical verdict depends on
that floating value.

Failing inputs were run:

- `--expect-b-u2 269` printed
  `FAIL C6 reverse-splitter U_2 minimization`, printed `RESULT FAIL`, and
  exited 1.
- `--expect-height 99` printed
  `FAIL C9 valuation-height countermodel`, printed `RESULT FAIL`, and exited
  1.

For reproduction reference only, the author `main.py` was rerun from a fresh
archive extraction under a 900-second bound. It printed 207 lines, all named
sections passed, and its final line began `GREEN:`. Every checker was then run
separately under the same bound; all printed pass and both mutation audits
killed their planted faults. Those runs do not test the false exact-arithmetic
prose claim.

## Lot C — verdicts

- Fence 2's repaired identity, modulus-axis inventory, guarded “least,” and
  named 396 totalization obligation: refutation-failed.
- Fence 3's mod-\(Q\) DEC invariant and exact coupled-\(6Q\) lower/upper
  closure: refutation-failed.
- \(b(U_2)=270\), the four nonsingleton triples, \(b(P)\ge6\), and the
  qualified \(1620>396\) comparison: refutation-failed.
- Theorem T, T-prime with valuation height, the
  \(2^{100}\nmid6^{39}\) countermodel, and Corollary G's sublevel/order-statistic
  form: refutation-failed.
- The evidence page's “exact integers and `Fraction` throughout”
  reproducibility claim: refuted-as-stated.
- The legacy \(b(P)\ge5\) helper: stale as current endpoint evidence, but its
  weaker inequality is true and is not a mathematical refutation.
- Candidate verdict on the single MINGAP package as filed:
  **refuted-as-stated**.

## Attacks that failed

- **A/WELD:** attacks on the repaired periodic-part sign law, finite-prefix
  invariance, lift freedom, band-vacuity equivalence, and null-set fence all
  failed under exact algebra. WELD nevertheless fell to the distinct
  \((65,41)\) principal-sheet counterexample recorded above.
- **B/PERTIF:** the attempt to turn rationality into an unconditional
  eventually-periodic classification failed because that direction is
  explicitly conditioned on the named-open Periodicity Conjecture. Boundary
  attacks with all-zero periods and arbitrary finite prefixes also failed.
- **C/MINGAP:** the orbit-grade modulus-6 witness failed against Fence 3's
  every-configuration scope; the five-state both-zero-branch escape failed
  against the replay case split; the old logarithmic threshold failed against
  the repaired valuation height; and the sparse assignment attacks only the
  discarded pointwise reading of G. MINGAP nevertheless fell on its false
  reproducibility statement.

## Verdict summary

- Lot A / WELD candidate verdict: **refuted-as-stated**.
- Lot B / PERTIF candidate verdict: **refutation-failed**.
- Lot C / MINGAP candidate verdict: **refuted-as-stated**.
- Docket status: **FILED**. These are isolated candidate verdicts; this
  vehicle asserts no tier promotion.
