---
name: report
desc: |
  Fresh-context refutation report on the frozen WELD and PERTIF packages,
  with MINGAP explicitly pending.
tags: []
sources: []
created: 2026-07-31T00:49:02Z
updated: 2026-07-31T00:49:02Z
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
- Claim pages read from the frozen archive:
  `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index.md`
  and
  `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index.md`.

- Code trees read and rerun from the frozen archive:
  `math/spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/evidence/`
  and
  `math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/`.

- Frozen context pages read only for definitions:
  `math/spine_potential/L527_g1_tower_kill/_index.md`,
  `math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `math/g1_tower/L601_tape_infinitude_form/_index.md`, and
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`.
- The MINGAP tree was extracted but not read or attacked; it remains outside
  this pass under the disk plan's fence.
- There are no separate proof pages for WELD or PERTIF; each proof is on its
  `_index.md`.

## Independence

- Before claim work, `git status --short --branch` showed the vehicle branch
  and only the untracked
  `.fractal/main.collatz.research.verify_weld_wave_2/` seed that this vehicle
  owns. `git rev-parse -q --verify MERGE_HEAD` printed nothing,
  `git log --oneline --merges main.collatz.research..HEAD` printed nothing,
  and the PREPARE conflict scan found no residue outside a documentation line
  that quotes the scan command. No foreign project edit or merge was present.
- `git merge-base HEAD main.collatz.research` printed
  `225143173acd75c6a26938345b88c5fa1f6f7bd4`, exactly the first recorded
  baseline and the frozen pin. The parent later advanced, but this literal
  merge-base did not move and no parent bytes were merged.
- `git cat-file -t 225143173acd75c6a26938345b88c5fa1f6f7bd4`
  printed `commit`.
- The docket paths were extracted by
  `git archive 225143173acd75c6a26938345b88c5fa1f6f7bd4 ... | tar -x`
  into node scratch. The extraction contained 60 files. The frozen page
  SHA-256 values printed as WELD
  `9162c2bb6d3cd986658e3cf915e160919a7e6407ee1913a657264d42d07faa29`,
  PERTIF
  `415e023a38f57b47bb26d6d574122e17b60a6870eb505630a659b3ba685b7b77`,
  and extracted-but-unread MINGAP
  `925f8dd0bf0ca3d3b73b4dfea73a979eb805daadbc3ab57f232e7b22ee142494`.
  No docket mathematics was read from a working tree.

- `fractal radio subs --json` printed `[]` before claim work and again before
  closing this pass. Nothing was unsubscribed because no row existed, and no
  subscription was created.
- `fractal radio messages --json` printed `[]` with `0 unread (0 total; --all
  shows everything)`. There are no arrival UUIDs to log and no KILL/STOP.
  Nothing was opened, replied to, or acted on.
- The only post-freeze read was the sanctioned dependency read
  `git show main.collatz.research:math/lemmas.md`. For this pass it resolved
  parent commit `b7e5352f2cd0b6cdd85c019cf711bbe3b8a8d083`; it was read-only
  and was not merged.
- Verification ordering is A/WELD, then B/PERTIF. The lots are mutually
  independent; this is docket order, not a dependency edge. The elementary
  finite-binary-support fact mentioned across the two pages was independently
  proved in each audit, so neither lot relies on the other's verdict.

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

PENDING — lot C verification not yet run; this report is not yet filed.

## Lot C — disjoint reproduction leg

PENDING — lot C verification not yet run; this report is not yet filed.

## Lot C — verdicts

PENDING — lot C verification not yet run; this report is not yet filed.

## Attacks that failed

PENDING — lot C verification not yet run; this report is not yet filed.

## Verdict summary

PENDING — lot C verification not yet run; this report is not yet filed.
