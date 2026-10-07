---
name: theory/g0_cycles/L620_corner_crossing_survival_density
desc: |
  L620 (corner-cell crossing-survival density, tier 0,
  author-recorded): at the m = 92 corner cell a depth-nu crossing
  certificate excludes first-order band candidates with Haar firing
  mass exactly 1 - tau_nu, bounded by 1 - sigma_nu; sigma_1, sigma_2
  carry certified brackets and sigma_3 a one-sided bracket with exact
  tail allowance; the band population law gives census growth
  H^(log_(3/2) 3) with an exact per-4x-rung constant. The decay rate
  of sigma_nu is measured, not claimed here.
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
updated: 2026-10-07T21:08:54Z
---

# theory/g0_cycles/L620_corner_crossing_survival_density

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L620_corner_crossing_survival_density/_proof|_proof]]: Proofs of L620's four parts -- the telescoping beta identity, the
closed-form depth-nu certificate, the exact 2-adic phase law, and the
certified depth-nu Haar firing mass with the band population law and
census growth constant -- plus Lemma E, the monotone bucketing whose
rounded grid computation lower-bounds sigma_nu; its reported depth 3-20
values are author-recorded, with no retained derivation. Candidate
proofs awaiting a graded adversarial audit; tier 0.

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/_index|evidence/]]: L620's stdlib exact-arithmetic engines. main.py checks part (A)
exhaustively, part (B) on real cell instances, the shat_1/shat_2
partial sums, and the population law and growth constant against
the band-20 count and L369's certified ladder. sigma3_exact.py
re-derives the partial sums, brackets sigma_3 one-sidedly, and
checks Lemma E's reported depth-3 figure against that bracket, plus
planted controls. bracket_check.py re-derives the certified brackets
from part (C)'s law by direct enumeration.

[[theory/g0_cycles/L620_corner_crossing_survival_density/verification_record|verification_record]]: Non-author adversarial disposition for L620 — refuted-as-stated on
three grounds (the universal bounded-depth threshold corollary, the
capped sigma_1/sigma_2 rationals, the unsafe depth-3 width) with the
stated core surviving by name, the owner-executed whole-statement
repair filed on 2026-08-01, and the two examiner reports that read
the repaired statement: a focused assessment of part (B) and a whole-statement
examination with mixed scope findings and no accepted grade. No tier
is asserted; L620 remains tier 0.

***

**Tier 0, author-recorded — no tier is asserted. The page has had one
non-author adversarial pass (the batch fresh-context verification at the
frozen subject of 2026-07-31: refuted-as-stated on three grounds,
surviving fragments by name — see Standing); the statement above is the
author-executed repair, which two later examiner reports have read
without an accepted grade — see Examiner records.**

**Examiner records.** Two retained reports read the repaired statement;
neither is a grade, and neither moves the row from tier 0. The
[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/conditional_certificate/_index|focused
L620(B) assessment]] as of 2026-09-12T01:20:11Z reports refutation-failed
for (B) under the stated L2 and L369 assumptions; it does not examine
(A), (C), (D), the Haar law or the consumers, and its editorial note
discloses a status-only instruction departure that returned an empty
table and exposed no message content. The
[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/_index|whole-statement
examination]] as of 2026-09-12T05:41:45Z reports refutation-failed for
the frontmatter clauses (A)–(D), refuted-as-stated for the proof page's
universal Scope gloss (a 2-adic phase whose alpha never exceeds `16/33`),
and unverified for Lemma E's DP provenance. Both are examiner reports
with mixed scope findings; a whole-row standing decision still needs
their scopes reconciled with the card.

**Significance.** [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]] clears
the bottom `2^58` of the corner cell's
habitable window by censusing first-order candidates and killing each with a
per-candidate certificate; its
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|full_window]]
door records a population ratio between `5*10^11` and `6*10^11` from
L369's census to the full window's first-order census, and two escape
routes, of which route (i) — the class-tree DP over letter cylinders —
has its scale discussed through measurements, not a proved bound. This
claim supplies the Haar-law constants and the census growth law that
discussion uses. Part (B) replaces per-row
threshold tables with one closed-form criterion; part (C) identifies the
exact phase law; part (D) turns them into the certified depth-`nu` Haar
firing mass (with the alpha-test pass mass `1 - sigma_nu` as its upper
bound) and the exact census growth exponent. Two of the door's recorded
constants fall out as consequences rather than measurements: the
first-jump survival fraction `4/7 + 2.18e-6` is `sigma_1`, and the
per-4x-rung reading "about 46x" is the exact constant
`3^{log_{3/2} 4} = 42.7847…`, of which `46` is one ladder step.

**What it quantifies.** The phase law makes the Haar alpha-test survival
probability sigma_nu independent of r. Certificate firing also needs H_nu,
which depends on K-r: its Haar mass is `1-tau_nu`, not `1-sigma_nu`.
Neither quantity is an exact finite-band proportion without a proved
cylinder decomposition and endpoint control.

The measured `≈4.39 nu` bits of phase description and the decay readings
`c` in `[0.21, 0.47]` motivate the full_window door's scale concern. They
do not give a uniform resolving modulus, a bound on every class-tree
algorithm, or a finite candidate-reduction cap. The certified sigma_3
bracket does bound the *Haar alpha-test* reduction by `1/sigma_3 < 15.11`.
Its product with either 46 or the smooth census-growth constant is greater
than one; applying either product to a finite residual is an additional
claim, not part (D). Likewise multiplying a census law by a positive
constant survival factor preserves its exponent, but part (D) does not
establish that factor for each finite band.

[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718 supplies
one exact finite instance]] at r = 20: all candidate profiles satisfy H_2,
and `452598119648` of `537027836109` candidates fire. Its nonempty
complement and its endpoint correction remain explicit.
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719
supplies a bounded-start position criterion for H_nu]], with a uniform
depth-85 corollary and a separately conditional full-profile-cylinder
bound.
[[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|L720
supplies the depth-three count in the same band]]: `501465628781`
candidates fire and `35562207328` lie outside the event, with zero
unclassified remainder.
[[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|L723
supplies a conditional exponential upper bound on alpha-test survival]]
under (C)'s law, `sigma_nu <= min(1, (79/50)(43213/50000)^(nu-1))`; the
exact exponent is still open. All four results are author-recorded; none
audits L620's repaired whole statement or closes the full window.

**Conventions.** Two floors appear at this cell (the analytic
`T = 1/(e^Lambda − 1)` and the rational `F = T(1 − (2/3)^K)`); as in L369
every statement here uses `F`, and the two differ by relative `(2/3)^K`,
far below every margin in play. `sigma_nu` is an infinite Haar probability
in the phase. For a specified finite disjoint family of residue cylinders,
the exact interval count differs from its periodic-density prediction by
less than the number of cylinders. An omitted infinite family requires
its own finite-occupancy bound; small Haar mass alone supplies none.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
cycle equation the statement consumes]], the statement being unconditional
at the cell and m-free.

**How to verify.** Run `evidence/main.py` (~1 s). It re-derives part (A)
exhaustively on 19,530 crossing profiles; checks part (B)'s difference
identity and kill threshold against brute-force cell arithmetic at 37 real
`(cell, band, x)` instances; recomputes the finite partial sums `shat_1`, `shat_2` (certified
brackets for `sigma_1`, `sigma_2` after the geometric tails) and checks
them against the door's recorded `4/7 + 2.18e-6` and against the `dmax(g)` divergence at `g = 11`;
and checks the band population law against the band-20 first-order count
`537027836109` — the count L720's proof computes as `v_max − v_min + 1`
from the band edges and L718 states as well; the frozen L369 card and
proof carry no band-20 count, and the whole-statement examination's
finding F8 recovers the value from `floor(F)` alone — with agreement
`6.4e-13` relative, and the growth constant against L369's certified
census ladder. Then run `evidence/sigma3_exact.py` (a few seconds; the
whole-statement examination's finding F6 measured 6.6 s): an
independent implementation (no shared code with `main.py`) that recomputes
`shat_1`, `shat_2` by its own accumulation — the printed `shat_k = p/q`
rationals must agree between the two engines — and computes the `sigma_3`
bracket by the direct six-fold sum with exact dyadic accumulators and
one-sided truncation, checks Lemma E's reported depth-3 figure against
the computed upper bound (the lower endpoint exceeds the figure by about
`5.141e-6`), prints scoped Haar-law comparisons, and carries two planted
controls plus a `--mutate` mode (every admissibility shift deepened one
bit) that must exit 1. Then run `evidence/bracket_check.py` (a few
seconds; 4.0 s in the same finding): the certified-bracket enumeration —
`shat_1`/`shat_2` re-derived from part (C)'s law by direct enumeration,
the surviving cylinders `(91,1)` and `(91,1,1,1)` exhibited with masses
`2^{-93}`/`2^{-95}`, the exact tails `2^{-91}`/`2^{-140}`, finer
truncations landing inside the brackets, the depth-three tail identity
`2^{-51}+2^{-50}+2^{-50} = 5/2^51`, and the display-law checks; two
planted controls (`--control skip-survivor`, `--control unsafe-width`)
must exit 1. Expected terminal line `RESULT: PASS (20/20 checks)`.

**Standing.** Tier 0, author-recorded. The
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report|batch fresh-context verification]]
(its report of record with the L620 keeper leg; frozen subject as of
2026-07-31) returned REFUTED-AS-STATED on three exact grounds — the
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
author-executed and the row remains tier 0. The focused L620(B)
assessment as of 2026-09-12T01:20:11Z was commissioned from the whole
claim folder, so its reviewer (a fresh-context session, Claude Fable
5.1) received this Standing paragraph, the Roadmap and
`verification_record.md` with their account of the batch verification and
of (B) surviving by name; a separately spawned fresh-context grader
(Claude Fable 5.1) weighed that exposure on 2026-09-18 and ruled it
IMMATERIAL — every attack, witness and finding traces to the frozen
statement, proof, author code and the reviewer's own derivations — and
the record stays what it was, a no-tier focused assessment on which no
standing rests. Parts (A)–(D) as repaired are
proved at candidate rung; the asymptotic decay rate `0.2113` bits per
crossing and the `4.39` bits per crossing description cost are **not**
part of the statement — the first is a heuristic large-deviation reading
and the second a Monte-Carlo measurement, both recorded on the door, not
claims here. `sigma_3` is asserted as the stated one-sided
bracket (exact tail allowance `5/2^51`, displayed width `3e-15`),
computed by the direct six-fold sum and cross-validated three ways:
against the same engine's same-caps `sigma_2` by-product, against strict
monotonicity `sigma_3 < sigma_2 < sigma_1`, and against the depth-3
figure `0.066215276111` that Lemma E's bucketing reported (exact minus
figure `= 5.141e-6 > 0`). That comparison corroborates the inequality
`sigma_3 >= 0.066215276111`; it does not reproduce the DP that produced
the figure. The `sigma_nu` values for `nu >= 4` are not asserted
exactly: the Lemma E figures for `nu = 4..20` (`sigma_4 >= 0.033544504`,
`sigma_20 >= 9.028e-5`) are author-recorded numerical claims whose DP
derivation is not retained — no program in the evidence computes them,
and the whole-statement examination left their provenance unverified.
The door's Haar-law comparisons that cite them inherit that standing;
finite counts still require cylinder and endpoint accounting. They are
reported bounds, not values, and the statement above does not assert them.

Two later edits touched text the examiner records read. On 2026-09-17 the
proof's Lemma E was retitled from "the rigorous lower bounds" to "the
lower-bound scheme" and its depth 3-20 figures re-described as
author-recorded with no retained derivation, the proof's Scope gained
L723's conditional decay bound and L724's phase obstruction, and the
evidence's band-20 count was re-attributed from L369's certified count to
the count L720's proof computes (the frozen L369 card carries none), in
`main.py`'s comments and the How to verify paragraph, with the value
`537027836109` and every check unchanged (finding F8 of the
whole-statement examination). The examinations of 2026-09-12 read the
earlier text; neither is re-adjudicated by these edits, and the read-set
ruling of 2026-09-18 rules only on the focused assessment's read set. The
row stays at tier 0. On 2026-10-07 the Significance paragraph's account
of the full_window door and the read-set ruling's date were corrected to
match those pages. On 2026-10-07 the proof's Lemma B was corrected from
leaving `j_ν < K` unstated to stating that the threshold `H_ν` gives it,
so that `P_ν` is a partial sum of L369's crossing-time expansion (the
whole-statement examination's finding F4, its section (c) W1).

## Roadmap

- [x] Parts (A)–(D) proved; `sigma_1`, `sigma_2` certified as brackets;
  band population law and census growth exponent exact.
- [ ] Recover or reproduce Lemma E's monotone fixed-point bucketing and
  retain it as evidence. Its reported figures (`sigma_3 >= 0.066215276`,
  `sigma_4 >= 0.033544504`, `sigma_20 >= 9.028e-5`) are author-recorded
  with no retained derivation; only the depth-3 inequality is corroborated,
  by the exact six-fold sum.
- [x] `sigma_3` bracketed one-sidedly with exact tail allowance `5/2^51`
  (displayed width `3e-15`) by the direct six-fold sum
  (`evidence/sigma3_exact.py`), Lemma E's depth-3 bound cross-checked against
  it, depth-3 Haar-law comparisons recorded.
- [x] Non-author audit executed (the batch fresh-context verification at
  the frozen subject of 2026-07-31: REFUTED-AS-STATED on the three grounds
  named in Standing; surviving fragments by name) and the statement
  repaired at the owner's pen — threshold event retained in (D),
  `sigma_1`/`sigma_2` re-presented as certified brackets with lawful
  truncated displays, width annotation replaced by the exact `5/2^51`
  allowance; `evidence/bracket_check.py` added as the brackets'
  real-enumeration leg.
- [x] One finite-band certificate count at r = 20 and depth two,
  with uniform H_2 and exact endpoints, is retained in L718 at tier 0.
  This is a finite integer count, distinct from the Haar mass `1-tau_2`.
- [ ] A finite cylinder decomposition and residual treatment for any
  broader band or depth where a finite exclusion is claimed. L718 leaves
  `84429716461` candidates outside its depth-two event; it does not clear
  that band. L719's bounded-start threshold does not provide the missing
  decomposition or residual exclusion.
- [ ] `sigma_4` and beyond as certified brackets — the eight-fold sum is
  ~20G iterations at comparable caps; a remainder, not a debt, since no
  consumer needs the depth-4 constant: the only depth-4 figure is Lemma E's
  author-recorded DP bound, whose derivation is not retained.
- [ ] Determine the exact exponential decay rate. L723 proves, under (C)'s
  law, the conditional upper bound
  `sigma_nu <= min(1, (79/50)(43213/50000)^(nu-1))`, so exponential decay
  is no longer open under that law; the exponent still is (the variational
  reading `rho = 0.863744` is a heuristic large-deviation computation here,
  matched by Monte Carlo but not proved).
- [ ] A whole-row standing decision on the repaired statement. The earlier
  verdict does not cover it; the two later examiner reports (the focused
  L620(B) assessment as of 2026-09-12T01:20:11Z, the whole-statement
  examination as of 2026-09-12T05:41:45Z) return mixed scope findings —
  refutation-failed for (A)–(D) and for (B) under the stated assumptions,
  refuted-as-stated for the proof page's universal Scope gloss, unverified
  for Lemma E's DP provenance — and no accepted grade. Reconciling those
  scopes with the card is the open step; L620 stays tier 0 until it is
  taken.

**Next:**

1. The exact exponential decay rate, sharpening L723's conditional upper
   bound. The three readings disagree in value while agreeing
   in consequence: the variational bound gives `0.2113` bits per crossing
   (heuristic), Monte Carlo `0.3362` (measured), the bucketed DP `0.4724`
   (an author-recorded reading whose derivation is not retained). All lie
   far below the `4.39` bits per crossing
   measured description cost. Proving a decay rate would settle a Haar-law
   question; finite cost and coverage would still require a specified
   construction, uniform bounds, and endpoint control.
2. `sigma_4` exact by the eight-fold sum, if a consumer ever needs a
   depth-4 constant; Lemma E's reported depth-4 figure has no retained
   derivation.
