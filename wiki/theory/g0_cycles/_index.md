---
name: theory/g0_cycles
desc: |
  The cycle question G0: no nontrivial cycles of the Collatz system.
  The cycle-equation algebra and its counting infrastructure, the
  divisor-lattice and primitive-divisor obstructions, the
  Hercher/SdW ladder machinery, the W92* endgame at m = 92, and the
  exclusion theorems.
tags: []
sources: []
created: 2026-07-23T16:15:44Z
updated: 2026-11-03T17:49:52Z
---

# theory/g0_cycles

[[theory/_index|..]]

[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116_sdw_ceiling_anatomy/]]: L116 (SdW ceiling anatomy): in the Simons-de Weger ceiling family,
delta^m (delta = log_2 3) enters only as the chaining exponent of
the one-step height estimate -- the exponential-in-m character is
real-admissibility of delta-geometric minima towers, the sole
integrality input the run condition 2^(k_i) | z_i + 1. Flat-case
ceiling proved above any published floor: K < m(log_2 R +
14.3 log_2 K + c*), c* < 8.26; the residual gap after any total
tower kill is quantified. Proved; map: T.

[[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117_rotation_identity_catalog/]]: L117 (rotation identity catalog): the exact, word-universal
identity system of a T-cycle traversal -- rotation action mod
D = 2^n - 3^K with one-divisibility propagation, product identity,
polynomial/resultant form, elementary-symmetric linear relation,
and the two-sided margin link |3 Lambda - e_{K-1}/e_K| <=
(e_{K-1}/e_K)^2/6 -- plus the re-aim: the linear-forms input is
already m-independent, and the catalog is profile-blind. Proved;
map: T.

[[theory/g0_cycles/L118_joint_local_blindness/_index|L118_joint_local_blindness/]]: L118 (joint local blindness): the joint local system of a circuit
pattern -- all m run conditions, gap coordinates, interior descent
exactness, trailing run >= e_m, no closure -- is exactly the
parity-word cylinder, one congruence class mod 2^n and nothing
more; every circuit pattern, ascending towers included, is
realized as an integer orbit segment at every scale; spread bounds
fail even m-dependently. The local layers couple only through the
closure divisibility D | rho. Proved; map: T.

[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119_hercher_ladder_stall/]]: L119 (Hercher ladder stall): at the verified floor X_0 = 2^71 - 1
the Hercher Thm-21 + Lemma-22 per-m exclusion ladder stalls at
m = 92 -- fixpoint K >= q_43 = 205632218873398596256 (~2.0563e20)
below the SdW ceiling 1.4784*92*delta^92 (~3.43e20), factor 1.668
short, so m* = 91: the 2^71 floor buys no new per-m exclusion.
Strategy-independent stall certificate; by-product per-m K bounds;
clearing threshold (2^73 - 1, 2^74 - 1]. Proved; map: T.

[[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120_achievable_set_parametrization/]]: L120 (achievable-set parametrization): at a rung (n, k) with
D = 2^n - 3^k > 0, the shape-(n, k) parity words with s[0] = 1 are
exactly the valid displacements of the mechanical base word; rho
is the exact mass-weighted evaluator sum_t M_t 2^{u_t}; every
displacement is reached by block-moves through valid
intermediates; single moves are the prefix-sum shift algebra. The
rung's achievable rho-set is fully parametrized. Proved; map: T
(cycle-equation side).

[[theory/g0_cycles/L125_delta_lattice_hunt/_index|L125_delta_lattice_hunt/]]: L125 (the many-move delta-lattice hunt, honest negative): the rung
arithmetic of the 2^n - 3^k lattice at the three named rungs
(k = 971, 15601, 190537) -- the minimizing exponents n* and the
exact bit-lengths of D(k) -- is proved in-tree by exact big-integer
computation. Open, not proved in this tree (author-recorded): the
hunt verdict -- window optima tracking the information floor
D/3^|T|, no box-shaped rows, no feasible nodes, all 37 windows
reproduced on the recorded rerun -- and the LLL-embedding
diagnosis. The rung-lattice floor D(k) is this row's object, read
sign-blind by the wall's batteries. Map: cycle-equation side.

[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135_difference_lattice_autocorrelation/]]: L135 (difference lattice autocorrelation): the 2-adic difference
lattice of a T-cycle IS the parity-word rotation autocorrelation;
run starts of runs of length >= k all lie in the single class
-1 mod 2^k, giving exact separation bookkeeping (sharp on the -17
cousin cycle) and a second, separation-route derivation of the
m-log window ceiling shape. Proved; map: T.

[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136_q7_ladder_anatomy/]]: L136 (q7 ladder anatomy): exact anatomy of the Q7/Hercher per-m
ladder -- epsilon floor, flip threshold exponential in m,
unconditional per-round cap, monotone weakening of every per-m
input -- plus the R4 no-go in witness form (explicit convergents of
log_2 3 satisfy the entire published input family for EVERY
m >= 92, exceptions empty; escapes exactly floor growth or
word-aware margin), the m = 92 stall postdiction, and the
certified exponential floor-growth law. Proved; map: T.

[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167_marf_no_decrease_certificate/]]: L167 (MARF no-decrease certificate): the MARF potential class
R(x) = alpha*log2 x + sum_j beta_j nu2(u_j(x)) + gamma_{x mod 2^m}
admits NO delta-decrease certificate for the honest 2-branch map
at ANY template (K, m, U), uniformly in the threshold n0; decrease
alone is infeasible (coercivity not needed) and the kill extends
to adaptive window lengths. Killed by the climb-entry jump; exact
Farkas certificates, 32/32 template cells. Proved; map: honest T.

[[theory/g0_cycles/L168_face_b_idempotent_types/_index|L168_face_b_idempotent_types/]]: L168 (Face-B idempotent run-types): window affine data and
level-kappa run-types formalized exactly; idempotency iff
2^{kappa-2} | o and 2^kappa | e; for kappa >= 4 the all-ones
anchor is a fixed nonneg-drift idempotent type realized in
orbit(2^b - 1) at >= b - 2^{kappa-2} + 1 starts (equality
measured at kappa in {6, 8}), so the orbit-uniform strengthening of
restated Face-B is FALSE; the single-orbit form is not refuted
(random orbits null-consistent; twin mirror exact). Proved;
map: honest T.

[[theory/g0_cycles/L179_marf_checker_benchmarks/_index|L179_marf_checker_benchmarks/]]: L179 (MARF checker benchmarks): the exact-arithmetic certificate
checker's five pre-registered verdicts, as certified results.
B1 binary GCD PASSES (K = 1, delta = 1 exact, polynomial slack
certificates). B2 3n-1 global descent REFUSED 148/148 (cycle and
family paths). B3 basin-{1,5,17}: refused with family witnesses
only -- the L167 kill transported. B4 honest-T zoo refused
148/148. B5 kill transport verbatim to truncated accelerated
maps A_J, 40/40 templates. Proved; map: honest T and twin.

[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183_hercher_thm21_repair/]]: L183 (Hercher Thm 21 repair): (A) the printed proof of Hercher's
Theorem 21 uses upper bounds on later window minima where lower
bounds are needed; for its window the bound does not follow from
the cited lemmas (whole-cycle witness). (B) Theorem 21':
cycle-lemma anchored window, width sum_l 3/(2^{v_l}-1), reproducing
Hercher's integer ladder exactly. (C) The printed statement holds:
the author's corrigendum, re-derived. Proved.

[[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184_cycle_subsum_nondegeneracy/]]: L184 (cycle subsum nondegeneracy): every cycle solution of either
twin's (k+2)-term vanishing sum is nondegenerate -- no proper
nonempty subsum vanishes; the minimum proper-subsum modulus equals
min_i T_i >= 2^(k-1), tight at k = 1. Boundary sharp: without
solutionhood, degenerate cycle-shaped configurations exist (minimal
witness k=3, A=5, S={0,2}, n=5), so nondegeneracy is bought by sign
structure, not cycle shape. Proved; map: odd T and twin U.

[[theory/g0_cycles/L187_rung_sum_completeness/_index|L187_rung_sum_completeness/]]: L187 (rung-sum completeness): below the bar eps* = beta_18 +
beta_21 of the log2-3 convergent ladder, every b in [1, q_22) with
margin delta(b) < eps* is exactly c_19 q_19 + c_21 q_21 with the
margin exactly additive, and conversely -- the sub-eps* hit set IS
the 159 admissible pairs. Sharp: q_21 - q_18 attains eps* exactly,
so the bar cannot be raised at all. Proved; margin convention
delta(x) = ceil(x theta) - x theta, theta = log2 3.

[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188_ostrowski_anchor_dichotomy/]]: L188 (Ostrowski anchor dichotomy): every b with above-side margin
delta(b) < 1/2 has an odd Ostrowski anchor -- equivalently
delta > 1/2 for every even-anchored b -- and, sharper, per-anchor
floors F(m) and even-site floors phi(i), each exactly attained by
convergent-difference witnesses, assemble into the sharp support
theorem eps5(mLo, Mc) parametrizing L187 across the certified
ladder. Proved; margin convention delta(x) = ceil(x theta) -
x theta, theta = log2 3.

[[theory/g0_cycles/L1_cycle_bijection/_index|L1_cycle_bijection/]]: L1 (cycle bijection): explicit mutually inverse bijections between
C-cycles (charter map) and T-cycles (shortcut map) on the positive
integers, preserving odd elements exactly; trivial corresponds to
trivial. Cycle exclusion and odd-element-count lower bounds
transfer verbatim between the two conventions, while cycle lengths
do not. Proved; map: C <-> shortcut T.

[[theory/g0_cycles/L227_w92_cor5_population/_index|L227_w92_cor5_population/]]: L227 (Theorem 4', the m = 92 Cor-5 population): under the stated
hypotheses C2 (Barina floor X0 = 2^71 - 1), C7 (printed ceiling),
C8 (ladder stall K >= q'), the Cor-5 wedge slice at m = 92 contains
exactly nine integers K = m q_43 + n q_42; completeness via the
unimodular convergent basis and a certified box scan. Lemma-7-free:
rows 8-9 stay in the population and die under the width test
(L228). Proved; map: shortcut C.

[[theory/g0_cycles/L228_w92_width_kill/_index|L228_w92_width_kill/]]: L228 (Theorem 5', the eight-ninths kill): the Theorem-21' width
test at the Barina floor kills candidates 2-9 of the m = 92 Cor-5
population at certified multiplicative margins 62.5x / 24.1x /
87.8x / 48.0x / 8.2x / 71.9x / 32.15x / 56.06x; candidate 1 =
(q', p') survives at 5.11x headroom (B1-only 4.758x) -- the corner
cell is the unique survivor. Rows 8-9 die here Lemma-7-free.
Proved; map: shortcut C.

[[theory/g0_cycles/L229_w92_window/_index|L229_w92_window/]]: L229 (Theorem 6, W92*): every 92-cycle of the shortcut map has
(K, K+L) = (q', p') and x_min in (3.745000e21, 1.723356e22) -- one
exponent pair, one window. Premise margin 12.15 percent; the
second-window caveat is closed (X*(90) = 1.85169e22 < xbar_max(91)
= 1.93267e22; the Cor-5 cap sits below xbar_max(90)); the window
lower end carries the corrected strict-bound rounding (3.745000e21,
rounded down). Proved; map: shortcut C.

[[theory/g0_cycles/L230_w92_closing_price/_index|L230_w92_closing_price/]]: L230 (Corollary 7, the closing price): raising the verified
no-cycle floor to X* = ceil(1/(Lambda(q') - wsum(q'))) =
17233559145553948757361 = 2^73.8676 (a 7.30x raise over 2^71)
closes m = 92 outright. The ceil-enclosure is exact, the transition
is certified on both sides (floor X* kills, X* - 1 stalls), and the
premise is certified at X* itself; independent implementations
agree on the 23-digit integer. Proved; map: shortcut C.

[[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231_corner_both_signs_duty/]]: L231 (composite C2, both-signs block duty): at the corner cell
(q', p'), any hypothetical cycle word with m >= 2 blocks has block
forms of BOTH signs -- all-upper squeezes every block's odd count to
l_b >= q_43 (best approximation), overflowing the odd budget;
all-lower contradicts Lambda(q') > 0. Unconditional given pinned CF
facts only: no floor, ceiling, ladder, or width input. Proved; map:
shortcut C.

[[theory/g0_cycles/L232_corner_harmonic_mean_pin/_index|L232_corner_harmonic_mean_pin/]]: L232 (composite C3, harmonic-mean pin / forced spread): at the
corner cell (q', p') over the C2 floor, Sum 1/x_i over the odd
elements lies in (3 Lambda(q'), 3 Lambda(q') (1 + 2^-73)), pinning
the harmonic mean to 7.700928e41 = 2^139.14; hence the maximal
element is >= 2^139.14. With L229's window the minimal element sits
below 2^73.87, so any hypothetical 92-cycle at the corner spans at
least 65 bits internally. Proved; map: shortcut C.

[[theory/g0_cycles/L238_wedge_census_pin/_index|L238_wedge_census_pin/]]: L238 (certified wedge census pin): the complete list of exponent
pairs (K, A) available to an m-cycle above the floor X0 = 2^71 - 1
is, for m = 92..105, exactly
7/18/35/60/103/173/282/453/737/1187/1903/3044/4868/7795 cells --
20,665 total, growth -> delta, the m = 92 row exactly seven -- by
certified-complete enumeration (D1/D2-repaired), two
implementations cell-for-cell. Conditional on the wedge's graded
inputs, consumed as printed. Proved; map: shortcut C.

[[theory/g0_cycles/L281_degree2_window_engine/_index|L281_degree2_window_engine/]]: L281 (degree-2 window engine): the exact machinery for degree <= 2
window-response certificates over the 2-branch map -- (T) stepper
closed form x_i = (3^o 2^(G-sh) u + B)/D making endpoint reads
mechanical; (R) per-family bar-beating = two lex disjunctions on the
response polynomial in span{t^2, tS, t, S, 1} over Q[L3]; (G) the
literal alpha >= 1 normalization is gameable via gamma-cross
lineality, repaired by the gauge-fixed mean log-slope; (D2-2) guard
inertness. Proved; map: 2-branch T_c.

[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282_degree2_quadratic_alias_verdict/]]: Lemma D2-1 decided: on the T map with c = +1, at every instance
(K, m) in {1,2,3,4,6,8,10,12} x {0,2}, no degree <= 2 certificate
beats the linear Farkas bar B = K(L3 - 1) on every pre-registered
family — ALL SIXTEEN DEATH, each with an exact Motzkin certificate
over Q(L3). Scope fence: the registered families are necessary
rows, so death holds for the full degree-2 program at these sixteen
instances, not beyond this grid and L281's atom set.

[[theory/g0_cycles/L283_degree2_signed_block_verdict/_index|L283_degree2_signed_block_verdict/]]: Signed-block verdict (Lemma D2-3): adjoining r-uniform order-coupled
chain and guard columns to the pure degree-2 block (K in {2,4}, both
signs) yields LP-life on the sound INTO-1-realized rows, 100 pct
gate-rejected: sign-blind under ablation, canonical exhibit
R = a_L + a_E Collatz-equivalent at c = +1 and realized-false at
c = -1 (cycle-ring Motzkin refutation 6/6), plain-row re-adjunction
restores DEATH.

[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2_cycle_equation_admissibility/]]: L2 (cycle equation + admissibility): the exact T-cycle equation
x_0 (2^n - 3^k) = rho_n = sum_i 3^(k-i) 2^(q_i), derived from the
parity-vector orbit formula, with the admissibility consequences:
k >= 1 on the nonzero integers, positive cycles force 2^n > 3^k,
sharp rho bounds with equality characterizations, and
minimum-element normalization. The Diophantine engine of the
cycle area. Proved; map: shortcut T.

[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337_necklace_gcd_package/]]: L337 ((2,3)-continuant necklace-gcd package): the cycle
denominator D obeys the same bilinear concatenation law as the
Bohm-Sontacchi numerator rho, and both iterate a three-term
(2,3)-deformed continuant recursion along the standard-word ladder
of log2 3; ladder Wronskian closed form
rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j+p_{j-1}-2}; residue
closed form N5 and self-similar renormalization N5-general;
cross-level divisor law instances. Proved; map: exact
(3x+1)/2^e steps.

[[theory/g0_cycles/L349_ccet_order_leverage/_index|L349_ccet_order_leverage/]]: L349 (CCET order-leverage theorems at r = 2 and joint moduli):
Theorem S2 (antipode law) — at r = 2 the discrete log of -3 is
FORCED, not distributed, killing carry-class fibers by
multiplicative order alone (S2', S2''); the complete r = 2
twist-prime XOR classification; and Lemma J1 + Theorem J +
Corollary J2, the subset-lattice Gauss-sum bound at r >= 3 with
exact rational sharpness at r = 3. Proved; map: exact
(3x+1)/2^e steps.

[[theory/g0_cycles/L350_two_charge_census/_index|L350_two_charge_census/]]: L350 (two-charge census identity): at the corner cell (13,21) with
prime determinant p = 502829, the pair statistic T(-alpha/beta mod
p) of the carry-sum ensemble equals, via an explicit bijection, the
number of closed balanced two-charge chains at the doubled cell
(26,42) with denominators dividing q = 2^21 + 3^13 — every
odd-representable T-multiplier is an enumerable cycle census;
positive-charge censuses all-positive. Proved; map: exact
(3x+d)-type chains at the corner cell.

[[theory/g0_cycles/L351_spine_hover_root_kills/_index|L351_spine_hover_root_kills/]]: L351 (spine hover-root arithmetic): Theorem R3-1(b), the
unconditional anti-merge kill — the root N = -(2^k+1)/3 dies at
step 1 by minimality via x_min == 3 (mod 4), no pinch, no floor,
no transcendence; the master integer identity and twin-flow
decomposition mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)} (the +1 of the
forward map IS the -1 of the defect flow); the S-bridge. Proved;
map: exact (3x+1)/2^e steps.

[[theory/g0_cycles/L367_rc0_statement/_index|L367_rc0_statement/]]: RC-0, the residual cycle class of the shortcut map, stated
fund-once in both charts — cycle-equation (rho, Delta) and
parity-word/necklace — with the chart equivalence proved, the
three-gate discharge mapping written, the balanced/Christoffel
exclusion composed at all slopes (D = 1 closed elementarily), and
the increment-1 ROI executed: R* = 72,057,431,991 certified dead
at 2^74 - 1 (ratio 4.33). A target map, not a kill.

[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368_locked_block_exclusion/]]: L368 (locked-block exclusion): for every j >= 1 no cycle of the
Syracuse map has all its odd points in one dyadic block
B_j = [2^j, 2^{j+1}) -- unconditional, uniform in j and in cycle
length; the only single-block cycle is {1} in B_0. Theorem Lambda
(aperiodic backchain forbids genuine orbits), Theorem E (lock =
death, one attracting cycle), Theorem S (trichotomy is a
dichotomy); twin inventory exactly {1} and {5, 7}. Lock frontier
j = 17-20/23 exact, 24 interval, 25 negative. Proved; map: Syr.

[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369_corner_slice_2e58/]]: L369 (corner-cell bottom slice): no cycle of the shortcut map with
exactly K = 205632218873398596256 odd steps and A =
325919355854421968365 halvings (the m = 92 corner cell) has its
minimum in (T', T' + 2^58], T' = (3^K - 2^K)/(2^A - 3^K) the cell
floor. Certified integer census of 1,042,488,102 candidates, zero
survivors, exact whole-slice accounting; unconditional at the
cell, m-free. The 2^60 analog is NOT asserted. Proved; map:
shortcut T.

[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370_duty_atlas_descent/]]: L370 (duty-atlas descent decoupling): the fused duty atlas
carries the pinned five-engine record m = 92..105 (26,244 cells,
515 live windows, zero recorded mismatches) and is extended to
m = 112 (160 width-survivors integer-empty); descent-sector
emptiness at rungs 1..183 rides only D1 + D2 + Lemma M +
[H]/L119; THEOREM A: no genuine m-cycle has a periodic word, at
any rung (unconditional, sign-blind); the 184 sector IS the
corner window W92* = (T, X*], ~2^71.35 odds. Proved; map:
shortcut T.

[[theory/g0_cycles/L371_t_equals_f/_index|L371_t_equals_f/]]: L371 (T = F identity package): the cell threshold T = 3^K/Delta
and the floor F = T(1 - (2/3)^K) are never equal (gap 2^K/Delta);
two-word spectrum below 3^K; the strip [F, T] closed at the
integer level three ways with exceptions exactly classified;
corner slice (T, T + 2^29.96] killed by three modexp residues at
17218217 (+ 9343 at q45); m-graded floor E*(m, K) with unique
minimizer, the m >= 2 seal, and the floor-motion no-go. Proved;
map: Syr.

[[theory/g0_cycles/L372_area1_shell/_index|L372_area1_shell/]]: L372 (area-1 shell theorem): at every CF-convergent level j >= 3
of log2 3, no single +-1 height defect of any rotation of s_j
(seam/wrap included, both signs) satisfies D_j | rho, so no
integer 3x+-1 cycle of either sign has a parity word in the
area-1 shell; all-j via the L328 irrationality measure; per-prime
obstruction retired; overshoot theorems U/K/S/CG/M + saturation
law; 17218217 | D_43, first known prime of the fence-cell
conductor. Proved; map: exact (3x+-1)/2^e steps.

[[theory/g0_cycles/L374_m92_free_kills/_index|L374_m92_free_kills/]]: L374: six free full-window kills as exact-integer certificates vs
the L238 census cells (K6 decisive: 9 X*_2(93) - 1 <= 6 floor(T_2));
spine ladder closures [L183 only] -- no spine-2 cycle with m <= 93
minima, spine-3/4 with m <= 94 (7,026 / 3,928,423 / EMPTY, zero
survivors); FIFO instrument rebuilt (99.0208% duty-window, LIFO
form refuted by measurement). m = 94 wide cells do NOT close.
Proved; map: shortcut C.

[[theory/g0_cycles/L375_c1_kernel/_index|L375_c1_kernel/]]: L375 (C1 necklace coprimality and the loophole cells): every
rotation of the Christoffel word of a reduced slope in [1,2] has
gcd(rho, 2^p - 3^q) = 1; for p, q >= 1, |2^p - 3^q| = 1 only at
(1,1), (2,1), (3,2); hence no rotation of any power w^d of a
Christoffel word w carries an integer (3x+1)/2^e cycle, either
sign, unless w is [1], [2], or [1,2] -- the three classical
hosts, all attained. Proved; map: exact (3x+1)/2^e steps.

[[theory/g0_cycles/L3_cycle_product_identity/_index|L3_cycle_product_identity/]]: L3 (cycle product identity): 2^n / 3^k = prod (1 + 1/(3 x_j)) over
the odd elements of a T-cycle; positive cycles force
0 < n/k - log2(3) < 1/(3 x_min log 2), so n/k is a
continued-fraction convergent of log2(3) whenever k^2 <= x_min.
The hinge every Diophantine cycle attack turns on; the sign flips
on the negative cycles. Proved; map: shortcut T.

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411_theorem_tp_christoffel_exclusion/]]: L411 (TP, beyond-pair Christoffel exclusion; proved, reviewed tier
1): for every same-sign Farey-adjacent pair of lower Christoffel
words u, v with |D(u) D(v)| >= 2 and all m, n >= 1, gcd(rho(u^m
v^n), D(u^m v^n)) <= |D|/2 -- no rotation of u^m v^n is an integer
cycle word, both maps 3x +- 1. Accepted by an independent
whole-statement review and grade of 2026-10-21; no literature
comparison made. Map: T, both signs.

[[theory/g0_cycles/L46_records_are_rungs/_index|L46_records_are_rungs/]]: L46 (records are rungs): the record set of the log2(3) near-miss
margin delta(k) is exactly the above-side convergent/semiconvergent
ladder, by exact in-block additivity; rung-certified thresholds
propagate to every k. Conditional on H(V) (V = 2^68 or 2^71): no
nontrivial positive T-cycle with fewer than 72,057,431,991 odd
steps; charter-map length >= 186,265,759,595. Proved; maps:
shortcut T, charter C length stated.

[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4_conditional_cycle_length_floor/]]: L4 (conditional cycle length floor): conditional on BOTH the
Barina 2^71 verification floor and Hercher's Corollary-29
computation (program-reliance leg, certifier defects recorded), every
nontrivial positive T-cycle contains K > 1.375*10^11 odd elements;
previous unconditional bound K > 7.20*10^10. Carries the m-vs-K
correction: the raised floor buys the next K-threshold, not the
next m-increment. Proved (conditional implication only); map:
shortcut T.

[[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|L531_deficit_ledger_trichotomy/]]: L531 (deficit ledger + survivor trichotomy): the word-side
determinant deficit at the corner is exactly 11255.667 bits at
rung 92, +121.14 bits/rung in generation 1, quadratic envelope
2·log2(log2 3)·m^2; the level-45 corner's entry at rung 102 with
threshold 2^81.0514; and LEMMA T — every two-block translate
family's mod-p survivor set is empty, everything, or one class mod
ord_p(2/3) — with the all-survive branch realized at p = 7, p = 13,
and the corner prime 17218217. Proved; map: Syr.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573_m92_sparse_comb_conductor_sieve/]]: L573 -- repaired sparse-comb conductor sieve. All
69431718702602833040578557 sparse-comb words at the m = 92 corner
cell have nonintegral fixed point (conductor prime 17218217 kills
the nonexceptional classes; exceptional progressions have
r >= 154 and die by certified fractional separation). Repair =
the 25-unit-interval enclosure is stated only for the exceptional
progressions, and candidate relevance is scoped by L575's repaired
valuation fence. Map: shortcut T.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/_index|L574_corner_unit_interval_certificate/]]: L574 -- repaired corner unit-interval certificate. Theorem G
(depth 1) stands. Corollary G2 is stated over the necessary outer
box 2 <= t < t' <= 400, t <= 28, with an exact liveness
predicate: 9654 pairs certify covered words live and 741 certify
them non-live; (28,400) is the regression witness. All 10395 bases
are certified off the integers. Map: shortcut T.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575_corner_deviation_gap_fence/]]: L575 -- repaired corner deviation-gap fence. The odd-orbit laws
are unconditional. At a cell (K,A), the valuation translation
v_2(n Delta - 3^K) = v_2(n+1) is asserted only when
v_2(n+1) < A; the corner window satisfies the stronger size fence
n+1 < 2^74 < 2^A. The resulting caps are s_1 <= 72,
s_2 <= 114 when s_1 <= 26, s_2 <= 186 in general, and h <= 138
for the sparse-comb candidate range. Map: shortcut T.

[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576_uniform_area2_exclusion/]]: L576 (the uniform area-2 exclusion, open; the repaired dossier is a
candidate proof, one audit filed, ungraded): for every convergent
level j >= 4, no rotation of the standard necklace with two distinct
signed unit defects has D_j | rho — letter-valid or not. The earlier
dossier was refuted as stated (Lemma SZ underived); the repair
derives the bridge from the same imports with exact integer
predicates 49 q_{j+1} / 16 q_{j+1}; grading the filed audit is the
open act.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587_single_seam_shell_all_magnitudes/]]: Open claim (candidate proof awaiting adversarial audit): at every
convergent level satisfying L372's master condition Cond+(j), no
rotation of the standard necklace with a SINGLE signed defect of ANY
magnitude below an explicit linear bound has D_j dividing rho.
Magnitude 1 is L372's area-1 shell theorem, reproved without its
Regime W; magnitude 2 is the metric area-2 shell's single-seam
component. Every mu >= 2 word is letter-invalid: formal-shell
content, no cycle-exclusion consequence.

[[theory/g0_cycles/L588_corner_window_word_faithfulness/_index|L588_corner_window_word_faithfulness/]]: Open claim (candidate proof; its adversarial audits refuted the
dossier as stated on scope surfaces only, repairs pending): below the
convergent horizon 137528045312, word descent and integer descent agree at
every index of every Syracuse orbit prefix that stays above 8.32e21; word
ascent is faithful unconditionally from the positive +1 carry. A certified
one-sided continued-fraction envelope keeps every proper-prefix descent
threshold below that floor, strictly below the explicit odd corner window;
on j <= 122 the frame is deleted outright.

[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59_unipotent_transfer_matrix_identity/]]: L59 (unipotent transfer-matrix identity): the nested slot sums of
the cycle-equation congruence frame are the corner entry of a
product of unipotent bidiagonal matrices, over any commutative
ring; read over the group ring Z[Z/p] the pinned product computes
the full residue distribution of rho(q) mod p in O(nkp) exact
integer additions. Sign-indifferent, map-free counting
infrastructure; excludes nothing itself. Proved.

[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5_real_relaxation_barrier/]]: L5 (real-relaxation barrier): for every floor B >= 1, infinitely
many pairs (n, k) with 2^n > 3^k admit reals x_j >= B satisfying
the cycle product identity exactly (equal x_j at every sufficiently
large upper convergent of log_2 3 work). Hence exclusion arguments
built solely from the identity over R, a floor, and true
Archimedean size bounds cannot be uniform in k: uniform exclusion
must consume integrality, orbit-realizability, or the positional
structure of rho. Proved; map: shortcut T.

[[theory/g0_cycles/L618_depth_m_collapse_identity/_index|L618_depth_m_collapse_identity/]]: L618 (depth-m collapse identity package, proved): the exact transfer
determinant identity at every depth m = j - r, with the
(2,3)-deformed continuant cofactor K_{r,j} — the depth-m
generalization of the adjacent Wronskian, W2S the m = 2 instance;
the matching-sum S-unit form; the gcd law (EXACTLY cross-conductor
coprimality, never new information); the depth-3 closed form. No
Archimedean bound on K is claimed here; the size-law addendum
(candidate, tier 0) carries the growth law separately.

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619_corner_prefix_budget_exclusion/]]: L619 (corner-prefix budget exclusion, proved): at the m = 92 corner
cell, the prefix carry budget of any orbit closing at the cell from
the window (T, X*] is capped by (D+1)/t_0, so the strict integer
predicate b t_0 > (D+1) 3^f kills a shared-prefix class of cycle
minima whole -- the census route's class-level death certificate,
unconditional at the cell, consuming only L371(i), the
L370(3)/L230 constants, and integer arithmetic. The load-bearing
step is the adjacent-swap exact tail minimum.

[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620_corner_crossing_survival_density/]]: L620 (corner-cell crossing-survival density, tier 0,
author-recorded): at the m = 92 corner cell a depth-nu crossing
certificate excludes first-order band candidates with Haar firing
mass exactly 1 - tau_nu, bounded by 1 - sigma_nu; sigma_1, sigma_2
carry certified brackets and sigma_3 a one-sided bracket with exact
tail allowance; the band population law gives census growth
H^(log_(3/2) 3) with an exact per-4x-rung constant. The decay rate
of sigma_nu is measured, not claimed here.

[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6_cycle_algebra_package/]]: L6 (cycle algebra package): the parity-vector algebra of the
generalized-sign shortcut map T_d on the odd-denominator
rationals -- composition formula, unique rational fixed point,
realization of EVERY parity vector as a rational T_d-cycle,
integrality criterion, product-form pinch with cousin flip, exact
floor dead test with column decision, and the C<->T bridge with
the negative-min trap pinned. Independent of L1/L2 by design.
Proved; map: shortcut T_d + C bridge.

[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717_one_defect_uck_exclusion/]]: One-defect circuit words have no positive integral cycle quotient,
uniformly in their length and circuit parameters. The proof combines
Wronskian transfer, L328 width control, and Hercher's published
small-minimum exclusion at its recorded source standing.

[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718_finite_depth_two_corner_band/]]: L718 (finite depth-two corner band, tier 0): exactly
452,598,119,648 of band 20's 537,027,836,109 first-order
candidates fire the depth-two L620(B) certificate. An exhaustive
finite cylinder count and a uniform threshold bound leave
84,429,716,461 candidates outside this event. Author-recorded;
L620(B) is consumed provisionally. No whole-band clearance.

[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719_bounded_start_position_threshold/]]: L719 (bounded-start position threshold, tier 0): the crossing
guard 6 j_nu + 150 <= K-r implies H_nu for positive first-order
corner-band integers below 2^75, uniformly through depth 85.
Full-profile cylinder bounds and a Haar tail estimate are
conditional on L620(C); exclusion uses L620(B)'s provisional rule.

[[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|L720_finite_depth_three_corner_band/]]: L720: exact depth-three firing and nonfiring counts on corner band 20,
with a uniform threshold and local cycle-equation exclusion; tier 0.

[[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|L721_clipped_fixed_word_partitions/]]: Matching finite upper families and incompatible bases attain object and explicit-letter minima in the fixed DIP/BUDGET grammar.

[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|L722_clipped_terminal_tail_partitions/]]: A final-valuation tail grammar has matching greedy lower bounds and clipped upper families; h50 attains 96 objects and 4516 parameters.

[[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|L723_conditional_alpha_survival_bound/]]: An inverse-square-root moment gives an explicit geometric upper bound on alpha-test survival under L620(C) only.

[[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_index|L724_phase_threshold_coverage_obstructions/]]: A rational 2-adic alpha survivor and a positive-Haar threshold obstruction do not imply occupied finite integer survivors.

[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725_primitive_large_gcd_bounded_spread/]]: Primitive positive rational words with normalized coefficient spread 1,
almost full original gcd, and a subexponential rational denominator.
Every nonparallel relation modulo that gcd has at least quadratic
determinant cost.

[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73_divisor_lattice_structure/]]: L73 (divisor-lattice structure): any prime p dividing any member of
{2^n - 3^k} is coprime to 6, and the family's divisibility by p is
exactly a rank-2 lattice L_p with Z^2/L_p isomorphic to
H = <2,3> <= F_p^*, of lattice index [Z^2 : L_p] = |H| =
lcm(ord_p 2, ord_p 3) dividing p - 1; order link and
Legendre parity constraints. Sign-blind input skeleton for the
cycle-equation window. Proved; map: cycle-equation side.

[[theory/g0_cycles/L74_forced_prime_classes/_index|L74_forced_prime_classes/]]: L74 (forced prime classes): residue profile of D = 2^n - 3^k for
n >= 3 -- D = 5/7 (mod 8) by parity of k and (-1)^n (mod 3);
positive D is never a square and always carries a prime p != 1
(mod 8); cousins (D < 0) still force p = +-3 (8) at k odd and
p = 2 (3) at (k even, n even), and escape ALL forcing exactly at
(k even, n odd) (witness 73). The band's first sign-asymmetric
input. Proved; map: cycle-equation side.

[[theory/g0_cycles/L75_ray_zsygmondy/_index|L75_ray_zsygmondy/]]: L75 (ray Zsygmondy): the cycle window is a union of rays, and every
pair with g = gcd(n, k) >= 2 (either sign) gives D = 2^n - 3^k a
ray-primitive prime p = 1 (mod g) with ord exactly g — Zsygmondy's
exceptions never fire — so P(2^n - 3^k) >= g + 1 > k/k_hat: effective
unconditional GPF growth along each ray. Residual gap: the primitive
pairs g = 1, including every principal convergent. Proved; map:
cycle-equation side.

[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76_ray_padic_rigidity/]]: L76 (ray p-adic rigidity): along any ray g -> D(g) = 2^(g nh) -
3^(g kh) (coprime direction), a fixed prime p appears exactly at the
multiples of its rank of apparition e = ord_p(2^nh 3^-kh), with
v_p(D(g)) = v_p(D(e)) + v_p(g/e) (lifting the exponent). Per-prime
behavior along rays is fully rigid; small primes cannot carry any
single D(g)'s mass. Sign-blind input. Proved; map: cycle-equation
side.

[[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77_cycle_valuation_balance/]]: L77 (cycle valuation balance, map T): over the odd elements y_i of
any T-cycle on nonzero integers, Pi(3y_i + 1) = 2^n Pi(y_i);
per-prime, Sigma v_p(3y_i + 1) = Sigma v_p(y_i) for every odd prime
p and Sigma v_2(3y_i + 1) = n; the cycle's odd prime support is
closed under the odd-part-of-(3y+1) step, in both directions.
Sign-free -- exact on the negative cousin cycles. Proved; the
identity descends from L3's product identity.

[[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78_coprime_hit_lattice/]]: L78 (coprime hit lattice; map-free mod-p algebra on the
cycle-equation side): at a coprime hit p | 2^n - 3^k, (n, -k) is
primitive in the exponent lattice L_p; H = <2,3> mod p collapses to
<2^s 3^t> for ANY Bezout complement, of order
|H| = lcm(ord_p 2, ord_p 3) = [Z^2 : L_p]; the hit order divides
gcd(ord_p 2, ord_p 3); every nonzero lattice vector yields a
positive integer < 6^max of one of two shapes; covol = |H|,
lam1*lam2 in [|H|, (4/pi)|H|], sup-norm lam1 <= floor(sqrt(|H|)).
Proved.

[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79_per_prime_window_collinearity/]]: L79 (per-prime window collinearity; positive-side T-cycle window
W_B, cone form): any two window pairs have
2079 B |n1 k2 - n2 k1| < 1000 k1 k2; if 1000 K^2 <= 2079 B all
window pairs with k <= K are collinear (K0 = 24 771 202 935 at
B = 2^68); if 1000 K^2 <= 2079 B |H_p| all window hits of p lie on
one primitive ray with apparition-progression levels, count
<= floor(K/(e khat)); straddling primes obey p < 6^sqrt(|H_p|) <
6^(0.694 K/sqrt B). Proved.

[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80_primitive_part_effectivity/]]: L80 (ray primitive-part effectivity; positive-side T-cycle window):
on a window ray X = 2^nhat, Y = 3^khat, Phi_g(X,Y) carries at most
one non-primitive prime, = P(g) to the first power, so Phi*_g >=
X^(phi-c)(X-Y)^c/P(g) > D(g)^theta(g), all its primes == 1 (mod g)
with apparition exactly g; exact floors: q0 = 72 057 431 991 at
2^68 AND 2^71 (window empty below), q1 = 78 644 250 661 resp.
137 528 045 312; summed coverage pi(y) floor(K/q0) + straddle.
Proved.

[[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84_shift_twisted_symmetrization_identities/]]: L84 (shift-twisted symmetrization identities): the ordered k-slot
sum of the cycle-equation congruence frame is an exact ray sum of
incomplete doubling-orbit sums P_L(c) over anchored staircase
coefficients; partition-lattice symmetrization closes inside the
family {P_L(c)} at k = 2, 3; the k = 2 defect is a two-direction
ray asymmetry, and the spike corollary yields the two-sided
avoider criterion. Map-free, sign-indifferent; excludes nothing
itself. Proved.

[[theory/g0_cycles/L85_two_shift_normal_form/_index|L85_two_shift_normal_form/]]: L85 (two-shift normal form): the staircase coefficients of the
cycle-equation congruence frame factor through the cyclic joint
group H = <2,3> with two shift parameters and coordinatewise
mod-T value rigidity; spike counts reduce exactly to a finite box
S_k(p) with tiling formulas; the k = 2 avoider criterion
collapses to one congruence and then to the (d,T)-parity
dichotomy (admission impossible for d > 2); ray primes have
d | K. Map-free, sign-indifferent. Proved.

[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865_exact_repeated_word_exits/]]: Exact repetition counts for shortcut parity words, including the zero-coordinate exception, and the residual valuation forced by a change of maximal run type.

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|L866_finite_coordinate_return_loops/]]: Arbitrarily high ascending cap-two orbit segments preserve any fixed finite list of polynomial valuations and reduced-quotient residues, obstructing finite-coordinate monotone exit ranks.

[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867_height_selected_word_exits/]]: A parity word selected at the binary height of its positive odd anchor has no zero return coordinate above 1 and repeats at most twice; contracting selected words occur only once.

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|L868_selected_exit_digit_regeneration/]]: Exact cap-four height-selected exits regenerate arbitrary higher binary residues from inputs with all constant digit runs bounded by seventeen, while preserving the endpoint raw type and its two coordinate valuations.

[[theory/g0_cycles/L869_finite_radix_path_reduction/_index|L869_finite_radix_path_reduction/]]: A finite halving budget eliminates fractional paths in the rational-base word graph; every nonzero closed path has integer values and actual Collatz parity.

[[theory/g0_cycles/L86_rung_word_octave_law/_index|L86_rung_word_octave_law/]]: L86 (rung-word octave law): at every ladder rung (n, k), k >= 2,
the odd elements of the characteristic Sturmian word's rational
T-cycle form the uniform log2 grid {m/k} perturbed pointwise by
at most delta(k); x_min and x_max are pinned to x*/(2 ln 2) and
x*/ln 2 with explicit certified error factors, the octave ratio
tends to 2, and the all-odd-elements floor test against
x* = 2 ln 2 B follows with two-sided thresholds. Says nothing
about other parity words or integer cycles. Proved.

[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889_central_balanced_carry_envelope/]]: Every rotation-invariant fixed-weight family meets the central balanced
fiber, with a factor-A counting loss, including repeated words. For
closing carries this gives a central-fiber consumer and explicit coarse
norm and entropy bounds. It supplies no signed zero-residue estimate.

[[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890_dyadic_carry_address_covariance/]]: In a balanced carry product, the remainder modulo the right dilation
identifies the left word. The quotient's L2 gain is exactly the
remainder-quotient covariance energy after explicit normalization.
Retaining marginal supports does not retain the closing phase.

[[theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_index|L891_thin_balanced_fiber_flattening_bound/]]: An actual nonsingleton balanced fiber in every cell (24n,14n) has
only 12n atoms in one factor. At an exponential coarse window its
convolution can gain at most that polynomial factor, refuting a
uniform exponential gain over all nonsingleton fibers.

[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_index|L892_prefix_conditioned_coarse_gain/]]: In an entropy-rich central balanced fiber, exposing any actual prefix
of length at most A/8 leaves a uniform exponential coarse convolution
gain on every conditional fiber. The prefix addresses and weights are
exact; the remaining low quotient bits still enter the closing phase.

[[theory/g0_cycles/L893_folded_conditional_coarse_gain/_index|L893_folded_conditional_coarse_gain/]]: Explicit coarse norm decay for the actual conductor-folded central
carry factors, uniform over every nonempty left restriction while the
right factor stays full. A labelled signed operator bound retains the
coarse addresses; no closing-residue estimate is asserted.

[[theory/g0_cycles/L894_length_twisted_renewal_contraction/_index|L894_length_twisted_renewal_contraction/]]: An explicit two-step L2 contraction for a length-twisted geometric
affine operator at the actual conductor. A monomial packet shows
that its optimal two-step norm tends to one; the bound does not
imply a signed closing-count estimate.

[[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895_minimum_parity_decoder/]]: At a positive rational cycle minimum, A+ceil(log_2 K) periodic parity
bits identify exactly the closing integer in the product pin interval.
A nonzero return defect gives the exact first mismatching bit.

[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|L896_minimum_residue_stopping_equivalence/]]: Coefficient stopping-time agreement is equivalent to a strict
least-parity-residue gap above every positive rational cycle minimum
greater than one. The equivalence does not prove either assertion.

[[theory/g0_cycles/L897_located_overlap_not_monotone/_index|L897_located_overlap_not_monotone/]]: Located coarse overlap at the actual closing phase can increase
under refinement, both in the complete balanced mixture and in
a central even-weight fiber. Exact positive deep-conductor
counterexamples to a signed monotonicity supplier; tier 0.

[[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|L898_common_grid_shift_not_enough/]]: At (30,18), every common dyadic grid shift has coarse actual-zero
overlap above one, both for the full mixture and for the central
fiber. Two and three explicit word pairs certify the bounds; tier 0.

[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_index|L899_crossing_flux_scalar_obstruction/]]: At the even-weight deep cell (24,14), no fixed real signed
combination of the two actual crossing overlap profiles is
nonincreasing at every scale. Two exact conductor refinements
impose incompatible coefficient bounds; tier 0.

[[theory/g0_cycles/L900_crossing_return_precision_tail/_index|L900_crossing_return_precision_tail/]]: Exact first-return counts in the unequal crossing slice. A return
of length nearly A/2 has probability of order 1/A on an infinite
positive deep-strip family, so its exponential precision moment
cannot fit a polynomial or small-exponent budget; tier 0.

[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901_inverse_transfer_potential_obstruction/]]: A positive odd inverse-transfer operator cannot have the required
contraction with a power weight and finitely many residue or rational
pole labels. The exact lower threshold exceeds the coarse consumer's
exponent; this obstructs the certificate class, not the cycle target.

[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902_positive_inverse_green_potential/]]: The positive odd inverse transfer has a finite critical Green
potential with an explicit polynomial height bound and an exact
strict drift identity. Its drift has no uniform improvement below
the critical factor, so it does not supply the cycle-exclusion gap.

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903_inverse_word_entropy_concentration/]]: At positive roots congruent to -1 modulo 3^m, the complete weighted
inverse-word law has bounded entropy and exponentially concentrated
all-one prefixes. Uniform finite-horizon branching gain therefore
fails; the roots vary with the horizon.

[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904_powered_green_transient_obstruction/]]: Powers of a finite critical Green function have an exact branching
gain. For every base exponent at least three, the actual positive
transient at 3077 defeats the uniform factor needed by the cycle
consumer, for every power greater than one.

[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|L905_coarse_negative_cycle_burden/]]: A uniform coarse kernel bound on positive conductor cells imposes a
necessary exponent on every negative cycle. At exponent 1/25 it would
classify negative cycles as the known three. The implication is proved
at author standing; its uniform-bound antecedent remains open.

[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|L906_compact_positive_phase_lattice_bound/]]: A compact actual-phase average has an exact positive suffix/predecessor
formula and an unconditional polynomial-height upper bound. Its
exponent exceeds the cycle-consumer exponent by an explicit positive
amount; the needed strict improvement remains open.

[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|L907_scalar_suffix_relaxation_obstruction/]]: Keeping the exact prefix law, original cut coefficients and real
restriction does not permit replacing literal suffix predecessors
by arbitrary positive odd integers. An explicit unrealizable return
then violates every proposed subcritical compact phase bound.

[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908_fixed_endpoint_inverse_transfer/]]: A compact actual-phase slice at a fixed positive endpoint is bounded
by the literal inverse path sum. A comparison between densities
transfers any strict geometric inverse estimate at the density fence
to the cycle consumer, with only a finite endpoint constant.

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933_strict_inverse_rate_ancestor_growth/]]: A strict decay rate for the positive inverse transfer at a root is
equivalent, up to the power, to exponential growth of its least
ancestor at each depth. The strict full-cycle inverse link is such a
growth law above rate 1/600000; L526 is its rate-free form.

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934_inverse_rate_basin_stopping_time/]]: The positive inverse decay rate can only fall along a forward orbit.
At the root one it is a logarithmic bound on total odd stopping
times, so a strict inverse rate at every positive root, as the cycle
consumer states it, implies such a bound with constant below 600000.

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|L935_off_f_green_branch_obstruction/]]: The complete positive inverse Green branch through 283763 owns more
than 249999/250000 of the mass at the transient 425645 for every
base exponent at least 5/2. This defeats the adequate uniform
powered drift outside the verified interval through 200000.

[[theory/g0_cycles/L936_uniform_green_branch_convergence/_index|L936_uniform_green_branch_convergence/]]: A uniform strict bound on full incoming Green branch fractions
excludes every positive orbit with infinitely many distinct values.
At the cycle consumer's threshold it implies full convergence and
a logarithmic bound on total odd stopping times.

[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937_haar_green_branch_concentration/]]: The complete inverse Green function has an exact conditional Haar
mean for 1<s<2. Near the negative fixed address its Green-weighted
dominant branch tends to full mass, while dense rational poles
prevent an automatic transfer to positive integer roots.

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_index|L938_adaptive_haar_green_drift_obstruction/]]: Averaging the complete Green function at a ternary depth chosen
from the positive integer's size gives finite full-address
potentials, but one actual off-F branch expands every power.

[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939_polynomial_inverse_rate_stopping_time/]]: A strict inverse rate outside the verified set whose root constants
grow at most like n^u is, on the basin of one, the same statement as
a logarithmic bound on total odd stopping times with constant below
600000. This applies to polynomially controlled all-time suppliers,
including powers of the complete Green potential.

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940_adaptive_inverse_stopping_certificate/]]: Bounded inverse stopping policies have a complete conditional
cycle consumer. A full finite-height certificate at 86093441 has
cost below 691/1000 and depth at most 106. Existence at every
required positive integer remains open.

[[theory/g0_cycles/L973_separator_clock_transfer/_index|L973_separator_clock_transfer/]]: An exact change of shortcut word moves steps across an earlier separator
at a displaced endpoint. Integer acceptance, a bound on intermediate
values and a finite family at arbitrary depth are explicit; periodic
continuation is not supplied.

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974_binary_unit_ternary_kernel/]]: L974: the binary kernel of a shortcut-invariant function is exactly the function together with its ternary restrictions at unit residues. Every unit restriction has a literal inverse construction of at most four shortcut steps per odd step. This gives no kernel finiteness.

[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975_periodic_basin_restriction_rigidity/]]: L975: if a shortcut-invariant function has an ultimately periodic restriction n -> f(3n+2), it is constant on the positive integers. Equivalently its two unit restrictions f(3n+1) and f(3n+2) agree. No automatic-sequence theorem is used.

***

The cycle question G0 asks whether the Collatz system admits any
nontrivial cycle. A cycle of the shortcut map T with m local minima
n_1, ..., n_m climbs k_i >= 1 odd steps from each minimum and falls
l_i >= 1 even steps to the next; K = Sum k_i odd steps and
A = K + L total steps tie the cycle to the exponent pair (K, A) and
to the margin Lambda = A ln2 - K ln3 > 0. Everything in this area
is machinery for showing such data cannot be realized by positive
integers: exact algebra of the cycle equation, counting structure
on the exponent pairs, arithmetic obstructions on 2^A - 3^K,
per-m exclusion ladders, and — where the ladders stall — the
priced endgame at m = 92. The area's claims land under this
chapter as folders named by their immutable L-ids.

**The cycle equation and its algebra.** The foundation is exact and
unconditional. Cycles of the charter map and the shortcut map are in
explicit bijection ([[theory/g0_cycles/L1_cycle_bijection/_index|L1]], the
map-convention anchor), so the area works on T where the arithmetic
is cleanest. A T-cycle satisfies the exact cycle equation
x_0 (2^A - 3^K) = rho with rho the parity-word weight
([[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]], which also
settles which words are admissible), and the product identity
2^A/3^K = prod (1 + 1/(3 x_j)) over the odd elements pins the
cycle's exponent ratio into a window shrinking in its minimum
([[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]). Composed with
the computationally verified floor and Hercher's Corollary-29
computation, the algebra already forces any nontrivial cycle to be
astronomically long
([[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4]], the
conditional length floor), while the real-relaxation barrier
([[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]]) proves that no
argument built only from the product identity over the reals, a floor,
and true Archimedean size bounds can exclude cycles uniformly in k: the
real relaxation of the identity is inhabited at every floor, so a
uniform exclusion must consume integrality, orbit-realizability, or the
positional structure of rho. The
package page ([[theory/g0_cycles/L6_cycle_algebra_package/_index|L6]])
assembles parity-vector composition, the cycle equation, and the
counting interfaces the later strata consume.

**Rungs and counting structure.** The margin Lambda is small only
near the continued-fraction convergents q_j of delta = log2(3) and
their semiconvergents — the rungs. Records of the approximation are
exactly the above-side rungs, with
exact threshold propagation between them
([[theory/g0_cycles/L46_records_are_rungs/_index|L46]]). The v2'
staircase family carries an exact unipotent transfer-matrix
identity ([[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59]]),
its ordered k-slot sums symmetrize into incomplete geometric orbit
sums ([[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84]]),
the joint structure factors through the cyclic group generated by 2
and 3 into a two-shift normal form with finite spike boxes
([[theory/g0_cycles/L85_two_shift_normal_form/_index|L85]]), and rung-word
rational T-cycles obey an exact octave law pinning their elements
to a log-grid ([[theory/g0_cycles/L86_rung_word_octave_law/_index|L86]]).

**The divisor-lattice wall.** The denominator Delta = 2^A - 3^K
carries arithmetic the cycle must survive. The divisor lattice of
{2^n - 3^k} has exact structure
([[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]) with
forced residue classes of its prime divisors
([[theory/g0_cycles/L74_forced_prime_classes/_index|L74]]); along rays it
admits a Zsygmondy theorem — primitive prime divisors in every
window cell ([[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]]) — and
complete p-adic rigidity
([[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]). On the cycle
side, per-prime valuations balance exactly over a cycle
([[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77]]), the
coprime-hit lattice packages the interface
([[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]]), window hits of a
fixed prime
collinearize onto one primitive ray under a certified threshold
([[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79]]), and
the ray-primitive part of D(g) = X^g - Y^g is effectively large
([[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80]]). The wall
this stratum documents: the arithmetic is rigid, exact, and — so
far — never quite intersects the window the analysis leaves open.

**Ladders and their anatomy.** The per-m exclusion machinery of
Simons–de Weger and Hercher walks m upward killing cycle lengths
one at a time. Its ceiling K < c(m) m delta^m reduces to one
inequality whose exponential character is the whole story
([[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]]); the
uniform-Baker cancellation route dies against an exact
rotation-identity catalog
([[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117]]); the
joint local system is exactly the parity-word cylinder — one
congruence class mod 2^n and nothing more — so local profiles are
blind to the global structure
([[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]); and the
ladder, re-run at the verified floor, stalls at m = 92
([[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]) — the stall
that names this area's frontier. The achievable displacement set at
a rung is exactly parametrized by Sturmian base-word displacements
([[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120]]).

**Difference lattices and the MARF fence.** The difference lattice
of a T-cycle is its word autocorrelation — an isometry with exact
bookkeeping ([[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135]])
— and the Q7/Hercher per-m ladder has exact anatomy including a
witness no-go: one explicit convergent of delta satisfies the full
published input system for every m >= 92, so no witness search can
close the stall ([[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136]]).
The MARF certificate class admits no valid delta-decrease
certificate for the honest 2-branch map at any template, uniformly
in the threshold ([[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]]);
the Face-B idempotent run-types, whose all-ones anchor shares the
geometry of the kill's climb family, refute the orbit-uniform
strengthening of Face B
([[theory/g0_cycles/L168_face_b_idempotent_types/_index|L168]]); and the
checker that adjudicated the class — exact-rational prover,
constructive refuters, BV hunter — carries its benchmark verdicts
([[theory/g0_cycles/L179_marf_checker_benchmarks/_index|L179]]).

**The Hercher capstones.** The printed proof of Hercher's Theorem
21 has an unjustified step; the author's corrigendum, re-derived
in-tree, proves the printed statement, and the repair Theorem 21' is
the load-bearing window bound of the whole endgame
([[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]). Every
solution of the cycle equation is nondegenerate — no proper subsum
of the vanishing sum is zero, with a sharp boundary
([[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]]). The
silent-regime shortlist is rung-sum complete
([[theory/g0_cycles/L187_rung_sum_completeness/_index|L187]]), general-scale
Ostrowski support forcing gives per-anchor floors with a clean
dichotomy ([[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]]),
and the degree-2 window-response engine supplies the exact stepper,
response tables, and gauge normalization the window arguments run on
([[theory/g0_cycles/L281_degree2_window_engine/_index|L281]]).

**The W92\* crown.** At the stall point m = 92, at verified floor
X0 = 2^71 - 1 and under named inputs — the floor (computational
provenance), the SdW ceiling band, the 21'-certified ladder stall,
and Theorem 21' itself — the wedge of admissible exponent pairs
contains exactly nine integers K, each decomposed in the
q_43/q_42 convergent basis
([[theory/g0_cycles/L227_w92_cor5_population/_index|L227]]). The 21' width
test kills eight of the nine at certified margins 8.2x–87.8x
([[theory/g0_cycles/L228_w92_width_kill/_index|L228]]); the survivor is
the corner cell (K, A) = (q_43, p_43) =
(205632218873398596256, 325919355854421968365), where W92* forces
every 92-cycle's minimum into the 2.2-bit window
(3.745000e21, 1.723356e22) — a single interval, its once-suspected
second window closed by branch analysis
([[theory/g0_cycles/L229_w92_window/_index|L229]]). The machinery closes
m = 92 outright the moment the verified floor reaches
X* = 17233559145553948757361 = 2^73.8676, 7.30x the floor 2^71 —
a 23-digit integer on which three independent implementations agree
to the last digit, with a closed-form explanation: it is the
width-equals-margin equation of the surviving cell
([[theory/g0_cycles/L230_w92_closing_price/_index|L230]]). Two composite
corollaries sharpen the corner: any corner cycle's min-to-min blocks
carry both signs, unconditionally given the pinned continued-fraction
facts ([[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231]]); and,
over the verified floor alone, the harmonic mean of its odd elements is
pinned at 2^139.14, forcing a maximal element above it, while under
L229's window conditions the minimum sits below 2^73.87 — at least 65
bits of internal spread
([[theory/g0_cycles/L232_corner_harmonic_mean_pin/_index|L232]]). Around
the survivor stands the obstruction map: every analytic channel —
fractional parts, irrationality measures, interpolation
determinants, unit-equation counting, the places 2 and 3, wild
primes, counting at the cell, halo functionals, telescoping — is
recorded as spent at the corner, where every relevant quantity is an
exactly computed number rather than an improvable bound; the rows are
author-recorded findings, with no proof or verification record retained. The named
residue M92+ is what a genuinely new idea must prove; any true
statement implying it closes m = 92 below the brute-force price,
and it must consume Delta = 2^A - 3^K > 0, because the 3n-1 twin
realizes the mirrored statement.

**The exclusion fleet.** Beyond the crown, a fleet of exclusion
theorems widens the front. RC-0, the fund-once target statement, is
stated exactly in both charts — cycle-equation and parity-word —
with the equivalence proved and its discharge gates mapped
([[theory/g0_cycles/L367_rc0_statement/_index|L367]]). No cycle of the odd
map has all odd points in one dyadic block, uniformly in the block
index j >= 1 and cycle length, the fixed point {1} in the block
[1, 2) being the only single-block cycle — an unconditional,
elementary exclusion
([[theory/g0_cycles/L368_locked_block_exclusion/_index|L368]]). The bottom
slice (T', T' + 2^58] of the corner window, above the cell floor
T' = (3^K - 2^K)/Delta, holds zero cycle minima, by pure-integer
certified accounting of every odd integer in it, its 1,042,488,102
first-order candidates each excluded by an exact-integer certificate
([[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]]).
The fused duty atlas is certified through m = 105 and extended to
m = 112 with its width-survivors integer-empty, and descent-sector
emptiness for 1 <= m <= 183 rides only the rotation identity, the
degeneracy lemma, the rung-multiplication Lemma M, and the m <= 91
exclusion via L119
([[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]]). The
corner identities T = 3^K/Delta and F = T(1 - (2/3)^K) are never
equal, the strip [F, T] is closed at the integer level three ways,
and a three-residue certificate kills the corner up to T + 2^29.96
([[theory/g0_cycles/L371_t_equals_f/_index|L371]]). The area-1 shell
theorem holds necklace-closed at every convergent level and retires
the per-prime obstruction — the mechanism's true boundary is the
two-defect corner/straddle family, a three-monomial integer — and
17218217 is the first known prime of the fence-cell conductor
([[theory/g0_cycles/L372_area1_shell/_index|L372]]). The word-side
determinant deficit at the corner is exactly 11,255.667 bits at
rung 92, growing +121.14 bits per rung in generation 1 with
quadratic envelope 2·log2(log2 3)·m², and the level-45 corner enters
at rung 102 with threshold 2^81.0514 —
and the true census law is a trichotomy (Lemma T): every two-block
translate family's mod-p survivor set is empty, everything, or
exactly one class mod ord_p(2/3), with the everything-survives
branch realized at the ledger primes and corner cells themselves
([[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|L531]]). An
earlier deficit-ledger wording was refuted as worded under dual
verification (its sweeping per-prime census law is false — the
survivor trichotomy's everything-survives branch is realized — and
its cost bound bounded from the wrong side); the surviving
arithmetic, with the census law stated in the form the mathematics
supports, is L531.
The RC-0 dependency bundles are likewise converted to claims: the
(2,3)-continuant necklace-gcd package
([[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]), the CCET
order-leverage theorems — antipode law, twist-prime XOR
classification, subset-lattice Gauss-sum bound
([[theory/g0_cycles/L349_ccet_order_leverage/_index|L349]]) — and the
spine hover-root arithmetic — the unconditional anti-merge ray
kill and the twin-flow defect decomposition
([[theory/g0_cycles/L351_spine_hover_root_kills/_index|L351]]) — are
tier-0 claims under the ids their bundles carried. L350's floor-plus-census
content splits: its floor half is retired by subsumption into
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (ii)/(v), recorded at
RC-0's register, while its two-charge census identity — spectral
pair statistics at the corner cell's prime determinant counted
exactly by closed two-charge chains at the doubled cell — is the
thin claim [[theory/g0_cycles/L350_two_charge_census/_index|L350]].
Six full-window kills against the census cells come free as
exact-integer certificates, and the spine-2/3/4 ladder closures
land at no computational cost — while a previously priced
certification form is refuted by measurement
([[theory/g0_cycles/L374_m92_free_kills/_index|L374]]). The C1 kernel
packages — the loophole-word classification checked with zero
informal imports — are in the kernel:
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] is author-recorded
(tier 0): its declaration passes the universal axiom audit, and no
independent whole-statement fidelity audit of it is retained. Its
exclusion terrain has prior art — Knight,
"Collatz High Cycles Do Not Exist" (HAL preprint hal-04261183, 2023;
catalogued as Discrete Mathematics 349(3), 2026, an edition not
inspected here), whose Theorem 5.4 states that no high cycle consists
of integers; how that statement corresponds to L375's exclusion is
unresolved, and the deltas L375 adds are recorded on its card.

**What stands.** The algebraic stratum is exact and unconditional
mathematics; the counting, divisor-lattice, and anatomy strata are
theorems with their scopes stated on their pages; the ladder stall,
the nine-candidate census, the eight kills, the window, and the
closing price form a single conditional chain whose named inputs —
the verified floor, the ceiling band, the ladder certificate, and
Theorem 21' — are carried explicitly by every claim that consumes
them. Of the two corner corollaries, L231 is unconditional at the
cell; L232's pin consumes only the verified floor, and its spread
clause adds L229's window conditions. The
exclusion theorems stand on self-contained elementary
arguments or certified integer computation. Each claim's page
carries its own standing and the scrutiny it has survived; the
chapter asserts none beyond that.

**What remains.** The question itself: no proof excludes a
nontrivial cycle, and the area's own barrier theorems (L5, L118,
L167, the obstruction map) prove that whole families of known
methods never will. Concretely open: the named residue M92+ — whose statement of record
is L573 (the sparse-comb family excluded whole, tier 0, zero
integer measure), fenced by L575 and priced against the measured
sweep bar — and any genuinely new arithmetic consuming Delta > 0; the floor
raise to X*, an external computation;
the band-scale verification gaps above m = 92 (odd-index champion
checks and witness floor-provenance), checkable computations rather
than conceptual doors; and the wild primes p >= 5, where the word
map is a p-adic isometry and no handle is known. The kernel phase is
not among the remains: four of the area's `lean:` declarations —
the cycle bijection and cycle equation
([[theory/g0_cycles/L1_cycle_bijection/_index|L1]],
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]), the
cycle product identity
([[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]) and the C1
packages ([[theory/g0_cycles/L375_c1_kernel/_index|L375]]) — pass the
axiom audit in the corpus's Lean tree; L1 and L2 stand at tier 1 on
the refutation reviews filed under their `evidence/verify/`, and L3 and
L375 are author-recorded (tier 0), L3 with a retained whole-statement
fidelity examination whose promotion decision lapsed when the Lean
subtree changed; tier 2 stays open for all four until an independent
whole-statement fidelity audit of each is retained and, for L3, a fresh
non-author clean-checkout gate and decision are filed. A fifth `lean:`
declaration, `Collatz.L619.claim`, is carried by
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]],
author-recorded (tier 0).

**Results carried without a claim folder of their own.** Several
author-recorded results that once framed this area have no claim
folder here; their surviving content lives on rebuilt pages. The
a2-curve exclusion (every odd-step count k <= 10^5 hosts no
nontrivial positive cycle, conditional on the external floor H(V))
lies strictly inside the RC-0 exclusion program of
[[theory/g0_cycles/L367_rc0_statement/_index|L367]], and its near-miss
approximation-ladder reading is carried by
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]]. The
ladder frontier pair and the R* = 72,057,431,991 continued-fraction
reproduction are the R* certificate of
[[theory/g0_cycles/L367_rc0_statement/_index|L367]]. The T = F fused duty
atlas is carried by [[theory/g0_cycles/L371_t_equals_f/_index|L371]]
and [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]]; the
floor-adic pinch's bottom-slice exclusion by
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]]; the fence-cell
conductor prime 17218217, the surviving fact of the modexp bridge's
conductor-prime ledger, by
[[theory/g0_cycles/L372_area1_shell/_index|L372]]; and the W92*
survivor-pair terrain by
[[theory/g0_cycles/L374_m92_free_kills/_index|L374]] and
[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]]. The
rotation-layer record log, the rung reflection identity, the
silent-regime additive decomposition, and the obstruction trio are
computational records of the ladder program, unconsumed here and
re-runnable from the rebuilt tools when needed; the silent-regime
shortlist completeness itself is carried at recorded standing on
L367's register. The FT-0 price staircase and the FT-1 transport
staircase were instruments of the killed symbolic-m induction; the
transport staircase is rejected as framing-grade, because it
transports floors to rungs while cells without floor growth exist
at every m. The five-identity transfer calculus and its (inf,3)
winding completion have no consumer here, and the flag-free
corner-exclusion composition was composed over inputs not filed
here — the rebuilt corner exclusions stand on their own
certificates. No AM-SUB threshold-law re-mint on the rebuilt base of
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (author-recorded,
tier 0) exists in this tree.

**Unexecuted reopenings.** Two specced reopening programs targeting this area
were never run and are recorded as explicit dispositions. **The fork-B
corner-equidistribution sweep**: the residual-statement routing record of the
corner program's fork — a priced sweep testing whether corner-cell candidate
classes equidistribute against the certified window laws — never executed; its
residual statement is owned by the corner window's own priced purchases
([[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner_window]]),
and any future sweep re-prices there against the rebuilt certificates; the
standing conditional answer binds — fund only a sweep that measures across-rung
increment structure, else it is declined on the record. **The route-3
wedge-arrangement reopening**: the second-minimum adjacency lemma (the (N2)
lever — the arrangement route's one surviving lever, a second-small-minimum
statement on word data) and the wedge-arrangement no-go it was to feed — the
counting-door framing survives only as narrative on the obstruction-map cluster
([[theory/g0_cycles/L238_wedge_census_pin/_index|L238]] carries the frame); the
reopening's lemma content was never derived anywhere, and this record is its
recorded end: re-openable only as a fresh mint against L238's stated frame, with
nothing to carry forward but the target's name. The route's ledger-window datum
dies with it and is recorded here at author grade: champion protection (Prop 2a)
— the ledger window never empties a wedge candidate, the continued-fraction
champions protecting every admissible pair by roughly four orders of magnitude
(a 696 m margin); never re-derived in this tree, re-openable only inside a fresh
route-3 mint.
