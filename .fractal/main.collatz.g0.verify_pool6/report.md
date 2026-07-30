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
- **Frozen dependency and contract surfaces read:**
  `math/g0_cycles/L372_area1_shell/_index.md`,
  `math/g0_cycles/L372_area1_shell/_proof.md`,
  `math/g1_tower/L328_rhin87_effective_measure/_index.md`, and
  `wiki/nodes/verify.md`.
- **Read method:** every lot and frozen dependency byte was read by
  `git archive` or `git show` at the pin, never from a working tree. Contract
  part (e) alone used the sanctioned live-ledger read identified below.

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

Pending. No lot-2 artifact was read or verdict filed in this pass.

## Lot 3 — wrap-transport batch

Pending. No lot-3 artifact was read or verdict filed in this pass.

## Lot 4 — uck cross-reading pair

Pending. No lot-4 artifact was read or verdict filed in this pass.

## Independence

1. **Subscription self-check:** at the first PLAN the subscription table was
   empty. EXECUTE independently reran `fractal radio subs --json` twice; each
   printed `[]`. Nothing was auto-wired or unsubscribed, and no subscription
   was created.
2. **Inbox seal:** the initial and verdict-filing passive listings each printed
   `0 unread (0 total)` and `[]`. There are no arrival UUIDs, no KILL/STOP
   directive, and no message was opened or acted on.
3. **Committed-clean/no merge:** the tracked project surface began clean and
   remained untouched. `git status` showed only this node's own untracked seed
   and then the permitted report/harness/records within it. `MERGE_HEAD` was
   absent, and `git log --merges main.collatz.g0..HEAD` printed no row.
4. **Merge base fixed:** `git merge-base HEAD main.collatz.g0` remained
   `f599dd371ed6ffdf1770f38837add4c962064b94`, the first-PREPARE baseline.
   The commissioning parent advanced independently to the live-ledger commit
   named in part (e), but no parent byte entered this worktree.
5. **Pin resolves:** `git cat-file -t
   f5846e4a723a0204af3de740b1ea7deb75f726ec` printed `commit`.
6. **Archive, not worktree:** the complete lot was extracted from that pin
   beneath node scratch and hashed before reruns. The preserved harness also
   extracts the pin directly.
7. **No-merge attestation:** no merge, fetch, pull, or upstream working-tree
   read occurred. The only live parent content read was the contract-authorized
   `git show main.collatz.g0:math/lemmas.md` for part (e). No radio send occurred
   in this per-lot pass.

## Debts

No staged-but-unrun lot-1 check remains. The aggregate author evidence, all six
adopted keeper commands, all three adopted controls, the fresh disjoint harness,
all three fresh controls, exact repaired-witness comparisons, frozen
dependency-surface checks, and the live-ledger dependency check were run and
their printed outputs read. Lots 2--4 are pending docket rows, not silently
dropped lot-1 checks.

