---
name: research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction
desc: |
  Open lead: the fair shortcut recursion is a Kesten perpetuity at
  E[A]=1 with tail exponent 1, and the twin primitive is -X. The direct D-sign
  Rademacher candidate is dead: its defect is delta(sgn D), a bounded
  coboundary. The affine structure group is amenable, while its free word
  semigroup still supports counting quasimorphisms. Open conjunction:
  twin-odd, bounded defect, nonzero class. Tier-0 lead material.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T22:29:34Z
---

# research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction

[[research/g0_cycles/necklace_gcd_package_l337/leads/_index|..]]

[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/defect_and_coboundary|defect_and_coboundary]]: Proofs for the settled sub-results: the D-sign defect is
delta(sgn D), hence a bounded coboundary; its ladder-Wronskian orientation
law and failed immediate repairs; the amenable ax+b structure group and its
character alpha; twin-odd class-zero and twin-blind nonzero-class examples;
and the exact Kesten-Goldie boundary hypotheses. Tier-0 support; the open
question remains on the lead card.

[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/evidence/_index|evidence/]]: Machine evidence for the perpetuity/quasimorphism lead: the exact
kill test for the D-sign deformed-Rademacher defect (coboundary
identity and 2-cocycle sweep, homogenization witness scan, the
nine ladder Wronskian pairs, four twin cycle-word calibrations),
the ax+b structure-group battery, the counting-class and sgn-rho
cheap halves, the named-correction obstructions, and the exact
Kesten-Goldie boundary certificates.

***

**Status: open.**

**Mechanism.** The stationary real primitive of the size cocycle is
a Kesten perpetuity X = AX + B with
E[A] = (1/2)(3/2) + (1/2)(1/2) = 1 exactly, so the Kesten-Goldie
tail exponent is kappa = 1: Cauchy-type 1/t tails, infinite mean.
Two consequences.

(a) Consonance: 1/t tails make logarithmic density the natural
scale -- a mechanism-level account, held nowhere else in this tree,
of why Tao's almost-all theorem (arXiv:1909.03562, in the library)
lands in logarithmic density.

(b) Refutation: the recursion is linear, so the twin's primitive
(B -> -B) is exactly -X in law -- the entire Bernoulli-generic
layer is odd under the sign flip. No stationary, measure-theoretic,
or generic-cocycle instrument sees the sign-site; a sign-seeing
instrument must be cone-sensitive -- positivity, bounded/ordered
cohomology, quasimorphisms. Cone data in the sense of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] and
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]],
distinct from the letter-order "order data" of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]], which is
proved sign-blind.

**Boundary applicability, pinned.** For the fair shortcut-branch
recursion (A, B) = (1/2, 0) or (3/2, 1/2), the elementary
hypotheses of the cited implicit-renewal theorem hold exactly:
E[A] = 1; E[log A] = (1/2) log(3/4) < 0, so the drift contracts;
E|B| = 1/4 < infinity; and with m(s) = (1/2)(2^(-s) + (3/2)^s) one
has m(0) = m(1) = 1 with m strictly convex and m(1/2) < 1, so
kappa = 1 is the unique positive root of E[A^kappa] = 1. The two
logarithmic atoms are centered-nonarithmetic: their exponent
vectors (-1, 0) and (-1, 1) in the (log 2, log 3) basis have
determinant -1, so they are Q-linearly independent and cannot share
a lattice h Z. The two branch fixed points 0 and -1 differ, giving
nondegeneracy. Per the cited theorem the stationary perpetuity then
carries a nonzero positive C/t tail, and B -> -B couples the twin
as exactly -X. The renewal theorem is imported at its published
hypotheses, not established here.

**Precedent.** The Rademacher quasimorphism on PSL(2, Z), whose
periodic data are the Dedekind sums with a reciprocity law along
the Euclid/CF ladder (Barge-Ghys) -- the one classical
bounded-cohomology object over a shift-like flow with arithmetic
periodic data.

**The observation.** The host package is already the Collatz analog
of that reciprocity data. The mediant covariance
D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v) is the identical bilinear law
as rho's concatenation, so (rho, D) are twin 1-cocycles with the
same twist -- one GL(2) cocycle whose determinant is {2,3}-smooth
-- and the ladder Wronskian
rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j + p_{j-1} - 2} is a
Dedekind-sum-shaped reciprocity along the CF ladder of log2 3. The
periodic data a candidate quasimorphism must reproduce are
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] Theorem B's cycle
cores with their sign law.

**The direct Rademacher transfer is settled, and it dies.** Write
alpha(w) = E(w) - |w| log2 3 for the log-slope of a word. Then
sgn D(w) = sgn alpha(w), and alpha is exactly additive under
concatenation, so the prescribed deformed-Rademacher defect
c(u, v) = sgn(D(u) D(v) D(uv)) satisfies, by the scalar sign
identity sgn(xy(x+y)) = sgn x + sgn y - sgn(x+y),

  c(u, v) = d(u) + d(v) - d(uv),   d(w) = sgn D(w).

The primitive d is bounded by 1, so this defect is a *bounded*
coboundary and its class vanishes; every other primitive is d + h
for an additive h, and since d(w^m) = d(w), every homogenization is
that h. No nonadditive witness pair exists. On adjacent standard
words the defect meets the ladder exactly but only in orientation,
c(s_{j-1}, s_j) = -sgn(rho_j D_{j-1} - rho_{j-1} D_j) = (-1)^(j+1),
discarding the whole dyadic valuation p_j + p_{j-1} - 2. The named
immediate repairs fail too: restriction to an admissible
sublanguage keeps the same bounded primitive; the (rho, D)-Wronskian
sign is not an ordinary 2-cocycle, failing already at the triple
((1), (1), (2)); log|rho/D| is exactly power-invariant and
unbounded; and log2 rho - E has defects tending to infinity along
u_n = (1)^n, v_n = (2)^(2n). This meets the letter of the
previously recorded kill test for that candidate -- but the
candidate is fixed by the twin flip (rho -> -rho fixes D), so it is
not the sign-seeing instrument the refutation half above requires,
and its death closes the direct transfer, not the entry. See
[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/defect_and_coboundary|defect_and_coboundary]].

**Why it dies, structurally -- and why that is not this entry's
death.** The affine word maps assemble into the upper-triangular
package M(w) = [ [3^{|w|}, rho(w)], [0, 2^{E(w)}] ] with
M(uv) = M(v) M(u); equivalently w -> F_w^+ lands in the ax+b group,
with slope lambda(w) = 3^{|w|} / 2^{E(w)} = 2^(-alpha(w)). That
structure group is solvable, hence amenable, so it carries no
bounded-cohomology class at all, and its characters factor through
the abelianization: the slopes form a rank-two lattice and the
translations lie in the commutator subgroup, so its real characters
pull back to the span of |w| and E(w), with log lambda (that is,
alpha) one of them. The Rademacher precedent draws its power from
PSL(2, Z) having infinite-dimensional second bounded cohomology;
this package's structure group has none. So any package-built
instrument that *extends to that structure group* homogenizes to a
combination x|w| + y E(w) -- rho-blind, twin-fixed, class zero --
and the death of the D-sign candidate above is the visible shadow of that
fact rather than an unlucky choice.

The escape is that the word semigroup sits inside that group
freely. The package map w -> (|w|, E(w), rho(w)) is injective on
words, so M(W) is a *free* sub-semigroup of the solvable group it
generates, and a bounded-defect function on M(W) need not extend to
that group -- indeed it usually does not. Counting functions make
this concrete: on the word monoid over {1, 2}, phi(w) = the number
of occurrences of the factor 12 has defect bounded by 1, and its
homogenization is non-additive, with phibar((1)) = phibar((2)) = 0
but phibar((1, 2)) = 1. Nonzero bounded-cohomology class is
therefore cheap on this language, exactly because the language is
free.

Two remarks follow, and together they are the entry's real
difficulty. First, injectivity means "built from (rho, D)"
constrains the *formula* and not the function class: every function
on words already factors through the package, so that phrase cannot
narrow the search. Second, the two supplies of instruments are
disjoint in precisely the wrong way. Instruments with nonzero class
are the counting ones, and those read only the letter sequence --
which the twin flip leaves untouched -- so they are twin-blind.
Instruments that are twin-odd must depend genuinely on rho, and
those funnel back through the ax+b structure group, whose
characters are the combinations of |w| and E(w). The gap between the two is where a surviving
candidate has to live.

The same split in group coordinates is the design law of
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|L526's
ambient class-transposition sandwich]]: closing the parity-branching
dynamics into a group sandwiches it between the amenable affine
shadow Z[1/6] semidirect Z^2, where instruments are mean-blind --
this ax+b funnel seen from the ambient group -- and the paradoxical
class-transposition pole, where the paradox destroys exactly the
cone/positivity data in which the sign lives -- the counting side's
letter-sequence blindness in group dress. Its twin fence (the
end-swap n -> -n conjugates the 3n + 1 data to the 3n - 1 data
inside the same group germ, so no invariant of the abstract group
type alone can decide the sign) restates the twin-blind horn at the
ambient group, and it supplies the gap's free non-amenable object --
F_2 inside CT_{2,3}(Z), via
[[../library/bleak_salazar_diaz_2013_free_products_thompson_v/theorem_1_1|Bleak and Salazar-Diaz]]
-- without posing the gap's question. That citation is carded
(claims checked in the arXiv version only; proof not verified):
F_2 = Z * Z is Theorem 1.1 at K_1 = K_2 = Z, an instance the
paper's introduction files as a previously observed, obvious fact
although its arXiv abstract counts the countable non-abelian free
groups among what it shows embed in V, and CT_2(Z) = V is Kohl's
identification, not the paper's. The two entries hunt one gap
under one amenability kill and one twin-blindness fence.

The analytic depth of that amenability kill is recorded on
[[research/models_computation/b_blindness_theorem_l48/leads/mean_blindness_brick/_index|L48's
mean_blindness_brick, which runs the same wall three levels up the
amenable toolbox over the same affine group Z[1/6] semidirect Z^2
-- Z null for every invariant mean, every character factoring
through the drift (alpha in these coordinates), twisted spectra
twin-identical]]. So an instrument that funnels through the
structure group is blind at every averaged register, not only in
its bounded cohomology, and the escape has to stay on the free word
semigroup at every one of them. Navigation only: the brick is an
author-recorded lead, and no standing moves along the edge.

**What a surviving instrument must satisfy.** Three properties, and
the conjunction is what is scarce -- not any one of them:

1. twin-odd: it must change under rho -> -rho;
2. bounded defect on the word language;
3. nonzero class -- no bounded primitive.

Cone-sensitivity alone is cheap and empty. Because rho(w) > 0 on
every word, s(w) = sgn rho(w) is +1 on the +1 side and -1 on the
twin, so it separates the twins with defect identically 1 on the
+1 side and -1 on the twin -- delta of s itself, constant on each
side, a bounded coboundary of class zero. At the other extreme the
honest twin-odd package quantity, the fixed
point rho/D, is exactly power-invariant, so its homogenization
vanishes identically while its defect grows without bound along the
standard words. Between a bounded instrument whose class is zero
and an unbounded one whose homogenization is zero is precisely the
gap a surviving candidate must occupy.

Property 1 has a ready harness. "Conclusion changes under the twin
flip" is, in the wall's coordinates, the c-swap consumption test
[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333]] holds
at tier 0 in the live ledger as a machine-decidable property -- a flip
detector and an invariance detector with planted cross-fed controls,
plus the cleaning-shift table showing the sign datum cannot be
normalized away -- and that battery's roadmap asks for exactly this
candidate stream: any proposed sign-read runs both harnesses before it
earns theory investment. A candidate here files its twin-oddness
through the battery before it is believed.

**Relation to the dead route.** The
[[research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/_index|critical_hecke_mahler_cocycle]]
grave killed the CF-lane consumer: coefficient-size rewrites of
rho_j supply neither the (R-a) rung-availability nor the (R-b)
timing data into which L261's leg G2'-Z was refined, and the
deviation-block
structure is held by
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]]. Its
recorded obstruction and reopening condition do not price the
bounded-cohomology reading of the same package: this entry files
beside the grave, not as a reopening, and the instrument category
it names -- quasimorphisms on the word monoid -- is not the
consumer the grave buried. Nothing recorded here supplies (R-a) or
(R-b), and the settled D-sign result above is not a reopening of
that route. L261's leg G2'-Z is carried at every scale and
intercept by
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
(proved, tier 0), where (R-a) and (R-b) are dissolved, not proved;
L261 records that correction (2026-10-07).

**Upgrade condition.** The Kesten-Goldie applicability pin and the
direct Rademacher transfer are both discharged above; the entry no
longer rests on either, and the question it now carries is:

  Is there a bounded-defect function on the word language that is
  twin-odd and has nonzero homogenization?

Everything above narrows to that. A survival is an explicit such
instrument, with its defect bound argued on the full language, an
exact twin-separating periodic pair, and a nonadditive homogenized
witness -- all three, since any two of them are individually cheap.
The natural attack is to break the twin-blind/twin-odd split
rather than to work either side of it: weight a counting
quasimorphism by rho-dependent data, so that the class comes from
the free combinatorics while the twin-oddness comes from the
package, and then show the defect stays bounded. Kill test,
recorded in advance: this entry dies when every twin-odd
bounded-defect instrument on the word language is shown to have
zero bounded-cohomology class. A candidate whose defect factors
through alpha decides nothing here (it is class-zero through the
structure group), one that reads only the letter sequence is
twin-blind, and a sharpening of the ladder Wronskian coefficient
changes neither.
