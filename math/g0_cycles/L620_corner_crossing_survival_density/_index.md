---
name: g0_cycles/L620_corner_crossing_survival_density
desc: |
  L620 (corner-cell crossing-survival density): at the m = 92 corner cell,
  a depth-nu crossing certificate excludes a band's first-order
  candidates with Haar firing mass exactly 1 - tau_nu, where tau_nu =
  Pr[alpha_nu <= 1 or the threshold event H_nu fails] and the alpha-test
  survival probability sigma_nu = Pr[alpha_nu <= 1] gives the upper
  bound 1 - sigma_nu for that mass; sigma_1 = 4/7 + 2.180895...e-6 and
  sigma_2 = 0.157216648326405... are certified brackets of widths
  2^-91 - 2^-93 and 2^-91 + 2^-140 - 2^-95 (finite partial sums plus
  geometric tails, not exact rationals),
  sigma_3 = 0.06622041718068... is bracketed one-sidedly with exact
  tail allowance 5/2^51 (displayed width 3e-15) by the direct six-fold
  sum, and the first-order band population is
  F/(2*3^(r+1)) + O(1) so the census grows as H^(log_(3/2) 3) with exact
  per-4x-rung constant 3^(log_(3/2) 4). The exponential decay rate of
  sigma_nu is measured, not claimed here. Tier 0, author-recorded.
tags: []
sources: []
id: L620
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd);
  on odd x the odd map x -> (3x+1)/2^{v_2(3x+1)} whose letters are the
  2-adic exponents. Corner cell: K = 205632218873398596256 odd steps,
  A = 325919355854421968365 halvings, Delta = 2^A - 3^K > 0,
  F = (3^K - 2^K)/Delta, q = 2/3, G(j) = 2^j 3^{K-j} - 2^K. Band edges
  b_r = floor(F(1 + q^r)), B_r = (b_{r+1}, b_r]; band r's first-order
  candidates are the x == -1 mod 2^{r+1} (L369). For such an x let
  (j_nu, delta_nu) be its crossing jumps, D_nu = sum_{i<=nu} delta_i
  (D_0 = 0), E_nu = j_nu - r, and
  alpha_nu = sum_{i<=nu} 2^{D_{i-1}}(2^{delta_i} - 1) q^{E_i}.
  THEOREM (four parts).
  (A) beta_nu := sum_{i<=nu} 2^{D_{i-1}}(2^{delta_i} - 1) = 2^{D_nu} - 1
  exactly.
  (B) With P_nu := sum_{i<=nu} 2^{D_{i-1}}(2^{delta_i} - 1) G(j_i),
  P_nu - N q^r = 2^K((3/2)^{K-r}(alpha_nu - 1) - (beta_nu - q^r)); hence
  if alpha_nu > 1 and K - r >= log_{3/2}((2^{D_nu} - 1) 3^{E_nu}) then x
  is not the minimum of a cycle at the cell.
  (C) Inside band r's first-order class, under Haar measure on the 2-adic
  phase, the delay g = v_2((x+1)/2^{r+1}), the jumps delta_i and the
  inter-crossing runs h_i are independent with P(g = k) = 2^{-(k+1)}
  (k >= 0) and P(delta = k) = P(h = k) = 2^{-k} (k >= 1).
  (D) Under the Haar law of (C), let
  H_nu = { (3/2)^(K-r) >= (2^(D_nu) - 1) 3^(E_nu) } and put
  tau_nu = Pr[alpha_nu <= 1 or H_nu fails]. The conditional certificate
  of (B) fires on the event {alpha_nu > 1} intersect H_nu, whose Haar
  measure is exactly 1 - tau_nu. No equality between this Haar measure
  and the exact density in a finite corner band is asserted without a
  finite-cylinder truncation and its endpoint errors. In particular
  sigma_nu := Pr[alpha_nu <= 1] records the alpha-test survival
  probability, while 1 - sigma_nu is only an upper bound for the
  certificate's Haar firing mass. The finite partial sums shat_1 (the
  exact g <= 90 sum) and shat_2 (the exact g <= 90, h <= 140 sum)
  certify the brackets
  shat_1 + 2^-93 <= sigma_1 <= shat_1 + 2^-91 and
  shat_2 + 2^-95 <= sigma_2 <= shat_2 + 2^-91 + 2^-140; hence
  sigma_1 = 0.571430752324108... and sigma_2 = 0.157216648326405... to
  the displayed (truncated) precision — certified brackets for the
  infinite Haar probabilities, not exact rational identifications; the
  alpha-test pass mass at depth two is 1 - sigma_2 =
  0.842783351673594.... The direct six-fold truncation gives the exact
  one-sided bracket S_3 <= sigma_3 <= S_3 + 5/2^51, contained in the
  displayed interval [0.066220417180682, 0.066220417180685] of width
  exactly 3e-15, with exact tail allowance
  5/2^51 = 2.220446049250313...e-15; the depth-3 alpha-test pass mass
  exceeds 1 - 0.066220417180685 = 0.933779582819315.
  Moreover the first-order band population is
  N_r = F/(2*3^{r+1}) + O(1), so the first-order census to height H above
  the floor grows as H^{log_{3/2} 3} = H^{2.7095...} with exact per-4x-rung
  constant 3^{log_{3/2} 4} = 4^{log_{3/2} 3} = 42.7847...
  The statement is unconditional at the cell and m-free; it consumes L2's
  cycle equation and L369's crossing expansion and band form.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L369]
created: 2026-07-31T23:24:34Z
updated: 2026-08-04T23:14:27Z
---

# g0_cycles/L620_corner_crossing_survival_density

[[g0_cycles/_index|..]]

[[g0_cycles/L620_corner_crossing_survival_density/_proof|_proof]]: Proofs of L620's four parts -- the telescoping beta identity, the
closed-form depth-nu certificate, the exact 2-adic phase law, and the
certified depth-nu Haar firing mass with the band population law and
census growth constant -- plus Lemma E, the monotone bucketing that yields
rigorous lower bounds on sigma_nu at depths the exact sums do not
reach. Candidate proofs awaiting adversarial audit; tier 0.

[[g0_cycles/L620_corner_crossing_survival_density/evidence/_index|evidence/]]: L620's engines (stdlib, exact integers/Fraction): main.py -- part (A)
exhaustively on 19,530 crossing profiles, part (B)'s identity and kill
threshold at 37 real (cell, band, x) instances against brute-force cell
arithmetic, the partial sums shat_1/shat_2 (certified-bracket data for
sigma_1/sigma_2) checked against the door's recorded constants and the dmax(g)
divergence at g = 11, the band population law against L369's certified
r = 20 count (6.4e-13 relative) and the growth constant against the
certified census ladder; expected terminal line ALL CHECKS PASSED.
sigma3_exact.py -- an independent implementation (no shared code):
the shat_1/shat_2 partial sums recomputed by its own accumulation
(printed rationals must agree with main.py's), sigma_3 bracketed
one-sidedly with exact tail allowance 5/2^51 (displayed width 3e-15)
by the direct six-fold sum with exact dyadic accumulators,
Lemma E's depth-3 DP bound validated (deficit 5.141e-6 > 0), the
depth-3 pricing rows, two planted controls, and a --mutate mode that
must exit 1; expected terminal line RESULT: ALL CHECKS PASSED (~2 min).
bracket_check.py -- the certified-bracket enumeration: shat_1/shat_2
re-derived from part (C)'s law by direct enumeration, the surviving
cylinders (91,1) and (91,1,1,1) with masses 2^-93/2^-95, the exact
tails 2^-91/2^-140, finer truncations landing inside the brackets, the
depth-3 tail identity, and the display-law checks; two planted
controls must exit 1; expected terminal RESULT: PASS (20/20 checks).

[[g0_cycles/L620_corner_crossing_survival_density/verification_record|verification_record]]: Non-author adversarial disposition for L620 — refuted-as-stated on the
narrow universal bounded-depth survival clause with the stated core
surviving by name, the owner-executed whole-statement repair at the
pinned commit, and the outstanding root countersign receipt for the
repaired statement. No tier is asserted; L620 remains tier 0.

***

**Tier 0, author-recorded — no tier is asserted. The page has had one
non-author adversarial pass (verify pool 10, lot 4: refuted-as-stated on
three grounds, surviving fragments by name — see Standing); the
statement above is the author-executed repair, which has itself had no
non-author audit.**

**Significance.** L369 clears the bottom `2^58` of the corner cell's
habitable window by censusing first-order candidates and killing each with a
per-candidate certificate; its
[[g0_cycles/L369_corner_slice_2e58/doors/full_window/_index|full_window]]
door records a `10^11` scale gap to the whole window and two escape routes,
of which route (i) — the class-tree DP over letter cylinders — is recorded as
having "behavior at heights far above `2^58` … unmeasured". This claim
supplies the law that governs that behavior. Part (B) replaces per-row
threshold tables with one closed-form criterion; part (C) identifies the
exact phase law; part (D) turns them into the certified depth-`nu` Haar
firing mass (with the alpha-test pass mass `1 - sigma_nu` as its upper
bound) and the exact census growth exponent. Two of the door's recorded constants
fall out as consequences rather than measurements: the first-jump survival
fraction `4/7 + 2.18e-6` is `sigma_1`, and the recorded "about 46x per 4x
height rung" is the exact constant `3^{log_{3/2} 4} = 42.7847…`, of which
`46` is one ladder step.

**What it prices.** Because the certificate is `alpha_nu > 1` and the phase
law is `r`-independent, the killed density is a constant in `r`: depth buys
density, never a change of growth exponent. The exchange rate is explicit —
a depth-`nu` cut leaves `sigma_nu` of the candidates and must read
`≈ 4.39 nu` bits of phase, so at any resolving modulus the surviving-class
count goes as `2^{(4.39 − c) nu}` with the decay rate `c` in `[0.21, 0.47]`
on every available reading. It grows in all of them. That is the
quantitative form of the door's route (i) question. At depth 3 the exchange
is now exact: the filtered growth coefficient is `46·sigma_3 ≤ 3.0462 > 1`
(with the exact census constant, `42.7847·sigma_3 ≤ 2.8333 > 1`), and the
depth-3 candidate-reduction cap is `1/sigma_3 ≤ 15.11x` against the door's
required `~10^11x` — no crossover. The same constants are the calibration
standard behind the full_window door's fixed-density fence on route (ii):
an aggregate whose survival factor is a constant in `r` (as every bounded
depth-`nu` cut is, by part (D)) never changes the census growth exponent
and is pre-killed as a closer.

**Conventions.** Two floors appear at this cell (the analytic
`T = 1/(e^Lambda − 1)` and the rational `F = T(1 − (2/3)^K)`); as in L369
every statement here uses `F`, and the two differ by relative `(2/3)^K`,
far below every margin in play. `sigma_nu` is a Haar (periodic) density in
the phase; finite-band counts differ from it by endpoint terms bounded by
the number of classes counted.

**How to verify.** Run `evidence/main.py` (~1 s). It re-derives part (A)
exhaustively on 19,530 crossing profiles; checks part (B)'s difference
identity and kill threshold against brute-force cell arithmetic at 37 real
`(cell, band, x)` instances; recomputes the finite partial sums `shat_1`, `shat_2` (certified
brackets for `sigma_1`, `sigma_2` after the geometric tails) and checks
them against the door's recorded `4/7 + 2.18e-6` and against the `dmax(g)` divergence at `g = 11`;
and checks the band population law against L369's certified `r = 20` count
(agreement `6.4e-13` relative) and the growth constant against L369's
certified census ladder. Then run `evidence/sigma3_exact.py` (~2 min): an
independent implementation (no shared code with `main.py`) that recomputes
`sigma_1`, `sigma_2` by its own accumulation — the printed `sigma_k = p/q`
rationals must agree between the two engines — and computes the `sigma_3`
bracket by the direct six-fold sum with exact dyadic accumulators and
one-sided truncation, validates Lemma E's depth-3 DP lower bound against
the exact value (deficit `5.141e-6`, the DP's grid loss, positive as it
must be), prints the depth-3 pricing rows, and carries two planted
controls plus a `--mutate` mode (every admissibility shift deepened one
bit) that must exit 1. Then run `evidence/bracket_check.py` (~30 s):
the certified-bracket enumeration — `shat_1`/`shat_2` re-derived from
part (C)'s law by direct enumeration, the surviving cylinders `(91,1)`
and `(91,1,1,1)` exhibited with masses `2^{-93}`/`2^{-95}`, the exact
tails `2^{-91}`/`2^{-140}`, finer truncations landing inside the
brackets, the depth-three tail identity `2^{-51}+2^{-50}+2^{-50} =
5/2^51`, and the display-law checks; two planted controls
(`--control skip-survivor`, `--control unsafe-width`) must exit 1.
Expected terminal line `RESULT: PASS (20/20 checks)`.

**Standing.** Tier 0, author-recorded. The pooled verification (verify
pool 10, lot 4) returned REFUTED-AS-STATED on three exact grounds — the
universal bounded-depth corner threshold corollary fails on a
positive-mass depth-one Haar cylinder (`r = 2`, `E = K − 3`,
`alpha_1 ∈ (1,2)` with `P_1 − Nq^2 < 0`; part (D)'s old "exact density"
consumed the false corollary), the old `sigma_1`/`sigma_2` "exact
rationals" were `g ≤ 90`-capped partial sums (the surviving cylinder
`(91,1)` adds `≥ 2^{-93}`), and the old depth-3 width annotation
`2.2e-15` was unsafe (exact allowance `5/2^51 = 2.2204…e-15`) — with the
telescope (A), the displacement identity and conditional certificate of
(B), the fresh-unit phase law (C), the decimals at shown precision, the
outer `sigma_3` interval with the depth-3 kill lower bound, and the
band-population and census-growth laws all surviving by name. The
statement above is the repaired form executing that verdict (threshold
event retained in (D), certified brackets, safe width); the repair is
author-executed and the row remains tier 0. Parts (A)–(D) as repaired
are proved at candidate rung; the asymptotic decay rate `0.2113` bits
per crossing and the `4.39` bits per crossing description cost are
**not** part of the statement — they are Monte-Carlo measurements
recorded on the door, not claims here. `sigma_3` is asserted as the
stated one-sided bracket (exact tail allowance `5/2^51`, displayed
width `3e-15`), computed by the direct six-fold sum and cross-validated
three ways: against the same engine's same-caps `sigma_2` by-product, against
strict monotonicity `sigma_3 < sigma_2 < sigma_1`, and against Lemma E's
rigorous depth-3 DP lower bound `0.066215276111` (exact minus DP
`= 5.141e-6 > 0`). The `sigma_nu` values for `nu >= 4` are not asserted
exactly: rigorous lower bounds for `nu = 4..20` exist by Lemma E (the
monotone fixed-point bucketing; `sigma_4 >= 0.033544504`,
`sigma_20 >= 9.028e-5`) and are what the door's pricing rests on; they are
bounds, not values, and the statement above does not assert them.

## Roadmap

- [x] Parts (A)–(D) proved; `sigma_1`, `sigma_2` certified as brackets;
  band population law and census growth exponent exact.
- [x] Rigorous lower bounds on `sigma_nu` for `nu = 3..20` by the monotone
  fixed-point bucketing of Lemma E (`sigma_3 >= 0.066215276`,
  `sigma_4 >= 0.033544504`, `sigma_20 >= 9.028e-5`).
- [x] `sigma_3` bracketed one-sidedly with exact tail allowance `5/2^51`
  (displayed width `3e-15`) by the direct six-fold sum
  (`evidence/sigma3_exact.py`), Lemma E's depth-3 bound validated against
  it, depth-3 pricing rows recorded.
- [x] Non-author audit executed (verify pool 10, lot 4:
  REFUTED-AS-STATED on the three grounds named in Standing; surviving
  fragments by name) and the statement repaired at the owner's pen —
  threshold event retained in (D), `sigma_1`/`sigma_2` re-presented as
  certified brackets with lawful truncated displays, width annotation
  replaced by the exact `5/2^51` allowance; `evidence/bracket_check.py`
  added as the brackets' real-enumeration leg.
- [ ] A finite-band certified firing mass `1 - tau_nu` at the corner
  (endpoint-error bookkeeping per the corrected (D)) — named future
  work; nothing computes `1 - tau_nu` today and no consumer currently
  needs it.
- [ ] `sigma_4` and beyond as certified brackets — the eight-fold sum is
  ~20G iterations at comparable caps; a remainder, not a debt: Lemma E's
  DP bound stands as the depth-4 statement.
- [ ] Prove the exponential decay rate rigorously (the variational bound
  `rho = 0.863744` is a heuristic large-deviation computation here, matched
  by Monte Carlo but not proved).
- [ ] Re-entry into the verify pool at the repaired statement (the
  pool-11 wave or later), for the repaired form's own adversarial pass.

**Next:**

1. A rigorous proof of the exponential decay rate. The three readings
   currently disagree in value while agreeing in consequence: the
   variational bound gives `0.2113` bits per crossing (heuristic), Monte
   Carlo `0.3362` (measured), the bucketed DP `0.4724` (rigorous but
   depressed by grid loss). All lie far below the `4.39` bits per crossing
   description cost, so the door's pricing holds in every reading; a proof
   would upgrade it from measurement to theorem.
2. `sigma_4` exact by the eight-fold sum, if a consumer ever needs the
   depth-4 constant at more than Lemma E's precision.
