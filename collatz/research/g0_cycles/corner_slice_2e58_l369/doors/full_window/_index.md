---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window
desc: |
  Open full-window program: 563389222690813436909 first-order
  candidates up to the conditional closing endpoint, whose height above
  the cell floor lies between 2^72 and 2^73. L718 counts exact depth-two
  certificate firing in one finite band; L719 supplies a bounded-start
  threshold. Complete coverage, the residual, and a justified cost at
  full-window scale remain open.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-09-12T00:50:34Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window

[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/_index|leads/]]: Leads of the full_window door: bounded, explicitly finite attacks on
single corner bands that test the door's band-kill laws against exact
integer counts rather than Haar densities.

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/two_crossing_band_kill|two_crossing_band_kill]]: Lead (worked instance, tier 0): explicit forty-cylinder family in
every corner-cell band, excluded whole by one closed-form
exact-integer certificate consuming the second crossing, zero members
scanned. Demonstrated at r = 20 (heights inside (2^60, 2^62) above
the cell floor): forty periodic classes kill
171,492,287,507 / 537,027,836,109 first-order candidates, periodic
density 327/1024. L718's complete finite depth-two event shows this
family is 37.89% of all firing candidates and 77.09% of the additional
candidates caught beyond depth one.

***

**Status: open.**

**The prize.** Under the window and closing hypotheses of
[[theory/g0_cycles/L230_w92_closing_price/_index|L230]], including its
C2/C7/C8 and L183 premises, excluding every possible cycle minimum through
`X* = 17233559145553948757361` would close the remaining m = 92 corner
window. The height `X* - F` lies strictly between `2^72` and `2^73`.
The slice exclusions attack that window from below. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|composition and
endpoint calculation]] states the closing implications and their scope.

**The scale gap.** The first-order band population is
N_r = F/(2 * 3^(r+1)) + O(1), since b_r - b_(r+1) = F q^r (1-q) +
O(1); at r = 20 the law agrees with the certified count
537,027,836,109 to 6.4 * 10^-13 relative. Consequently the census
to height H above the floor grows as H^(log_(3/2) 3) = H^2.7095...,
with exact per-4x-rung constant 3^(log_(3/2) 4) = 4^(log_(3/2) 3)
= 42.7847... (L620); the certified ladder's own per-4x ratios
(45.04, 39.82, 45.98, 42.29) oscillate around it, so the "about
46x" reading is one ladder step rather than the constant. The exact
first-order census through X* is `563389222690813436909`, between
`5*10^11` and `6*10^11` times L369's `1042488102` candidates. This is
a population ratio. It does not measure runtime or the cost of a class
certificate, which depends on the retained construction and checks.

**The flicker structure of the residual.** The first-order
candidates carry exact structural laws — consequences of the
crossing-time identity
([[theory/g0_cycles/L369_corner_slice_2e58/_proof|_proof]]) and short
congruence arithmetic — that any band-killing amplification must
consume, together with the refutation records of their tempting
sharper forms:

- *Flicker roots.* A single-'2' letter (the flicker step) fires at
  an odd y exactly when v_2(3y + 1) = 2, i.e. exactly when
  y == 1 mod 8 — one line of congruence arithmetic.
- *First-jump law.* For a band-r candidate (x == -1 mod 2^{r+1},
  eta < (2/3)^r) whose first crossing sits at s_1 = r + 1 + g
  (delay g >= 0), positivity of the crossing-time expansion forces
  2^{delta_1} - 1 < (3/2)^{g+1} on the first jump
  delta_1 = v_2(3^{s_1} u - 1), u = (x+1)/2^{s_1}. So delta_1 = 1
  is forced exactly for g <= 1: at g = 2 the bound (3/2)^3 = 3.375
  already admits delta_1 = 2, and explicit census candidates
  realize it — the sharper "forced for g <= 2" reading is false.
- *Cadence.* The only true cadence is the per-level envelope
  s_t >= log_{3/2}(2^{t-1}/eta), from the level-t crossing
  condition 2^{t-1} (2/3)^{s_t} <= eta; the sharper reading that
  consecutive crossings sit at least log_{3/2} 2 apart is false —
  zero gaps dominate the residual.
- *Kill fraction.* With dmax(g) = floor(log2(1 + (3/2)^{g+1})) the
  admissible first-jump count at delay g, the apparent pattern
  dmax(g) = floor(g/2) + 1 first fails at g = 11 (dmax = 7);
  consequently the geometric-limit fraction of first-order
  candidates surviving the first-jump law is 4/7 + 2.18 * 10^-6,
  not 4/7 — the "= 4/7 exactly" reading is refuted at the sixth
  digit.
- *Haar probabilities and finite firing.* L620 brackets the infinite
  Haar alpha-test survival probabilities: sigma_1 = 0.571430752324108...
  and sigma_2 = 0.157216648326405... at the displayed truncated precision,
  with sigma_3 in [0.066220417180682, 0.066220417180685]. The certificate
  also needs H_nu; its Haar firing mass is `1 - tau_nu`, bounded above
  by `1 - sigma_nu`. These probabilities are not finite-band counts.
  [[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718 counts
  the exact depth-two event at r = 20]]: `452598119648` of
  `537027836109` candidates fire, leaving `84429716461` outside that
  event. It proves H_2 for every integer candidate in that band and
  retains endpoint counts for a complete finite cylinder decomposition.
  The forty-cylinder worked family excludes `171492287507`, about
  37.89% of that full firing count and 77.09% of the additional
  `222444503947` candidates caught beyond depth one.
- *Threshold scope.* [[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719
  proves H_nu from a crossing-position bound]] for positive odd starts
  below `2^75`: `6 j_nu + 150 <= K - r` suffices. Its depth-85 corollary
  is uniform over the stated bands. A cylinder fixing the entire
  crossing profile gives a further conditional position bound. Neither
  result removes H_nu on unrestricted Haar profiles or proves that a
  proposed family covers every candidate.
- *Census precision.* The exact integer endpoint X* gives the full
  first-order count above; all its digits are meaningful. A count using
  a truncated closing-price ratio instead certifies only that specified
  truncated interval. The endpoint convention must accompany a count.

**Escape routes.** Route (i) uses a class-tree DP: certificate
inequalities over letter cylinders can exclude whole classes through
an exact budget-cut/dip-cut/per-integer accounting partition. This shifts
work from candidate count toward the size of a checked class construction.
L718 supplies one finite-band example, not a complete full-window algorithm.

The available measurements motivate a scale concern. Exact-arithmetic
Monte Carlo with N = 4 * 10^6, anchored on L620's certified low-depth
brackets, measured about `4.39 nu` bits of phase description. Readings
of sigma_nu decay gave `0.2113` bits per crossing from a heuristic
large-deviation calculation, `0.3362` over nu = 17..20 in Monte Carlo,
and `0.4724` from a grid-depressed monotone-bucketing lower bound (the
bucketed DP of L620's Lemma E), a reading reported by the author with
no retained derivation. Combining those readings with one common
resolving modulus suggests class counts behaving like `2^((4.39-c) nu)`.
This is a model of the measured construction, not a uniform modulus
bound or a lower bound on every possible algorithm.

For r = 20, that model puts an enumeration crossover near nu = 9.6
and extrapolates depth near 147 and a modulus near `2^644` to reach
sigma below `1/537027836109`, about `1.86e-12`. L620's Lemma E figures
sigma_10 >= 2.481e-3 and sigma_20 >= 9.028e-5, reported by the author
with no retained derivation and outside L620's statement, would bound
the corresponding Haar alpha-test reductions by about 403 and 11077;
transferring such bounds to a finite band requires endpoint and
omitted-cylinder control.
Even a finite expected count below one does not certify an empty residual.
A class with modulus greater than the interval width may contain one
integer, and average description length does not bound every class.
L719 shows that a full-profile cylinder with ell <= 644 at r = 20
would satisfy the threshold. Constructing a covering family with that
uniform bound, counting its finite occupants, and treating its residual
remain separate obligations. Multiplying a smooth census law by an
assumed positive constant survival fraction preserves its exponent;
that observation alone does not establish the survival fraction or
runtime of a finite computation.

Route (ii) seeks a mechanism excluding entire bands without per-candidate
scans, consuming the closure congruence x Delta = S(w) beyond its first
crossing. Route (ii)'s crossing-language sector is now
narrowed by theorem at the corner's own constants (the
corner_window door's
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/moving_cofactor_saturation_wall|moving_cofactor_saturation_wall]]
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision|universal_crossing_collision]]
pages, tier 0): the moving first-crossing cofactor — the one
candidate modulus the carry-collapse fence does not pre-kill — is
formally saturated on every deep first-crossing stratum, every
finite same-tail collection below the saturation bar is walled
with it, and the whole rotated vector of moving-cofactor
congruences collapses to the single divisibility lcm_nu c_nu | D
of one scalar defect, so no method in this family yields independent
fibers. The surviving crossing-language obligation is the moving-conductor
decay program, now stated, with what would close it, on its own page
([[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]],
open): the completion-side multiplicity clause it used to carry is
false as posed (an occupied fiber forces C >= L/M, and the repair
by an order hypothesis fails on an explicit injective family), the
~1.5-1.9 bits-per-crossing margin was an instrument artifact (the
constant was measured as max over mean-on-support, which equals the
demanded max*L/M only on saturation), and above the exact threshold
r_2 = ceil((2A-K)/8) = 55775811604430667560 the completion count is
a 0/1 indicator: the whole obligation is one interval-avoidance
count for the moving-modulus tail target
t_x(r) = 2^(A-n_r) x - 3^(k_r) x_(n_r) mod L'_r(x), with the
start-side moment as its main term — and one empty band at r_2
kills every corner cycle with lambda < K/r_2 = 3.686763... A successor instrument must consume global closure or
minimum order through that lcm's growth, or in some genuinely
different way; for this sector the gap is no longer only scale.

**What would close route (i) — the census program.** Route (i) is
the mechanism of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|the
return_time_census_path map]]; it passes this door only through two
separate steps, as follows:

1. **Word-faithfulness (gap r1; the soundness step).** A claim
   proving the following. Put X_w = 8320000000000000000000 and
   J = 137528045312. For every odd x in the explicit corner window
   11235001691093021257303 <= x <= 17233559145553948757361 and every
   1 <= j < J, word ascent implies x_j > x unconditionally from
   rho_j > 0; if x_i > X_w for every 0 <= i < j, then integer
   descent at j equals word descent at j. Consequently the first
   integer-descent index equals the first word-descent index
   whenever either is below J, and for a hypothesized cycle minimum
   the above-floor frame holds at every proper prefix. At every such
   word-descent index, the claim carries runnable exact-arithmetic
   evidence for the certified NORMALIZED threshold envelope
   (mu_j/x) rho_j/(2^{c_j}-3^j) <= Theta* < 8.3185621513e21 < X_w,
   mu_j = min_{0<=i<j} x_i, through the strict horizon. An exactly
   scoped sub-horizon or sub-window version of this framed
   statement, or of the unframed statement, counts as a partial
   result only when the obstruction to the rest is named. Such a
   claim is author-recorded until independently verified.
2. **The class-level computation (gap r2; the scale step).** It
   counts only against a validated port: first an
   interval-restricted run on a 2^30 sub-band of the window with
   exact soundness data reproduced (maximum descent threshold,
   budget ceiling bracket), then the full-window cost measured
   from the port before any run at scale.

**What would close route (ii) — the band-kill program.** Route (ii)
passes this door only as: (1) a claim proving, unconditionally at the
corner cell, a band-kill theorem — an explicitly characterized
family of congruence-size bands, each excluded whole by a
closed-form exact-integer certificate consuming the closure
congruence x·Δ = S(w) beyond its first crossing, evaluated on band
data alone with no per-candidate scan — with runnable
exact-arithmetic evidence at demonstration rungs and the excluded
first-order-census fraction stated exactly against this door's
recorded growth law; an exactly scoped sub-family version counts
as a partial result only when the obstruction to the rest is named.
And (2) the program's cost curve stated with it: the certified
per-rung cost of the surviving residual after band kills, with the
crossover height (if any) where the residual re-enters enumeration
scale. Such claims are author-recorded until independently
verified. A negative result passes only as the route (ii) wall:
a proved obstruction with witness bands, closing the route and
leaving route (i) as the door's only route.
