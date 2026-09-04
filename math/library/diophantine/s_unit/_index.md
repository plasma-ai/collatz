---
name: library/diophantine/s_unit
desc: |
  S-unit equations and multiplicative-group Diophantine analysis:
  the Bugeaud-Corvaja-Zannier gcd upper bound for a^n-1 and b^n-1
  and the Corvaja-Zannier height lower bound at S-unit points --
  the subspace-theorem school's control of gcd's shaped like
  gcd(rho, 2^A - 3^K) -- plus Stewart's superlinear lower bound for
  the greatest prime factor of Lucas and Lehmer numbers. Levin's
  blowup gcd/Vojta theorems are cataloged reference-only (no open
  copy exists).
tags: []
sources: []
created: 2026-07-25T02:26:23Z
updated: 2026-09-04T06:53:36Z
---

# library/diophantine/s_unit

[[library/diophantine/_index|..]]

[[library/diophantine/s_unit/bugeaud_corvaja_zannier_2003_gcd_upper_bound.pdf|bugeaud_corvaja_zannier_2003_gcd_upper_bound.pdf]]:
Bugeaud-Corvaja-Zannier (2003): the subexponential upper bound gcd(a^n-1,
b^n-1) < exp(epsilon n) via the Schmidt subspace theorem.

[[library/diophantine/s_unit/corvaja_zannier_2005_height_sunit_points.pdf|corvaja_zannier_2005_height_sunit_points.pdf]]:
Corvaja-Zannier (2005): height lower bounds for rational functions at S-unit
points -- the general moving-target form of the gcd bound.

[[library/diophantine/s_unit/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf|evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf]]:
Evertse-Schlickewei-Schmidt (2002): uniform bound on the number of
nondegenerate solutions of linear equations in n variables from a
multiplicative group of finite rank.

[[library/diophantine/s_unit/stewart_2013_divisors_lucas_lehmer.pdf|stewart_2013_divisors_lucas_lehmer.pdf]]:
Stewart (2013): the greatest prime factor of Lucas and Lehmer numbers grows
superlinearly -- effective primitive-divisor rank supply.

***

## Card catalog

### bugeaud_corvaja_zannier_2003_gcd_upper_bound.pdf

Yann Bugeaud, Pietro Corvaja, and Umberto Zannier, *An upper bound for the
G.C.D. of a^n - 1 and b^n - 1*, Math. Z. 243 (2003) 79-84 (author copy from
Bugeaud's Strasbourg page, converted from his posted PostScript; 4 pp.). Proves
gcd(a^n - 1, b^n - 1) < exp(epsilon n) for multiplicatively independent a, b and
all large n, by the Schmidt subspace theorem — ineffective but of exactly the
shape the corpus keeps meeting. Feeds
[[g0_cycles/L372_area1_shell/doors/bcz_gcd_upper_bound/_index|g0's two-defect
frontier reading of gcd(rho, 2^A - 3^K) as a moving-target gcd bound, on L372's
bcz_gcd_upper_bound door]],
[[g1_tower/L379_break_rewrite_dissolved/doors/break_ledger/_index|g1's
break-ledger door, where deficit funding is the 2-part of 3-power expressions]],
and
[[wall/adelic/L221_deep_agreement_rigidity/doors/wild_places_obstruction/_index|the
wall's wild-places obstruction, whose per-word route is a factorization black
box at corner scale -- nothing computes v_p(Delta) for Delta = 2^p' - 3^q']].
All three prospective: only L372's door names this machinery.

Read status: claims checked — the Theorem (multiplicatively independent integers a, b >= 2, every epsilon > 0, n sufficiently large, gcd(a^n - 1, b^n - 1) < exp(epsilon n)) and Remark (5)'s ineffectivity clause read against the held copy at L568's periodic_conductor_order_import lead, which records the hypothesis walk and the exact non-fit (fixed bases, one shared exponent) it consumes; author-recorded and owed a fresh-context check; every other consumer (L372's bcz_gcd_upper_bound door and demand_set frontier lead, L219's chim_wild_prime_cap lead, L526's s_unit_ascent_path route, L527's clearance_carry_perimeter_rail and band_return_seed_floors routes, L527's valuation_axis_ceiling lead) names the theorem's shape only; proof not verified.

### corvaja_zannier_2005_height_sunit_points.pdf

Pietro Corvaja and Umberto Zannier, *A lower bound for the height of a
rational function at S-unit points*, arXiv:math/0311030v2 (2004;
published Monatsh. Math. 144 (2005) 203-224; 18 pp.). Generalizes the
gcd bound to height lower bounds for rational functions evaluated at
S-unit points, via the subspace theorem — the moving-target machinery
in its general form, still ineffective. The companion to the
Bugeaud-Corvaja-Zannier bound on the same doors:
[[g0_cycles/L372_area1_shell/doors/bcz_gcd_upper_bound/_index|g0's
two-defect frontier / bcz_gcd_upper_bound door on L372]],
[[g1_tower/L379_break_rewrite_dissolved/doors/break_ledger/_index|g1's
break-ledger door]], and the wall's wild-places obstruction pricing
(see the card above). Prospective on all fronts except L372's door,
which names the machinery.

Read status: claims checked — Corollary 1 (Gamma a finitely generated subgroup of G_m^2(Q); for multiplicatively independent pairs (u, v) in Gamma, h((u - 1)/(v - 1)) ~ h(1 : u : v) as max{h(u), h(v)} -> infinity) read against the held copy at L568's periodic_conductor_order_import lead, which records why the height form is cited rather than the introduction's integer gcd statement (Theorem 1's exceptional subtorus translates do not arise for multiplicatively independent pairs) and consumes only the reachable ord -> infinity substatement; author-recorded and owed a fresh-context check; the Main Theorem and Theorem 1 are named, not read, by the remaining consumers (L372's bcz_gcd_upper_bound door, L527's valuation_axis_ceiling lead, L526's s_unit_ascent_path route) — the 'Corvaja–Zannier Main-Theorem data point' of L527's band_return_seed_floors route is the Acta Math. 193 (2004) rational-approximation paper, not this one; proofs not verified.

### stewart_2013_divisors_lucas_lehmer.pdf

C. L. Stewart, *On divisors of Lucas and Lehmer numbers*,
arXiv:1008.1274v1 (2010; published Acta Math. 211 (2013) 291-314;
18 pp.). Proves that the greatest prime factor P(u_n) of the n-th
Lucas or Lehmer number exceeds n exp(log n / 104 log log n) for large
n, resolving Schinzel's 1962 question and Erdos's 1965 conjecture;
the engine is p-adic linear-forms estimates applied to primitive
divisors. Specialized to u_n = 3^n - 2^n this is the superlinear
P(3^m - 2^m) bound whose unextracted thresholds are
[[g0_cycles/L80_primitive_part_effectivity/doors/coprime_base_points/_index|g0's
recorded stopping point on L80's coprime-base-points door]] and the
Stewart-grade rank supply for
[[g0_cycles/L372_area1_shell/doors/level_uniform_certificates/_index|L372's
level-uniform certificates door]]; on the wall's
wild-places side it is the primitive-divisor control companion to the
Bugeaud-Corvaja-Zannier gcd bound (factorization of 2^p' - 3^q').

Read status: claims checked — display (2) (Zsigmondy / Birkhoff–Vandiver as restated by Stewart: for integers a > b > 0 and n > 2, P(a^n - b^n) >= n + 1) read against the held copy at L75, which consumes it as one citable carrier of its primitive-divisor backbone and checks the (2, 1, 6) exception (P(63) = 7 = 6 + 1) against it; Theorem 1 / display (8) (P(Phi_n(alpha, beta)) > n exp(log n / 104 log log n) for n > C, C effectively computable in omega(alpha beta) and the discriminant of Q(alpha/beta)) is restated with its effectivity clause at L568's periodic_conductor_order_import lead and L526's mixed_exponent_prime_frontier route and named as unextracted-threshold rank supply on L80's coprime_base_points door and L372's level_uniform_certificates door, but no consumer walks its hypotheses on (alpha, beta) — that read stays owed; author-recorded; proofs not verified.

### evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf

Jan-Hendrik Evertse, Hans Peter Schlickewei, and Wolfgang M. Schmidt,
*Linear equations in variables which lie in a multiplicative group*,
Ann. of Math. 155 (2002) 807-836 (author preprint from Evertse's Leiden
page; 33 pp.). For a subgroup Gamma of finite rank r in (K*)^n over a
field of characteristic 0, the equation a1 x1 + ... + an xn = 1 has at
most exp((6n)^{3n}(r+1)) nondegenerate solutions in Gamma — the
uniform finiteness theorem for S-unit equations in n variables.
[[g0_cycles/L184_cycle_subsum_nondegeneracy/_index|The nondegeneracy
floor L184 proves in-tree]] is the stated input of
[[g0_cycles/L372_area1_shell/doors/two_defect_frontier/_index|g0's
two-defect frontier and its genuinely new 4-term S-unit problem, on
L372's frontier door]], the theorem's n!-floor specialization is
consumed verbatim at n = p - 1 by
[[g0_cycles/L238_wedge_census_pin/_index|L238's Lemma-4.5 scoping]],
and the four-term S-unit word family behind
[[spine_potential/L526_no_nontrivial_t_cycles/doors/new_arithmetic/_index|the
spine's new-arithmetic door (L526), whose named next stratum --
the two-defect corner/straddle four-term family -- nothing yet
prices]].

Read status: claims checked — Theorem 1.1 (Gamma <= (K^*)^n of finite rank r over an algebraically closed field of characteristic 0; at most exp((6n)^{3n}(r + 1)) nondegenerate solutions of a_1 x_1 + ... + a_n x_n = 1, uniformly in the coefficients) transcribed from journal page 808 of this frozen copy (SHA-256 pinned) at L611 together with the preceding definitions and the following coefficient-uniformity paragraph, and that transcription survived L611's fresh-context adversarial pass (tier 1); the introduction's n = p - 1 lower-bound example (permutations of -zeta - ... - zeta^{p-1} = 1, A(n, 0) >= n!) read and scoped verbatim at L238's proof appendix; the nondegeneracy convention alone is consumed by L184; L220's contrast and the S-unit doors and leads (L5's s_unit_subspace_recast, L372's two_defect_frontier, L526's new_arithmetic, L580's ess_uniform_count) name the count only; proofs not verified — imported as published.

### levin_2019_gcd_vojta_blowups (reference only)

Aaron Levin, *Greatest common divisors and Vojta's conjecture for
blowups of algebraic tori*, Invent. Math. 215 (2019) 493-533 (doi
10.1007/s00222-018-0831-z). No file held: the paper was never posted
to arXiv, the journal version is Springer-paywalled, and the author's
Michigan State page links only a read-only Springer SharedIt copy
(rdcu.be/8ANE). Note the title: it is "blowups of algebraic tori",
not "of projective space". Proves gcd inequalities for multivariable
polynomials evaluated at S-unit arguments and cases of Vojta's
conjecture for blowups of toric varieties -- the strongest
moving-target gcd theorems in print, subsuming the
Bugeaud-Corvaja-Zannier and Corvaja-Zannier bounds held above. The
declared first test of
[[g0_cycles/L372_area1_shell/doors/bcz_gcd_upper_bound/_index|g0's
bcz_gcd_upper_bound door -- write the exact quantifier gap between
Levin's strongest moving-target theorem and the staircase-sum
statement -- consumes this text]]; the door names Levin (Invent.
2019, incl. moving targets) verbatim.

Read status: unread — no copy held, so nothing has been read against the text; the corpus consumes only the name and shape of its gcd inequalities for polynomials at S-unit arguments, on L372's bcz_gcd_upper_bound door (whose declared first test — the exact quantifier gap between Levin's strongest moving-target theorem and the staircase-sum statement — is the read this card owes) and as a named member of the moving-target family on L527's clearance_carry_perimeter_rail and band_return_seed_floors routes and L526's s_unit_ascent_path route; L372's demand_set frontier lead quarantines the Levin row as unopened; an open prior-art debt.
