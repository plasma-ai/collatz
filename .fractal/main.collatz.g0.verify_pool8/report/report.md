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

Lots 2–6 remain pending and have not been adjudicated.

## Independence

- **Subscriptions:** `fractal radio subs` printed only
  `sub_id,node,target,channel,created_at`: zero rows. No subscription was added.
- **Inbox:** the first check printed `0 unread (0 total)` and `[]`; the
  verdict-filing check `fractal radio messages --all --json --body` printed
  `[]`. There were no arrival UUIDs. The inbox remained sealed.
- **Committed-clean/no-merge condition:** at the verdict check,
  `git status --short --branch` printed the branch header and only
  `?? .fractal/main.collatz.g0.verify_pool8/`, the verifier’s own report,
  harness, memory, plan, and scratch tree. No corpus path was modified.
  `git rev-parse -q --verify MERGE_HEAD` printed no hash (recorded as `none`);
  `git log --merges --oneline main.collatz.g0..HEAD` printed nothing.
- **Invariant merge base:** `git merge-base HEAD main.collatz.g0` printed
  `5204a79cc259b282121763f233f2bc7486dde708`, equal to the first-PREPARE
  baseline.
- **Pin:** `git cat-file -t
  5204a79cc259b282121763f233f2bc7486dde708` printed `commit`.
- **Committed-byte route:** the extraction command was
  `git archive 5204a79cc259b282121763f233f2bc7486dde708 math | tar -x -C
  .fractal/main.collatz.g0.verify_pool8/tmp/frozen`. A fresh path-specific
  archive listing printed the lot page, evidence index, and evidence driver.
  No working-tree copy of a lot was read.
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

## Lot 2 — PENDING

The L587 repaired-dossier regrade has not yet been adjudicated.

## Lot 3 — PENDING

The L588 repaired-dossier regrade has not yet been adjudicated.

## Lot 4 — PENDING

The \(m=2\) kill section and adjacent-cluster width-three re-scope have not yet
been adjudicated.

## Lot 5 — PENDING

The repaired L618 size-law addendum has not yet been adjudicated.

## Lot 6 — PENDING

The carry-collapse wall package has not yet been adjudicated.
