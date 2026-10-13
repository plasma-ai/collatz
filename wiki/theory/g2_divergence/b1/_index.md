---
name: theory/g2_divergence/b1
desc: |
  Structural foundations of the bad set and the predecessor-pressure
  ladder: B's skeleton and floor, the parity-word calculus above it,
  and root-uniform lower bounds on backward-tree growth.
tags: []
sources: []
created: 2026-07-23T20:36:25Z
updated: 2026-10-13T12:04:38Z
---

# theory/g2_divergence/b1

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104_sharpened_power_floor/]]: L104 (sharpened power-law size floor): the L81 statement at
theta = 27/64 -- a nonempty B forces an odd m in S_V with
N_B(x) >= c_* (x/(3m+1))^(27/64) for all real x >= 3m+1, c_* an
explicit certified rational (~3.7372e-3). L81's floor-agnostic
mod-3 bridge consuming the sharpened root-uniform predecessor
floor (L52) at the even root 3m+1; exponent rises 0.225 ->
0.421875, exact crossover vs L81 at x/(3m+1) ~ 1.87e9. Proved;
map: C.

[[theory/g2_divergence/b1/L105_odd_step_size_law/_index|L105_odd_step_size_law/]]: L105 (SL(eps), odd-step size law): (i) each branch node has the
unique odd C-preimage (z-1)/3, pinned just below z/3; (ii) exact
backward-chain law v_r = 2^(E - r alpha) v_0 times a drift
correction -- upper face, Cap-1, integer-W Cap-2 (repaired: the
frozen real-W face is refuted by chain (17, 11)), SL(eps)
packaging; (iii) window 2^E v_0 > 3^r; (iv) cousin covariance
with flipped correction sign for 3n-1. Proved; map: C.

[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10_parity_words_above_floor/]]: L10 (parity words above the floor): under the charter map C, orbit
parity words avoid 11; the substitution 1 -> 10, 0 -> 0 bridges T-
and C-words; each finite admissible prefix is realized by one full
residue class mod 2^t (infinite-word realization fails); the exact
drift identity with a floor cap and an integer-W distinct-values
cap; the divergent odd-density window [log2/log6, 1/2], unbounded
drift; cycle densities pinned within 2^-70 below the edge. Proved;
map: C.

[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_index|L11_divergent_aperiodic_parity/]]: L11 (divergent orbits have aperiodic parity words): under the
charter map C, a positive orbit's parity word is eventually
periodic iff the orbit enters a cycle; divergent orbits therefore
carry aperiodic words. 3n+1-specifically, an eventually periodic
word with an expanding repeating block (3^a > 2^e) is realized by
NO positive orbit at all -- a 2-adic valuation blowup -- while on
3n-1 the cycle through 5 sits exactly on an expanding fixed point:
the exclusion is +1-specific. Proved; map: C.

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148_kl_ladder_rung3/]]: L148 (k = 3 ladder rung): on the charter map C, every root m not
divisible by 3 has P_m(x) >= c_3 (x/m)^(149/256) for all real
x >= m, with c_3 ~ 3.09e-5 an explicit certified rational -- the
third rung of the predecessor-pressure ladder, lifting L52's 27/64
to theta_3 = 149/256. Mod-27 class system (18 fertile classes,
exact child residue mod 9, min over three mod-27 lifts),
exact-rational Perron certificate at lambda = 2^(149/256).
Proved; map: C.

[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149_kl_ladder_rung4/]]: L149 (k = 4 ladder rung): on the charter map C, every root m not
divisible by 3 has P_m(x) >= c_4 (x/m)^(41/64) for all real
x >= m, with c_4 ~ 1.06e-12 an explicit certified rational -- the
fourth ladder rung, lifting L148's 149/256 to theta_4 = 41/64 =
0.640625, above Krasikov-Lagarias's untruncated k = 3 value.
Mod-81 class system (54 fertile classes, exact child residue
mod 27, min over three mod-81 lifts), exact-rational Perron
certificate at lambda = 2^(41/64). Proved; map: C.

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150_faces_only_pessimal_exponent/]]: L150 (faces-only pessimal exponent): the faces-only
predecessor-counting inventory (worst-case p = 2 parity forcing,
2-of-3 sterility at kill-smallest placement, upper-face counting
only) has a unique critical exponent theta*, certified in
(407/1024, 51/128); M(21/32) < 0.5003 and M(27/64) < 1 -- no
faces-only floor at any exponent above 51/128. Kill-smallest is
the termwise-minimum placement, so the bracket is the
any-placement floor. Proved; map: C.

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_index|L161_true_pessimal_exponent/]]: L161 (true pessimal exponent -- REFUTED AS STATED): the claim that
theta*_min in (293/1024, 147/512) is the true pessimal faces-only
critical exponent. The claim's shift menu {4, 6, 8, ...} is not the
map's backward technology (menus start at shift 1 or 2), so its
f_min = (z^6+z^8)/(1-z^6) is an unrealized sub-inventory and the
true any-placement floor is L150's (407/1024, 51/128), strictly
above. The certificate layer survives; successor: L173.

[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173_canonical_pessimal_fence/]]: L173 (canonical pessimal fence): the four-leg canonical-fence
packaging of the pessimal faces-only inventory -- placement-minimum
mechanism over the full placement inventory; the any-placement
FLOOR crossing certified in (407/1024, 51/128); channel arithmetic
149/256 minus the floor bracket = (47/256, 189/1024); and the
(293/1024, 147/512) crossing of (z^6+z^8)/(1-z^6) fenced as a fact
about an UNREALIZED sub-inventory. Successor packaging of L161's
surviving certificate layer.

[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189_regime1_window_discrepancy/]]: L189 (Regime-I theorem): every divergent positive Syracuse orbit
has prefix ratios R_j = 3^j/2^{e_j} unbounded above -- any
one-sided band R_j <= 6^W is contradictory past a certified
p*(x_0, W), and the running max obeys the corridor
max_{j<p} R_j > p^(5/6)/((4947/1000) x_0) at every p. Consequence:
no divergent positive C-orbit has window discrepancy bounded
above -- every divergent positive C-orbit is regime I. Proved;
map: Syr, C consequences via the bridge lemma.

[[theory/g2_divergence/b1/L190_b_floor_theta3/_index|L190_b_floor_theta3/]]: L190 (B-floor at theta_3 = 149/256): if B is nonempty then there
is an odd m in S_V with N_B(x) >= c_3 (x/(3m+1))^(149/256) for all
real x >= 3m+1, c_3 an explicit certified rational (~3.087e-5) --
L104's two-line Step 4' with the ladder rung L148 substituted for
L52; exponent rises 27/64 -> 149/256. Exponent-complete
calibration, never a wall separator (L102). Proved; map: C.

[[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191_b_floor_theta4/]]: L191 (B-floor at theta_4 = 41/64): if B is nonempty then there is
an odd m in S_V with N_B(x) >= c_4 (x/(3m+1))^(41/64) for all real
x >= 3m+1, c_4 an explicit certified rational (~1.0614e-12) -- a
nonempty bad set forces near-x^0.64 growth, the strongest
certified in-corpus B-floor at exponent grade; L104's two-line
Step 4' with the k = 4 ladder rung (L149) substituted.
Exponent-complete calibration, never a wall separator (L102).
Proved; map: C.

[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_index|L192_bs4_excursion_profile/]]: L192 (extremal regime-I excursion profile): the corridor of
L189(2) read as a kill-only instrument -- every divergent positive
Syracuse orbit must satisfy max_{j<p} R_j > p^(5/6)/((4947/1000)
x_0) at every p, a running max against a growing curve, so record
excursions must recur at multiplicative cadence forever. A
NECESSARY pre-gate for any described divergence candidate: it is
sign-blind by shape and can only kill, never admit. Proved;
map: Syr.

[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40_root_uniform_predecessor_pressure/]]: L40 (root-uniform predecessor pressure): on the charter map C,
every root m not divisible by 3 has P_m(x) >= (1/4)(x/m)^(9/40)
for all real x >= m -- absolute constants, no exceptional roots,
no convergence input. Mod-9 fertility window + embedded binary
subtree; the whole proof reduces to 2^14 <= 3^9 and
22^9 <= 2^80. Sterile roots (3 | m) genuinely fail (logarithmic
count). Base rung of the predecessor-floor ladder. Proved;
map: C.

[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52_predecessor_floor_sharpened/]]: L52 (predecessor floor sharpened): on the charter map C, every
root m not divisible by 3 has P_m(x) >= c_* (x/m)^(27/64) for all
real x >= m, with c_* ~ 3.74e-3 an explicit certified rational --
the 27/64 lift of L40's 9/40 floor. Mod-9 class system with
min-over-lifts, ray-block box-closure recursion, monotone
y-induction, exact-rational Perron certificate at
lambda = 2^(27/64). Second rung of the ladder. Proved; map: C.

[[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53_relabeling_covariance/]]: L53 (relabeling covariance of counting floors): a uniform-theta
counting floor #(S cap [1,x]) >= c(x/q)^theta transfers under any
strictly increasing relabeling phi of bounded linear distortion,
with the SAME exponent theta and constant c(2 lambda)^(-theta).
Method fence: uniform-theta floors alone cannot separate genuine
dynamics from relabeled fakes, so a +1-specific basin-density
input must break relabeling covariance. Proved.

[[theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/_index|L54_residue_cutoff_route_nogo/]]: L54 (route no-go): no residue-classes + scaled-cutoffs UPPER
system (mod-3^h class state + size floors, any cutoff schedule)
certifies the predecessor-tree closing inequality
Memb_m(x) <= h(m) x. Channels: excursion escape (~0.40 of
membership escapes any cutoff tree, sign-blind), scale
non-propagation (honest systems degenerate to trivial bounds --
load-bearing), blind-boundary inflation (~3^h/2), sign-blind
calibration on real 3n-1 alien trees. Proved as modeled.

[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81_power_law_size_floor/]]: L81 (power-law size floor): a nonempty bad set B forces power-law
growth -- there is an odd m in S_V such that
N_B(x) >= (1/4)(x/(3m+1))^(9/40) for all real x >= 3m+1. The
mod-3 bridge (S_V oddness, fertility of 3m+1, Pred(3m+1) inside
B) chains L9's bad-set structure into L40's root-uniform
predecessor floor. The corpus's first "nonempty B forces
power-law size" theorem; constants absolute. Proved; map: C.

[[theory/g2_divergence/b1/L82_sharpened_cycle_window/_index|L82_sharpened_cycle_window/]]: L82 (sharpened cycle-pinning window, map C): every nontrivial
C-cycle has odd-letter density in [log2/(log6 + 1/(3V)),
log2/log6), V = 2^68 -- strictly narrower than L10(d)'s window,
the strictness certified by the integer inequality 4 < 6. A free
consequence of L10's density window and cycle pinning over the L9
floor: the two lower edges cross, and the crossing is exact.
Proved.

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83_asymptotic_size_floor/]]: L83 (asymptotic size floor at 0.84): a nonempty bad set B forces
N_B(x) >= x^0.84 for all sufficiently large x -- the refereed
literature exponent, imported from Krasikov-Lagarias 2003 through
a three-step bridge to the T-successor target m'' = (3m+1)/2 of
the S_V witness. Part (b) is unconditional but ineffective; part
(c) is effective for all real x >= m'' but conditional on B_div
nonempty, with numeric-LP-grade constants. Proved; maps named
per part: B is C-defined, cited counts are T-counts.

[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9_bad_set_structure/]]: L9 (bad set structure): under the charter map C, the bad set B
(orbits never reaching 1) is forward-closed, sits entirely above
the verified floor V = 2^68, and splits as B_div ⊔ B_cyc --
divergent orbits tend to infinity, cyclic ones ride nontrivial
C-cycles above V. Every B-orbit passes through its minimum, giving
B nonempty iff S_V = {m > V : sigma_T(m) = infinity} is nonempty
and B = union of predecessor trees rooted in S_V. Proved; map: C,
with T/Syr bridges.

***

The b1 family is the structural bedrock of the divergence question:
L9 fixes the bad set's skeleton (forward closure, the verified floor,
the B_div/B_cyc split), L10 and L11 develop the parity-word calculus
above the floor (drift identity, caps, aperiodicity of divergent
words), and the predecessor-floor ladder opening at L40 gives
root-uniform polynomial lower bounds on backward-tree growth.
