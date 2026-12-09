---
name: research/g2_divergence/b1
desc: |
  The b1 family, the structural stratum of the bad set B: the skeleton
  of B (forward closure, the verified floor, the B_div/B_cyc split) and
  the predecessor-pressure ladder giving root-uniform power-law lower
  bounds on backward-tree growth -- size floors, the theta_4 floor, KL
  ladder rungs 3 and 4, the faces-only pessimal exponent, the BS4
  excursion profile -- with the residue-cutoff route recorded as a
  no-go. Open: sharper exponents and what growth floors alone cannot
  certify.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-12-09T05:58:09Z
---

# research/g2_divergence/b1

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/b1/asymptotic_size_floor_l83/_index|asymptotic_size_floor_l83/]]: Approaches to two gaps in L83's x^0.84 bad-set floor: its
Krasikov-Lagarias LP constants are numeric, not exactly certified, and
its effective leg excludes cycle roots. The doors seek an
exact-rational LP feasible point (k = 3, then k = 11) and an
effective floor covering B_cyc. The leads read one k = 3 certificate
as a debt shared with L148 and L175, track its external
mechanization, find two of the cycle-root door's three routes in
Applegate-Lagarias 1995, and compose them into one program.

[[research/g2_divergence/b1/b_floor_theta4_l191/_index|b_floor_theta4_l191/]]: Lifting L191's certified bad-set floor exponent 41/64 via higher
root-uniform predecessor-counting rungs through Step 4'. Since the
congruence-cover k >= 5 tail is fenced at L149, the one lead reads
Applegate-Lagarias 1995's tree-search method (minorant vectors on pruned
depth-k trees plus Chernoff bound, no truncation loss) as a rung
mechanism outside that fence; printed depth-30 exponent 0.654717 is a
literature float awaiting exact re-derivation.

[[research/g2_divergence/b1/bad_set_structure_l9/_index|bad_set_structure_l9/]]: Open gap of L9: density(B) = 0, via B = union of PredTree(m) over
never-dipping m > 2^68. Live door needs a within-window tree bound plus
a +1-specific excursion-control invariant; residue-class/scaled-cutoff
and annealed Kesten tree routes are dead. Leads test non-realization
tools (Furstenberg slicing, Erdos ternary digits) after
choice/compactness failed, and read Applegate-Lagarias majorant for
within-window alien-tree bounds (excursion wall untouched).

[[research/g2_divergence/b1/bs4_excursion_profile_l192/_index|bs4_excursion_profile_l192/]]: Inputs for running L192's excursion demand -- every divergent Syracuse
orbit needs max_{j<p} R_j > p^(5/6)/(4.947 x_0) for all p -- against
described divergence candidates. Two leads supply candidate profiles:
the published excursion record tables (Oliveira e Silva, Roosendaal)
to calibrate the bar and probe the corridor band, and the
repeated-random-walk extremal laws (Lagarias-Weiss,
Kontorovich-Lagarias, Sinai) as model profiles. The demand is
necessary only; passing it admits nothing.

[[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/_index|faces_only_pessimal_exponent_l150/]]: Attacks on L150's faces-only pessimal exponent theta* in (407/1024,
51/128), showing parity menus, 2-of-3 sterility, and upper-face counts
alone cannot certify a predecessor floor > 51/128. The one door tried
rereading generating function f as friendliest placement to lower the
pessimal floor; the realization lemma and exact certificates refute it
and its f_min successor (closed attack). Successor claims: L161
(refuted) and L173 (surviving certificates).

[[research/g2_divergence/b1/kl_ladder_rung3_l148/_index|kl_ladder_rung3_l148/]]: Raising L148's k = 3 predecessor floor exponent 149/256. The open door
keeps the advanced s = 1 term the certificate truncates: the
untruncated 18-class Perron value ~0.611262 matches
Krasikov-Lagarias's gamma_3 to six decimals, and the identity
"untruncated C-native supremum = gamma_k" is a lemma target, blocked
by the monotone y-induction format. The deeper-residue door became the
k = 4 rung L149; its k >= 5 tail fades as increments decay x0.366 per
rung while class counts triple.

[[research/g2_divergence/b1/kl_ladder_rung4_l149/_index|kl_ladder_rung4_l149/]]: Open questions on L149's k = 4 predecessor floor exponent 41/64. One
door seeks an empirical control exercising Lemma F at shifts s > 21 of
smax = 54 (sole stated verification limit). The other weighs k = 5:
mechanical from k = 4, but certified increments decay x0.366/rung while
certified-vs-gamma_k gap grew 0.0147 -> 0.0292 -> 0.0485/level, so
truncated format may cap below gamma_k -- measure k = 5, 6 in floats
first.

[[research/g2_divergence/b1/power_law_size_floor_l81/_index|power_law_size_floor_l81/]]: Strengthening L81's bad-set floor N_B(x) >= (1/4) (x/(3m+1))^(9/40),
lifted by any root-uniform predecessor floor via the floor-agnostic
mod-3 bridge. theta_ladder consumes sharper rungs (L104 at 27/64 to L191
at 41/64); density_clash aims at theta -> 1 (positive lower density of
B), clashing only with open density(B) = 0 (L9's gap), fenced by
covariance obstruction and two-track witness, with excursion control as
+1-specific candidate input.

[[research/g2_divergence/b1/predecessor_floor_sharpened_l52/_index|predecessor_floor_sharpened_l52/]]: Improving L52's k = 2 predecessor floor exponent 27/64. Constant-polish
door tracks three mechanical slacks -- J = 2 truncation (J = 3 frontier
~0.4350), advanced-term delta lag, rationalization margin -- all below
untruncated k = 2 supremum ~0.4366. Finer-class-systems door removes
min-over-lifts loss at deeper 3-adic levels; k = 3, 4 became L148, L149,
while unbuilt k >= 5 faces diminishing returns.

[[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/_index|residue_cutoff_route_nogo_l54/]]: After L54's no-go on residue-class/scaled-cutoff upper bounds for
predecessor-tree membership, one door pursues the surviving route:
within-window bound plus a +1-specific (sign-blind certificates fail at
measured scales), relabeling-aware excursion-control invariant in L10's
drift language taming the ~0.40 escaping membership. Also open: whether
a non-conjugate fake tunes the escape constant, and if this fence, L53,
and L49 share one missing invariant.

[[research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/_index|root_uniform_predecessor_pressure_l40/]]: Ways past L40's root-uniform predecessor floor exponent 9/40. One door
inventories proof undercounts (worst-case charging, sterile rays/even
nodes, single-level counting); its class-tracked branch became
L52/L148/L149, leaving only a 2D ray-mass count to move theta.
Literature-transfer door imports Krasikov-Lagarias 2003's 0.84 via
Pred_T subset Pred_C at cost of an ineffective threshold (Thm 6.1) or,
effectively (Thm 2.2), a T-cycle target exclusion.

[[research/g2_divergence/b1/sharpened_power_floor_l104/_index|sharpened_power_floor_l104/]]: Ways to lift L104's bad-set floor exponent 27/64 further through the
same floor-agnostic bridge from L81. The one door records what a next
rung takes: inside the k = 2 class-system architecture only
~0.013-0.015 of exponent remains (a float-grade measurement; a rung
like 55/128 is plausibly certifiable), so a material lift needs a k =
3 architecture -- which the ladder rung L148 later supplied, with
L149 at k = 4 above it, consumed at L190 and L191.

***

The b1 family is the structural stratum of the bad set: its skeleton and the
predecessor-pressure ladder giving root-uniform power-law lower bounds on
backward-tree growth, with the residue-cutoff route recorded as a no-go. The
live doors are sharper exponents and the question of what growth floors alone
cannot certify.
