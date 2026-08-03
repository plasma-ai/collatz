---
name: g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence
desc: |
  Bounded route evidence for transport_window_induction: exact
  conductor-step, descent-carry, Bezout-walk, anchored-floor,
  anchor-zone, collapse-rung, prediction, and telescoped-loss
  checks through (149,94), both signs; sigma_itinerary.json
  carries the per-pair orientation crossings. The formerly
  untested spine steps are covered by the sibling
  ladder_step_closure evidence leg. loss_law.py carries the
  loss-law reconciliation, guarded census, anti-telescope,
  redundancy, and scanned-box rigidity/ratio checks;
  denominator_census.py carries the exhaustive seven-pair
  signed guard-admissible census (1,580,062 candidates, zero
  improvements); floor_closed_form.py carries the exact
  two-sheet window-floor closed form and brackets.
  drifted_transport.py carries the drifted-family identification,
  sign-split floors, and the four workshop kills; three_twist.py
  carries the conductor congruence and the 3-twist form;
  beta_reentry.py defines and exhausts the one-sided predecessor
  inventory, quoted cap-relative (36 cells at the declared cap
  32, sweep 8..40 checked; only the beta=0 emptiness is
  cap-robust). Exact phase orders are certified in the
  sibling ladder_step_closure phase_orders.py leg. Route
  evidence only: no claim, tier, adoption, ranking, or missing
  minimum bound.
tags: []
sources: []
created: 2026-07-27T13:47:16Z
updated: 2026-07-31T08:31:05Z
---

# g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/beta_reentry.py|beta_reentry.py]]:
is a self-contained stdlib exact-integer exhaustion of the one-sided
predecessor representation cells at the seven nonseed spine pairs. It
defines the current and predecessor strict-window guards and the exact
transported-base congruence, checks zero current-beta-zero cells, and
checks the all-beta pair counts `(2,0,0,0,0,0,34)`, total 36, at the
declared cap 32. It then sweeps the cap over {8,12,16,20,24,28,31,32,
33,36,40}, checking the totals (74 down to 26), the middle-pair
inhabitation at caps 8 and 12 only (8 and 4 cells at
(27,17)->(46,29)), zero current-beta-zero cells at every cap, and the
two structural-degeneracy identities behind the inhabited pairs
(D_pp = 1 with e' = -1 at the first; e' = +D_pp at the last). It takes
`--output-dir`, writes `beta_reentry.json`, prints every pair count and
the sweep line, and exits nonzero on any inventory mismatch.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/denominator_census.py|denominator_census.py]]:
is the exhaustive signed guard-admissible denominator census at the
seven recorded pairs: every z = [delta 3^i 2^j D_p]_D with shifted
witness 3^i 2^{t+j} < D, both multiplier signs, every admissible
exponent (the strict guard makes the domain finite) — 1,580,062
candidates, each asserted to represent the same section and to carry a
genuine lower bound, zero aggregate window improvements in all
fourteen (pair, sign) cells. Exits 0 ending DENOMINATOR_CENSUS_PASS.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/drifted_transport.py|drifted_transport.py]]:
is a self-contained stdlib exact-integer checker for the drifted-family
identification and the workshop kills: the unimodular fan hypotheses, the
range lemma at all 718 guarded cells, modes and drifts re-derived, the
drifted carry equal to the predecessor hover element at offset t-Delta,
the sign-split floors on all 704 nontrivial windows, the tight minus
cycle-shadow cell, the erased-phase witness identities, and the K1-K4
kills with their exact witnesses. 20 named checks; prints CHECKS/FAILURES
and RESULT PASS, exit 0 = green.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/floor_closed_form.py|floor_closed_form.py]]:
checks the exact two-sheet closed form of the guarded-window floor —
endpoint attainment, both integer brackets, guard inertness from D odd,
and the impossibility of the exact-exponent identity F_sigma D_p = D —
against brute-force window minima at all fourteen recorded cells.
Exits 0 ending FLOOR_CLOSED_FORM_PASS.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/loss_law.py|loss_law.py]]:
is a self-contained stdlib exact-integer check of the loss-law blocks on
the route page: the rung-transfer dossier witness reconciliation
s = r + lambda D_p, the beta-general guarded census (canonical range,
zero lift, exact drift), fixed-window vacuity, the anti-telescope
depths, the gcd(e', D_p) redundancy scan, the minimal-hypothesis floor,
the scanned-box rigidity comparison, and the bit-length ratio census.
Prints every check and exits 0 ending ROUTE_EVIDENCE_ALL_CHECKS_PASS.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/main.py|main.py]]:
is a deterministic exact-integer/Fraction probe of the route mechanism. An
executed run prints all ten check families, a ten-rung table with both index
conventions, the 18-row prediction artifact, and one terminal `tools.Checker`
verdict. It exits nonzero after collecting every failed predicate; in
particular, check 8 runs even if an earlier predicate fails.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/sigma_itinerary.json|sigma_itinerary.json]]: ...

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/three_twist.py|three_twist.py]]:
is a self-contained stdlib exact-integer checker for the 3-power twist:
the conductor congruence at every rung, the 3-TWIST form reproducing
every guarded carry with no period-deep offset (shifts 0/+5/+27/+46),
ladder-exponent shift bounds, and the two presentations agreeing at the
telescope cell (450 = 450). 5 named checks -- N2(i), N2(i-b),
N2(ii), N2(iii), and N2(iv); prints CHECKS/FAILURES and RESULT PASS,
exit 0 = green.

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/verify/_index|verify/]]: Preserved disjoint verifier legs and candidate package verdicts for TRANSPORT2 and DRIFT2.

***

## Scope and conventions

**S1 — the conductor sign-site.** The realizer denominator
\(D(A,K)=|2^A-3^K|\) is the additive \(+1\) shadow and is the modulus of every
family representative. The ladder is exactly

```text
(1,1),(2,1),(3,2),(8,5),(19,12),(27,17),
(46,29),(65,41),(84,53),(149,94).
```

The program tests all nine consecutive pairs and both family signs: \(18\)
pair/sign rows. It prints zero-based and one-based rung indices rather than
guessing which the route intended. **Calibration (sign-blind):** this ladder
is neither L261's certified-convergent list nor the plain Stern–Brocot path.
The tight denominator \(13=D(8,5)\) forces \((8,5)\) immediately before
\((19,12)\). The intervening step is \((11,7)\), not a ladder rung.
Only from predecessor \((19,12)\) onward does every step equal an earlier
route rung.

**Coverage against the route's own count.** The route page records the step
identity at eight consecutive certified rung pairs; the ladder above has ten
rungs and therefore nine pairs, and the evidence checks all nine on both
signs, one pair more than the route's count. The discrepancy is one of
reconstruction: the ladder here is derived from the route's own arithmetic —
the tight cell's denominator fixes the predecessor — rather than read off the
route page, whose Rung-convention spine differs from this reconstruction and
fixes no rung index; whether the two untested spine steps are a coverage gap
turns on which list is canonical (see Discrepancy of record below).

**Discrepancy of record (coverage half closed).** The route's own
Rung-convention section defines a transport spine that includes \((5,3)\);
the reconstructed ladder above omits \((5,3)\) and adds \((1,1),(2,1)\), so
spine steps \((3,2)\)–\((5,3)\) and \((5,3)\)–\((8,5)\) are untested by THIS
probe. Both steps are now covered by the sibling evidence leg
`math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/main.py`
(its 228 + 228 spine cell census runs the strengthened transport lemma on
every consecutive spine pair, those two included). Which list is canonical
remains unadjudicated — the g2p front rules it at adoption.

**Orientation data.** `sigma_itinerary.json` records, per consecutive spine
pair, whether \(\sigma=+1\) transports to \(\sigma'=+1\) under the
closed-form shift: 3 of 7 nonseed pairs are coherent, 4 cross to the twin's
side — the datum behind the route page's one-anchor-bit orientation
paragraph.

**S2 — the carry sign-site.** For sign \(\sigma\), direct offset \(u\), and
one consecutive pair, the program generates

\[
y_u\equiv \sigma2^uD_{k-1}^{-1}\pmod {D_k},\qquad 0<y_u<D_k,
\]

then computes the descent integer \(S\) with signed denominator \(e_k\) and
the digit carry \(s=\operatorname{sgn}(e_k)S\) with positive denominator
\(D_k\). Thus the sign of the family and the sign of \(e_k\) are never
conflated. The \(D=1\) current-conductor pairs have no positive section and
are retained only as explicitly labeled residue-zero calibration rows.

**S1+S2 — beta convention.** Source prose does not uniquely specify a beta
enumeration. The evidence uses the convention forced by both displayed
Bezout ledgers:

\[
b_{t,\beta}\equiv
\sigma3^\beta2^{-t}D_{k-1}^{-1}\pmod {D_k},\quad 0<b_{t,\beta}<D_k,
\]

\[
b_{t,\beta}3^{K-\beta}D_{k-1}
=\sigma2^{A-t}+s_{t,\beta}D_k .
\]

It enumerates every \(0\le\beta\le K\) and
\(0\le t\le\min(A,128)\). Starting only from \(b_{0,\beta}\) and
\(s_{0,\beta}\), it independently iterates

\[
b_{t+1}=\frac{b_t+(b_t\bmod2)D_k}{2},\qquad
s_{t+1}=\frac{s_t+(b_t\bmod2)3^{K-\beta}D_{k-1}}2
\]

and compares the walk with every direct modular state and quotient.

**S2 — the predicted degenerate cell.** The singular rung/sign window is
\((8,5),\sigma=+1\), whose predecessor conductor is \(1\). Within that one
cell the two floor displays have exactly five exceptional
\((\text{floor},\beta,t)\) subcells:

```text
(first,0,0), (first,1,0),
(second,5,6), (second,5,7), (second,5,8).
```

The beta-5 carry is zero at \(t=5,6,7,8\). The program records and checks this
cell rather than suppressing it. Both floors hold on both signs everywhere
else in the finite grid. At \((19,12)\), beta \(12\), minus sign, \(t=15\),
it independently recovers the nondegenerate equality
\(549=(7153-2^4)/13\) with \(s=1\).

**S1+S2 — anchor and zone convention.** A checked direct offset is Zone I
exactly when \(0\le t\le A\), endpoints included; every other signed offset
is Zone II/period bulk. The route does not define “mediant translate,” so
the evidence derives it from the step identity. If
\((A,K)=(A_p,K_p)+(a,c)\) and \((a,c)\) is an earlier rung, then
\(3^{-K_p}\equiv2^{-A_p}\pmod {D_p}\), while
\(e'= \operatorname{sgn}(e')D(a,c)\). Consequently the transported family
has earlier-rung basis \(D(a,c)^{-1}\) and translated offset
\[
t\longmapsto t-A_p .
\]
The program checks this congruence at every offset and prints the direct
interval, translated interval, and exact intersections with \([0,A]\).
The non-rung step \((11,7)\) is labeled external rather than silently treated
as a route-rung basis.

**S1+S2 — 18-row convention.** “18 predictions” is underdetermined by the
route page. The evidence takes the only reading fixed by this docket:
nine consecutive pairs times two signs. For \(D>1\), its parameter-free
window is
\[
T(D)=\min\{128,\max(t:2^t<D)\}.
\]
It recomputes \(M=\min_{0\le t\le T}y_t\) and the transported carry minimum
\(M'=\min s_t\). If their argmin sets meet, the least common offset \(t_*\)
gives the prediction
\[
P=\frac{M'D+\sigma2^{t_*}}{D'}.
\]
The row verdict checks \(P=M\), the section range, and the route inequality
\(M\ge(M'D-2^T)/D'\), all exactly. The four current-\(D=1\) rows use the
disclosed residue-zero calibration convention. The executed docket obtains
18/18 passing rows; the tight minus row is \(P=M=549\) at offset \(4\).

**Cap versus boundary.** Through \((84,53)\) the cap \(128\) is inert, so
\(T(D)=\max\{t:2^t<D\}\) and those rows sit exactly at the window boundary. At
\((149,94)\) the cap binds instead: \(\max\{t:2^t<D\}=142\) while \(T=128\).
The two collapse rows are therefore cap-limited rather than boundary-limited,
and test the guard \(2^T<D\) only weakly; the make-or-break content at that
rung is carried by the collapse Bezout/\(s\)-walk/beta-shift check, not by its
two prediction rows.

**S1+S2 — telescope convention.** For each \(T\in\{8,16,24,32\}\), let \(j\)
be the first rung in the tested ladder with \(2^T<D_j\) and \(D_{j-1}>1\).
The program evaluates, in exact Fractions,
\[
\prod_{i=j+1}^{n}\frac{D_i}{D_{i-1}}=\frac{D_n}{D_j},\qquad
L_T=\sum_{i=j+1}^{n}\frac{2^T}{D_iD_{i-1}},
\]
checks \(L_T<2^{T+1}/(D_jD_{j-1})\), and recomputes every admissible
one-step inequality on that tail. This is a finite amplification/loss
evaluation only. **Calibration (deliberately sign-blind substitution):**
the output also shows what happens if one incorrectly substitutes a standard
same-sign predecessor minimum for the transported \(M'\). Those comparisons
are labeled calibration, never route verdicts; the transported basis and
mediant shift are load-bearing.

## Exact caps and modes

- Rungs: the ten listed above, ending at \(D(149,94)\), a 43-digit integer.
- Pair/sign domain: all \(9\times2=18\) cells.
- Descent and direct-anchor offsets: every integer \(0\le t\le128\).
- Bezout and floor grid: both signs, every \(0\le\beta\le K\), and every
  \(0\le t\le\min(A,128)\).
- Collapse rung: both signs, all \(0\le\beta\le94\), and all
  \(0\le t\le149\), i.e. 28,500 cells.
- Prediction windows: the exact \(T(D)\) rule above.
- Telescoped-loss windows: \(T\in\{8,16,24,32\}\).
- `--quick`, default, and `--full` are intentionally identical: every mode
  runs the full docket. Expected runtime is under two seconds on one worker.

No randomness, seed, float, logarithm, factorization package, or external
data table enters a verdict. Modular inverses use exact gcd checks and
`pow(x,-1,m)`.

From this evidence directory:

```sh
python main.py --quick
python main.py --full
```

From repository root:

```sh
python math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/main.py --quick
python math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/main.py --full
```

## Ten checks and failure meanings

1. **Calibration — ladder/index:** failure is a route/evidence contract
   mismatch, not a mathematical counterexample.
2. **S1 — step and gcd:** failure falsifies the printed conductor identity or
   an inverse hypothesis at a named pair.
3. **S1+S2 — descent:** failure falsifies exact divisibility, congruence,
   size, offset preservation, index shift, or basis twist at a printed cell.
4. **S2 — independent Bezout walk:** failure means the direct quotient and
   independently iterated digit carry disagree.
5. **S1+S2 — anchors:** failure means the freshly scanned minimum or derived
   earlier-rung basis/translate does not match exact modular arithmetic.
6. **S2 — floors:** failure outside the separately enumerated seed cell is a
   finite counterexample to a displayed anchored floor; mismatch inside that
   cell means the predicted degeneracy was recorded incorrectly.
7. **S1+S2 — zones:** failure means an anchor lacks a total classification
   under the stated inclusive boundary or a mediant translation is wrong.
8. **S1+S2 — collapse:** failure is the route's stated make-or-break
   obstruction at \((149,94)\); this check always runs.
9. **S1+S2 — predictions:** failure is a reproducible mismatch in one of the
   stable 18 finite rows.
10. **S1+S2 — finite telescope:** failure falsifies a printed exact product,
    loss sum, bound, or one-step finite inequality. It is not by itself a
    generic route-killing argument.

## Limitation

Finite success here cannot prove the generic descent lemma, the induction
inequality outside the enumerated grid, any asymptotic window bound, or
L419's missing windowed coset-minimum bound. In particular, the loss sum does
not prove that successively transported, shifted minima form one compatible
all-rung chain. This page is route evidence only: it changes no claim tier,
route status, adoption, or ranking.

## The loss-law leg (loss_law.py)

Fourteen printed checks, exact integers throughout, stdlib only, no
inputs read: the four rung-transfer dossier witnesses at (5,3)->(8,5)
print s = r + lambda D_p with guard status ((LIFT) and (COLL) t = 9
unguarded with lambda = -8; (COLL) t = 1 and (CHAIN) guarded with
lambda = 0); the 20544-offset-cell guarded census across 456
(pair, beta, sign) cells; the 200000-offset vacuity at all seven
non-seed pairs; the anti-telescope guarded descent depths (0 at every
pair at the natural windows); the T <= 2 telescope bound at the
smallest non-unit conductor; the 158686-pair gcd(e', D_p) redundancy
scan (zero counterexamples); the 0/14 denominator-rigidity census; and
the exponent census (floor exponent 1 - log D_{k-1}/log D_k, maximum
recorded deficit 0.763). Independently implemented from the stated
rules rather than derived from any other driver, so agreement with the
sibling ladder_step_closure leg and the rung_transfer_break legs is a
cross-check, not a re-run.

## The drifted-family and 3-twist legs

`drifted_transport.py` (20 checks) and `three_twist.py` (5 checks) are
independent implementations written from the displayed definitions —
the ladder spine re-derived by an exact Stern–Brocot walk, fan modes
tested directly on u − r and u + r rather than by determinant
comparison, no code shared with `main.py`, `loss_law.py`, or any prior
driver. Both run in seconds, stdlib only, no inputs read, no writes.
The K1 census check states its convention: the retained sheet
orientation is fitted to the recorded erased-phase witnesses, and the
count is asserted only in the form ≥ 327 of 704 under those
representatives (the un-phased τ = +1 convention gives 435/704 with a
six-pair failing set of which five coincide; the witness cell reproduces
field-for-field under both conventions). Scratch-copy mutation audits (planted
drift-off-by-one and twist-erasure mutants, killed at their named
checks) ran at the staging pass; the committed checkers are never
modified by any audit.

## The beta-reentry leg

`beta_reentry.py` reconstructs every inventory bound from the rung
conductors and enumerates exponents from zero until the strict guard fails;
there is no phase certificate, factoring input, or discrete-log search. From
this evidence directory:

```sh
python3 beta_reentry.py --output-dir <scratch>
```

The exact finite scope is the seven cap-selected windows
`T = min(32, bit_length(D)-1, bit_length(D_p)-1)`, both current signs, every
current beta satisfying `3^beta 2^T < D`, and every predecessor
sign/beta/phase satisfying `3^beta' 2^(phase+T) < D_p`. Because the census
totals are artifacts of the declared cap, the same run sweeps the cap over
{8,12,16,20,24,28,31,32,33,36,40} and checks every number the route page
quotes cap-relative: totals 74/66/56/52/46/42/38/36/34/32/26, middle-pair
cells 8 and 4 at caps 8 and 12, zero current-beta-zero cells at every cap,
and the two degeneracy identities (first pair `D_pp = 1`, `e' = -1`; last
pair `e' = +D_pp`, whose cells the base run checks to be exactly
`sigma' = -sigma`, `q = 0`, `beta' = beta - 53`). Nothing asymptotic or
all-rung follows.
