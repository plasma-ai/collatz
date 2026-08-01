# First independent verification of `digit_forcing_alignment_bridge`

**Outcome so far:** Partial result. Lots 1--3 are verified in dependency order;
this file is filled one closed lot at a time. No tier assertion is made here.

## Header block

- **Verify vehicle:** `main.collatz.verify_df_bridge2` (fresh-context,
  non-author verify steward).
- **Branch:** `main.collatz.verify_df_bridge2`.
- **Frozen commit:** `402c91c37b7f9d86a5c41494dc53ab07a8dabaae`
  from branch `main.collatz`.
- **Frozen page read:**
  `math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/_index.md`.
- **Frozen code tree read:**
  `math/spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/`
  (for lots 1--3: `_index.md`, `bridge_driver.py`,
  `dictionary_deficit_driver.py`, `deficit_trend.py`, and their pinned JSON
  reports). No proof page exists in the package.
- **Frozen row context read:** `math/lemmas.md` at the pin. The only live
  branch artifact read is `main.collatz:math/lemmas.md`, solely for the
  dependency checks.
- **Extraction:** all package and pinned-ledger bytes came from
  `git archive 402c91c37b7f9d86a5c41494dc53ab07a8dabaae`; no package byte was
  read from a working tree.
- **Batch order:** 1, then 2, then 3. Lot 2 may consume lot 1; lot 3 may
  consume lots 1--2. There is no forward citation and no citation cycle.

## Independence

The four isolation facts were re-read from command output before adjudication.
`git status --porcelain=v1 --untracked-files=no` printed nothing: the tracked
tree was committed-clean (the only ordinary-status entry was this node's own
untracked seed surface). `git rev-list --merges PIN..HEAD` printed nothing, so
there was no merge commit on the branch. `git merge-base HEAD main.collatz`
printed `402c91c37b7f9d86a5c41494dc53ab07a8dabaae`, unchanged from the blind
baseline. `git rev-parse PIN^{commit}` printed the same hash. The frozen
inventory and nine SHA-256 values printed after the `git archive` extraction
are preserved in `tmp/execute/frozen_inventory.txt`.

At PREPARE, two automatically wired subscriptions (`main.collatz` public and
outbox) were removed before any feed or message consumption. During EXECUTE,
`fractal radio subs --json` printed `[]`. The radio-first inbox metadata command
printed `0 unread (0 total)` and JSON `[]`; no message body was opened and there
is no inbound UUID to record. One outbound priority-9 seed-defect notice,
`C1B21083`, reports that the frozen page explicitly consumes L577 although the
seed's row-context list omitted it. No reply was sought or read.

The independent attack list was fixed at `tmp/attack_list.md` after the frozen
page was read and before any evidence source/report was read or run. No
`audits.md`, grading record, sibling node directory, or contaminated predecessor
surface was read. Every search named an allowed file or path. No merge, push,
unfiltered process listing, or out-of-scope write occurred.

## Lot 1 — THEOREM A: exact two-coordinate dictionary

### (a) Restatement

**Named check 1 — whole statement.** Work under the shortcut map
\(T(x)=(3x+1)/2\) for odd \(x\) and \(T(x)=x/2\) for even \(x\), with parity
recorded before the step. For every binary word, every integer \(t\ge0\), and
every \(D\ge1\) such that \(w_t=\cdots=w_{t+D-1}=1\), let
\(O_n=\sum_{j<n}w_j\), let
\(C_0=0,\ C_{n+1}=3^{w_n}C_n+w_n2^n\), and let
\[
 R_n=(-C_n3^{-O_n})\bmod 2^n,\qquad
 y_n=(3^{O_n}R_n+C_n)/2^n.
\]
There is a unique \(F_{t,D}\in[0,2^D)\) with
\(R_{t+D}=R_t+2^tF_{t,D}\), and
\[
 F_{t,D}\equiv-(y_t+1)3^{-O_t}\pmod {2^D},\qquad
 R_{t+D}\equiv-(C_t+2^t)3^{-O_t}\pmod {2^{t+D}}.
\]
The low-to-high bits of \(F_{t,D}\) are exactly the seed digits
\(\varepsilon_t,\ldots,\varepsilon_{t+D-1}\). Thus the packet and
carry-seed class are equivalent coordinates, while forcing a new 1 is the
additional predicate \(F_{t,D}\ne0\). Exactly one of the \(2^D\) lifts of
\(R_t\) tracks \(1^D\), and exactly one of \(2^{D+1}\) tracks \(1^D0\): the
index is exactly \(2^D\), with hidden \(O(1)=0\). At
\((t,D,O_t)=(2,1,1)\), strict pasts `10` and `01`, each followed by `10`,
give \((C_t,y_t,F)=(1,1,0)\) and \((2,2,1)\), realized by 1 and 6. Hence the
advertised triple does not determine even packet nonvanishing. The algebra is
local and assumes no H1 condition; separately, L577 supplies a cofinal
inventory of anchor windows with both coordinates unbounded. This is the
pinned **Candidate proof, own chain** statement, not a closure of L527.

### (b) Checklist verdicts

1. **Almost all upgraded to all — clear.** The proof is an identity for every
   stated \((w,t,D)\), not a density inference.
2. **Induction presupposing termination — not applicable.** No termination or
   induction premise occurs.
3. **Probabilistic/averaging heuristic as proof — clear.** Random words occur
   only in finite evidence; the proof is exact modular algebra.
4. **Circular Collatz-equivalent premise — clear.** L527 is the target, not a
   premise; the dictionary does not assume integer realizability or termination.
5. **Exceptional set dropped — not applicable.** There is no density argument.
6. **2-adic conjugacy misuse — clear.** Finite cylinder residues are not
   promoted to ordinary nonnegative-integer realizers.
7. **Finite verification overreach — clear.** The finite counts are labeled
   computational evidence; universality comes from the derivation.
8. **Relaxed/averaged convergence substituted — not applicable.** No limit
   system proves the statement.
9. **Model-class transport instead of entailment — not applicable.** No axiom
   extension or model-class classification is used.
10. **Finite instances asserted uniform — clear.** The arbitrary-\(D\) unit
    cancellation proves the uniform formula; constants do not come from the
    scan.
11. **Consequence sentences — clear after attack.** Exact index, zero hidden
    constant, same-triple insufficiency, and forcing-additional were attacked
    separately and survived.
12. **Sequence inventory bounds — clear, with a seed defect recorded.** The
    local theorem quantifies over every all-one window; the cofinal schedule
    sentence explicitly consumes live, unstaled tier-1 L577. The seed omitted
    this row from its context list, reported as radio `C1B21083`.
13. **Reproducibility notes — clear for this lot.** The advertised 15-check and
    32-check runs reproduced, including 4,097 exhaustive maximal runs,
    2,046 word/seed pairs, 114,688 second-engine runs, and zero failures.
14. **Verdict words — clear.** The full word appears below.
15. **Certified brackets — not applicable.** No capped numerical enclosure is
    used in this lot.
16. **Harness with no failing input — clear.** The author sign/carry/shift
    mutations fired 9/9 each; the disjoint leg's `--delete-plus-one` input
    produced 280 mismatches and terminated unsuccessfully.

### (c) Weakest steps re-derived

**Named check 2 — weakest-step derivation.** First, iterating the carry through
the \(D\) ones gives
\[
C_{t+D}=3^DC_t+\sum_{j=0}^{D-1}3^{D-1-j}2^{t+j},\quad
O_{t+D}=O_t+D.
\]
Because
\(\sum_{j<D}2^j3^{-j-1}=1-(2/3)^D\), substitution in the definition of
\(R_{t+D}\) leaves
\(-C_t3^{-O_t}-2^t3^{-O_t}\) modulo \(2^{t+D}\); the omitted term is exactly
divisible by \(2^{t+D}\). This is (7), including \(t=0\).

Second, substitute \(R_{t+D}=R_t+2^tF\), multiply by the odd unit
\(3^{O_t}\), and use
\(3^{O_t}R_t+C_t=2^ty_t\). The resulting congruence is divisible by \(2^t\),
so cancellation changes the modulus from \(2^{t+D}\) to \(2^D\), giving
\(y_t+1+3^{O_t}F\equiv0\pmod {2^D}\). Oddness of \(3^{O_t}\) gives one and
only one \(F\) in the stated range.

Third, prefix compatibility says
\(R_{n+1}-R_n=\varepsilon_n2^n\). Summing from \(t\) through \(t+D-1\)
gives \(F=\sum_{j<D}\varepsilon_{t+j}2^j\). Hence exactly one free
high-bit completion equals the required prefix residue; adding the exit bit
adds one binary choice and leaves one accepted completion. The explicit
endpoint-first reconstruction independently returned the witness rows
`10 -> (1,1,1,0,1)` and `01 -> (1,2,2,1,6)` in the order
\((O,C,y,F,\text{realizer})\).

### (d) Strongest attack

**Named check 3 — exhibited attack.** The author batteries advertise maximal
one-runs. I attacked the stronger pinned quantifier—*every* all-one window—on
all interior and overlapping subwindows of `0^q 1^r 0`,
\(0\le q\le10,1\le r\le12\). The verifier did not evolve the carry or
enumerate forward `T`: it solved the endpoint modulo \(3^O\), reconstructed
the seed through inverse affine branches, and solved every prefix afresh.
This is structurally disjoint from both author routes. Exact rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot1/reproduce.py \
  --qmax 10 --rmax 12
```

Printed output:

```text
PATTERN_WORDS=132
ALL_ONE_SUBWINDOWS=4004
NONMAXIMAL_OR_OVERLAPPING=3872
BACKWARD_RECONSTRUCTION_BAD=0
EQ6_BAD=0 EQ7_BAD=0 DIGIT_BAD=0
INDEX_BAD=0 EXIT_INDEX_BAD=0
SAME_TRIPLE_ROWS={'10': (1, 1, 1, 0, 1), '01': (1, 2, 2, 1, 6)} WITNESS_OK=1
TOTAL_BAD=0
FAIL_INPUT=--delete-plus-one
```

The attack failed to refute THEOREM A. Deleting the `+1` sign-site on a bounded
mutation run printed `EQ6_BAD=140 EQ7_BAD=140 TOTAL_BAD=280` and process status
1, so the leg has teeth.

**Named check 4 — frozen evidence reruns.** The exact frozen
`bridge_driver.py` command printed
`PASS bridge_driver CHECKS=15 FAILURES=0 abstract_runs=2764 orbit_runs=23739`,
the nine beta values
`63 189 464 1058 2281 4771 9806 19943 40300`, and `25 / 25` nonzero
\(w_R\) packets. Its generated JSON was semantically identical to the pinned
report; its three mutations caught 9/9. The frozen independent driver printed
32 PASS rows and `CHECKS=32 FAILURES=0`; its generated JSON also matched the
pinned report. Its relevant rows reported 32,766 words, 114,688 one-runs, and
zero formula, index, exit-index, or witness failures. A scratch wrong-margin
mutation later made that driver print a FAIL and terminate unsuccessfully.

**Named check 6 — cross-lot scalar guard.** Lot 1 defines neither \(\delta\)
nor \(\widehat\delta\); none can be interchanged here. The exact N1 scalar
bytes have nevertheless been frozen for the lot-3/lot-5 comparison.

### (e) Dependency check

**Named check 5 — live ledger.** L260 is live tier 2 and supplies only the map
and parity conventions; those conventions also appear self-contained in the
package. L601 is live tier 0, but lot 1 consumes only its well-defined cylinder
notation, redefined on the page and proved directly; it consumes none of
L601's TIF*/L527 equivalence assertions. L527 is the open identification
target, not a premise. L577 is the sole external load-bearing premise—the
cofinal anchor inventory—and is live tier 1 with no stale mark; its live row is
byte-equal to the pinned row. Thus contract item (e) passes despite the seed's
L577-context omission. No batch-internal premise is needed for lot 1.

### Independence

The shared Independence section applies unchanged. This lot used only frozen
package bytes, the sanctioned live-ledger rows, and its endpoint-first verifier
leg. **Verdict: refutation-failed.** This is the package's first survived
independent cycle for lot 1, and no tier promotion is asserted by this vehicle.

## Lot 2 — COROLLARY B and the `M=1` amortization witness

### (a) Restatement

**Named check 1 — whole statement.** For every all-one window covered by lot 1,
the following four predicates are equivalent:
\[
F_{t,D}=0;\qquad R_{t+D}=R_t;\qquad 2^D\mid y_t+1;\qquad
R_t\text{ itself tracks the next }D\text{ one-steps}.
\]
Consequently, if a fixed positive integer \(M\) realizes the entire infinite
word and \(t>\lfloor\log_2M\rfloor\), then \(R_t=M\), and every all-one
window starting at or after that \(t\) has zero packet. The concrete positive
integer \(M=1\) has parity word \((10)^\infty\); at every even \(t\ge2\) its
depth-one alignment class recurs while \(F_{t,1}=0\). Thus recurring alignment
classes do not imply recurring new seed 1-digits, and multiplying the nominal
window indices treats nested cylinders falsely as independent.

The statement is deliberately an amortization obstruction, not a wall. The
`M=1` word has bounded checkpoint depth and is not H1. The pinned conditional
is only this: if some positive-integer orbit had pd-anchor depths
\(L_i\to\infty\), then
\(v_2(T^{t_i}(M)+1)\ge L_i\) would imply
\(T^{t_i}(M)\ge2^{L_i}-1\to\infty\), so that integer orbit would be divergent.
Nonexistence of such an H1 integer witness is precisely open ground; it is not
assumed or proved. The pinned rung is **Candidate proof**, and the stated
conclusion is “insufficient input,” never “digit forcing is impossible.”

### (b) Checklist verdicts

1. **Almost all upgraded to all — clear.** The equivalence is pointwise and the
   finite-seed conclusion is for every late window of the stated realizer.
2. **Induction presupposing termination — not applicable.** No induction or
   termination claim appears.
3. **Probabilistic/averaging heuristic as proof — clear.** No probability is
   used.
4. **Circular Collatz-equivalent premise — clear after attack.** The H1 clause
   proves only `integer H1 witness => divergent`; it does not assume L527 or
   convert the open nonexistence assertion into a premise.
5. **Exceptional set dropped — not applicable.** No density conclusion occurs.
6. **2-adic conjugacy misuse — clear.** The positive integer \(M\) is assumed
   explicitly in the finite-seed clause; no arbitrary 2-adic word is declared
   integer-realized.
7. **Finite verification overreach — clear.** The author seed sweep and my
   \(2^k\) sweep are evidence only; the universal late-support sentence follows
   from \(M<2^t\) and cylinder uniqueness.
8. **Relaxed/averaged convergence substituted — not applicable.** The orbit is
   the actual shortcut orbit.
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — clear.** The all-\(M\) result is
    algebraic; no constant is inferred from `M<=128` or `k<=512`.
11. **Consequence sentences — clear after attack.** “Every later packet zero,”
    “indices cannot be multiplied,” and “not a wall” were each attacked. The
    conditional H1 fence prevents the stronger false reading.
12. **Sequence inventory bounds — clear.** The witness inventory is exactly
    even starts \(t\ge2\); the H1 sentence explicitly ranges over pd-anchor
    depths tending to infinity.
13. **Reproducibility notes — clear for this lot.** The author runs reproduced
    23,510 late windows with zero nonzero packets, 128 `M=1` windows, and the
    second engine's 198 even starts, all without failure.
14. **Verdict words — clear.** The full verdict appears below.
15. **Certified brackets — not applicable.**
16. **Harness with no failing input — clear.** The verifier leg names
    `--perturb-representative`; it produced 36 zero-equivalence failures and
    terminated unsuccessfully.

### (c) Weakest steps re-derived

**Named check 2 — weakest-step derivation.** By definition
\(R_{t+D}=R_t+2^tF\) with \(0\le F<2^D\), so equality of the two
representatives is equivalent to \(F=0\). Lot 1 gives
\(3^{O_t}F\equiv-(y_t+1)\pmod {2^D}\); because \(3^{O_t}\) is a unit modulo
\(2^D\), \(F=0\) is equivalent to \(2^D\mid y_t+1\). Finally the length-
\(t+D\) cylinder has one residue and \(R_t\) already lies in the length-
\(t\) cylinder, so \(R_t\) tracks the additional \(D\) bits exactly when it
equals \(R_{t+D}\). This includes \(D=1\) and \(t=0\).

If \(M\) realizes the infinite word and \(t>\lfloor\log_2M\rfloor\), then
\(0\le M<2^t\) and \(M\equiv R_t\pmod {2^t}\); least nonnegative uniqueness
forces \(R_t=M\). The same holds at \(t+D\), so every later packet vanishes.
For \(M=1\), direct iteration is \(1\mapsto2\mapsto1\); hence its pre-step
parities are exactly `10`, the even starts have \(y_t=1\), and
\(2\mid y_t+1\).

For the H1 fence, the run law supplies
\(2^{L_i}\mid T^{t_i}(M)+1\). Positivity gives the exact lower bound
\(T^{t_i}(M)\ge2^{L_i}-1\). Therefore depths tending to infinity force orbit
values tending to infinity along those anchors. No converse and no
nonexistence assertion was used.

### (d) Strongest attack

**Named check 3 — exhibited attack.** The author sweep stops at seed 128. I
used the unbounded symbolic family \(M=2^k\): after \(k\) actual even steps it
enters the exact `1,2` cycle, and for every later odd start \(t>k\),
\(M<2^t\) makes \(M\) the least representative at both ends. The executable
leg tested 513 members through \(k=512\), but the displayed derivation is for
arbitrary \(k\). Its route is direct integer dynamics and support, not either
author's carry/residue engine. Exact rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot2/reproduce.py \
  --kmax 512 --cycle-windows 64
```

Printed output:

```text
POWER_OF_TWO_SEEDS=513 MAX_EXPONENT=512
LATE_WINDOWS=32832 ZERO_EQUIVALENCE_BAD=0
TRACKING_BAD=0 SUPPORT_BAD=0
DEPTH_ONE_BAD=0
M1_ANCHORS=1024 M1_BAD=0
NOMINAL_INDEPENDENT_INDEX_PRODUCT=2^1024
NOMINAL_PRODUCT_EXACT=179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137216
ACTUAL_NESTED_POINTS=1
TOTAL_BAD=0
FAIL_INPUT=--perturb-representative
```

The family strengthens rather than breaks the amortization exhibit. Its
bounded mutation printed `ZERO_EQUIVALENCE_BAD=36 TOTAL_BAD=36` and status 1.

**Named check 4 — frozen evidence reruns.** The exact frozen primary driver
printed 15 checks and zero failures; its late-support row was
`late_runs=23510, late_nonzero=0`, and its `M=1` row was
`windows=128, zero_lifts=128, largest_start=256`. The frozen second driver
printed `even_t_checked=198, nu=1` and zero Corollary-B failures inside its
32-check, zero-failure run. Generated JSON from both drivers matched their
pinned reports. The primary driver's sign/carry/shift mutation checks fired
9/9 each.

**Named check 6 — cross-lot scalar guard.** Lot 2 uses no deficit scalar. Its
only valuation is \(v_2(y_t+1)\), so neither \(\delta\) nor
\(\widehat\delta\) can be silently substituted.

### (e) Dependency check

**Named check 5 — live ledger and batch order.** Lot 2 consumes lot 1's exact
dictionary, already closed `refutation-failed` above, so the backward
batch-internal citation is lawful. L260 contributes only its live tier-2 map
convention. The cylinder definitions also occur in live tier-0 L601, but they
are quoted definitional material and are well-defined and re-derived without
L601's unverified TIF* equivalence. L527 is the open refutation/identification
target: the conditional says what an H1 integer witness would be, without
assuming L527. No other external premise carries the proof.

### Independence

The shared Independence section applies unchanged. This lot used the frozen
page and drivers, the passed lot-1 dictionary, the sanctioned ledger read, and
its direct-integer leg. **Verdict: refutation-failed.** This is the package's
first survived independent cycle for lot 2; this vehicle makes no tier claim.

## Lot 3 — THEOREM N1 and COROLLARY N1′

### (a) Restatement

**Named check 1 — whole statement.** For every word and every all-one window
\([t,t+L)\), define
\[
\Lambda_t=3^{O_t}+C_t,\qquad
\widehat\delta(t,L)=\lfloor O_t\log_2 3\rfloor-t-L,\qquad
\delta(t,L)=\lfloor\log_2\Lambda_t\rfloor-t-L\ge\widehat\delta(t,L).
\]
THEOREM N1 asserts five clauses.

1. Unconditionally,
   \(R_{t+L}\ge(2^{t+L}-2^t-C_t)/3^{O_t}\).
2. If \(L\ge2\) and \(\delta(t,L)\le-2\), then
   \(\beta(t+L)=\lfloor\log_2R_{t+L}\rfloor\ge-\delta(t,L)-3\).
   On `0^t1^L`, equality is
   \(R_{t+L}=2^t(2^L-1)\) and
   \(\beta=-\delta-1\); hence the published `-3` is not witnessed sharp.
   The general sharpening \(\beta\ge-\delta-1\) is explicitly OPEN, not part
   of the theorem.
3. If \(\widehat\delta(t,L)\ge1\), the lower bound in clause 1 is below 2
   (indeed below \(1/2\)); that bound forces no seed bit.
4. If the one-window is maximal and flanked by zeros, with left and right zero
   positions \(z_J=t-1,z_{J+1}=t+L\) and \(k_J=O_t\), then its lacunary
   product-formula gap is exactly
   \(z_{J+1}-\lfloor k_J\log_2 3\rfloor=-\widehat\delta(t,L)\).
5. On the explicitly built `w*`, the exact \(\delta\)-values at the first nine
   anchors are
   `-17, 1, 57, 192, 491, 1125, 2435, 5105, 10505`, identical to the pinned T5
   margins. The lower-form trend satisfies
   \(t_i/L_i\to4\), \(O_{t_i}/t_i\to1\), and
   \(\widehat\delta/L_i\to4\log_2 3-5\), displayed as `1.33985...`; the
   block-20 finite measurement is `1.33974`.

COROLLARY N1′ then claims a ruling: the height-lock and sparse-zeros
irrationality instruments are “one lane” and every argument whose only
non-congruence input is archimedean reduces to the sign of one scalar; the lane
is vacuous in the stated resistance region, including `w*`, so the
digit-forcing branch cannot be closed archimedeanly. It says this closes a lane,
not L527, and explicitly leaves residue nonvanishing, the N2 toll, and genuine
2-adic finiteness untouched. The resistance sentence says a schedule resists
exactly when \(\lfloor O_t\log_2 3\rfloor-t\) covers \(L\). The pinned rung is
**Candidate proof awaiting adversarial audit**, with finite tables labeled
**Computational evidence**.

### (b) Checklist verdicts

1. **Almost all upgraded to all — failure in the consequence, not N1(1)--(5).**
   A local identity for one gap is upgraded to a universal ruling about every
   archimedean-only argument without a defined class or entailment proof.
2. **Induction presupposing termination — not applicable.**
3. **Probabilistic/averaging heuristic as proof — clear.** The asymptotic limit
   is derived from explicit counts, not statistical extrapolation.
4. **Circular Collatz-equivalent premise — clear.** The local bounds do not
   assume digit infinitude or L527.
5. **Exceptional set dropped — not applicable.**
6. **2-adic conjugacy misuse — clear for N1.** It concludes only an unbounded
   top-bit floor when the stated subsequence exists.
7. **Finite verification overreach — clear in the prose scope, but not enough
   to save the lot.** The block-20 trend is labeled finite and the limit has an
   analytic derivation. The executable evidence contract fails separately.
8. **Relaxed/averaged convergence substituted — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — clear for N1(1)--(5); failure for
    N1′ is stronger.** The universal “any argument” sentence has no formal
    inventory at all, rather than merely too few test cases.
11. **Consequence sentences — failure.** “One scalar,” “any archimedean
    argument,” and “exactly the resistant region” do not follow. A zero-flanked
    exact family below gives \(\delta=1\) while
    \(\widehat\delta=9-t\to-\infty\), so the exact height deficit and the
    N1(4) gap even have opposite signs.
12. **Sequence inventory bounds — failure in N1′.** N1(4) correctly fences
    maximal zero-flanked windows; N1′ silently expands that identity to an
    undefined class of all archimedean arguments. The `w*` schedule itself is
    explicit and bounded correctly.
13. **Reproducibility notes — failure.** The frozen evidence page says every
    driver accepts an output-report path and is exit-determining.
    `deficit_trend.py` accepts a block count, writes no report, has no
    assertion/failure accumulator, and survived a corrupted floor routine.
14. **Verdict words — clear.** The full verdict appears below.
15. **Certified brackets — clear as far as used.** The Decimal routine has an
    exact-power fallback near its stated margin; no capped routine silently
    returns a cap artifact. Its missing content gate is a separate failure.
16. **Harness with no failing input — failure for the frozen trend leg.** A
    `+1` corruption of every non-fallback floor shifted the global supremum
    from 19 to 18, still printed `MATCH` on blocks 1--19, and returned normally.
    The verifier leg itself has a real failing input: `--overstrengthen` printed
    79 failures and terminated unsuccessfully.

### (c) Weakest steps re-derived

**Named check 2 — weakest-step derivation.** Put \(n=t+L\),
\(p=3^{O_t}\), and let \(x=T^t(R_n)\). The next \(L\) pre-step parities are
odd, so repeated use of \(x+1\mapsto3(x+1)/2\) requires
\(2^L\mid x+1\), whence \(x\ge2^L-1\). The exact cylinder identity
\(pR_n+C_t=2^tx\) gives N1(1).

Let \(q=\lfloor\log_2\Lambda_t\rfloor=n+\delta\). If \(L\ge2\) and
\(\delta\le-2\), then
\(C_t<\Lambda_t<2^{n+\delta+1}\) and \(2^t\le2^{n-2}\). Therefore the
numerator in N1(1) is strictly larger than \(2^{n-2}\), while
\(p\le\Lambda_t<2^{n+\delta+1}\). Thus
\(R_n>2^{-\delta-3}\), and integrality yields
\(\beta(n)\ge-\delta-3\). For `0^t1^L`, \(p=1,C_t=0\), so
\(\delta=-(t+L)\), \(R_n=2^t(2^L-1)\), and
\(\beta=t+L-1=-\delta-1\). My exhaustive branch-state attack found no
counterexample to the OPEN `-1` sharpening in 33,493,498 eligible windows, but
this finite survival neither proves nor decides it; the sharpening remains
OPEN.

For N1(3), \(\widehat\delta\ge1\) means
\(p\ge2^{t+L+1}\), whereas the numerator is less than \(2^{t+L}\), so the
displayed lower bound is below \(1/2\). For N1(4), the left flank is a zero,
so the number of ones before \(z_J=t-1\) equals \(O_t\); substituting the next
zero \(z_{J+1}=t+L\) gives the claimed equality with
\(-\widehat\delta\), with no off-by-one. The verifier checked 4,096 such index
instances, including \(t=1,L=1\).

Finally,
\[
\frac{\widehat\delta(t_i,L_i)}{L_i}
=\frac{O_{t_i}}{t_i}\frac{t_i}{L_i}\log_2 3
-\frac{t_i}{L_i}-1+o(1),
\]
so the two pinned limits give \(4\log_2 3-5\). This establishes the trend for
\(\widehat\delta\); it does not identify \(\delta\) with
\(\widehat\delta\).

### (d) Strongest attack

**Named check 3 — exhibited mathematical refutation.** For each \(t\ge10\),
take the strict past
\[
0^{t-8}1^7 0
\]
and follow it by the maximal, zero-flanked window `11` and an exit `0`. At the
window start,
\[
O_t=7,\quad 3^{O_t}=2187,\quad
C_t=(3^7-2^7)2^{t-8}=2059\,2^{t-8}.
\]
The integer \(\Lambda_t=2187+2059\,2^{t-8}\) lies in
\([2^{t+3},2^{t+4})\), so for \(L=2\)
\[
\delta(t,2)=1,\qquad \widehat\delta(t,2)=11-t-2=9-t.
\]
Thus \(\delta-\widehat\delta=t-8\to\infty\), and for every \(t\ge10\)
the two signs differ. N1(4)'s exact lacunary gap is
\(-\widehat\delta=t-9\to\infty\), while the carry-aware deficit used by
N1(2) is the constant \(+1\) and never fires. This is on N1(4)'s own maximal,
zero-flanked domain. It directly refutes the pinned “ONE deficit functional”
and “same obstruction” consequence as stated. The required repair shape is to
name two distinct scalars, assign each instrument to the one it actually uses,
and add an explicit hypothesis controlling
\(\delta-\widehat\delta\) before any lane equivalence or partition is claimed.
The broader “any archimedean argument” sentence must also be narrowed to a
formally defined instrument class actually entailed by the proved inequalities.

The structurally disjoint leg grows strict-past states as a binary branch tree,
then appends one-windows by endpoint parity; the author engines instead
enumerate complete words and use closed carry formulas. Exact rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot3/reproduce.py \
  --tmax 20 --lmax 18 --prefix-family-max 512
```

Printed output:

```text
TMAX=20 LMAX=18 PASTS=2097151
ELIGIBLE_DELTA_WINDOWS=33493498
UNCONDITIONAL_BOUND_BAD=0
PINNED_MINUS_DELTA_MINUS_3_BAD=0
OPEN_MINUS_DELTA_MINUS_1_BAD=0
BEST_OPEN_GAP_ROW=(beta+delta+1,t,L,O,C,R_t,y_t,R_N,delta,beta)
(0, 0, 2, 0, 0, 0, 0, 3, -2, 1)
VACUITY_BAD=0
LONG_ZERO_PREFIX_CASES=510
LONG_ZERO_PREFIX_BAD=0 MAX_DELTA_MINUS_HAT=510
OPPOSITE_SIGN_FAMILY_CASES=503
OPPOSITE_SIGN_BAD=0 MAX_OPPOSITE_GAP=504
ZERO_PAIR_CASES=4096 ZERO_PAIR_BAD=0
VACUITY_PAIR_ROWS=[(20, 2, 15, 6, 1, 3, 1048544, 14348906, 4194272), (20, 2, 15, 6, 1, 0, 1018352, 13935563, 1018352)] PAIR_OK=1
OVERSTRENGTHEN_BAD=0
TOTAL_BAD=0
FAIL_INPUT=--overstrengthen
```

The same-scalar pair in the output has identical
\((t,L,O,\delta,\widehat\delta)=(20,2,15,6,1)\) but packets 3 and 0; even
within a scalar cell, packet nonvanishing is additional arithmetic data.

**Named check 4 — frozen evidence reruns and mutation teeth.** The frozen
primary driver printed 15 checks and zero failures; the frozen independent
driver printed all 32 PASS rows, the nine exact T5 margins, and zero failures.
Both generated JSON objects equal their pinned reports. A scratch mutation of
the independent driver's first expected margin (`-17` to `-18`) produced one
named FAIL, `CHECKS=32 FAILURES=1`, and unsuccessful termination.

The exact trend rerun printed:

```text
blocks=20  N=83883691  zeros=250  one_density=0.99999702
block 19: max=-11237836  -delta_hat=-11237836  MATCH
block 20: max=-23299622  -delta_hat=-22477159  (edge: successor zero outside range)
global sup over 249 gaps = 19, at zero position 31
```

It also printed the block-20 ratio `1.33974` and MATCH for blocks 1--19. But the
driver has no exit-determining assertion. After changing its non-fallback floor
to return one too large, it printed shifted values (global supremum 18), still
printed MATCH for blocks 1--19, and printed process status 0. Exact defect:
`evidence/deficit_trend.py` contains only displays; the evidence page's sentence
that every driver takes an output-report path and is exit-determining is false.
Repair shape: add an output path if promised, exact expected landmarks and
range-edge assertions that control termination, and a mutation test that makes
each asserted quantity fail independently.

**Named check 6 — cross-lot scalar guard, awaiting lot 5 closure.** The exact
pinned definition bytes are:

```text
δ̂(t,L) = ⌊O_t log₂3⌋ − t − L ,      δ(t,L) = ⌊log₂Λ_t⌋ − t − L ≥ δ̂(t,L) .
```

N1(3)--(4) use \(\widehat\delta\); N1(2) and the later limsup partition use
\(\delta\). They are not byte-identical scalar definitions, and the family
above proves the difference is unbounded and sign-changing. The formal
N1′/R2 cross-lot adjudication remains marked **awaiting lot 5**, but lot 3
already fails any silent interchange.

### (e) Dependency check

**Named check 5 — live ledger and batch order.** N1's cylinder algebra is
self-contained and may use the already-passed lot-1 alignment definitions; it
does not require lot 2. L260 supplies only the live tier-2 shortcut-map and
pre-step parity convention. L601 is live tier 0, but its \(O,C,R,\nu\)
notation is definitional material restated on the package page; no TIF*
equivalence or integrality assertion from L601 is used to prove N1. L527 is the
open target, not a premise. L577's live tier-1 anchor schedule is relevant only
to identifying the cofinal H1 inventory; the explicit `w*` construction and
all margin computations are reproduced from their displayed rule. The T5
table comparison is an identification/check target, not a premise for the N1
inequalities. Contract item (e) therefore passes; the lot falls on its own
consequence and evidence claims, not on a tier-0 dependency.

### Independence

The shared Independence section applies unchanged. The refuting family was
fixed before author evidence ran, uses frozen definitions, and is preserved in
the disjoint leg. **Verdict: refuted-as-stated.** N1(1)--(5) themselves
survived the attacks reported here, and the OPEN `-delta-1` sharpening remains
undecided; the aggregate lot falls because COROLLARY N1′ conflates two
sign-changing scalars and because its trend leg's reproducibility claim is
false. No tier action is taken by this verifier.
