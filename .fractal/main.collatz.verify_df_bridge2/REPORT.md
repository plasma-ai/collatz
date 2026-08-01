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
