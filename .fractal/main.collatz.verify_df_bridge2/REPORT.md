# First independent verification of `digit_forcing_alignment_bridge`

**Outcome:** Disproved. Lots 1, 2, 4, and 6 closed `refutation-failed`; lots 3
and 5 closed `refuted-as-stated`, all in dependency order. This vehicle makes
no tier assertion.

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
  (`_index.md`, `bridge_driver.py`, `dictionary_deficit_driver.py`,
  `deficit_trend.py`, `r2_wedge_driver.py`, and all three pinned JSON reports).
  No proof page exists in the package.
- **Frozen row context read:** `math/lemmas.md` at the pin. The only live
  branch artifact read is `main.collatz:math/lemmas.md`, solely for the
  dependency checks.
- **Extraction:** all package and pinned-ledger bytes came from
  `git archive 402c91c37b7f9d86a5c41494dc53ab07a8dabaae`; no package byte was
  read from a working tree.
- **Batch order:** 1, then 2, then 3, then 4, then 5, then 6. Each lot may
  consume only earlier closed lots. There is no forward citation and no
  citation cycle.

## Independence

The four isolation facts were re-read from command output before adjudication
in both iterations.
`git status --porcelain=v1 --untracked-files=no` printed nothing: the tracked
tree was committed-clean (the only ordinary-status entry was this node's own
untracked seed surface). `git rev-list --merges PIN..HEAD` printed nothing, so
there was no merge commit on the branch. `git merge-base HEAD main.collatz`
printed `402c91c37b7f9d86a5c41494dc53ab07a8dabaae`, unchanged from the blind
baseline. `git rev-parse PIN^{commit}` printed the same hash. A fresh
second-iteration `git archive` extraction listed the same nine frozen files;
its printed paths and SHA-256 values are preserved in
`tmp/execute2/frozen_inventory_paths.txt` and
`tmp/execute2/frozen_inventory_sha256.txt`.

At PREPARE, two automatically wired subscriptions (`main.collatz` public and
outbox) were removed before any feed or message consumption. During EXECUTE,
`fractal radio subs --json` printed `[]`. The radio-first inbox metadata command
printed `0 unread (0 total)` and JSON `[]`; no message body was opened and there
is no inbound UUID to record. One outbound priority-9 seed-defect notice,
`C1B21083`, reports that the frozen page explicitly consumes L577 although the
seed's row-context list omitted it. No reply was sought or read.

The first attack list was fixed at `tmp/attack_list.md`; the lots 4--6 list was
fixed independently at `tmp/attack_list_146_2.md`. Each was written after the
frozen page was read and before any evidence source/report was read or run. No
`audits.md`, grading record, sibling node directory, or contaminated predecessor
surface was read. Every search named an allowed file or path. No merge, push,
unfiltered process listing, or out-of-scope write occurred.

The closing recheck printed subscriptions `[]`, inbox metadata `0 unread (0
total)` and `[]`, no merge commit since the pin, the same merge-base, and the
pin resolving to itself. No anomalous inbound UUID exists. All second-iteration
predecessor scratch was archived unread under this node's own `tmp/execute/prev/`;
no result was adopted from it.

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

## Lot 4 — THEOREM N2: the run-coordinate toll

### (a) Restatement

**Named check 1 — whole statement.** Let an infinite word with infinitely many
maximal alternating runs be written

\[
w=1^{d_1}0^{g_1}1^{d_2}0^{g_2}\cdots,
\qquad d_i,g_i\ge1,
\]

and let (p_i) start its (i)-th one-run. For any realizer (m), put
(z_i=T^{p_i}(m)+1). Then (v_2(z_i)=d_i) exactly, so
(a_i=z_i/2^{d_i}) is odd, and for every (i)

\[
a_i\equiv3^{-d_i}(1-2^{g_i})
 \pmod {2^{g_i+d_{i+1}}},\qquad
a_{i+1}=\frac{3^{d_i}a_i-1+2^{g_i}}
 {2^{g_i+d_{i+1}}}.
\]

The right side of the congruence is a function of the local schedule; the
state remains in (a_i). Including the required oddness of (a_{i+1}), the
toll has exact relative index (2^{g_i+d_{i+1}}) in the odd (a_i)-states.
Back-solving determines (a_1), hence the 2-adic seed, through at least
(K_i=\sum_{j\le i}(g_j+d_{j+1})\to\infty) bits. Thus a fixed infinite
schedule leaves no independent residual seed population against which its
successive tolls can be multiplied. This is a **Candidate proof** statement;
it asserts neither integer realizability nor a kill of L527.

### (b) Checklist verdicts

1. **Almost all upgraded to all — clear.** The derivation is per run triple.
2. **Induction presupposing termination — not applicable.** Precision uses
   finite-prefix induction and the explicitly infinite run schedule, not orbit
   termination.
3. **Probabilistic/averaging heuristic as proof — clear.** No probability is
   used.
4. **Circular Collatz-equivalent premise — clear.** Neither L527 nor TIF* is a
   premise.
5. **Exceptional set dropped — not applicable.** No density argument occurs.
6. **2-adic conjugacy misuse — clear.** The seed conclusion is explicitly
   2-adic; no arbitrary schedule is promoted to an ordinary integer orbit.
7. **Finite verification overreach — clear.** The finite run triples are
   evidence; the arbitrary-run statement follows from the exact branch laws.
8. **Relaxed/averaged convergence substituted — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — clear.** All constants are exact and
    independent of the tested run-length bounds.
11. **Consequence sentences — clear after attack.** The factor-two ambiguity
    in “index” disappears only after the next quotient's oddness is included;
    with that stated condition the exact index and accumulated precision are
    correct.
12. **Sequence inventory bounds — clear.** The (K_i\to\infty) conclusion is
    for the displayed infinite maximal-run schedule, where every summand is at
    least two. Ultimately finite run decompositions are not silently included.
13. **Reproducibility notes — clear for N2.** The frozen second engine reran all
    10,397 integer-orbit, 54 `w*`, and 24 `w_R` run triples with zero bad rows.
14. **Verdict words — clear.** The full word appears below.
15. **Certified brackets — not applicable.** There is no numerical enclosure.
16. **Harness with no failing input — clear.** The verifier's
    `--delete-two-power` input produced 135 recurrence failures and status 1;
    the frozen N2 sign mutation produced three failed named checks and status 1.

### (c) Weakest steps re-derived

**Named check 2 — exact branch and index derivation.** Through (d_i) odd
steps, the (z=x+1) coordinate changes by (z\mapsto(3/2)z), hence the state
at the run exit is (3^{d_i}a_i). Through (g_i) even steps,
(z\mapsto(z+1)/2), so

\[
z_{i+1}=\frac{3^{d_i}a_i-1+2^{g_i}}{2^{g_i}}.
\]

Writing (z_{i+1}=2^{d_{i+1}}a_{i+1}) gives both displayed formulas. Exact
maximality adds (a_{i+1}) odd. If (k=g_i+d_{i+1}), then among the (2^k)
odd classes modulo (2^{k+1}), exactly one has
(v_2(3^{d_i}a-1+2^{g_i})=k). The weaker congruence modulo (2^k) alone has
two lifts modulo (2^{k+1}); quotient oddness selects one. Thus the claimed
relative index is exactly (2^k), not (2^{k-1}) or (2^{k+1}).

For accumulation, solve the first toll as
(a_i=r_i+2^{k_i}b_i). Substitution makes
(a_{i+1}=c_i+3^{d_i}b_i), an affine map with odd linear coefficient. Hence a
constraint on (a_{i+1}) modulo (2^h) uniquely constrains (a_i) modulo
(2^{k_i+h}). Induction fixes (a_1) modulo
(2^{1+\sum_{j\le i}k_j}), stronger than the page's stated (2^{K_i})
precision. Since (m+1=2^{d_1}a_1), the seed is fixed to the corresponding
nested cylinder. The word supplies one point, never a fresh population at each
run.

The scalar seam is absent: N2 defines and uses neither \(\delta\) nor
\(\widehat\delta\), so no interchange occurs.

### (d) Strongest attack

**Named check 3 — exhibited attack.** I attacked the factor-two index seam and
the accumulated-precision claim on a Cartesian box (1\le d,g,d'\le5) and on
four alternating-extreme multi-run words, including the direct-cylinder seed
235711 with word `111111010000111110`. These seeds exceed the frozen driver's
integer range 1--200 and the words are neither its `w*` nor `w_R` family. The
leg obtains each cylinder by testing its two next direct \(T\)-lifts, reads
valuations from the resulting orbit, and exhausts odd (a)-states for the
index; it never uses a closed carry/toll formula to generate the word. Exact
rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv1462/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot4/reproduce.py
```

Printed output:

```text
DIRECT_LIFT_WORDS=129 RUN_TRIPLES=135
RECURRENCE_BAD=0
INDEX_CASES=125 CONGRUENCE_ONLY_LIFTS=250 EXACT_TOLL_LIFTS=125 INDEX_BAD=0
PRECISION_ROWS=[(13, 8192, 1), (11, 2048, 1), (19, 524288, 1), (12, 4096, 1)] PRECISION_BAD=0
AMBIENT=odd_a_mod_2^(g+d_next+1); exact quotient oddness included
TOTAL_BAD=0
FAIL_INPUT=--delete-two-power
```

The attack did not refute N2. With `--delete-two-power`, the same leg printed
`RECURRENCE_BAD=135` and `TOTAL_BAD=135`, then returned status 1.

**Named check 4 — frozen evidence and mutation teeth.** The fresh frozen
second-engine run printed
`NEW N2:run_coordinate_congruence_on_integer_orbits` with
`seeds=200, run_triples=10397, bad=0`, the `w*` row with 54 triples and zero
bad, the `w_R` row with 24 triples and zero bad, and finally
`CHECKS=32 FAILURES=0`. Changing only the toll's `1-2^g` to `1+2^g` in a
scratch copy printed bad counts 549, 54, and 24 on those three rows,
`CHECKS=32 FAILURES=3`, and status 1. All four package drivers were rerun from
the fresh archive; their printed outputs and generated-report comparisons are
preserved under `tmp/execute2/runs/`.

**Named check 6 — scalar guard.** There is no deficit symbol in N2's statement,
derivation, index, or ledger paragraph. Neither scalar is imported from N1.

### (e) Dependency check

**Named check 5 — live ledger and batch order.** L260 is live tier 2 and fixes
the shortcut-map/pre-step-parity convention. Lot 4 may lawfully consume the
already-passed lot-1 cylinder dictionary, but its run derivation is independent
of it. L601 is live tier 0; only its well-defined notation for the 2-adic seed
is echoed, while uniqueness follows here from the nested precision calculation,
not from L601's TIF* equivalence. L527 is the open target, not a premise. L577
is unused. No external tier-0 assertion bears the proof.

### Independence

The shared Independence section applies unchanged. The attack list preceded all
evidence reads, and the direct-lift leg used only the frozen statement and
ordinary integer \(T\)-dynamics. **Verdict: refutation-failed.** This is lot 4's
first survived independent cycle; this verifier asserts no tier.

## Lot 5 — THEOREM R2: endpoint wedge and deficit partition

### (a) Restatement

**Named check 1 — whole statement.** Call a word super-critical when, over its
all-one windows, (limsup_i[-\delta(t_i,L_i)]=+\infty), where the partition
uses the exact carry-aware
\(\delta=\lfloor\log_2(3^{O_t}+C_t)\rfloor-t-L\). N1(2) then makes the
nondecreasing seed top bit unbounded on a subsequence, excluding every
nonnegative-integer realizer. If that limsup is (<+\infty), N1(2) supplies
only a bounded top-bit floor.

For (A=64), define `w**` by the prefix (1^{A-1}0) and, from (t_1=A),
blocks (1^{L_i}0), where
(L_i=\lceil5t_i/8\rceil), (N_i=t_i+L_i), and
(t_{i+1}=N_i+1). The theorem asserts:

1. Every nonnegative integer matching through (N_i) obeys
   ((m+1)3^{O_{t_i}}\ge2^{L_i+O_{t_i}}), hence
   (log_2(m+1)>t_i/26>(N_i-1)/43), using
   (3^{104}<2^{165}). Thus
   \(\beta(N_i)>(N_i-1)/43-1\) and the seed is unrealized at a linear digit
   rate. Deleting either occurrence of the (+1) destroys the argument.
2. The anchor scores (s_i=3L_i-2t_i) strictly descend. The pd positions are
   exactly an initial portion of the prefix run, every anchor, and precisely
   those anchor-tail positions (t_i+j) satisfying
   (5j\le s_i-s_{i+1}). No zero is pd; every block-(i) pd depth is at least
   (39t_i/64-2), giving strong H1 with the stated linear threshold
   (K(V)\le8(V+1)/3+2). The word also satisfies DIV*, the re-anchor law, and
   aperiodicity. Its displayed lower deficit has
   \(\widehat\delta/t_i\to\log_2 3-13/8<0\).
3. For geometric schedules with (d_{i+1}/d_i\to R) and
   (g_i/d_i\to b), the page annexes the wedge
   (R+b>\log_2 3, 3R-5-2b<0, b<\log_2 3-1), calling it respectively
   super-critical, H1, and DIV*. It cites a prior wide-gap corridor for an
   interior slice and `w**` for the (b=0,R=13/8) endpoint, while expressly
   leaving the general interior pd inventory a “named routine gap.”
4. It calls the archimedean channel—described as every argument to which N1(4)
   applies—a sign test for exact \(\delta\), says it kills exactly the
   super-critical portion of H1 \(\wedge\) DIV* and is empty on the rest “by
   N1(3),” and names the complement the sub-critical region. It places `w*`
   there.
5. As finite **Computational evidence**, `w_R` has
   \(\widehat\delta\le0\) through block 9, positive and increasing from block
   10 through 44, with stated limiting slope
   (5\log_2 3-15/2).

The rung is **Candidate proof awaiting adversarial audit**; the 12-block
endpoint and 44-block `w_R` tables remain finite evidence only.

### (b) Checklist verdicts

1. **Almost all upgraded to all — failure.** Two proved cells and an admitted
   general-interior pd gap are described as the “whole wedge.”
2. **Induction presupposing termination — not applicable.**
3. **Probabilistic/averaging heuristic as proof — clear.** The asymptotic
   schedule calculations are deterministic.
4. **Circular Collatz-equivalent premise — clear.** Unrealizability is derived,
   not assumed from L527.
5. **Exceptional set dropped — clear for the endpoint.** Its zero count and
   every pd position are explicit.
6. **2-adic conjugacy misuse — clear in the endpoint kill.** An unbounded seed
   top bit excludes finite binary support; it does not assert a finite prefix
   is integer-realized.
7. **Finite verification overreach — clear for the endpoint tables, but the
   full-wedge prose remains unproved.** The tables are labeled finite.
8. **Relaxed/averaged convergence substituted — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — failure.** The general interior
    H1 inventory is named as a gap in the same paragraph that asserts the whole
    wedge.
11. **Consequence sentences — failure.** R2(4) changes N1(3)--(4)'s
    \(\widehat\delta\) into the partition's \(\delta\). Those functionals can
    have opposite signs and unbounded separation.
12. **Sequence inventory bounds — failure for the interior wedge, clear for
    `w**`.** The endpoint suffix inventory is complete; the general wedge's is
    not.
13. **Reproducibility notes — R2-specific driver clear.** It reproduced 20
    checks and its content mutation failed loudly. The package-wide statement
    about `deficit_trend.py` already failed under lot 3 and is not repaired by
    this lot.
14. **Verdict words — clear.** The full verdict appears below.
15. **Certified brackets — clear.** Power comparisons decide every sign;
    decimal ratios are display only.
16. **Harness with no failing input — clear.** `--erase-carry-gap` produced 71
    failures and status 1; a frozen sign-site mutation produced two failed
    checks and status 1.

### (c) Weakest steps re-derived

**Named check 2 — endpoint forcing constants.** At anchor (t_i), the next
(L_i) odd steps give (v_2(T^{t_i}(m)+1)\ge L_i). The envelope
(T^t(m)+1\le(3/2)^{O_t}(m+1)) therefore yields

\[
\log_2(m+1)\ge L_i-O_{t_i}(\log_2 3-1)
 \ge t_i(13/8-\log_2 3)>t_i/26.
\]

Here (L_i\ge5t_i/8), (O_{t_i}\le t_i), and
(3^{104}<2^{165}) gives (13/8-\log_2 3>1/26). Also
(N_i-1=t_i+\lceil5t_i/8\rceil-1<13t_i/8), and
(1/26>13/(8\cdot43)). Since (R_{N_i}+1\le2^{\beta(N_i)+1}), the strict
logarithmic lower bound gives the pinned strict beta inequality.

For the named **R2(b) pd-inventory seam**, a run-tail position (t_i+j) has
depth (L_i-j) and score (s_i-5j). Every future within-run score is smaller;
every future zero score is smaller; and strict descent of anchor scores makes
(s_{i+1}) the only competing future maximum. Hence the suffix-maximum
definition gives exactly (5j\le s_i-s_{i+1}), including equality. Direct
ceiling arithmetic gives
(s_{i+1}-s_i\le-5t_i/64+19/4<0) for (t_i\ge61) and
(s_i-s_{i+1}\le5t_i/64+13/4). Therefore every such pd tail has depth at least
(39t_i/64-2). More sharply, the same displayed difference gives
(d\ge39t_i/64-13/20). If a pd point has depth (d\le V), then
(k=t_i+L_i-d\le5V/3+313/120); hence its successor is strictly below
(8(V+1)/3+2). This gives the stated exact linear (K(V)) inequality; the
finite prefix is checked separately. No zero can be a suffix maximum because
the next anchor has the larger score.

The endpoint really is super-critical for exact \(\delta\), although the pinned
display states only \(\widehat\delta\). Writing
(C_t=3^{O_t}S_t), the single-zero geometric growth gives
(Z(t)=O(\log t)), hence every summand of (S_t) is bounded by
(C t^c(2/3)^t) for fixed (C,c). Thus (S_t) is uniformly bounded and
\(\delta-\widehat\delta=O(1)\); the linear negative
\(\widehat\delta\) forces exact \(\delta\to-\infty\). This repairs that local
omission but cannot repair R2(4)'s global scalar identification.

For the **limsup boundary**, the extended-real alternatives
\(\limsup(-\delta)=+\infty\) and \(<+\infty\) do partition sequences. On the
second side N1(2) yields only a bounded beta floor. N1(3), however, proves
literal vacuity only where \(\widehat\delta\ge1\); it does not identify that
region with the whole exact-\(\delta\) complement.

### (d) Strongest attack

**Named check 3 — exhibited refutation.** The exact pinned bytes define both
scalars on one line, use `δ̂(t,L) ≥ 1` in N1(3), use `−δ̂(t,L)` in N1(4), but
define R2's partition by `limsup_i −δ(t_i,L_i) = +∞`. R2(4) nevertheless says
“every argument N1(4) reduces to the sign of `δ`” and cites N1(3) for emptiness
of the exact-\(\delta\) complement.

For every \(t\ge10\), take strict past \(0^{t-8}1^7 0\), the maximal window
`11`, and exit `0`. Then

\[
O_t=7,\quad C_t=2059\,2^{t-8},\quad
\widehat\delta(t,2)=9-t,\quad \delta(t,2)=1.
\]

This lies on N1(4)'s own zero-flanked domain and makes the alleged one
functional have opposite signs with unbounded gap \(t-8\). The error occurs in
the frozen `_index.md`, THEOREM R2(4), and in the summary's “same deficit
functional” sentence. Repair requires two named channels: N1(2)'s exact
\(\delta\) channel and N1(3)--(4)'s lower-form \(\widehat\delta\) channel, plus a
separate bound on \(\delta-\widehat\delta\) wherever a transfer is desired.
“Empty on the rest” must be weakened to “supplies no unbounded beta floor” for
the exact partition. Separately, the “whole wedge” must be narrowed to its two
proved cells or supplied with the admitted uniform pd-inventory proof.

The verifier leg uses quadratic all-future score comparisons rather than the
frozen driver's suffix recurrence, then independently generates analytic pd
intervals. It adds \(3/5\) and \(2/3\) threshold schedules with alternating
one/two-zero gaps, absent from the frozen c=1/2 and c=5/8 families. Exact rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv1462/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot5/reproduce.py
```

Printed output:

```text
PD_HORIZON=3209 PD_COUNT=123 PD_SYMDIFF=0
ANCHORS_BAD=0 ZEROS_PD=0 THRESHOLD_BAD=0
ENDPOINT_ROWS=[(64, 40, -5, -4), (105, 66, -8, -7), (172, 108, -13, -12), (281, 176, -18, -17), (458, 287, -28, -27), (746, 467, -41, -40), (1214, 759, -60, -59), (1974, 1234, -92, -91)] ENDPOINT_BAD=0
PERTURBED_LAST_DEFICITS=[('1/2', (79, 80)), ('3/5', (-45, -44)), ('5/8', (-98, -97)), ('2/3', (-213, -212))] PERTURB_BAD=0
SCALAR_ROWS=[(10, 7, 8236, -1, 1, 2), (20, 7, 8433664, -11, 1, 12), (40, 7, 8843337662464, -31, 1, 32), (80, 7, 9723352588228599495000064, -71, 1, 72)] SCALAR_FAMILY_BAD=0
PINNED_DEFINITION_FOUND=1 VACUITY_USES_HAT_DELTA=1 PARTITION_USES_DELTA=1 SAME_SCALAR_BYTE_FOR_BYTE=0 MISMATCH_EXHIBITED=1
REFUTING_R2_ONE_FUNCTIONAL_CLAIM=1
TOTAL_BAD=0
FAIL_INPUT=--erase-carry-gap
```

With `--erase-carry-gap`, it printed `SCALAR_FAMILY_BAD=71 TOTAL_BAD=71` and
status 1.

**Named check 4 — frozen evidence and mutation teeth.** The exact frozen R2
run printed all 20 PASS rows, including `pd_count=605, sym_diff=0`, 12 anchors,
no pd zero, endpoint beta values through 22387, sign-site rejection 12/12, and
`CHECKS=20 FAILURES=0`. Its generated JSON was semantically identical to the
pinned report. Replacing only the run-law's `v2(x+1)` by `v2(x)` in a scratch
copy made the forcing and sign-site checks fail, printed
`CHECKS=20 FAILURES=2`, and returned status 1. The 20-block trend, both bridge
engines, and their reports were also rerun fresh; this does not cure the prose
scalar mismatch.

**Named check 6 — cross-lot scalar verdict.** N1′'s vacuity region and R2's
partition do **not** use the same scalar byte-for-byte. The former is
\(\widehat\delta\); the latter is exact \(\delta\). Their difference is not a
bounded floor artifact in general: the displayed family makes it \(t-8\).
This is the precise cross-lot failure, not a verdict transferred merely because
lot 3 fell.

### (e) Dependency check

**Named check 5 — live ledger and batch order.** L260 is live tier 2 and fixes
the map convention. L577 is live tier 1 and supplies the suffix-maximum/pd/H1
interpretation; the endpoint inventory was also re-derived directly. L601 is
live tier 0, but R2 uses only its explicit definitions of DIV*, H1 terminology,
and the 2-adic seed, proving the endpoint properties without consuming L601's
unverified L527 \(\Leftrightarrow\) TIF* assertion. L527 is the open target.
Lots 1 and 4, both already closed `refutation-failed`, may be consumed backward;
lot 3's failed N1′ ruling is not used to validate the surviving endpoint
calculation. R2 does, however, cite N1(2), which sits inside aggregate lot 3.
Because aggregate lot 3 is `refuted-as-stated`, that backward citation cannot
by itself satisfy the batch rule. The exact N1(2) inequality was independently
re-derived above and in lot 3, so the endpoint calculation is mathematically
self-contained; the pinned citation still requires the repair to split the
surviving theorem from the failed corollary or inline its proof. The paragraph's
reliance on the tier-0
`wide_gap_ratio_corridor` lead for the general interior slice is not an
admissible external premise for a whole-wedge theorem and reinforces the
required narrowing.

### Independence

The shared Independence section applies unchanged. The scalar family and
threshold attacks were fixed before evidence code was read and were recomputed
from frozen definitions by a disjoint leg. **Verdict: refuted-as-stated.** The
endpoint family's forcing, suffix inventory, strong H1, DIV*, aperiodicity, and
exact super-criticality survived. The lot falls on its own R2(4) scalar
interchange and its unproved whole-interior-wedge assertion. No tier action is
taken here.

## Lot 6 — package-head equivalence and forcing-additional claim

### (a) Restatement

**Named check 1 — whole statement.** On every all-one window ([t,t+D)), the
successor digit packet
(F_{t,D}=(R_{t+D}-R_t)/2^t\in[0,2^D)) and link-5's residue demand

\[
R_{t+D}\equiv-(C_t+2^t)3^{-O_t}\pmod {2^{t+D}}
\]

are equivalent coordinates for the same unique cylinder lift; equivalently,
(F_{t,D}\equiv-(y_t+1)3^{-O_t}\pmod {2^D}). Applied pointwise to L577's
cofinal anchor windows, the successor demand and map link 5 therefore ask for
the same data in two coordinate systems. The bridge itself supplies no theorem
that this packet is nonzero: (F_{t,D}\ne0), or “the packet contains a new
1,” is a strictly additional predicate. This narrow package-head statement is
**Candidate proof** language, not a forcing theorem and not a closure of L527.

### (b) Checklist verdicts

1. **Almost all upgraded to all — clear.** The identity is pointwise for every
   stated window.
2. **Induction presupposing termination — not applicable.**
3. **Probabilistic/averaging heuristic as proof — clear.**
4. **Circular Collatz-equivalent premise — clear.** Link 5 is identified as the
   open demand, not assumed solved.
5. **Exceptional set dropped — not applicable.**
6. **2-adic conjugacy misuse — clear.** Coordinate equivalence is not promoted
   to integer realizability.
7. **Finite verification overreach — clear.** The universal bridge is algebraic;
   the finite family is only an adversarial reproduction.
8. **Relaxed/averaged convergence substituted — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — clear.** The unit cancellation is
    uniform in (t,D,O_t,C_t).
11. **Consequence sentences — clear under the pinned narrow reading.** “Same
    wound” means equivalent requested coordinates, not that alignment forces
    nonvanishing; “strictly additional” is witnessed by bridge-valid zero
    packets.
12. **Sequence inventory bounds — clear.** Cofinality belongs to live tier-1
    L577; the local bridge does not manufacture it.
13. **Reproducibility notes — clear for this claim.** Both frozen bridge engines
    reran with zero failures and their generated reports matched the pin.
14. **Verdict words — clear.** The full verdict appears below.
15. **Certified brackets — not applicable.**
16. **Harness with no failing input — clear.** `--force-nonzero` produced
    15,903 failures and status 1; the frozen `+1` deletion produced four failed
    named checks and status 1.

### (c) Weakest steps re-derived

**Named check 2 — coordinate and quantifier audit.** Substituting
(R_{t+D}=R_t+2^tF) into the residue demand, multiplying by the odd unit
(3^{O_t}), and using
(3^{O_t}R_t+C_t=2^ty_t) gives
(3^{O_t}F+y_t+1\equiv0\pmod {2^D}). Every operation is reversible, so this is
an equivalence, not merely an implication. Applying it separately at every
L577 anchor preserves the cofinal quantifier but adds no cross-window
independence.

Nonvanishing is not a consequence: the congruence has the legitimate solution
(F=0) exactly when (2^D\mid y_t+1). Conversely, nonzero packets also occur,
including in the same ((t,D,O_t)) cells. Thus the only valid head conclusion
is additionality relative to the bridge identities. It does not say that no
extra H1, residue, or finiteness input could force nonvanishing.

Lot 3's refutation and lot 5's refutation do not enter these equivalences. The
narrow head assertion neither names nor uses a deficit scalar, so no
\(\delta/\widehat\delta\) interchange occurs.

### (d) Strongest attack

**Named check 3 — exhibited attack.** I tried to break both directions and the
additionality fence on strict pasts of lengths 15--18, beyond the frozen
engine's exhaustive length-14 box. Representatives were reconstructed from
inverse endpoint branches
\(x\leftarrow2x\) and \(x\leftarrow(2x-1)/3\), not from a forward carry or
seed enumeration, and were then checked by direct \(T\). All 24 coarse
((t,D,O_t)) groups contained both a zero and nonzero packet. Exact rerun:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv1462/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot6/reproduce.py
```

Printed output:

```text
ENDPOINT_FIRST_ROWS=98304 MIN_TOTAL_LENGTH=16 MAX_TOTAL_LENGTH=24
EQ6_EQ7_BAD=0
ZERO_PACKETS=15903 NONZERO_PACKETS=82401
COARSE_GROUPS=24 MIXED_ZERO_NONZERO_GROUPS=24
MIXED_EXAMPLES=[((15, 1, 7), '111111100000000', '111111001000000'), ((15, 2, 7), '111111100000000', '111111001000000'), ((15, 3, 7), '111110000001100', '111111100000000'), ((15, 4, 7), '111101010001000', '111111100000000'), ((15, 5, 7), '111101001000100', '111111100000000'), ((15, 6, 7), '111100011001000', '111111100000000'), ((16, 1, 8), '1111111010000000', '1111111100000000'), ((16, 2, 8), '1111111010000000', '1111111100000000')]
BRIDGE_HOLDS_WHILE_FORCING_FAILS=1
FORCED_STRENGTHENING_BAD=0
TOTAL_BAD=0
FAIL_INPUT=--force-nonzero
```

The attack did not refute the narrow head claim. With `--force-nonzero`, the
same leg printed `FORCED_STRENGTHENING_BAD=15903 TOTAL_BAD=15903` and status 1.

**Named check 4 — frozen evidence and mutation teeth.** The primary frozen
driver printed `CHECKS=15 FAILURES=0`, 2,764 abstract and 23,739 integer-orbit
runs; the second printed 32 PASS rows and `CHECKS=32 FAILURES=0`. Both generated
JSON reports matched the pin. Deleting the (+1) from the primary packet
prediction in a scratch copy printed four named failures,
`CHECKS=15 FAILURES=4`, and status 1.

**Named check 6 — scalar guard.** The package-head dictionary/additionality
claim contains neither deficit scalar. Its validity is independent of the false
one-functional N1′/R2 prose.

### (e) Dependency check

**Named check 5 — live ledger and batch order.** The claim consumes lot 1,
already closed `refutation-failed`, in the lawful backward direction. L577 is
live tier 1 and supplies only the cofinal anchor inventory. L260 is live tier 2
and supplies the map convention. L601's cylinder/seed notation is definitional
and re-established by the bridge; its tier-0 TIF* equivalence is not a premise.
L527 is the open target. Neither the refuted N1′ consequence nor R2(4) is used,
so their failure does not propagate to this narrow head claim.

### Independence

The shared Independence section applies unchanged. The hidden-quantifier and
forcing attacks were fixed before evidence reads and the endpoint-first leg is
structurally disjoint from both frozen engines. **Verdict: refutation-failed.**
This is lot 6's first survived independent cycle; no tier promotion is asserted.
