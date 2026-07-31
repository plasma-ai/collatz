# Pooled four-lot independent verification report

## Header block

- **Verify vehicle:** `main.collatz.g0.verify_pool6`.
- **Vehicle branch:** `main.collatz.g0.verify_pool6`.
- **Commissioning branch:** `main.collatz.g0`.
- **Pinned commit:** `f5846e4a723a0204af3de740b1ea7deb75f726ec`.
- **Frozen lot-1 surfaces read:** the complete committed tree
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/`, including
  `_index.md`, `_proof.md`, and every file beneath `evidence/` (`cover/`,
  `mag2_census/`, and the adopted `verify/` keeper tree).
- **Frozen lot-2 surfaces read:** all 13 committed files beneath
  `math/g0_cycles/L588_corner_window_word_faithfulness/`: the claim card,
  candidate proof, evidence card/driver/committed summary, and the complete
  adopted `evidence/verify/` keeper tree.
- **Frozen lot-2 consumer surfaces read:** every external `L588` hit under
  `math/` at the pin: the L576 and L587 verifier reports, L619's card and
  proof, the generated area index and ledger, and the return-time-census route
  card and engine.
- **Frozen lot-3 surfaces read:** every committed byte beneath
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/`
  `split_support_three_frame_rung/`: the lead card, evidence card, all seven
  Python engines, all 53 output/manifest artifacts, and the complete
  per-level JSON/TSV record. The extraction also included the frozen verify
  charter. In total the lot plus charter comprised 63 files and 324,838 bytes;
  all 24 JSON documents and the corridor TSV parsed, and every other file was
  decoded and read.
- **Frozen lot-4 surfaces read:** all 104 committed files beneath the
  `math/g0_cycles/L372_area1_shell/doors/`
  `area_r_usable_depth_collapse/` door and all eight files beneath the
  `math/spine_potential/L526_no_nontrivial_t_cycles/routes/`
  `one_defect_uck_rung/` route. The Program's citation closure added the
  complete 17-file L618 dossier, L337's card/proof, and L328's
  card/proof/primary engine. With the frozen verify charter, the final lot-4
  read inventory comprised 135 files and 1,092,619 bytes; all 29 JSON
  documents parsed and every file decoded.
- **Frozen dependency and contract surfaces read:**
  `math/g0_cycles/L372_area1_shell/_index.md`,
  `math/g0_cycles/L372_area1_shell/_proof.md`,
  the complete L618 dossier, L337's card/proof,
  `math/g1_tower/L328_rhin87_effective_measure/_index.md`,
  its proof/primary engine, and
  `wiki/nodes/verify.md`.
- **Read method:** every byte used to adjudicate a lot or frozen dependency
  was read by `git archive` or `git show` at the pin, never substituted from
  a working tree. Contract part (e) alone used the sanctioned live-ledger read
  identified below.

## Lot 1 — L587 second cycle

### (a) Claim restated

Let \(p_j/q_j\) be a continued-fraction convergent of
\(\alpha=\log_2 3\), let \(D_j=2^{p_j}-3^{q_j}\), and let \(s_j\) be
the standard cyclic word with \(q_j\) letters, total height \(p_j\), and
letters in \(\{1,2\}\). At one cyclic seam (including the wrap), transfer
an integer amount \(\delta\), \(|\delta|=\mu\), between the adjacent
letters:

\[
(e_{s-1},e_s)\longmapsto(e_{s-1}+\delta,e_s-\delta).
\]

For a possibly letter-invalid result, \(\rho\) is evaluated in
\(\mathbb Z[1/2]\); divisibility by the odd \(D_j\) is well-defined and
rotation-invariant. Put \(Q_j=\log_3 q_{j+1}\). Whenever

\[
q_j-q_{j-1}\ge 3.2Q_j+12
\]

(the stated inventory is \(j=5\) and every \(j\ge 7\)), the claim excludes
\(D_j\mid\rho\) for every rotation, seam, sign, and integer magnitude

\[
1\le\mu\le
\frac{q_j-q_{j-1}-2Q_j-7}{2\log_3 2}.
\]

At the three levels outside that inventory, only \(\mu=2\) is additionally
addressed: \(j=4,6\) have no formal hit, while \(j=3\) has exactly one
canonical formal hit and it is letter-invalid. Every moved word with
\(\mu\ge2\) is letter-invalid, so its exact-\((3x+c)/2^e\) integer-cycle
consequence is vacuous; the \(\mu=1\) consequence is the L372 area-1 shell.
No sharpness assertion is included.

### (b) Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: not found in the mathematical
   argument.** The proof supplies a deterministic conditional cover rather
   than a density argument.
2. **Induction presupposing termination: not applicable.** There is no orbit
   induction.
3. **Probabilistic or averaging heuristic as proof: not applicable.** The
   claimed mechanism consists of identities and explicit inequalities.
4. **Circular use of a Collatz-equivalent statement: not found.** The
   load-bearing imports are the L372 shell identities/bounds and L328's
   effective denominator control, not a restatement of the desired
   all-magnitude exclusion.
5. **Exceptional sets dropped: survived.** The statement explicitly records
   the formal \(j=3\) hit, scopes \(j=4,6\), and makes no \(\mu\ge3\) assertion
   at the three failing levels.
6. **2-adic conjugacy misuse: not found.** The only extension is
   \(\mathbb Z[1/2]\) modulo an odd conductor. The exact wrap and rotation
   identities were rerun on 2,148 wrap, 2,148 wrap-congruence, and 45,852
   rotation cases with zero failures.
7. **Finite verification presented as a uniform proof:
   refuted-as-stated on a reproducibility surface, not on the analytic
   theorem.** The infinite inventory is carried by the displayed inequalities
   and L372, and those survived re-derivation. But `_index.md:115-116` says an
   overlap check was performed exactly through \(j=22\), while neither frozen
   author engine contains that domain. The adopted old verifier already
   records this mismatch; the repaired card retains the sentence without a
   current rerun leg.
8. **Relaxed or averaged dynamics substituted for the orbit: not
   applicable.** Formal-word divisibility is computed exactly, and the card
   explicitly labels the \(\mu\ge2\) cycle consequence vacuous.

#### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system classification occurs.
2. **Uniformity inferred from finitely many instances: survived on the
   theorem surface.** The proof's \(T/H\) inequalities are uniform in the
   stated parameters; finite scans are corroboration. In particular the
   repaired odd-wrap estimate is derived below rather than inferred from its
   922 scanned rows.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** The
   current card roadmap says the wrap \(\nu=-1\) size estimate is checked and
   “discharged at candidate” (`_index.md:229-234`), and the proof contains
   (W0)/(W1)/(WM) (`_proof.md:191-224`). The same frozen evidence tree says
   that this estimate “stands as the named open proof obligation on the
   roadmap” (`evidence/verify/_index.md:35-40`). Both statuses cannot describe
   the pinned artifact.
4. **Sequence quantifiers carry inventory bounds: survived.** The level,
   rotation, seam, sign, and magnitude inventories are explicit, as are the
   three exceptional levels.
5. **Reproducibility notes are claims: refuted-as-stated.** The stated
   aggregate command printed green and exited 0, but its
   `mag2_census/main.py:323-325` deletes the complete default output directory
   and does not regenerate the committed `output/_index.md`. A before/after
   tree diff exhibited that deletion; every regenerated data file otherwise
   matched. Separately, `cover/main.py:1-3` claims exact integer arithmetic
   throughout while lines 28 and 46-67 derive the continued fraction,
   \(\alpha\), and \(\log_3\) values from fixed-precision `Decimal.ln()`.
   Those are exact operations on uncertified approximants, not exact
   transcendental comparisons.
6. **Verdict words spelled in full: satisfied here.** The earlier adopted
   report also spells its historical verdict in full.
7. **Certified-bracket functions fail loudly: not directly applicable.** No
   capped bracket API is advertised. The uncertified `Decimal` route is filed
   under the reproducibility finding above.
8. **Harness leg with no failing input: survived.** All six adopted keeper
   commands were rerun: the three ordinary runs ended `VERDICT=PASS` and exit
   0; the wrap-multiplier and two conductor mutants ended `VERDICT=FAIL` and
   exit 1. The new harness's three controls likewise each flip one named leg.

The neighbouring ensemble-deduplication discipline is not applicable. The
evidence-tests-its-own-clauses discipline does bite: the adopted
`uniform_and_surface.py` still tests the prior pin's three erroneous sentences.
Its green output is a historical regression result, not a leg that can turn red
when the current (W0)/(W1)/(WM) repair is false.

### (c) Weakest steps re-derived

#### 1. Perturbation, wrap transport, and the two-monomial collapse

At an interior seam only \(E_s\) changes, so

\[
\Delta\rho
=3^{q-1-s}2^{E_s}(2^\delta-1)
=\varepsilon(2^\mu-1)2^V3^{q-1-s},
\quad
V=E_s-\mu\,\mathbf 1_{\delta<0}.
\]

At the wrap the literal difference has a different form. Directly,

\[
2^\delta\rho(w')
=\rho(w)+(2^\delta-1)3^{q-1}.
\]

For the standard word \(2^p\equiv3^q\pmod D\), hence the dossier's Laurent
quantity

\[
F=\rho(s_j)+\varepsilon(2^\mu-1)2^V3^{-1}
\]

satisfies \(F\equiv2^\delta\rho(w')\pmod D\). Thus it has the same
divisibility verdict. Multiplying by \(D'=D_{j-1}\), using L372's

\[
\rho_jD'-\rho_{j-1}D=(-1)^j2^{p+p'-2},
\]

and using \(\gcd(D,D')=1\) gives

\[
D\mid\rho(w')
\iff
D\mid\left((-1)^j2^{p+p'-2}
  \varepsilon(2^\mu-1)D'2^V3^{q-1-s}\right).
\]

The exact-rational keeper run and the independent denominator-cleared census
both agreed with these identities.

#### 2. The repaired odd-wrap \(\nu=-1\) estimate

Let \(a=\log_3 2\), \(g=q-q'\), and suppose \(\mu\) is odd, so
\(c=v_3(2^\mu-1)=0\). At \(s=q\), normalization \(T\) has \(\nu=-1\).
After removing the common power of two, its term magnitudes are

\[
X_0=3\cdot2^{p+p'-2-V},
\qquad
X_1=(2^\mu-1)|D'|.
\]

Here \(V=p\) for \(\delta>0\) and \(V=p-\mu\) for \(\delta<0\). With
\(\theta'=p'-q'\alpha\), \(|\theta'|<1/12\), and L372's upper size bound
for \(D'\),

\[
\log_3X_0
=1+q'+a(\theta'-2+\mu\mathbf1_{\delta<0})
<q'+1+\mu a,
\qquad
\log_3X_1<q'+\mu a.
\]

The stated magnitude bound is exactly

\[
g\ge2Q+2\mu a+7.
\]

It implies \(q'+1+\mu a<q-Q-2\), so both terms are strictly below
\(3^{q-Q-2}=B_0/9<M/2\). \(X_1\) is odd and the power of two in \(X_0\)
has exponent at least \(p'-2\ge1\), so the W2 nonzero witness fires.
This re-derivation finds the new wrap block mathematically sufficient; the
refutation is the pinned tree's contradictory account of whether that block is
present/open, not a counterexample to the block.

The independent harness also checked all 464 odd-magnitude wrap rows at
\(j=5,7,8\) by the exact inequalities
\(9q_{j+1}X_i<3^{q_j}\), with zero failures.

#### 3. Scope, exact magnitude arithmetic, and the small levels

Exponentiating the magnitude bound converts it without floating point:

\[
\mu\le\frac{q-q'-2\log_3q_{j+1}-7}{2\log_3 2}
\iff
2^{2\mu}q_{j+1}^2\le3^{q-q'-7}.
\]

This gives exact integer maxima \(11,185,265\) at \(j=5,7,8\); the next
integer fails each comparison. The prior large-\(\mu\) witness is genuinely
absorbed. Exact comparisons give

\[
2^{1054}<3^{665},\quad 3^{19}>2^{30},\quad
1054\cdot9487+30\cdot27=10000108>10^7,
\]

while \(665\cdot9487+19\cdot27=6309368<631\cdot9999\). Together these
prove the old \(0.631\)-surrogate reverses at \(\mu=10000\), while the
replacement \(2^\mu\le2(2^\mu-1)\) is exact and that magnitude lies in the
\(j=9\) range.

For \(\mu=2\), a disjoint upper-mechanical-word enumeration found canonical /
redundant hit counts \(1/4,0/0,0/0\) at \(j=3,4,6\), respectively. Its
\(j=3\) hit is letter-invalid; every one of the \(10,24,106\) canonical moved
words is letter-invalid. More generally, because each original letter is 1 or
2, one of the two changed letters becomes nonpositive whenever \(\mu\ge2\).
The repaired statement carries exactly these qualifications.

### (d) Strongest attack and why it failed

The strongest attack did **not** fail on the complete pinned artifact. It
cross-read every current status sentence and executed every stated evidence
command. Three exact witnesses resulted:

1. **Open/discharged contradiction:** the claim card and proof mark the
   \(\nu=-1\) wrap estimate discharged, while the frozen keeper index says the
   same estimate remains the named open roadmap obligation. The preserved
   harness locates the conflicting statements at card line 229, proof line
   204, and keeper-index line 39.
2. **Non-preserving stated rerun:** the fresh aggregate rerun printed
   `ALL PROBES GREEN` and exited 0, but deleted the committed
   `mag2_census/output/_index.md`. This was observed by snapshotting the
   committed output tree before the run and diffing afterward.
3. **Arithmetic-model mismatch:** the cover labels its route exact integer
   arithmetic throughout while computing \(\alpha\), its continued fraction,
   and \(\log_3\) from finite-precision Decimal logarithms.

The strongest attack on the mathematical exclusion itself *did* fail:
the disjoint exact census reproduced every finite statement count, the repaired
large-magnitude comparisons held, and the wrap estimate above closed. Thus this
is a refutation of L587's full pinned claim/evidence dossier as stated, not a
counterexample to its central divisibility exclusion.

**Named repair shapes (not applied here):**

- Make the keeper index timeless and consistent: either say explicitly that
  the old pin left the wrap estimate open and that the current card adds an
  unaudited candidate block, or, after grading the current block, describe the
  current candidate discharge. Do not simultaneously call the current roadmap
  open and checked.
- Make the magnitude-two generator preserve `output/_index.md` (delete only
  regenerable data files, or write data beneath a separate generated
  directory), then make the stated command tree-clean on rerun.
- Replace the Decimal route by certified integer-power comparisons, or narrow
  the evidence prose to say exactly which values are approximate and which
  downstream comparisons have certified margins.
- Scope the adopted old verifier script/README explicitly to its pinned
  historical artifact; add a current repair-regression leg that goes red if
  the repaired text or (W0)/(W1)/(WM) implication regresses.

### (e) Dependency check

The card's `depends_on` list is exactly `[L328, L372]`. At verdict filing, the
sole sanctioned live read

```sh
git show main.collatz.g0:math/lemmas.md
```

read the ledger at commissioning-parent commit
`af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`. Its L328 and L372 rows
record `proved`, tier `1`, and no stale mark. L372 supplies the one-step
Wronskian, consecutive-conductor coprimality, the size and balanced-path
bounds, rotation/Bohm-Sontacchi interfaces, the three exceptional levels, and
Cond+. L328 supplies the effective denominator control used by L372 for the
all-tail Cond+ statement. The optional two-step identity is derivable from
L372 and is not load-bearing; no L576 assertion is consumed. There is no
batch-internal premise or citation cycle. Contract part (e) passes.

### Verdict

**refuted-as-stated.**

Exact witnesses are the frozen open/discharged wrap-status contradiction, the
observed deletion of a committed index by the stated green rerun, and the
fixed-precision Decimal route under an “exact integer arithmetic throughout”
label. No counterexample to the central divisibility exclusion was found.

### Harness

Preserved at
`.fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/`.

Normal rerun from the repository root:

```sh
ulimit -t 300
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/exact_audit.py
```

It extracts the frozen pin itself, uses integer arithmetic only, and prints
three `PASS LEG` rows, `AUDIT_OUTCOME=REFUTED_AS_STATED`, and
`VERDICT=PASS`. The mathematical reproduction is disjoint:

- author route — standard-word recursion, Wronskian collapse, modular Laurent
  evaluation, and two-shift certificates;
- verifier route — upper mechanical words from ceiling differences, direct
  seam edits, minimal denominator clearing, and ordinary integer divisibility.

Planted controls, each expected to print `VERDICT=FAIL` and exit nonzero:

```sh
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/status_resolved.py
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/math_fault.py
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/rerun_repaired.py
```

The controls respectively remove the status contradiction, replace
\(D_4=7153\) by \(1\) (giving 24 canonical and 264 redundant hits), and model
a tree-preserving honestly labelled regenerator. Fresh runs produced exits
`1,1,1` and flipped exactly the named legs.

## Lot 2 — L588 second cycle

### (a) Claim restated

For an odd positive \(x=x_0\), let

\[
a_{i+1}=v_2(3x_i+1),\qquad
x_{i+1}=\frac{3x_i+1}{2^{a_{i+1}}},\qquad
c_j=\sum_{h=1}^{j}a_h,
\]

and

\[
\rho_j=\sum_{i<j}3^{j-1-i}2^{c_i}.
\]

Then \(2^{c_j}x_j=3^jx+\rho_j\). A word descent at \(j\) means
\(2^{c_j}>3^j\), a word ascent means \(2^{c_j}<3^j\), and an integer
descent means \(x_j<x\). Put

\[
X_w=8320000000000000000000,\qquad J=137528045312.
\]

The repaired candidate asserts four things.

1. Word ascent implies \(x_j>x\), without a size or prefix hypothesis.
2. If \(1\le j<J\) and every proper-prefix value \(x_i\), \(0\le i<j\),
   is strictly above \(X_w\), then word descent is equivalent to integer
   descent. Quantitatively, with
   \(\mu=\min_{i<j}x_i\), the descent threshold is at most
   \((x/\mu)\Theta^*\), where
   \(\Theta^*<8.3185621513\cdot10^{21}<X_w\). Consequently, **for
   \(x>X_w\)** the first word- and integer-descent indices agree below \(J\).
   This boldface qualifier is the second-cycle repair: the old witness
   \(x=1\) word-descends at \(j=1\) but never strictly integer-descends, and
   is now explicitly outside the consequence.
3. At the corner pair
   \((K,A)=(205632218873398596256,325919355854421968365)\),

   \[
   T'=\frac{3^K-2^K}{2^A-3^K},\qquad
   \lfloor T'\rfloor=11235001691093021257301.
   \]

   Thus the odd corner window starts at
   \(11235001691093021257303\), ends at
   \(17233559145553948757361\), and lies strictly above \(1.35X_w\).
4. On that corner window and for \(1\le j\le122\), the frame can be
   deleted: word descent and integer descent agree for every prefix. The
   stated realisable-word envelope passes through \(122\) and first fails
   at \((j,c)=(123,195)\). No frame-free conclusion is asserted for
   \(123\le j<J\), and nothing is asserted at \(j\ge J\).

### (b) Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: survived.** The uniform range below
   \(J\) follows from a lattice lemma on every denominator stretch, not a
   density calculation. Clause (iv) is a finite exact rectangle.
2. **Induction presupposing termination: not applicable.** The only
   inductions prove finite prefix identities and carry bounds.
3. **Probabilistic or averaging heuristic as proof: survived.** The only
   heuristic is explicitly labelled in proof section 7 and is not used.
4. **Circular use of a Collatz-equivalent statement: not found.** The proof
   derives the orbit identity, sign implication, threshold, lattice lemma,
   and cap envelope in the dossier itself.
5. **Exceptional sets dropped: survived.** The strict horizon, strict frame,
   \(j\le122\) frame-free range, \(x=1\) boundary, and \(x=165\) below-floor
   witness are all explicit. In particular, `_index.md:40-48` both states
   \(x>X_w\) and explains why the old \(x=1\) witness is excluded.
6. **2-adic conjugacy misuse: not found.** The word-class check uses ordinary
   integer congruences modulo \(2^{c+1}\), and every theorem sentence concerns
   literal positive odd Syracuse prefixes.
7. **Finite verification presented as a uniform proof: survived on the
   mathematical claim.** The 44 half-open stretches cover every
   \(1\le j<J\) by the proved unimodular lemma; the million-denominator scan
   is expressly redundant. The false keeper-inventory count below is a
   reproducibility-note defect, not the source of uniformity.
8. **Relaxed or averaged dynamics substituted for the orbit: survived.**
   Clause (iv)'s \(\mathrm{RHO}\) is explicitly an upper envelope. Its strict
   inequality implies the literal threshold inequality for every realisable
   word; it is not asserted to characterise realisable words.

#### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No model
   classification is invoked.
2. **Uniformity inferred from finitely many instances: survived.** The
   continued-fraction partition and lattice lemma are symbolic; the constants
   are selected by 44 certified rational comparisons. The optional deep
   finite anchor is corroborative, not a premise.
3. **Consequence sentences are claim surfaces: mixed.** The repaired
   first-descent consequence survived: all earlier word ascents are integer
   ascents, so for \(x>X_w\) all values before the first word descent exceed
   \(x>X_w\), exactly furnishing clause (ii)'s frame. The committed adopted
   keeper is stale, however: `frame_scope.py:97-99` still says that “the
   frozen statement” lacks an above-floor qualifier, although the same frozen
   card carries it at `_index.md:40-48`. Also, the card's phrase that frame
   deletion beyond \(122\) “needs residue-class information” must be read in
   the narrower sense actually proved: every envelope using only the displayed
   chain and realisability caps fails at \((123,195)\). Necessity for every
   conceivable proof was not established.
4. **Sequence quantifiers carry inventory bounds: survived.** The card
   distinguishes \(j<J\), \(j\le122\), and \(j\ge123\), and names every
   frame and endpoint explicitly.
5. **Reproducibility notes are claims: refuted-as-stated.** Frozen
   `evidence/verify/_index.md:33` calls `run_all.sh` “all four legs plus the
   three flipping controls.” The literal runner has four `run_fail` calls
   (`run_all.sh:34-37`), the README lists four controls
   (`README.md:31-44`), and the just-run aggregate printed four
   `EXPECTED_CONTROL_EXIT=1` rows. This is an exact committed-content
   contradiction.
6. **Verdict words spelled in full: satisfied here.** The report below uses
   `refuted-as-stated` in full.
7. **Certified-bracket functions fail loudly: survived in the default
   path.** Continued-fraction extraction proceeds only when interval endpoints
   have the same floor, exponential bounds are outward rational bounds, and
   close scaled-anchor comparisons abort instead of guessing.
8. **Harness leg with no failing input: survived.** All four adopted
   ordinary legs printed `VERDICT=PASS` and exited 0; all four adopted
   controls printed `VERDICT=FAIL` and exited 1. Each of the three new
   controls also flipped exactly its named leg.

The neighbouring-ensemble deduplication discipline is not applicable. The
evidence-tests-its-own-clauses discipline exposes a secondary coverage gap:
the adopted `frame_scope.py` remains a regression harness for the *old*
unqualified sentence, not a leg that turns red if the repaired \(x>X_w\)
qualifier or its first-descent derivation regresses. The new harness supplies
that missing current-statement leg.

#### Consumer sweep

Frozen `git grep` found 32 external hits in exactly eight files. Each file was
read at every hit:

1. `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report.md` —
   **survived; not a consumer.** Its hits only describe the old verifier's
   isolation and archive inventory.
2. `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/report.md`
   — **survived; not a consumer.** Its hits are the same historical
   bookkeeping plus an explicit statement that no L588 assertion is
   load-bearing.
3. `math/g0_cycles/L619_corner_prefix_budget_exclusion/_index.md` —
   **survived.** L619's minted conclusion excludes the word-descent branch;
   the L588 extension is expressly open, conditional, and restricted to the
   corner window and \(k\le122\).
4. `math/g0_cycles/L619_corner_prefix_budget_exclusion/_proof.md` —
   **survived.** Part II is fenced out of L619's minted claim and explicitly
   cites the repaired \(x>X_w\) sentence, the corner window above
   \(1.35X_w\), and the frame-free \(j\le122\) clause.
5. `math/g0_cycles/_index.md` — **survived; generated navigation only.**
6. `math/lemmas.md` — **survived; generated views only.** Its L588 row
   reproduces the repaired qualifier, while the L619 row fences candidate
   L588 use out of its theorem.
7. `math/spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/_index.md`
   — **survived.** The route requires the proper-prefix-above-\(X_w\) frame
   for a cycle minimum, records \(j\le122\) as frame-free, and labels L588
   open with re-verification pending.
8. `math/spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/corner_block_tiling/census_port.py`
   — **survived at its stated candidate use.** The coefficient cut is
   explicitly corner-window and \(k\le122\); in the implemented horizon
   \(k\le25\), its odd landing has \(j=f\le k\), and the surrounding dossier
   says the universal implication is supplied by L588 only at candidate
   standing.

No consumer uses the pre-repair, unqualified first-descent sentence.

### (c) Weakest steps re-derived

#### 1. Sign, frame, and the repaired first-descent consequence

Induction on the exact Syracuse recurrence gives

\[
2^{c_j}x_j=3^jx+\rho_j,\qquad
\rho_{j+1}=3\rho_j+2^{c_j},\qquad \rho_j>0\ (j\ge1).
\]

If \(2^{c_j}<3^j\), then

\[
x_j-x=\frac{(3^j-2^{c_j})x+\rho_j}{2^{c_j}}>0.
\]

If \(2^{c_j}>3^j\), then

\[
x_j<x\quad\Longleftrightarrow\quad
x>\frac{\rho_j}{2^{c_j}-3^j}.
\]

Writing \(r_i=\rho_i/3^i\) and
\(\varepsilon_i=c_i-i\log_2 3\) gives

\[
2^{\varepsilon_i}x_i=x+r_i,\qquad
r_{i+1}=r_i+\frac13\,2^{\varepsilon_i}.
\]

For \(\mu=\min_{i<j}x_i\), this yields the geometric-recursion bound

\[
r_j\le \frac{x\,j}{3\mu}
\exp\!\left(\frac{j-1}{3\mu}\right).
\]

At \(\mu>X_w\) and \(j<J\), the certified envelope makes the threshold
strictly less than \(x\). Before the first word descent, every index is a word
ascent, hence every \(x_i>x\). Therefore \(x>X_w\) supplies the full
proper-prefix frame at the first word descent. At \(x=1\), the premise fails;
the old witness is explicitly excluded rather than hidden.

#### 2. Complete one-sided ladder and threshold envelope

For \(\alpha=\log_2 3\), put
\(\delta(n)=\lceil n\alpha\rceil-n\alpha\). Let upper and lower lattice
points \(U=(q,p)\), \(L=(s,r)\) be unimodular, with errors
\(d=p-q\alpha>0\) and \(\lambda=s\alpha-r>0\). Writing
\((n,\lceil n\alpha\rceil)=uU+vL\), any hypothetical
\(0<\delta(n)<d\) forces \(u,v\ge1\), hence \(n\ge q+s\). Thus

\[
1\le n<q+s\quad\Longrightarrow\quad\delta(n)\ge d.
\]

The same sign walk gives
\(\delta(n)\ge\lceil n/q\rceil d\). Consecutive upper
semiconvergents differ by the lower partner and retain determinant one, so
their half-open stretches meet without a gap from \(1\) to \(J-1\).
Combining the refined inequality with
\(2^z-1\ge z\log 2\) reduces the theorem to 44 outward rational
comparisons. Fresh output printed

\[
\Theta^*<8.318562151294\cdot10^{21}<X_w,\qquad
\Theta^{**}<4.3585\cdot10^{21}.
\]

The complete default driver printed all 40 checks and
`ALL 40 CHECKS PASSED`; its regenerated summary was byte-for-byte equal to
the committed summary.

#### 3. Corner endpoint and the frame-free \(j\le122\) envelope

With \(\Lambda=A\log2-K\log3\), certified series bounds give
\(0<\Lambda<1\) and bound

\[
T'=\frac{1-(2/3)^K}{e^\Lambda-1}
\]

between rationals having the same floor,
\(11235001691093021257301\). Thus the least odd window element is
\(11235001691093021257303>1.35X_w\); the repaired display remains intact at
`_index.md:196`.

For a realised word of length \(j\), total weight \(c\), and
\(x\le X^*\), both

\[
c_i\le c-(j-i),\qquad 2^{c_i}\le4^ix
\]

hold. Termwise monotonicity therefore gives the stated \(\mathrm{RHO}(j,c)\)
upper bound. Exact integer comparison passes for every admissible \(c\) and
\(1\le j\le122\), then first fails at \((123,195)\). The cap-feasible letter
assignment \((73,1,\ldots,1)\) has carry

\[
3^{122}(1+2^{73})-2^{195}
\ge
11235001691093021257303(2^{195}-3^{123}),
\]

so every envelope using only those two caps must fail there. This proves the
advertised method ceiling, not a counterexample to frame-free faithfulness at
\(j=123\).

### (d) Strongest attack and why it failed

The strongest attack **did not fail on the full pinned dossier**. It found the
literal reproducibility contradiction:

- `evidence/verify/_index.md:33` says **three** flipping controls;
- `evidence/verify/run_all.sh:34-37` contains **four** `run_fail` calls;
- `evidence/verify/README.md:31-44` documents **four** controls; and
- the fresh aggregate run printed four expected-control exits and
  `SUITE=PASS`.

The new harness generalised the catch across every frozen keeper index,
README, and aggregate runner. The offending phrase occurs only here, and its
only associated runner has four controls. A planted “coverage repaired”
version changing three to four makes the refutation leg go red.

The stale `frame_scope.py:2,97-99` description provides a second statement-
surface inconsistency: it calls the pinned claim unqualified, while the pinned
claim is explicitly qualified. The script still usefully reproduces the old
\(x=1\) boundary attack, but its prose does not describe the current artifact.

All reruns used a dependency-free scratch venv whose interpreter printed
Python 3.13.12, Clang 21.0.0, and macOS-26.5.2-arm64. Bounded by
`ulimit -t 600`, the author command from the frozen claim root printed all 40
checks, ended `ALL 40 CHECKS PASSED`, and exited 0 in 2.36 seconds. The
evidence-card command, run verbatim from frozen `evidence/`, did the same and
exited 0 in 2.31 seconds. In both cases the regenerated
`evidence/output/summary.txt` was byte-for-byte equal to the committed
snapshot. Each of the four adopted ordinary commands printed
`VERDICT=PASS`/exit 0; each of the four controls printed
`VERDICT=FAIL`/exit 1. The aggregate printed all eight runs,
four `EXPECTED_CONTROL_EXIT=1` rows, and `SUITE=PASS`, exiting 0 in
0.86 seconds.

The strongest attacks on the **repaired mathematics** failed. The author
driver, every adopted ordinary leg and control, the exact \(x=1\) scope
check, all eight consumer files, and the disjoint word-first reproduction
found no counterexample. The disjoint leg enumerated all 24,309 positive
compositions of lengths \(1\) through \(8\) and excess height at most \(8\),
solved the realising odd class modulo \(2^{c+1}\), and reported zero residue,
identity, or predicate failures across 953 ascent, 922 framed, and 609
first-descent checks.

**Named repair shapes (not applied here):**

- Change “three flipping controls” to “four flipping controls” in the keeper
  index.
- Relabel `frame_scope.py` as a historical regression for the old sentence,
  and add a current-statement leg that checks the repaired \(x>X_w\)
  qualifier and its first-descent derivation.
- Keep the \(j=123\) limitation expressly caps-only: what is proved is that
  the displayed chain/realisability-cap envelope cannot cross \(123\), not
  that every possible frame-deletion proof must use residue classes.

### (e) Dependency check

The frozen card declares `depends_on: []`. Its proof derives every
load-bearing identity and inequality, so contract part (e) passes vacuously.

At verdict filing, the sole sanctioned live-parent content read was

```sh
git show main.collatz.g0:math/lemmas.md
```

at parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`.
The live L1/L2 and L369/L370/L371 rows remain in the states required by the
charter and have no stale marker. They are orientation and exact-constant
cross-checks only; the proof does not consume them. L619 is a downstream
consumer, not a premise, and its live row expressly fences L588 out of its
minted theorem. No unlisted load-bearing dependency or citation cycle was
found.

### Verdict

**refuted-as-stated.**

The exact witness is the pinned keeper index's count of three controls against
the runner, README, and fresh execution's count of four. The stale adopted
script description independently misstates the repaired frozen scope. No
counterexample to L588's repaired mathematical statement was found.

### Harness

Preserved at
`.fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/`.

Normal rerun from the repository root:

```sh
ulimit -t 300
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/exact_audit.py --root .
```

It extracts the frozen pin itself, imports no candidate code, and prints three
`PASS LEG` rows, `AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`.
The routes are disjoint:

- author route — start-integer-first orbit iteration plus continued fractions
  and logarithm enclosures;
- verifier route — enumerate positive exponent compositions first, solve each
  unique odd residue class by modular inversion modulo \(2^{c+1}\), then use
  the literal odd map only as a cross-check.

Planted controls, each expected to print one named `FAIL LEG`, end
`VERDICT=FAIL`, and exit nonzero:

```sh
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/drop_frame.py --root .
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/word_modulus.py --root .
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/coverage_repaired.py --root .
```

They respectively expose the exact \(x=1\) witness by dropping the repaired
frame, replace the exact \(2^{c+1}\) word modulus by \(2^c\) (12,286 residue
failures), and repair the keeper count so the dossier-refutation detector
must disappear. Fresh runs exited `1,1,1` and each flipped exactly its named
leg.

## Lot 3 — wrap-transport batch

### (a) Claim restated

Fix a convergent cell \(D_j=2^{p_j}-3^{q_j}\) and its balanced ladder word;
the divisibility certificate is sign-agnostic, while plus-cycle consumption
selects \(D_j>0\). On the area-3 **split-support** stratum, the perturbation
support is one adjacent pair and one separated singleton. After the adjacent
pair is coalesced and powers of 2 and 3 are stripped, its defect is asserted
to have two ordered carry monomials with coefficients in
\(\{1,5,7\}\). Multiplying a putative divisibility hit by
\(U=D_{j-1}\) and using the L372 Wronskian produces three nonzero
completion frames \(N,H,X\).

The frozen author-candidate has three substantive obligations:

1. For the fixed-cut interior convention, the four sufficient regions

   \[
   (N,H_1,H_2,X)=(116,148,596,412)
   \]

   cover whenever

   \[
   q_j-2q_{j-1}\ge 3\log_3 q_{j+1}+15.
   \]

2. For every split \(uv\), with \(u\) having \(i\) letters and height \(h\),

   \[
   2^h\rho(vu)\equiv3^i\rho(uv)\pmod {D_j}.
   \]

   Rotation invariance and the four seam-zero positions—absent, singleton
   at 0, pair \((0,1)\), and pair \((q-1,0)\)—are asserted to yield a
   uniform two-monomial normal form. Its cyclic region constants are

   \[
   (N,H_1,H_2,X)=(228,596,8568,1412),
   \]

   and its sufficient corridor has constant 20.

3. On the exact \(j=7,\ldots,20\) corridor table, the failures are precisely

   \[
   \{12,13,15,18,19\}
   =\{j:a_j=1\}
   =\{j:q_j-2q_{j-1}<0\}.
   \]

At the two finite bases \(j=7,8\), the cyclic inventory is claimed to contain
\(986{,}166\) valid rows, of which \(5{,}026\) use seam zero; the
\(979{,}308\) fixed-cut rows are literal subsets, and there are no
divisibility hits. The three-singleton stratum and the negative-margin levels
remain outside the claim.

### (b) Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: not found.** The candidate states a
   deterministic corridor implication and separately fences the
   three-singleton and negative-margin strata.
2. **Induction presupposing termination: not applicable.** No orbit induction
   is used.
3. **Probabilistic or averaging heuristic as proof: not found in the stated
   candidate.** The horizon samples are expressly described as boundary
   probes, not as the uniform discharge.
4. **Circular use of a Collatz-equivalent statement: not found.** The only
   clear mathematical premise is the L372 Wronskian; the target is a proper
   split-support subproblem.
5. **Exceptional sets dropped: survived.** The five table failures,
   three-singleton residue, semiconvergent mirror hit, and conductor-sign
   selection are all named.
6. **2-adic conjugacy misuse: not found.** The transport takes place modulo
   the odd integer \(D_j\), and both powers multiplying \(\rho\) are units.
7. **Finite verification presented as a uniform proof:
   refuted-as-stated.** The finite base census and corridor table rerun, but
   the claimed uniform region implications do not have their advertised
   algebraic derivation in the frozen tree. `envelope_hardening.py:4` says an
   accompanying `REPORT.md` gives it; no such file is committed. The engine
   merely installs the factors and multipliers at lines 327–346. Therefore
   the overlap argument is conditional on an unproved load-bearing assertion,
   despite `_index.md:118-120,192-196` saying the algebraic-level hardening
   carries a candidate discharge.
8. **Relaxed or averaged dynamics substituted for the orbit: not
   applicable.** Every finite row uses the literal word \(\rho\) identity and
   exact conductor.

#### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system or certificate-class extension is classified.
2. **Uniformity inferred from finitely many instances:
   refuted-as-stated on the missing derivation.** The constants are uniform
   in \(j\), but the frozen code checks them at \(j=7,8\) and hard-codes their
   arithmetic; it does not derive the balanced-word inequalities that would
   make each region sufficient for arbitrary corridor levels.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** Three
   exact claims fall independently: (i) the card says all three obligations
   carry candidate discharges although the regional proof file is absent;
   (ii) `evidence/_index.md:35-36` says no float decides anything although
   `horizon_sample.py:12` uses eleven floating-point quantiles to select the
   sampled inventory; and (iii) the advertised “source manifest” neither
   validates the committed tree nor includes the three new load-bearing
   engines.
4. **Sequence quantifiers carry inventory bounds: survived.** The table is
   explicitly \(j=7,\ldots,20\); the corridor theorem is conditional; its
   complement and the three-singleton family remain outside.
5. **Reproducibility notes are claims: refuted-as-stated.** From
   `evidence/`, `shasum -a 256 -c output/SHA256SUMS` found only 4 of 50
   paths; from `evidence/output/`, 35 rows printed `OK` and 15 could not be
   read. The manifest mixes roots, names absent `ANALYSIS.md` and
   `REPORT.md`, includes interpreter cache files, and omits
   `envelope_hardening.py`, `cyclic_wrap_census.py`, and
   `cyclic_wrap_frames.py`. In addition, `kill_tests.py:18` and
   `j12_extended_shifts.py:5-6` hard-code a scout scratch path, so both
   archive-root runs end in `FileNotFoundError`. There is no aggregate
   `main.py`.
6. **Verdict words spelled in full: satisfied here.** This report uses
   `refuted-as-stated` and `refutation-failed` without abbreviation.
7. **Certified-bracket functions fail loudly: survived.** The continued-
   fraction certificate uses exact `Fraction` atanh bounds and assertions;
   the horizon float finding is inventory selection, not a falsely certified
   bracket. Exact rational reconstruction showed that the eleven floats happen
   to choose the same grid points at \(j=9,\ldots,13\), so no stronger
   numerical claim is made.
8. **Harness leg with no failing input: survived for this verification
   vehicle.** Each of the four preserved legs has a planted mathematical or
   artifact input that turns exactly that leg red. The frozen candidate has no
   aggregate planted-control suite, but it makes no contrary control-count
   assertion.

The ensemble-deduplication discipline is not applicable: no significance
claim over merged orbits occurs. The evidence-tests-its-own-clauses discipline
does bite. No frozen leg can fail when the missing regional derivation is
wrong; no leg checks the “no float” sentence; and the source manifest excludes
the very engines carrying the new candidate obligations.

### (c) Weakest steps re-derived

#### 1. Rotation transport

For words \(u,v\), let \(i=|u|\), \(q-i=|v|\), \(h=\sum u\), and
\(p-h=\sum v\). Direct concatenation gives

\[
\rho(uv)=3^{q-i}\rho(u)+2^h\rho(v),\qquad
\rho(vu)=3^i\rho(v)+2^{p-h}\rho(u).
\]

Multiplying the second identity by \(2^h\) and reducing
\(2^p\equiv3^q\pmod D\) yields

\[
2^h\rho(vu)
\equiv 3^i2^h\rho(v)+3^q\rho(u)
=3^i\rho(uv)\pmod D.
\]

No balanced-word property enters this identity. The disjoint harness checked
it for every cut of every positive word over \(\{1,2,3,4\}\) of lengths
2 through 7: 123,792 cut checks and zero failures.

#### 2. The four seam-zero cases

Let \(d_s\) denote the transfer across seam \(s\), and let \(E_i\) be the
unperturbed prefix height. After rotating a chosen cut to zero,

\[
E'_i-E_i=-d_0+d_i.
\]

Put \(s=2^{-d_0}\) and choose the least positive power \(L\) clearing the
denominators of \(s\) and \(1-s\). Away from the changed sites,
\(\rho(w')\) is \(s\rho(w)\); the \(i=0\) term contributes the boundary
correction \(L(1-s)3^{q-1}\). This leaves exactly four possibilities:

- if seam zero is absent, there is no boundary correction;
- if it is the singleton, the boundary term is the singleton carry;
- if it is the first seam of the adjacent pair \((0,1)\), that boundary term
  coalesces with the seam-1 term;
- if the pair is \((q-1,0)\), multiplication by 3 changes the boundary term
  to \(L(1-s)3^q\), and \(3^q\equiv2^p\pmod D\) coalesces it with the
  terminal seam term.

Thus only an adjacent-pair carry and a separated singleton remain, up to a
2–3 unit. A generic sparse-monomial reconstruction—not the candidate
normalizer—recovered exactly these four cases on all 5,026 seam-zero rows.
It directly recomputed the integer \(\rho(w')\) for every one and reported
zero congruence, taxonomy, region, or selected-frame failures. The observed
unit multipliers were a subset of the claimed set, and the claimed head,
coefficient, and offset bounds all held.

#### 3. Corridor pinch and exact table

Assume, for this paragraph only, that each displayed regional inequality
really is sufficient for its named frame. In the fixed-cut \(H_1\) branch,
simultaneous failure of \(H_1\) and \(X\) gives

\[
3^{q-2q'}\le148\cdot412\,(q_+)^2.
\]

Failure of \(N,H_2,X\) gives

\[
3^{q-2q'+1}\le596\cdot116\cdot412\,(q_+)^3.
\]

The corridor \(q-2q'\ge3\log_3q_++15\), together with

\[
3^{15}=14{,}348{,}907>60{,}976,\qquad
3^{16}=43{,}046{,}721>28{,}484{,}032,
\]

contradicts the respective simultaneous failures. The same multiplication
with cyclic constants gives the advertised pinch; in particular

\[
3^{13}=1{,}594{,}323>596\cdot1412=841{,}552,
\]
\[
3^{20}=3{,}486{,}784{,}401
>8568\cdot228\cdot1412=2{,}758{,}347{,}648.
\]

Fresh exact `Fraction` reconstruction recovered the continued-fraction
prefix, and pure integer-power comparisons at every \(j=7,\ldots,20\)
gave the fixed and cyclic failure set
\(\{12,13,15,18,19\}\), exactly equal to the \(a_j=1\) and negative-margin
sets. This proves the overlap *conditional on regional sufficiency*; it does
not fill the missing balanced-word derivation of those region implications.

### (d) Strongest attack and why it failed

The strongest attack on the finite wrap mathematics failed. Three frozen
load-bearing engines reran under explicit alarms and printed the claimed
counts and inequalities. Their four generated outputs—the cyclic census,
cyclic frames, envelope result, and corridor TSV—were byte-for-byte equal to
the committed artifacts. The independent route then regenerated all
\(986{,}166\) cyclic rows, found all \(5{,}026\) seam-zero rows, proved the
\(979{,}308\) fixed-cut keys a literal subset, and found zero divisibility
hits. It reconstructed all seam-zero \(\rho\) values instead of trusting
constant-time updates. Two initially over-strong development assertions—one
equating every nonwrap row with the fixed-cut subset, and one assuming a zero
counter key must exist—were rejected, replaced by the literal fixed-cut
predicate and an explicit zero assertion, and independently rerun.

The horizon outputs also reproduced: \(3{,}031/3{,}031\) rows closed at
\(j=9,10,11\); the corrected \(j=12\) run printed 406 valid, 326 closed,
and 80 failures; the \(j=13\) run printed 216 valid, 179 closed, and 37
failures. The latter two JSON files are byte-identical to the committed
versions. Recreating the hard-coded scout-relative directory in node-local
scratch allowed the remaining scripts to reproduce their committed bytes:
the semiconvergent witness is

\[
(p,q,\Delta,\rho)=(11,7,-139,2363),
\]

and the wider \(j=12\) shift scan tested 80 failures and newly closed zero.
That emulation validates the integer work but does not cure the nonportable
paths.

The attack **did not fail on the pinned dossier**. It found three independent
exact witnesses:

1. The claimed algebraic regional derivation is absent. The engine explicitly
   delegates it to a nonexistent `REPORT.md`; the finite row checks cannot
   supply the missing all-corridor implication.
2. The 50-row `SHA256SUMS` file fails from both plausible roots and omits all
   three new load-bearing engines.
3. “No float decides anything” is literally false for the deterministic
   sample inventory, and two advertised engines cannot run from the archive
   without synthesising another node's scratch layout.

`output/coalescence_control.stdout` records 1,960 zero mismatches, but the
source that produced that standalone output is not committed; therefore that
particular control cannot be independently rerun from the lot. Current
`probe.py` does carry a coalescence check during its enumerations, so this is
an evidence-provenance defect rather than a demonstrated false identity.

**Named repair shapes (not applied here):**

- Commit the promised algebraic report—or put the complete balanced-word
  derivation in the claim proof—and add a clause-sensitive leg that fails when
  any regional implication is weakened.
- Replace all scout scratch literals by input/output arguments or paths
  relative to the extracted evidence root; provide one aggregate runner.
- Replace the float quantile grid by exact rationals and regenerate the sample
  artifacts.
- Regenerate a single-root manifest from committed source and outputs,
  excluding caches and including the three load-bearing engines; gate it with
  a planted stale-manifest control.
- Commit the coalescence-control source and clarify whether the adjacent-
  cluster sibling is merely context or a consumed premise.

### (e) Dependency check

The live-parent ledger was read only through

```sh
git show main.collatz.g0:math/lemmas.md
```

at parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`.
The L372 Wronskian is the sole clear load-bearing imported claim; its live row
is proved, meets contract part (e)'s recorded-standing threshold, and has no
stale marker. L5, L118, and L167 are contextual fences; L575 is explicitly
marked not applicable here; L526 is the target/container.

The adjacent-cluster sibling has no minted claim id and remains at
author-candidate standing. Contract part (e) therefore has two readings:

- **Contextual reading:** the sentence “which coalesces per the sibling lead”
  identifies the stratum only, while the local two-monomial formula and fresh
  direct checks re-establish every coalescence fact used. On this reading,
  L372 is the only premise and part (e) passes.
- **Premise reading:** the phrases “per the sibling lead” and “the sibling
  lead's coalescence identity” consume that sibling's unverified assertion.
  On this reading, part (e) fails outright. The missing standalone control
  source makes this reading materially possible rather than cosmetic.

The commissioner must classify the citation when grading. Under either
reading, the dossier is already refuted on the independent surfaces above.

### Verdict

**refuted-as-stated.**

The transport identity, four-case seam-zero normal form at both finite bases,
full cyclic census, exact corridor table, and displayed numerical witnesses
are **refutation-failed**. No counterexample to those finite statements was
found. The all-corridor candidate discharge is not verified because its
load-bearing regional derivation is absent, and the explicit manifest,
exact-arithmetic, and archive-runnability statements have the witnesses
listed above. This verdict moves no standing.

### Harness

Preserved at
`.fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/`.
It uses only the Python standard library, extracts the frozen commit itself,
and neither imports nor executes candidate code.

Normal rerun from the repository root:

```sh
ulimit -t 300
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/exact_audit.py \
  --root .
```

The fresh normal run printed four `PASS LEG` rows,
`AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`. Its author/verifier
routes are disjoint: the author enumerates two ladder words and uses
constant-time cyclic updates plus a hand-coded normalizer; this harness starts
from all small positive words for transport, uses generic prefix-height
changes, reconstructs the integer \(\rho\) of every seam-zero row, and groups
sparse monomials without calling the candidate normalizer.

The four controls each printed exactly one named `FAIL LEG`, ended
`VERDICT=FAIL`, and exited 1:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/swap_transport.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/drop_pair_last_case.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/corrupt_region.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/repair_manifest.py --root .
```

They respectively swap the transport multipliers, delete the
\((q-1,0)\) case, change the fixed \(H_2\) multiplier \(596\) to \(595\),
and replace the stale mixed-root manifest by a committed-engine manifest.
Each mutation flips only its intended leg.

## Lot 4 — uck cross-reading pair

### (a) Pair restated

The door-side Program and the route-side transport note describe one
cross-reading, not an implication between the two open programs.

On the door side, the top-band convergent-word program multiplies by a shallower
convergent conductor.  Its exact transfer carrier is

\[
\rho_jD_{j-m}-\rho_{j-m}D_j
=(-1)^{j-m+1}2^{p_{j-m+1}+p_{j-m}-2}K_{j-m,j},
\]

with \(K\) a deformed continuant.  A usable depth additionally needs size,
valuation, and coprimality inputs.  On the route side, a periodic comb
\(C=(k,h)\), repeated \(m-1\) times with one defective circuit
\(C'=(k+\kappa,h+\eta)\) at position \(b_0\), is multiplied by

\[
D(C)=2^{k+h}-3^k.
\]

The repeated geometric sums then collapse to six signed monomials.  The two
homes align the following roles:

- \(D(C)\) plays the door's auxiliary \(D_{j-1}\);
- the six-monomial identity plays the depth-continuant collapse;
- the split over \(b_0\) plays the seam-spread regime split;
- the intended large-parameter input is L328;
- only the order “size, valuation, gcd” and the T-form normalization lesson
  transport.  The door's \((W)/(G)\) selector does not transport, neither
  program subsumes the other, and no theorem or mint rides the note.

The audited assertion is that the two descriptions say the same mathematics
and that their declarative content is supported by the committed route probe
and the door artifacts it names.

#### Claim-by-claim cross-reading table

| surface | door Program | route transport note | audit |
|---|---|---|---|
| Domain | periodic-comb bottom band versus Christoffel top band; neither statement subsumes the other | one-defect cell-coordinate instance of the *template*; door theorems do not transport | aligned |
| Auxiliary conductor | \(D(C)\) against \(D_{j-1}\) | \(D(C)\) “plays \(D_{j-1}\)” | aligned |
| Collapse carrier | six monomials against depth continuant \(K\) | six-monomial relation “plays” the continuant collapse | aligned; both exact finite carriers reran |
| Regime variable | defect position versus seam frames | \(b_0\) versus seam-spread frames | aligned |
| Large-parameter input | “close large parameters by L328” | “L328 closes large parameters on both sides” | textually aligned but unsupported as a present-tense closure |
| Transported content | navigation only; neither statement subsumes; no uck mint before audit | battery order and T-form lesson only; \((W)/(G)\) has no comb analogue; no mint | aligned |
| Finite uck evidence | cited through the route | nine-check engine and parameter-bounded scan | reproduced exactly |
| L618 size-law receipt | depth carrier and size normalization cited | T-form ruling cited | substantive probe reproduced, but the committed manifest is broken and the dependency is unpinned |

No constant, conductor index, domain, sign, or scope qualifier is contradicted
between the two homes.  The divergence attack therefore failed.  The pair falls
instead on its shared support surface.

### (b) Audit-checklist verdicts

#### Canonical modes

1. **“Almost all” upgraded to “all”: not found.** The transport note is
   explicitly an open, uniform posed problem; the finite boxes are separately
   labelled empirical.
2. **Induction presupposing termination: not applicable.** No orbit induction
   occurs.
3. **Probabilistic or averaging heuristic as proof: not found in the
   cross-reading.** The route engine has seeded sample legs, but the identities
   were re-derived algebraically and the two cited censuses are exhaustive on
   their stated finite domains.
4. **Circular use of a Collatz-equivalent statement: not found.** The
   cross-reading relates two proper cycle subprograms and expressly says no
   theorem transports.
5. **Exceptional sets dropped: survived.** The comb and Christoffel domains
   remain distinct; the \((W)/(G)\) selector's missing comb analogue, the
   \(\Delta>0\) sign fence, and the infinite fixed-\(K\) family are all named.
6. **2-adic conjugacy misuse: not applicable.** The statements use exact
   integer carry identities and odd conductors, not a shift-to-integers
   transport.
7. **Finite verification presented as uniform closure:
   refuted-as-stated.** Door `_index.md:369-370` and route
   `_index.md:114-115` say in the present tense that L328 closes large
   parameters.  Yet route `_index.md:128-145` calls L328-closability part of
   the posed battery, says its five exact predicates are not in the entry, and
   asks that they be stated before a cover table exists.  Neither committed uck
   engine contains an L328/Rhin leg.  Thus the finite exact evidence does not
   support the displayed uniform-closure sentence.
8. **Relaxed or averaged dynamics substituted for the actual object: not
   applicable.** Every computed carry is the literal exponent-word carry.

#### Named patterns

1. **Model-class transport instead of entailment: survived.** Both homes call
   the relation a template/navigation cross-reading and deny theorem
   transport or subsumption.
2. **Uniformity inferred from finitely many instances:
   refuted-as-stated.** The uck engines close \(K\le14\) and the separate
   parameter box, but no exact L328-closing predicates or proof are committed.
   The sentence “L328 closes” is stronger than “the posed inequalities are
   intended to be L328-closable.”
3. **Consequence sentences are claim surfaces:
   refuted-as-stated.** The shared present-tense L328 sentence is auditable
   independently of the surrounding “navigation, not a claim” disclaimer.
   The correct candidate-strength wording is prospective until the predicates
   and their implications are proved.
4. **Sequence quantifiers carry inventory bounds: survived elsewhere.** The
   route states every finite parameter bound and explicitly proves by the
   family \((1,h+1,h+1)\) that fixed \(K\) does not bound the domain.  Its
   all-cell conclusion remains a posed subproblem, not a finite-scan
   consequence.
5. **Reproducibility notes are claims: mixed; the uck runs survived, the cited
   size-law receipt is refuted.** The uck `main.py`, `direct_scan.py`,
   `results.json`, `direct_scan.json`, and `direct_scan.stdout` all reproduced
   exactly.  By contrast, literal
   `shasum -a 256 -c evidence/size_law_135/SHA256SUMS.txt` on the cited L618
   T-form receipt exits 1: `SUMMARY.md`, `run.stdout`, and `run.stderr` are
   listed but absent.  Its `gmpy2` dependency has no local version pin.
6. **Verdict words spelled in full: satisfied here.** This report says
   `refuted-as-stated` and `refutation-failed` in full.
7. **Certified-bracket functions fail loudly: survived on the executed
   probes.** The uck computations use integers.  The cited size-law probe
   carries a signal timeout that exits 124, and its verdict-bearing brackets
   use integer cross-multiplication; floating logarithms populate display
   fields only.
8. **Harness leg with no failing input: survived for this vehicle.** The four
   preserved legs have four demonstrated single-leg controls: conductor-map
   divergence, output corruption, prospective qualification of the L328
   sentence, and a synthetic tier-1 L618 ledger row.

The ensemble-deduplication discipline is not applicable: no orbit-ensemble
significance claim occurs.  The evidence-tests-its-own-clauses discipline
fails exactly at the L328 closure sentence: no committed route leg consumes
L328 or would turn red if the unfiled cover predicates were not L328-closable.

### (c) Weakest steps re-derived

#### 1. The two auxiliary-conductor collapses really have the advertised form

For block lengths \(k_b\), excesses \(h_b\), cumulative endpoints \(t_b\), and
\(e_b=t_b+\sum_{c<b}h_c\), direct telescoping gives

\[
\rho(w)=3^K-2^A+
\sum_b2^{e_b}(2^{h_b}-1)3^{K-t_b}.
\]

For \(m-1\) copies of \(C=(k,h)\) and one \(C'\), multiplying the geometric
sums by \(D(C)=2^{k+h}-3^k\) leaves the route's six displayed monomials.
Fresh execution checked 8,310 exact instances.  Independently, a cell-first
enumeration evaluated the right side above without constructing words and
recovered 52,921 parameter-box configurations and zero divisibility hits.

On the door side, the shared recurrence

\[
v_n=A_nv_{n-1}+B_nv_{n-2},\qquad v_n=(\rho_n,D_n),
\]

implies

\[
v_j=K_{r,j}v_{r+1}+L_{r,j}v_r.
\]

Taking determinants with \(v_r\) and inserting the adjacent Wronskian yields
the displayed depth determinant.  The cited L618 primary engine reran all
sixteen checks and reproduced its committed result bytes.

These are analogous cross-determinant operations.  They are not a substitution
that turns one theorem into the other, exactly as both pages say.

#### 2. “\(m\)-free at fixed cell” is an algebraic shape, not yet a uniform kill

The route's explicit exponents contain \(mk\) and \(m(k+h)\).  At fixed cell

\[
K=mk+\kappa,\qquad A=m(k+h)+\kappa+\eta,
\]

so these become \(K-\kappa\) and \(A-\kappa-\eta\).  This removes explicit
\(m\) from the collapse coefficients, while \(b_0\), the circuit data, and the
regime inequalities remain.  It justifies the phrase “\(m\)-free at fixed
cell”; it does not prove that the five regimes cover every cell.

The finite-domain warning is also exact.  For every \(h\ge1\),

\[
(m,k,\kappa,\eta,b_0)=(2,1,1,0,1)
\]

gives word \((1,h+1,h+1)\), \(K=3\),
\(A=3+2h\), and \(\Delta=2^{3+2h}-27>0\).  The word is primitive because its
first letter differs from the other two.  Hence a \(K\)-bounded census alone
cannot be exhaustive.

#### 3. What L328 supplies, and what it does not

With \(\alpha=\log_2 3\), L328 applied at \((p,q)=(A,K)\) supplies

\[
\left|\alpha-\frac AK\right|>
\frac1{360K^{14.3}},
\qquad
|A-K\alpha|>\frac1{360K^{13.3}}.
\]

Since

\[
\Delta=2^A-3^K=3^K\bigl(2^{A-K\alpha}-1\bigr),
\]

this is an effective lower separation of the two powers.  It can feed a
specified size inequality.  It does **not**, by itself, state the size/PIN3/
PIN2/CRT/fold predicates, prove their regime cover, or produce a comb analogue
of the door's \((W)/(G)\) selector.

The door itself records the limitation at `_index.md:302-315`: its
L328-plus-finite-prefix selector avenue is insufficient and additional
continued-fraction arithmetic is needed.  That limitation is author-candidate
material, so it is not used here as a proved countertheorem; the route's own
admission that its predicates are absent is already enough to show that the
committed artifacts do not establish the present-tense closure sentence.

### (d) Strongest attack and exact witnesses

The strongest divergence and finite-mathematics attacks failed:

- the two homes agree on every role and every scope disclaimer in the table;
- the uck nine-check engine reran with nine PASS rows and regenerated
  `results.json` byte-for-byte;
- the parameter-bounded scan regenerated both its JSON and stdout byte-for-byte;
- a structurally disjoint cell-first enumeration recovered 1,714 cells,
  52,921 configurations, and zero positive integral hits;
- a bounded search over 310,464 larger primitive-word rows found no
  nonprimitive member, and 459 exact tail-lemma rows found no counterexample;
- the L618 primary determinant engine and the substantive 135-pair size-law
  probe both reran successfully.

The attack **did not fail on the support surface**.  It found two exact
witnesses:

1. **Unsupported shared closure sentence.** Door `_index.md:369-370` says the
   template closes large parameters by L328; route `_index.md:114-115` says
   L328 closes large parameters on both sides.  The route then says at
   `_index.md:128-145` that L328-closability is part of the posed subproblem
   and that its five predicates have not been stated.  Its committed engines
   contain no L328/Rhin check.  Present-tense closure is therefore unsupported.
2. **Broken cited T-form receipt.** The L618 size-law `SHA256SUMS.txt` lists six
   files, but three are absent.  The surviving probe has no dependency lock and
   its defaults (`--sign-through 16`) do not generate the committed
   18-sign artifact; the reconstructed `--sign-through 17` run does reproduce
   every substantive field, with only elapsed time changing.  Thus the
   mathematics survived, but the committed receipt's literal reproducibility
   claim did not.

**Named repair shapes (not applied here):**

- Replace both “L328 closes” sentences by prospective candidate language until
  all five comb predicates and the L328 implications are stated and proved.
- Keep the nontransport/no-mint fences verbatim; they are correct and aligned.
- Add a pinned dependency specification and exact rerun command for the L618
  size-law probe; regenerate a single-root manifest from committed files only,
  excluding elapsed time from any deterministic digest.
- For contract part (e), either make L618 and its size-law lesson purely
  contextual in both notes, inline the exact facts actually needed, or wait for
  the dependency's independent grade before treating it as a premise.

### (e) Dependency check

The sole live-parent read was

```sh
git show main.collatz.g0:math/lemmas.md
```

at parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`.
Neither ladder page has a `depends_on` field, which is structurally normal for
a door and a route.  The relevant live rows are:

- L2: proved, recorded tier 2;
- L328: proved, recorded tier 1, no stale marker;
- L337: proved, recorded tier 0;
- L372: proved, recorded tier 1, no stale marker;
- L618: proved, recorded tier 0;
- L526: open target/container;
- L587: open and used only for the route's distinctness comparison.

The two texts require the same dual reading:

- **Navigation reading:** their explicit “navigation/cross-reading only; no
  mint; no theorem transports” language means L618, the door, and the T-form
  lesson identify analogous carriers rather than premises of a proved
  conclusion.  L2 and L328 are the only established background rows used
  mathematically, and both meet part (e).  On this reading part (e) has no
  failing proof premise.
- **Literal factual reading:** the Program calls L618 “the identity package,”
  and the route says it transports L618's T-form ruling.  Those declarative
  facts are premises of the asserted mapping.  L618 is tier 0 in the filing
  ledger, while its size-law addendum is likewise author-candidate; the
  unminted door is not a tiered dependency at all.  On this reading part (e)
  fails outright.

The commissioner must classify that dependency reading.  The lot is already
refuted independently by the unsupported present-tense L328 sentence and the
literal cited-receipt defect.

### Verdict

**refuted-as-stated.**

The claim-by-claim cross-reading, both uck engines, the six-monomial identity,
the finite censuses, and the substantive L618 calculations are
**refutation-failed**.  No mathematical divergence or finite counterexample
was found.  The pinned pair nevertheless falls because both homes assert
present-tense L328 closure that their committed artifacts expressly leave
posed, and the cited T-form receipt does not validate its own committed file
inventory.  This verdict moves no standing.

### Harness

Preserved at
`.fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/`.
It is standard-library-only, self-extracts the pinned bytes, and runs candidate
engines only as bounded subprocesses in temporary storage.

Normal rerun:

```sh
ulimit -t 180
PYTHONDONTWRITEBYTECODE=1 \
  .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/run_all.sh .
```

The fresh run printed four `PASS LEG` rows,
`AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`.

The four controls each printed exactly one named `FAIL LEG`, ended
`VERDICT=FAIL`, and exited 1:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/diverge_conductor.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/corrupt_output.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/qualify_l328.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/promote_l618.py --root .
```

They respectively create a conductor-map divergence, corrupt a committed uck
result, replace the unsupported closure sentence by prospective language, and
synthesize a filing-time tier-1 L618 row.  Each flips only its intended leg.

## Independence

1. **Subscription self-check:** at the first PLAN the subscription table was
   empty. Every later PLAN/EXECUTE recheck, including lot 4, printed either
   `[]` or only the CSV header. Nothing was auto-wired or unsubscribed, and no
   subscription was created.
2. **Inbox seal:** the initial and verdict-filing passive listings in all four
   passes printed `0 unread (0 total)` and `[]`. There are no arrival UUIDs,
   no KILL/STOP directive, and no message was opened or acted on.
3. **Committed-clean/no merge:** the tracked project surface began clean and
   remained untouched. The final status named only permitted files beneath
   `.fractal/main.collatz.g0.verify_pool6/`. `MERGE_HEAD` was absent, and
   `git log --merges main.collatz.g0..HEAD` printed no row.
4. **Merge base fixed:** `git merge-base HEAD main.collatz.g0` remained
   `f599dd371ed6ffdf1770f38837add4c962064b94`, the first-PREPARE baseline.
   The commissioning parent advanced independently to the live-ledger commit
   named in part (e), but no parent byte entered this worktree.
5. **Pin resolves:** `git cat-file -t
   f5846e4a723a0204af3de740b1ea7deb75f726ec` printed `commit`.
6. **Archive, not worktree:** every adjudication inventory came from the pin.
   Lot 2's complete tree had 13 files; lot 3's complete tree had 62 files
   (63 with the charter); lot 4's two primary trees had 112 files, and its
   citation closure plus charter brought the read inventory to 135.  Each
   extraction was hashed before reruns, and every preserved harness extracts
   the pin directly.
7. **No-merge attestation:** no merge, fetch, pull, or upstream working-tree
   read occurred. The only live parent content read was the contract-authorized
   `git show main.collatz.g0:math/lemmas.md` for part (e). No radio send
   occurred before the lot-4 verdict was filed.

## Debts

No staged-but-unrun lot-1, lot-2, lot-3, or lot-4 check remains. For lot 4,
both uck engines, the L618 primary engine, both variants needed to reconstruct
the L618 size-law receipt, the disjoint census, all four harness legs, and all
four controls were run and their printed results read.  The source-default
size-law invocation exposed the committed sign-range mismatch; the explicit
`--sign-through 17` invocation then reproduced every substantive result.  The
first candidate-rerun shell command was rejected before execution because it
contained a recursive scratch cleanup; a new uniquely named tree was used
instead and no check was dropped.

For lot 3, every load-bearing new engine was rerun, the base probes and
\(j=9,\ldots,13\) horizon samples were rerun, the two hard-path scripts were
both attacked from an ordinary archive context and reproduced in an isolated
compatibility layout, all four new harness legs and all four controls were run,
and every printed result was read. The first malformed zsh loop for
\(j=12,13\) exited at argument parsing and is preserved as a failed invocation;
both jobs were then rerun separately with correct bounded arguments and
byte-comparison.

One exact lot-3 reproduction is impossible from committed source:
`output/coalescence_control.stdout` has no committed generating script.
Likewise, the absent algebraic `REPORT.md` cannot be rerun or audited. These
are verdict-bearing frozen-artifact defects, not silently dropped checks.

The optional corroborative deep anchors
`evidence/main.py --deep-anchor 6586818670` and
`evidence/main.py --deep-anchor 137528045311` were deliberately not run: the
frozen proof advertises costs of about ten core-minutes and a few core-hours,
respectively, and expressly makes the proved lattice lemma—not either
optional scan—the load-bearing uniform argument. They are unrun optional
corroboration, not a staged or required check.

The lot-4 L618 size-law receipt cannot pass its own literal manifest because
three listed files are not committed.  This is a verdict-bearing artifact
defect, not an unrun debt.  Its surviving computation was nevertheless rerun
successfully with the explicit scratch dependency pin recorded above.
