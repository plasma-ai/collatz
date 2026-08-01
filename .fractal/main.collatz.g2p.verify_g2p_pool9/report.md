# Sealed verification report — frozen five-lot docket

**Outcome:** Partial result  
**Vehicle:** `main.collatz.g2p.verify_g2p_pool9`  
**Branch:** `main.collatz.g2p.verify_g2p_pool9`  
**Pinned commit:** `d89c1ec9aba791c8e7fdc355204e46a030fc7fde`  
**Mission:** refutation-first; tier-0 pen only; no tier movement.

Frozen subject paths read for the completed lot:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/evidence/` (the entire frozen tree)
- `math/g2_divergence/div/L651_ks_ledger_power_saving/_index.md`
- `math/g2_divergence/div/L651_ks_ledger_power_saving/_proof.md`
- `math/g2_divergence/div/L651_ks_ledger_power_saving/evidence/` (the entire frozen tree)

The artifact was extracted with `git archive` from the pin. The filing-time
dependency reading is the committed parent-branch `math/lemmas.md`, obtained by
`git show main.collatz.g2p:math/lemmas.md`. No working-tree mathematical page
was read as evidence.

## Lot 1 (a) — restatement

The map is the positive shortcut map

\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.
\end{cases}
\]

In the lead's anchor-block coordinates, (D_j) is cumulative odd-step count,
(N_j) cumulative total-step count, and
(2^{\rho_j}=3^{D_j}/2^{N_j}).

1. **LEDGER-CENSUS.** Every divergent positive orbit is claimed to satisfy
   \(\sum_j2^{-s\rho_j}<\infty\) for every (s>138/139). The page also claims
   the equivalent reach consequences at its stated rung: no band word
   \(\rho_j\sim c\log_2j\) with (c<139/138), an absolute escape-clock count
   (O((1+\log X)X^{138/139})), and the two profile-space reach witnesses
   (a no-envelope divergent ledger and a sparse-dip summable ledger).
2. **Sharp exponent.** For
   \(A=10^{20}/(9^9 11^{11})=r^{20}\), the internal integer certificate is
   claimed to have first passing denominator (q=139):
   (A^{139}\le2^{-20}), while (A^{138}>2^{-20}). The page promotes this
   algebraic fact to the source census exponent (138/139); alternatively it
   records a source-custody-safe exponent (139/140).
3. **KS-LEDGER.** If (R_j) counts maximal runs of odd orbit values in
   (B_j=[2^j,2^{j+1})), the lead claims the absolute orbit-uniform bound
   \(\sum_{j\ge2}jR_j2^{-j}\le3.43\cdot10^8\), together with finiteness of
   every fixed polynomial moment \(\sum_jj^mR_j2^{-j}\).
4. **L651.** The minted claim makes the strict numerical version
   \(\sum_{j\ge2}jR_j2^{-j}<343000000\) and the same all-(m\) moment claim,
   without asserting that a divergent orbit exists or claiming L528.

## Lot 1 (a) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: not-violated.** The proof does not make
  that conversion; its problem is that the all-window exponent it consumes is
  not source-verified at the sharp value.
- **Induction presupposing termination: not-applicable.** No termination
  induction occurs.
- **Probabilistic/averaging heuristic presented as proof: not-violated.** The
  Chernoff step is an exact inequality conditional on the cited source shape;
  the defect is missing source custody, not a heuristic-to-theorem jump.
- **Circular Collatz-equivalent premise: not-violated.** None is consumed.
- **Exceptional sets dropped from density: not-violated.** The frozen text
  retains the small-(n) and coefficient terms; no specific dropped exception
  was found.
- **2-adic conjugacy misuse: not-applicable.** No 2-adic shift transfer enters.
- **Finite verification overreach: violated in evidence.**
  `reach_separation.py` labels a series “converges” and says finite dyadic block
  samples “tend to zero” using only (m=4,\ldots,21). The analytic profile
  calculation does prove that particular claim, but the advertised evidence
  leg itself does not.
- **Relaxed/averaged convergence substituted for the orbit: not-violated.**
  The formal derivation is on the actual orbit, conditional on its census
  premise.

Named patterns:

- **Model-class transport instead of entailment: not-applicable.**
- **Infinite-family uniformity from finitely many instances: not-violated in
  the prose proof.** The eight-orbit identity probe is not its universal
  argument. Its evidence description must nevertheless be read only at that
  finite scope.
- **Consequence sentences are claim surfaces: violated.** “L565's schema is
  retired as a route to its own conclusion” rides the incomplete sharp census
  transfer and is not established by the pinned proof.
- **Sequence quantifiers carry inventory bounds: not-violated.** Anchor indices,
  block levels, divergent-orbit values, and the exceptional (j<29) prefix are
  named.
- **Reproducibility notes are claims: violated.** All frozen scripts reran, but
  `ledger_census.py` printed `"all_probes_agree": false` and exited 0. Its
  `all_deposit` flag is updated once (`all_deposit &= seed_ok["deposit"]`) but
  never printed, never folded into `all_probes_agree`, and never gates the
  exit code.
  `ks_ledger_discharge.py` uses floating-point 60,000-term sums for its moment
  table despite the page characterizing that leg as exact `Fraction`
  arithmetic.
- **Verdict words spelled in full: not-applicable** to the author artifact.
- **Certified-bracket functions fail loudly: not-applicable.** No capped
  bracket function carries the proof. The finite float probes above are not
  accepted as certificates.
- **A harness leg with no failing input is decoration: violated.**
  `ledger_census.py`, `reach_separation.py`, `exponent_sharpening.py`,
  `ks_ledger_discharge.py`, and `converge_independent.py` are JSON printers with
  no exit-determining claim assertions. Several can print false fields and
  still exit 0. Only `resolve_independent.py` and L651's `main.py` are fail-loud
  among the rerun scripts.

Neighbouring disciplines:

- **Dedupe-before-testing: not-applicable.** No ensemble significance claim is
  made.
- **Evidence-tests-its-own-clauses: violated.** L651's five-check `main.py`
  expressly tests only exponent/head/tail arithmetic and has no red leg for
  the universal per-window input or the all-(m) clause. The prose proof can
  carry a theorem beyond computation, but the evidence package does not watch
  every stated clause as advertised by corpus law.

## Lot 1 (a) — weakest steps

1. **Source-to-census transfer (fails at the filed strength).** The exact
   integer calculation (A^{139}\le2^{-20}<A^{138}) was independently
   reproduced. But the lead itself says the custody-frozen source PDF is not
   reachable and that a source-level reread is owed in case `199/200` has
   another role. Consequently the frozen record does not establish that the
   sharpened integer conversion may replace the source theorem's exponent.
   The only route warranted by the frozen source-scope disclosure is the
   conservative (139/140) route based on the printed certificates. This is
   the earliest load-bearing gap.

2. **Run injection (survives).** For fixed (j), distinct maximal runs are
   disjoint nonempty subsets of the set (P_j) of odd positions whose values
   lie in (B_j). Choosing one position from each run injects the runs into
   (P_j), hence (R_j\le|P_j|). L325(a) makes orbit values pairwise distinct
   on a divergent orbit, so (|P_j|) is at most the number (N_j) of distinct
   orbit values in (B_j). No scale alignment or window allocation is used.

3. **Head, tail, and moments (survive conditionally, but the frozen
   conservative recomputation is missing).** Block capacity gives
   \(R_j\le2^{j-1}\) and
   \(\sum_{j=2}^{28}jR_j2^{-j}\le405/2\). Assuming
   (N_j\le8(j+1)2^{\beta j}), the tail is bounded by
   \(8\sum_{j\ge29}j(j+1)a^j\), where (a=2^{-(1-\beta)}<1).
   The independent forward-recurrence enclosure at the sharp route is below
   343000000. For every fixed (m\ge0), the term ratio is
   \[
   a\left(1+\frac1j\right)^m\left(1+\frac1{j+1}\right),
   \]
   which is (<1) for all sufficiently large (j). Indeed,
   ((1+1/j)^m\le(1-m/j)^{-1}), and the other linear factor is at most
   ((1-1/j)^{-1}); at (j\ge279(m+1)) their product is at most
   (279/278). With (a\le277/278), the ratio is therefore at most
   (277\cdot279/278^2=77283/77284<1). Thus the all-m argument is valid
   once a subunit census exponent is valid. On the conservative (q=140) route,
   (2\cdot277^{140}\ge278^{140}), so a repair can reuse (277/278) and
   retain the numerical bound. That certificate and recomputation are absent
   from the pinned proof, however; they cannot be silently supplied by the
   verifier.

For completeness, the LEDGER-CENSUS algebra after the missing census input is
sound. With (B_j=n+\Gamma_j), MASTER gives
(x_{r_j}=2^{\rho_j}B_j), while the deposit identity gives

\[
0<\Gamma_{j+1}-\Gamma_j
 =2^{-\rho_j}\bigl(1-(2/3)^{d_{j+1}}\bigr)
 \le B_j/x_{r_j}.
\]

Thus (B_{j+1}\le B_j(1+1/x_{r_j})); FLOOR bounds the product. A bounded
sublevel of \(\rho_j\) then injects into finitely many census values, and a
shell sum is geometric for every (s>\beta). This does not repair the missing
sharp census premise.

## Lot 1 (a) — strongest attack

The strongest attack succeeded: the proof's own source-scope gate is open.
The sharp (138/139) route is an internally correct algebraic certificate but
is not transferred to the source theorem by any frozen, auditable source
statement. **Source-scope ruling: select the conservative (139/140) route.**
Under the commission's named rule, L651's displayed constant therefore needs
recomputation and restatement; silent retention is forbidden. The independent
recomputation indicates a short repair is possible, but that is new verifier
work, not a proof contained in the pin.

The evidence attack independently exhibits a second defect: executing the
pinned `ledger_census.py` produces a red boolean and exit 0. This directly
refutes the evidence package's fail-loud/reproducibility claim.

Author-evidence rerun from frozen bytes (hard timeout 180 seconds per script):

| Script | Result read from output | Committed log |
|---|---|---|
| `ledger_census.py` | exit 0; 166 lines; final `all_probes_agree: false` | byte match |
| `reach_separation.py` | exit 0; 89 lines | byte match |
| `exponent_sharpening.py` | exit 0; 82 lines | byte match |
| `ks_ledger_discharge.py` | exit 0; 37 lines | byte match |
| `converge_independent.py` | exit 0; 277 lines | byte match |
| `resolve_independent.py` | exit 0; final `ALL PASS` | byte match |
| L651 `evidence/main.py` | exit 0; `PASS: 5/5 L651 checks green` | no committed log |

The structurally disjoint reproduction is
`harness/lot_a/independent_arithmetic.py`. The author uses direct giant-power
comparisons and two closed forms for the infinite tail. The verifier walks
successive exact `Fraction` powers and sums tail coefficients forward, bounding
the unsummed remainder by a monotone geometric ratio. It therefore cannot
share a closed-form subtraction/transcription bug. It confirms (q=139),
rejects (q=138), encloses the sharp total below 343000000, shows a looser
`278/279` bracket already misses that constant, and performs the required
conservative recomputation. Exact integers/Fractions alone decide verdicts.

## Lot 1 (a) — dependency check

At filing time, the parent's committed ledger has L10, L115, L325, and L329 at
tier 1 and L683 at tier 2, with no stale mark. Their rows are byte-unchanged
between the pin and the live parent ledger. L565 is tier 0 but appears only as
the target whose conclusion is being identified; it is not a premise. L647 is
used only for notation/definitional algebra, not as an unproved assertion.

The per-window sharp census is carried by the same-batch tier-0 lead. A
batch-internal dependency would be admissible only if that preceding result
passed this report. It does not: its source transfer is unproved at (138/139).
Therefore L651's load-bearing citation fails under both the frozen and live
readings. No relevant row moved, so no further dual-reading branch is needed.

## Lot 1 (a) — verdict

**Lot verdict: refuted-as-stated.** This is an audit refutation by an unproved
load-bearing source transfer and invalid evidence gates, not a counterexample
orbit and not a proof that the numerical theorem is false.

Per asserted result:

- **LEDGER-CENSUS at (138/139): refuted-as-stated.** The subsequent Gronwall
  and shell argument survives, but its sharp per-window premise is not warranted
  by the frozen source scope.
- **Two-direction reach witnesses: refutation-failed.** Their elementary series
  calculations survive; the finite float evidence does not prove them, but
  direct comparison does.
- **Sharp exponent as the census/source exponent: refuted-as-stated.** The
  narrower integer statement “(q=139) holds and (q=138) fails” survived the
  independent attack; what fails is the labelled promotion of that certificate
  through an inaccessible source theorem.
- **KS-LEDGER: refuted-as-stated at the displayed absolute constant in the
  pinned proof.** Run injection and every-m convergence survive on the
  conservative route, and the constant appears repairable, but the mandated
  conservative recomputation/restatement is absent.
- **L651 statement plus pinned proof: refuted-as-stated.** Its proof explicitly
  rides the unverified sharp route and its same-batch dependency did not pass.
- **“L565 retired” consequence: refuted-as-stated on the frozen proof chain.**
  It may be refiled after a conservative proof repair and fresh audit.

## Lot 2 (b) — restatement

PENDING — not yet adjudicated; outside this iteration's sealed read fence.

## Lot 2 (b) — checklist

PENDING — not yet adjudicated.

## Lot 2 (b) — weakest steps

PENDING — not yet adjudicated.

## Lot 2 (b) — strongest attack

PENDING — not yet adjudicated.

## Lot 2 (b) — dependency check

PENDING — not yet adjudicated.

## Lot 2 (b) — verdict

PENDING — no verdict filed.

## Lot 3 (c) — restatement

PENDING — not yet adjudicated; outside this iteration's sealed read fence.

## Lot 3 (c) — checklist

PENDING — not yet adjudicated.

## Lot 3 (c) — weakest steps

PENDING — not yet adjudicated.

## Lot 3 (c) — strongest attack

PENDING — not yet adjudicated.

## Lot 3 (c) — dependency check

PENDING — not yet adjudicated.

## Lot 3 (c) — verdict

PENDING — no verdict filed.

## Lot 4 (d) — restatement

PENDING — not yet adjudicated; outside this iteration's sealed read fence.

## Lot 4 (d) — checklist

PENDING — not yet adjudicated.

## Lot 4 (d) — weakest steps

PENDING — not yet adjudicated.

## Lot 4 (d) — strongest attack

PENDING — not yet adjudicated.

## Lot 4 (d) — dependency check

PENDING — not yet adjudicated.

## Lot 4 (d) — verdict

PENDING — no verdict filed.

## Lot 5 (e) — restatement

PENDING — not yet adjudicated; outside this iteration's sealed read fence.

## Lot 5 (e) — checklist

PENDING — not yet adjudicated.

## Lot 5 (e) — weakest steps

PENDING — not yet adjudicated.

## Lot 5 (e) — strongest attack

PENDING — not yet adjudicated.

## Lot 5 (e) — dependency check

PENDING — not yet adjudicated.

## Lot 5 (e) — verdict

PENDING — no verdict filed.

## Independence

- **Committed-clean/no merge:** PREPARE printed HEAD at the pin; the only
  initial status entry was this node's own untracked seed. No `MERGE_HEAD` was
  present and `git log --merges main.collatz.g2p..HEAD` printed no commit.
- **Merge-base:** `git merge-base HEAD main.collatz.g2p` printed
  `d89c1ec9aba791c8e7fdc355204e46a030fc7fde`, unchanged from the recorded first
  isolation check.
- **Pin resolution:** `git cat-file -e <pin>^{commit}` completed successfully.
- **Frozen read:** the lot paths were extracted by `git archive <pin> ... |
  tar -xf -` into node scratch. Mathematical working-tree bytes were not used.
- **Subscriptions:** PREPARE found two auto-wired parent rows before any feed
  consumption, removed both, and printed an empty table. The first PLAN and
  verdict-filing rechecks also printed an empty table. No subscription was
  created.
- **Inbox UUID log:** zero arrivals at PREPARE, first PLAN, EXECUTE start, and
  verdict filing; the metadata listing was `[]`. No body was opened and there
  are no UUIDs to list.

## Harness index

- Preserved disjoint exact-arithmetic leg:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/independent_arithmetic.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/independent_arithmetic.py
  ```

- Preserved frozen-byte fail-open attack:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/evidence_gate_attack.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/evidence_gate_attack.py
  ```

- Author-rerun orchestration and printed outputs:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/run_author_evidence.py`
  and `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_runs/`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/run_author_evidence.py
  ```

The preserved harness README states its exact-arithmetic discipline,
algorithmic disjointness, finite bounds, and the input that makes each leg go
red.
