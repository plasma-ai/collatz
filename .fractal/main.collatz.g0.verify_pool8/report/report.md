# Pool 8 independent verification report

**Vehicle:** `main.collatz.g0.verify_pool8`  
**Branch:** `main.collatz.g0.verify_pool8`  
**Frozen branch:** `main.collatz.g0`  
**Frozen commit:** `5204a79cc259b282121763f233f2bc7486dde708`

The artifact was read only through `git archive` extraction. For lot 1 the
rooted paths read were:

- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/_index.md`;
- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence/_index.md`;
- `math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence/main.py`;
- `math/g0_cycles/L119_hercher_ladder_stall/_index.md`; and
- `math/lemmas.md`.

The sanctioned live dependency check additionally read
`math/g0_cycles/L2_cycle_equation_admissibility/_index.md` and
`math/g0_cycles/L3_cycle_product_identity/_index.md` from
`main.collatz.g0` with `git show`; neither was used as a replacement for a
frozen lot artifact.

For lot 2 the rooted frozen paths read were:

- the complete tree
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/`, including the
  claim card, proof, author evidence and outputs, and adopted keeper tree;
- `.fractal/main.collatz.g0.verify_pool6/report.md`, lines 50–388 (the actual
  pool6 lot-1 license and verdict), plus its lot-1 harness inventory;
- `math/g0_cycles/L576_uniform_area2_exclusion/_index.md` and
  `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report.md` as
  related frozen context; and
- `math/lemmas.md`.

The plan inventory called L587’s adopted
`evidence/verify/report.md` the pool6 report. Its bytes instead identify the
older pool-2 vehicle and pin. The actual pool6 report above was therefore
extracted from the same frozen commit; no plan, memory, or live sibling
material was substituted.

Lots 3–6 remain pending and have not been adjudicated.

## Independence

- **Subscriptions:** `fractal radio subs` printed only
  `sub_id,node,target,channel,created_at`: zero rows. No subscription was added.
- **Inbox:** the first check printed `0 unread (0 total)` and `[]`; the
  verdict-filing check `fractal radio messages --all --json --body` printed
  `[]`. There were no arrival UUIDs. The inbox remained sealed.
- **Committed-clean/no-merge condition:** the second PREPARE began from a
  committed-clean worktree at node commit `0ff6bf43`. At the lot-2 verdict
  check, `git status --short --branch` printed only changes under
  `.fractal/main.collatz.g0.verify_pool8/`: this report, this node’s memory,
  the lot-2 harness, and its plan. The explicit outside-node status filter
  printed `none`; no corpus path was modified.
  `git rev-parse -q --verify MERGE_HEAD` printed no hash (recorded as `none`);
  `git log --merges --oneline main.collatz.g0..HEAD` printed nothing.
- **Invariant merge base:** `git merge-base HEAD main.collatz.g0` printed
  `5204a79cc259b282121763f233f2bc7486dde708`, equal to the first-PREPARE
  baseline.
- **Pin:** `git cat-file -t
  5204a79cc259b282121763f233f2bc7486dde708` printed `commit`.
- **Committed-byte route:** lot 2 was freshly extracted with
  `git archive 5204a79cc259b282121763f233f2bc7486dde708
  math/g0_cycles/L587_single_seam_shell_all_magnitudes ... | tar -x -C
  .fractal/main.collatz.g0.verify_pool8/tmp/frozen/91.2_lot2_fresh`.
  A final path-specific archive listing printed the claim page, proof, and
  aggregate driver. No working-tree copy of a lot was read.
- **Seed-pin discrepancy:** the deployed PREPARE profile names the older
  ancestor `f5846e4a723a0204af3de740b1ea7deb75f726ec`, whereas the mission and
  docket pin the 2.13 filing `5204a79c…`. Both resolve, the former is an
  ancestor, and the docket’s 2.13 files exist only at the latter. The mission
  pin governed; the commissioning parent was notified outbound before work.
- **Containment discrepancy:** the deployed EXECUTE charge accidentally names
  the old `verify_corner_pool4` seed while calling it this node’s seed. The
  active plan and actual node identity name `verify_pool8`. Under the canonical
  containment rule, every write stayed inside
  `.fractal/main.collatz.g0.verify_pool8/`; the old seed was untouched.
- **No integration:** no merge, checkout, pull, or upstream artifact read
  occurred. The sole live read was the sanctioned dependency command
  `git show main.collatz.g0:math/lemmas.md`.
- **Process containment:** the final process census for the lot-2 harness and
  extraction paths printed `none`; no launched computation remained alive.

## Lot 1(a) — Restatement

At the fixed corner cell
\[
(K,A)=(205632218873398596256,\;325919355854421968365)
       =(q_{43},p_{43})
\]
for \(\log_2 3\), let \(\Delta=2^A-3^K>0\),
\(\Theta=3^K/\Delta\), and let \(m\) count the local minima (odd block
starts) of a positive cycle of the shortcut Collatz map. The lead makes two
claims.

1. Every such cycle has \(m\ge 92\), using only L2’s cycle equation, the
   elementary \(+1\) run law, and cell-local arithmetic. In particular, it
   claims not to use the \(2^{71}\) verification floor, Hercher Theorem
   21/21′, Simons–de Weger 3(d), or the \(m=92\)-conditional closing price
   \(X^*\).
2. This counting family cannot be strengthened to \(m\ge93\): even at the
   smallest cell-admissible start, the 92-block climb allowance is about
   \(1.499970K\), while excluding \(m=92\) would require a start of at most
   \(49.404414\) bits, \(23.846004\) bits below the forced floor.

**Verdict: refuted-as-stated.** The main \(m\ge92\) conclusion and the
saturation numbers survived an independently repaired computation, but the
printed proof contains one false quantitative sentence and one unsupported
load-bearing transition:

- with \(u=2^{-73}\), the page asserts
  \(\log_2(1+u)<u\), whereas exactly
  \[
  \log_2(1+u)>u;
  \]
- after stating a recurrence with positive per-step slack, the displayed
  climb cap omits that slack without an absorption lemma. Already at run
  length \(n=2\), the cap justified by the stated recurrence is the displayed
  quantity plus exactly \(\varepsilon\). This is a proof gap; it does not rule
  out a sharper cap derived from additional integer structure.

A secondary evidence-label defect is the sentence “\(m=91\) excluded even at
the bare floor.” The bare floor is a **lower** bound on \(W_1\), and the cap is
increasing in \(W_1\); evaluating the cap at that lower endpoint cannot by
itself exclude \(m=91\). The full \(\nu\)-split scan does exclude \(m=91\), so
this is a direction/label defect rather than a failure of the repaired main
conclusion.

**Repair shapes (not executed):**

1. replace the false \(2^{-73}\) base-2 bound by the safe
   \(\log_2(1+2^{-73})<2^{-72}\), or consistently use the engine’s
   \(2^{-70}\);
2. define and use
   \[
   \operatorname{cap}_{\varepsilon}(w,n)
   =wG_n-(1-\varepsilon)\frac{G_n-n}{\delta-1}
   \]
   throughout the proof/evaluation, reserving the slack-free cap only for the
   saturation impossibility where its smaller value is conservative;
3. relabel the bare-floor \(m=91\) row as a best-case capacity comparison and
   point the actual exclusion to the full scan; and
4. add mutation controls tying the proof’s slack constant and lower-bound
   direction to exit-determining checks.

## Lot 1(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: not applicable.** The reduction is
   deterministic for an arbitrary finite cycle; no density statement is used.
2. **Induction presupposing termination: not applicable.** Only finite
   iteration over the already finite block inventory is used.
3. **Probabilistic/averaging heuristic as proof: survived.** The author’s
   3,000 random R2 segments are only a reproducibility check; R2 is derived
   algebraically. The allocation is a maximum, not an average.
4. **Circular Collatz-equivalent input: survived.** The executable and proof
   section contain none of the banned inputs. The page mentions \(X^*\) only
   to exclude it or compare the final deficit, not as a bound in the proof.
5. **Exceptional sets dropped from density: not applicable.** No density or
   exceptional-set step occurs.
6. **2-adic conjugacy misuse: not applicable.** The valuation
   \(v_2(y_j+1)\) is used directly on integers; no conjugacy transport is
   invoked.
7. **Finite verification overreach: survived with one evidence caveat.** The
   finite scan is exactly the bounded \(m\le93\) arithmetic left after the
   symbolic all-cycle reduction. Random-segment evidence is not treated as
   proof. The printed slack formula, however, is not the formula the scan
   runs; that mismatch is the refutation above.
8. **Relaxed/averaged dynamics replacing actual dynamics: survived.** The
   climb is an upper envelope derived from the exact block recursion, and the
   Bellman computation maximizes over every composition. No relaxed orbit is
   asserted realizable.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finite instances: survived.**
   The cell is fixed, constants do not claim uniformity in \((A,K)\), and
   every \(m\in[1,91]\) is enumerated after a symbolic cycle reduction.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** This is
   where the false base-2 inequality, unsupported cap-slack deletion, and reversed
   bare-floor evidence label bite.
4. **Sequence quantifiers carry inventory bounds: survived.** Runs partition
   the \(m\) block starts of one finite cycle; the proof never upgrades a
   per-inventory statement to unbounded depths.
5. **Reproducibility notes are claims: refuted-as-stated in content, reproduced
   byte-for-byte in execution.** The printed command produced all 18 `ok`
   rows and `RESULT PASS`, but one PASS formula uses the repaired
   \(\varepsilon=2^{-70}\) while the page displays the slack-free cap, and the
   “bare floor” label has the wrong implication direction.
6. **Verdict words spelled in full: survived.** This report uses
   `refuted-as-stated` throughout; the pinned page itself carries candidate
   language, not an abbreviated adjudication.
7. **Certified-bracket functions fail loudly: not applicable to the author
   driver; independently closed.** The author uses fixed-precision Decimal,
   not a cap-limited bracket API. The verifier leg supplied exact rational
   atanh-series and exponential enclosures and failed on any interval
   ambiguity.
8. **A harness leg with no failing input: survived.** The preserved runner
   demonstrated nonzero controls for the author \(t_0\) literal, the certified
   floor, reverse allocation, slack attack, and banned-ingredient scan.

The neighbouring evidence-clause discipline points to the same defect: the
author check does not go red when the page’s displayed cap drops its slack
without justification, because the code already uses a different repaired
formula. The
dedupe-before-testing discipline is not applicable (there is no ensemble
statistic).

## Lot 1(c) — Weakest steps re-derived

### 1. The exact floor chain

Exact rational atanh-series bounds for \(\ln2,\ln3\) enclose
\[
d=A\ln2-K\ln3>0,\qquad \Theta=(e^d-1)^{-1}.
\]
They give one common floor
\[
\lfloor\Theta\rfloor
=11235001691093021257301
\]
and fractional part in a rational interval strictly inside \((0.4,0.5)\).
The same interval yields \((q_{43},p_{43})=(K,A)\). Since \(K\) is even,
\[
\Theta-F=\frac{2^K}{\Delta}
=\frac{(2/3)^K}{e^d-1}
<2^{-K/2+74}<\frac14<\{\Theta\}.
\]
Thus \(t_0<F<\Theta<t_0+1\), so
\(\lceil F\rceil=t_0+1>\Theta\). The rational interval width was below
\(10^{-253}\); independent 80- and 250-digit evaluations agreed at the
precision each cancellation level permits.

### 2. R2 and the climb cap

Writing the exact block recursion as
\[
v_{j+1}=B_j+(1-2^{-e_j}),\quad
B_j=\frac{3^{k_j}v_j}{2^{k_j+e_j}}>2^{73},
\]
gives
\[
W_{j+1}\le\delta W_j-e_j+
\log_2(1+2^{-73}).
\]
For \(u=2^{-73}\),
\(\ln(1+u)>u/(1+u)>u\ln2\), hence
\(\log_2(1+u)>u\): the pinned page’s next inequality is false.
Conversely \(\ln(1+u)<u\) and \(\ln2>1/2\), so the local repair
\(\log_2(1+u)<2u=2^{-72}\) is valid.

With \(e_j\ge1\) and any safe slack \(\varepsilon\), iteration gives
\[
\sum_{r=1}^n W_r\le
wG_n-(1-\varepsilon)\frac{G_n-n}{\delta-1}.
\]
At \(n=2\) the right side is
\((1+\delta)w-1+\varepsilon\); the printed cap is
\((1+\delta)w-1\). This exact one-step difference is the refutation witness.

### 3. The \(\nu\)-split, allocation, and saturation

From the regrouped product,
\[
d=\ln(1+1/\Theta)<\sum_j\frac1{y_j}.
\]
If \(\nu\) starts lie in \([x,Y]\) and the other \(m-\nu\) exceed \(Y\),
then
\[
\sum_j\frac1{y_j}
\le \frac{\nu}{x}+\frac{m-\nu}{Y},
\]
with strictness supplied by every large term. Rearranging when the
denominator is positive gives exactly the page’s upper cap on \(x\); 2,898
small exact assignments independently confirmed the direction.

The verifier then iterated the recurrence explicitly and maximized partitions
by choosing the last run first in a reverse Bellman recursion, rather than
using the author’s closed-form Decimal primitive. It excluded every
\(m\le91\), while \(m=92\) and 93 survived; the worst ratios at
91/92/93 were respectively
\[
0.94740016362061,\quad1.5016122766673,\quad2.380028558955.
\]
The independent saturation computation gave threshold
\(49.404414079335\) bits and deficit \(23.84600434986\) bits.

## Lot 1(d) — Strongest refutation attack

The strongest attack was to make the page’s R2 logarithmic conversion and
climb summation exact rather than trusting the author PASS. It succeeded:
\[
\log_2(1+2^{-73})>2^{-73},
\]
and the recurrence as stated only yields a cap larger than the display by
\(\varepsilon\) already at \(n=2\). The first defect also has an exact
in-regime block witness:
\[
y_j=59920009019162780038949,\quad k_j=1,\quad e_j=3,\quad
y_{j+1}=11235001691093021257303,
\]
whose additive logarithmic cost is \(>2^{-73}\). These are exact rational
comparisons, not floating-point discrepancies. The preserved leg is
`harness/lot1_corner_m_floor/slack_attack.py`.

The attack did **not** refute the repaired \(m\ge92\) conclusion. Replacing the
slack by the engine’s conservative \(2^{-70}\) and propagating it through the
cap reproduced the exclusion margin; the disjoint reverse-allocation leg
agreed. A separate smuggling attack also failed: the executable and proof
section did not consume \(X^*\), the verification floor, Hercher 21/21′, or
SdW 3(d).

Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot1_corner_m_floor/run.sh
```

The final run printed `LOT1_RESULT PASS (verdict witness reproduced:
refuted-as-stated)` and exited 0. Every planted control printed
`CONTROL_FLIP … observed`.

## Lot 1(e) — Dependency check

At verdict-filing time the sanctioned command

```sh
git show main.collatz.g0:math/lemmas.md | rg '^\| L(2|3) \|'
```

printed L2 as proved at ledger tier 2 and L3 as proved at ledger tier 1.
Fresh live-card reads showed no `standing: stale` on either.

- **Minimal reading:** the derivation consumes L2; R4’s product is re-derived
  by multiplying R2, so the L3 link is identification only. This reading
  passes.
- **Strict citation reading:** count the explicit “This is L3(i)” sentence as
  consumption. L3 also meets the dependency condition, so this reading passes.

The \(+1\) run law is proved in-line. L4, L118, L119, L183, L230, L240, L371,
and the corner-door references are comparison, fence, target, or provenance
mentions; the proof’s validity does not ride on their asserted conclusions.
Lot 1 is first in the pooled verification ordering and has no batch-internal
premise.

## Lot 2(a) — Restatement

Let \(p_j/q_j\) be a continued-fraction convergent of
\(\alpha=\log_2 3\), let \(D_j=2^{p_j}-3^{q_j}\), and let \(s_j\) be the
standard cyclic word of length \(q_j\) and total height \(p_j\). At one cyclic
seam, including the wrap, transfer a signed integer amount \(\delta\),
\(|\delta|=\mu\), between the adjacent letters while preserving total height.
The resulting possibly letter-invalid word is evaluated in
\(\mathbb Z[1/2]\), where divisibility by the odd \(D_j\) is well-defined and
rotation-invariant.

Writing \(Q_j=\log_3q_{j+1}\), L587 claims that whenever

\[
q_j-q_{j-1}\ge 3.2Q_j+12
\]

(\(j=5\) and every \(j\ge7\)), no rotation, seam, sign, or integer magnitude

\[
1\le\mu\le
\frac{q_j-q_{j-1}-2Q_j-7}{2\log_3 2}
\]

gives \(D_j\mid\rho\). At the three failing levels, only \(\mu=2\) is
additionally treated: \(j=4,6\) have no formal hit, while \(j=3\) has one
canonical formal hit, which is letter-invalid. The integer-cycle consequence
is vacuous for every \(\mu\ge2\), because one changed letter is nonpositive;
\(\mu=1\) is L372’s area-1 shell.

This lot also claims that the three surfaces named by pool6 were repaired:
the keeper index is current, the magnitude-two rerun preserves its committed
index, and the cover docstring honestly describes its Decimal seeds.

**Verdict: refuted-as-stated.** The output-index and cover-docstring repairs
landed, the repair diff did not alter the exclusion mathematics, and the
central divisibility exclusion survived both the author rerun and a disjoint
466,572-configuration attack. The repaired dossier nevertheless retains two
exact statement/evidence contradictions:

1. The card says the verifier’s 922-row wrap scan is “corroboration, not the
   warrant” (`_index.md:229-233`), while the keeper index still calls that
   same scan “the wrap seams’ current warrant”
   (`evidence/verify/_index.md:30-31`). The linked keeper script still prints
   PASS for counterexamples to the already-repaired old \(V\), wrap-\(\nu\),
   and decimal sentences and reads no current page bytes. Thus the keeper
   body’s open/discharged sentence was changed, but the indexed keeper tree
   was not brought wholly current as claimed.
2. The card still says the cover’s overlap requirement “was verified exactly
   through \(j=22\)” (`_index.md:114-116`). The named cover driver constructs
   only 14 continued-fraction terms, checks imported rows only in
   `range(3,11)`, and runs certificate levels only at \(j=5,7,8\)
   (`evidence/cover/main.py:65,187-190,209-241`). No L587 engine contains a
   \(j=22\) leg. The adopted historical report records the same mismatch at
   `evidence/verify/report.md:170-174`.

These are refutations of the complete claim/evidence dossier as stated, not
counterexamples to its central divisibility exclusion.

**Repair shapes (not executed):**

1. change the keeper link description from “current warrant” to an explicitly
   historical, pin-scoped corroboration description; scope the old
   `uniform_and_surface.py` labels to their historical pin and add a
   page-coupled current-repair regression leg;
2. delete or qualify the \(j=22\) reproducibility sentence, or preserve an
   exact \(j\le22\) engine whose executed output supports it; and
3. retain the successful index-preserving generator and honest Decimal-seed
   docstring unchanged.

## Lot 2(b) — Audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: not applicable.** The theorem is a
   deterministic conditional cover, not a density statement.
2. **Induction presupposing termination: not applicable.** There is no orbit
   induction or termination premise.
3. **Probabilistic/averaging heuristic as proof: not applicable.** The proof
   uses identities and explicit inequalities. The finite evidence is
   exhaustive on each inventory it actually names.
4. **Circular use of a Collatz-equivalent statement: survived.** The only
   load-bearing imports are L372’s shell/size package and L328’s effective
   denominator control. Neither is the L587 conclusion.
5. **Exceptional sets dropped: survived.** The \(j=3\) formal hit is explicit;
   \(j=4,6\) and \(\mu=2\) are separately scoped; no \(\mu\ge3\) claim is made
   at the three failing levels.
6. **2-adic conjugacy misuse: not applicable.** The extension is direct
   arithmetic in \(\mathbb Z[1/2]\) modulo an odd conductor. The exact wrap
   and rotation keeper tests reproduced with zero failures.
7. **Finite verification overreach: refuted-as-stated on the reproducibility
   surface.** The analytic all-level proof does not rest on the finite census,
   but the separate assertion of exact verification through \(j=22\) has no
   such engine. The actual cover import loop stops at \(j=10\).
8. **Relaxed/averaged dynamics replacing actual dynamics: not applicable.**
   Formal-word divisibility is exact, and the card states explicitly that the
   \(\mu\ge2\) integer-cycle consequence is vacuous.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family from finite instances: survived on
   the mathematical surface.** The uniform conclusion is carried by the
   displayed \(T/H\) inequalities and L372’s all-tail Cond+ result, not by
   extrapolating the \(j=5,7,8\) census.
3. **Consequence sentences are claim surfaces: refuted-as-stated.** “Now
   corroboration, not the warrant” and “current warrant” are opposite
   present-tense descriptions of the same 922-row scan.
4. **Sequence quantifiers carry inventory bounds: survived.** Levels, seams,
   signs, rotations, magnitudes, and the three exceptional levels are all
   explicit.
5. **Reproducibility notes are claims: refuted-as-stated.** The fresh aggregate
   printed `ALL PROBES GREEN`, preserved all 14 output files byte-for-byte,
   and the repaired cover docstring matches its Decimal use. The separate
   \(j=22\) sentence remains unsupported, and the keeper’s current-warrant
   description is not page-coupled.
6. **Verdict words spelled in full: survived.** This section uses
   `refuted-as-stated`; no ambiguous abbreviation carries a verdict.
7. **Certified-bracket functions fail loudly: not applicable.** The author
   cover uses fixed-precision Decimal seeds rather than a cap-limited certified
   bracket API, and its repaired docstring now says so.
8. **A harness leg with no failing input: survived.** The preserved lot-2
   runner demonstrates six nonzero controls: resolving each residual page
   contradiction, regressing each successful repair, injecting a forbidden
   proof-file change into the repair diff, and replacing \(D_4=7153\) by \(1\).

The neighbouring evidence-clause discipline bites twice: neither the stale
“current warrant” link description nor the \(j=22\) sentence has a current
page-reading leg that turns red. Ensemble deduplication is not applicable.

## Lot 2(c) — Weakest steps re-derived

### 1. Seam transport and two-monomial collapse

At an interior seam, only prefix height \(E_s\) changes, so exactly

\[
\rho(w')-\rho(w)
=3^{q-1-s}2^{E_s}(2^\delta-1)
=\varepsilon(2^\mu-1)2^V3^{q-1-s},
\quad
V=E_s-\mu\mathbf1_{\delta<0}.
\]

At the wrap, direct summation instead gives

\[
2^\delta\rho(w')
=\rho(w)+(2^\delta-1)3^{q-1}.
\]

Since \(2^p\equiv3^q\pmod D\), the dossier’s Laurent wrap expression is
congruent to \(2^\delta\rho(w')\), a unit multiple. Multiplying by
\(D'=D_{j-1}\), then using L372’s identity

\[
\rho_jD'-\rho_{j-1}D=(-1)^j2^{p+p'-2},
\]

reduces divisibility to the stated two-monomial \(C\). The ordinary and
control keeper runs reproduced 7,656 interior identities, 2,148 wrap
identities, 2,148 wrap congruences, and 45,852 rotation identities.

### 2. The repaired odd-wrap estimate

For odd \(\mu\), \(c=v_3(2^\mu-1)=0\), so at the wrap normalization \(T\)
has \(\nu=-1\). Put \(a=\log_3 2\), \(g=q-q'\). After common-content removal,
the magnitudes are

\[
X_0=3\cdot2^{p+p'-2-V},
\qquad
X_1=(2^\mu-1)|D'|.
\]

With \(\theta'=p'-q'\log_2 3\), \(|\theta'|<1/12\), and L372’s upper size
bound,

\[
\log_3X_0<q'+1+\mu a,\qquad
\log_3X_1<q'+\mu a.
\]

The exact magnitude bound is

\[
g\ge2Q+2\mu a+7,
\]

which implies \(q'+1+\mu a<q-Q-2\). Thus both terms are below
\(3^{q-Q-2}=B_0/9<M/2\). \(X_1\) is odd while \(X_0\) has positive
2-exponent, so W2 makes the normalized sum nonzero. An independent
integer-power check covered all 464 odd-wrap rows with zero bound failures.

### 3. Exact magnitude inventory and direct finite attack

For integer \(\mu\), exponentiating the claimed bound gives the exact
equivalence

\[
\mu\le\mu_{\max}(j)
\iff
2^{2\mu}q_{j+1}^2\le3^{q_j-q_{j-1}-7}.
\]

It yields exact maxima \(11,185,265\) at \(j=5,7,8\), hence

\[
2(41)(11)+2(306)(185)+2(665)(265)=466572
\]

claimed configurations and \(2(11+185+265)=922\) wrap rows. The verifier
generated upper mechanical words, edited cyclic seams directly, and evaluated
the Laurent numerator modulo \(D_j\), without the author’s standard-word
recursion, \(D_{j-1}\) collapse, or certificate selection. It found zero
hits and zero direct-rebuild mismatches. At \(j=3,4,6,\mu=2\), the
\((\text{hits},\text{valid hits})\) counts were respectively
\((1,0),(0,0),(0,0)\).

## Lot 2(d) — Strongest refutation attack

The strongest whole-dossier attack cross-read every present-tense repair
sentence against the file it indexes, parsed the named cover’s actual level
inventory, snapshotted the author output tree around a fresh rerun, and
diffed the pool6 pin against the repair commit. It succeeded on the two exact
surfaces in part (a): the keeper still says “current warrant” where the card
says “not the warrant,” and the \(j=22\) verification sentence has no named
engine.

The attack failed against the other two licensed repairs and against the
central exclusion:

- the aggregate rerun exited 0, printed `ALL PROBES GREEN`, retained all 14
  committed output files, and reproduced their SHA-256 hashes exactly;
- the cover docstring explicitly identifies its uncertified Decimal seeds;
- the complete repair diff changes only the card roadmap, keeper index,
  generator cleanup, and docstring—never `_proof.md` or an exclusion
  algorithm; and
- the disjoint integer census reproduced all finite statement counts and the
  odd-wrap inequalities.

The preserved runner is
`harness/lot2_l587_regrade/run.sh`. Rerun:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot2_l587_regrade/run.sh
```

Its final run printed all six `CONTROL_FLIP ... observed` rows,
`VERDICT_SURFACE refuted-as-stated`, and
`LOT2_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`.

## Lot 2(e) — Dependency check

The frozen and sanctioned-live commands

```sh
rg '^\| L(328|372|587) \|' <frozen-extraction>/math/lemmas.md
git show main.collatz.g0:math/lemmas.md |
  rg '^\| L(328|372|587) \|'
```

agree: L328 and L372 are `proved`, ledger tier 1, with blank stale fields;
L587 remains open. L372 supplies the one-step Wronskian,
consecutive-conductor coprimality, size and balanced-height bounds, rotation
transport, the exceptional-level scope, and Cond+. L328 supplies the
effective denominator control consumed by L372’s all-tail Cond+ result. The
two-step identity is derivable from L372 and is optional; no L576 conclusion
is load-bearing. There is no batch-internal premise or citation cycle.
Contract part (e) passes under both ledger readings, but cannot cure the
**refuted-as-stated** dossier surfaces.

## Lot 3 — PENDING

The L588 repaired-dossier regrade has not yet been adjudicated.

## Lot 4 — PENDING

The \(m=2\) kill section and adjacent-cluster width-three re-scope have not yet
been adjudicated.

## Lot 5 — PENDING

The repaired L618 size-law addendum has not yet been adjudicated.

## Lot 6 — PENDING

The carry-collapse wall package has not yet been adjudicated.
