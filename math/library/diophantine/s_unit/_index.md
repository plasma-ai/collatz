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
updated: 2026-07-25T02:49:47Z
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
