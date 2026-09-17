---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction
desc: |
  Dead route: the forced-window reduction of the DIV face to a
  windowed coset-minimum lower bound. Both pointwise deciders are
  refuted -- the local 3^q family by scale, the global whole-prefix
  family by anchor coincidence -- and every finitary family cut dies
  on convergent realizers. Reopening condition: a non-finitary,
  divergence-only family cut. The exact dictionary and the design
  rule survive as instruments.
tags: []
sources: []
status: dead
created: 2026-07-29T13:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/evidence/_index|evidence/]]: Obstruction certificates for the dead route: the dictionary and
natural-scale-vacuity legs, the anchor-coincidence and
bracket-closure legs (C1-C4), and the realizability probe (C5) --
exact integers, stdlib only, deterministic; main.py runs all
three legs, exit 0 = the obstructions hold.

***

**Status: dead.** The route posed the DIV face's kill as a windowed
coset-minimum lower bound: weld the corset band's enemy forms
([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]],
[[theory/g2_divergence/div/L547_logarithmic_corset/_index|L547]] -- on an
infinite-run-mass orbit the mass rides ultra-short runs) to the
least-representative machinery
([[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]],
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]]), so that a
repulsion bound on windowed coset minima over an explicit family would
contradict the enemy's endpoint bound. Three obstructions, each with a
runnable certificate under `evidence/`, kill every decider of this shape that
is specified by finitary data. The lens verdict, stated once: on every family
constructed here, the pinch's archimedean side and its finite side either
live at incomparable scales or are the same integer -- there is nothing to
pinch.

**Obstruction 1 -- natural-scale vacuity (local 3^q family; dead outright).**
For a short run (dwell d < log2 j at block B_j), the run subword has length
tau <= d - 1 < log2 j, so 3^tau < 2^j by the doubling induction anchored at
3 < 4. Hence EVERY representative modulo the natural conductor satisfies
rep_{3^tau}(z) < 3^tau < 2^j, uniformly in z: a lower bound of any strength
beta(q) < 3^q on the
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]] window
minimum gives 3^{2k_f+1} beta(q) < 3^tau < 2^j, which can never contradict
the endpoint inequality 3^{2k_f+1} U(k_f) = m(w) + 5 < 2^{j+1} + 5. This is a
deterministic scale obstruction -- it survives ANY cutting of the family by
word conditions -- so the local decider is dead beyond repair, not merely
unproven. (Certificate: the `D4` legs of `evidence/util/verify_indep.py`.)

**Obstruction 2 -- anchor coincidence (global whole-prefix family; dead as
constructed).** The whole-prefix construction escapes the scale obstruction:
reducing the prefix identity 2^{A_n} x_n = 3^n x_0 + c_n modulo
D_n = |2^{A_n} - 3^n| gives x_n - x_0 == c_n 2^{-A_n} (mod D_n), an S-unit
conductor of logarithm comparable to the value scale, nonvacuous eventually
by [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s effective
measure. But its exponent window's representatives are 2^r h_n
(h_n = (x_n - x_0)/gcd(c_n, D_n)), strictly increasing under the window's own
no-wrap hypothesis, so the window minimum is attained at the anchor r = 0 and
IS the orbit datum h_n < 2^{j+1}: the two sides of the intended pinch are one
integer, and the reduction is circular. The bracket is closed -- the lower
face h_n >= 1 is exactly
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T3)'s defect floor (the
event is that tier-0 row's upper face in changed coordinates), the upper face
is x_n in B_j, definitional -- and the lifted smallness is a theorem about
ALL orbits ((x_n - x_0)/D_n < 720 x_0 n^{133/10} (2/3)^n unconditionally), so
no occupancy or multiplicity statement can price it either: within one orbit
each nondegenerate reduced conductor occurs once. (Certificates: the `C1`,
`C2`, `C3`, `C4` legs of `evidence/util/c1_c4_checks.py`.)

**Obstruction 3 -- realizability (every finitary re-anchoring; dead as
constructed).** The successor shape -- re-anchor by varying the word, not the
exponent (append G^k to a fixed prefix, window in k at the moving conductor
D(k) = |2^{A_0} 8^k - 3^{n_0} 9^k|) -- obeys the design rule below and has
the right scale, and it fails anyway: every probed window containing a
position realized by an actual integer orbit falsifies the needed bound
(19/19), and the unrealized windows fail at k = 0, which is the orbit's own
state -- obstruction 2 recurring. The mechanism is general: a family
specified by conditions a divergent orbit's prefix words satisfy must, if
those conditions are finitary (bounded windows of the word), also contain
initial segments of convergent orbits, which realize small representatives
and falsify any repulsion bound. (Certificate:
`evidence/util/probe_reanchor.py`.) The probed general mechanism is now a
theorem for every finite word:
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]]
(every finite nonzero parity word has a convergent positive-integer
completion) carries the realizability obstruction exhaustively, not
sample-wise.

**The design rule (survives as an instrument).** Any forced-window
construction must place the orbit's residue strictly inside the window, never
at its extremum -- a window anchored at the orbit's own residue has its
minimum at the anchor and cannot pinch. And by obstruction 3, the family's
defining conditions must be non-finitary: asymptotic, germ-scale, whole-tail
-- exactly the separator data
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] prices at unbounded
germ scales, over the aperiodic bulk above the periodic cores that
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]/L261 price.

**Reopening condition.** A non-finitary, divergence-only family cut: a
specification of coset-representative events that (i) provably contains a
divergent orbit's events, (ii) contains no event realized by any integer
orbit's initial segment, and (iii) whose deciding functional is not
comparable-from-below to the orbit value at tame endpoints and whose firing
condition is not of linear-corridor shape — the door program proved that
(i)+(ii) alone are satisfiable while buying nothing: a value-comparable
functional's cap is equivalent to the DIV face itself (the tautology fence,
on the [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|door]]'s
design-fence section, standing on L325(a)(e)'s counting), and
linear-corridor triggers never fire on the face (L326's O(N^{1/9}) tame
value cap). Meeting all three is the job; the surviving prosecution of
that object is the live map
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill]]
(its Psi functional), and the door owning the windowed bound is
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]].

**What survives, at lead strength.** (a) The exact dictionary: the run
endpoint congruence y == c_w 2^{-A} (mod 3^tau) with the carry
c_w = sum_i 3^{tau-i} 2^{A_{i-1}} as the exact +1 sign-site; every legal
internal word, after deleting at most two leading 2s and one trailing 1, is
empty or uniquely G^{k_0}F...FG^{k_f} (middle k_i >= 1 forced; k_f = 0
legal); fixing the prefix exponents gives the exact consecutive coset window
U(k) = rep_{3^q}(C 2^{-1} 8^{-k}) with period 2*3^{q-2} matching
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]](a). (b) The
run-count sharpening N_j(L) <= L(floor((2^j-1)/3^{L-1}) + 1), a factor-two
improvement of
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]](d)'s law at
dyadic blocks -- same exponent. (c) The location-threshold composition
recorded on
[[research/g2_divergence/div/logarithmic_corset_l547/leads/location_threshold_1_over_log3/_index|L547's
ladder]]. All dictionary legs are machine-checked under `evidence/`.

**How to verify.** `evidence/main.py` runs the three certificate legs
(exact integer arithmetic, stdlib only, deterministic; exit 0 = green =
the obstructions hold). Expected runtime: a few minutes.
