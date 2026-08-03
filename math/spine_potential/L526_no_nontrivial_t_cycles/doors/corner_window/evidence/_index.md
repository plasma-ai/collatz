---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence
desc: |
  Machine evidence for the corner_window door's pages — one
  subdirectory per page, stdlib-only exact engines, each page names
  its expected printed terminal line.
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-08-01T08:59:47Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/_index|block_compression/]]: The block_compression page's engines (stdlib, exact): Lemma A on
1387 block configurations (block_compression.py), the analogue and
sub-octave occupancy rows (suboctave_fast.py), the corner comb
family with the max-gap ladder (corner_comb_family.py), the exact
IFS covering check and N_occ bound (ifs_interval.py), the depth-20
hardened rows (ifs_depth20.py), the P(n) prefix census through
n = 32 (prefix_entropy.py), the comb-family membership theorem
checks with planted control (comb_membership.py), and the
full-modulus congruence identity on 252,568 words over four cells
(full_modulus_congruence.py) — the last is the check of the
full_modulus_exponential_congruence lead.

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/_index|carry_collapse/]]: The carry_collapse page's engines (stdlib, exact): main.py — the
collapse identity on 40 genuine q-shortcut closed words (6,568
contiguous cyclic factors, 3,258,446 ordered factor pairs), both
parity-cylinder decoders, rotation linearity, the terminal run law
and block-regrouped product identity as collapse consequences, the
n0 = 46 window pricing with the r = 1/2/3 cylinder exhibit, the
interior-factor price, and the kill-test regression over the door's
four recorded dead ends, with four controls (one verdict-flipping
re-run on a planted orbit); resolution_addendum.py — carry
injectivity exhaustive to length 18 with the decoder round-trip,
the exact coupling unit -3^{-K} S mod Delta at three cells with the
cell relation, the certified corner brackets (Theta, Delta >
2^{A-74}, c* maximality, the count margin), and the bounded
degree-2 probe, with five verdict-flipping controls. Both print
status=pass. profile.json / profile_B.json — the 2.13 attack
record's two 184-block counting-admissible window-live corner
profiles (witness data; standalone checker is a named debt on the
full_modulus lead).

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/_index|degree_two_carry_forms/]]: The degree-two decision page's engines (stdlib, exact integer /
Fraction arithmetic; each takes an output directory, writes
report.json, prints checks=N failures=0 then status=pass): main.py
— the fixed-partition trichotomy (fiber separability at 6
partitions, unit-difference triples, planted nonzero remainder
nonzero at every grid point, proj Z == pivot-realizable, the corner
no-wrap arithmetic, the vacuity-trap dimension counts; 13 checks, 4
controls); adaptive.py — the local-adaptive closure (sublanguage
separability, the K_i >= 2 boundary exact across 77 cells, the
frozen degeneration; 7 checks, 3 controls); granularity.py —
Theorem E at (2,4), (3,6), (5,8), twin (7,11) across 5 predicates
each with exclusion == not-P exactly, Corollary E-prime, Theorem F
on a genuinely global fiber plus the empty-fiber vacuity witness;
15 checks, 6 controls; crosscheck.py — method-independent set
equality of the universal wall on Z/35, Z/49, Z/7, identity (1)
exact over Z, closing censuses, position-DP separability; 14
checks, 2 controls; corner_sign_certificate.py — certified
exact-rational enclosure: Delta > 0 at the corner and
2^(A-74) < Delta < 2^(A-73); 5 checks, 2 controls;
quadratic_wall.py and independent_division_check.py — the 2.14
ATTACK engines (56 + 11 checks; three genuine verdict-flipping
controls — even_modulus and anchor_mislabel are vacuous as
controls, per the page's section 10 honesty note).

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/full_modulus_m2/_index|full_modulus_m2/]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/mcld_program/_index|mcld_program/]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/moving_cofactor_saturation_wall/_index|moving_cofactor_saturation_wall/]]: The moving_cofactor_saturation_wall page's engines (stdlib, exact
integers): main.py -- the concatenation identity exhaustively, the
moving-modulus target equivalence, Result 2 on every in-hypothesis
cell with a <= 15 and odd u < 48 (114 cells) plus b = 1..4 cells, both
ingredients re-derived, the beyond-bar non-cover at (8,5,13), the
joint-conductor form, Result 5 on real trajectories (600 rotation rows,
5,808 endpoint equivalences, 5,000 adjacent-collision rows), and every
corner constant of Result 4 recomputed from K, A, X*; expected terminal
line RESULT: PASS. profile_family.py -- the 68-profile real witness
family re-derived from the block rule (t = 4..71; the t = 3 boundary
excluded by the window cap alone); expected terminal line RESULT: PASS.

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall/_index|padic_depth_wall/]]: The padic_depth_wall page's engines (stdlib, exact; each takes an
output directory, prints one line per check, terminal line
status=pass): main.py — 19 checks: the corner side conditions from
(A, K, 92), the Delta > 2^(A-74) certificate by Mercator enclosure
cross-checked against libmpdec and L619's banked corner floor t_0
(23 digits), Theorem 1 at 49 cells/734 translation rows, Theorem 2
at 650 (cell, depth) pairs with the injectivity gap closed, Theorem
3 over 1600 (x, N) rows with bijectivity mod 2^n (n <= 12), Theorem
4's certificates (both binomial bounds n <= 29, the exact worst-block
inequality), Theorem 5 over 37,002 congruence rows with the real
cycles and branching counts, Theorem 6's greedy witness at every
depth m <= 11, the cone read's structure-blindness control, and the
twin split with its side condition. resolve_check.py — the
independent fourth implementation, 12 checks: series-free/ln-free
certificates (square-and-compare log bits + directed-rounding
integer-sqrt chain reproducing the certificate, t_0, and T < X*),
top-position-recursion enumeration, Theorems 1-6 on fresh data
(exact saturation at the A = 6m boundary; content-blindness at a
different cell and modulus), Theorem 4's safe constants pinned both
directions, and Theorem 7 (growth lemma exhaustive at M <= 11,
DP-image covering at all cells a <= 24 plus targeted cells to
M = 37 including composite 25 and 35, the cube construction at
s = M-1, the (8,5) at M = 13 non-covering control).
sieve_calibration.py — the 15 reachable analogue cells with A <= 24
(Section 5a): true cycles by orbit simulation, 2-adic survivor
counts at every depth, full-depth 3-adic survivors (report.json's
tail_only field), reachable-set sizes, and the head/tail synergy
test.

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/relative_phase_wall/_index|relative_phase_wall/]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/signed_residual_carry/_index|signed_residual_carry/]]: The signed_residual_carry page's check: independent_recheck.py
(stdlib, takes an output-dir argv) rebuilds the carry language from
the defining rule to length 12, checks lift/dynamics/terminal on
51,870 real orbit prefix states both signs, closure membership on
47 closed orbits, all 15 twin cycle representatives from the
integers, and the corner comparisons at Decimal 300/500. Expected:
"INDEPENDENT RECHECK PASS: 0 failures" (21 checks).

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision/_index|universal_crossing_collision/]]: The universal_crossing_collision page's engines (stdlib, exact
integers): main.py -- N1 on 1,309,404 real crossing pairs (557,053
sharing a factor), N2's bounds and adjacent specialisation, N3's
run-length identity, N4 on 3,000 conductor vectors, N6's parity
criterion on 963,487 pairs; controls `defect` and `n4` each exit 1;
expected terminal line RESULT: PASS. third_check.py -- a fully
independent second battery (own harness and RNG): N1/N6 on 250,075
fresh pairs, the v_3(L_r) formula on 400 trajectories, an independent
lcm-waste implementation, the exact corner pricing arithmetic; expected
terminal line RESULT: PASS. p1_multiplicity_check.py -- the
completion-side constant on 16 toy cells (3-free C in [1.002, 1.091];
3-part C up to 2.83). lcm_waste_check.py -- the Mertens waste table,
three populations x five values of r (~3 min).

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify/_index|verify/]]: Adopted keeper legs from non-author verification cycles of this
door's pages -- durable copies of verification evidence that
otherwise rides only node scratch. relative_phase_wall_epsilon_
keeper.py: the avoid-side epsilon certificate of relative_phase_wall
re-derived by the root countersign's disjoint route (stdlib decimal,
120 digits cross-checked at 150: g = A ln2 - K ln3 > eps/(1-eps)
with eps = 2^-74 + 2^-100, ratio 1.681305), covering the leg the
steward harness's hit-side control never exercised; discriminating
control --control eps73 (one bit stronger, must fail) exits 1.

***
