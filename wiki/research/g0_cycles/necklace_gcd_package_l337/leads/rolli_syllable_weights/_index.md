---
name: research/g0_cycles/necklace_gcd_package_l337/leads/rolli_syllable_weights
desc: |-
  Literature lead: Rolli's split quasimorphisms (arXiv:0911.4234)
  are the exact template of the perpetuity lead's named attack --
  non-counting quasimorphisms from bounded odd weights on syllable
  exponents, defect bounded locally at the concatenation seam and
  modular in the weights, nonzero bounded classes. L37's (v, t)
  alphabet reads the word language's runs of the letter 1; the open
  work is rho/cone-dependent weights. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-19T01:45:17Z
---

# research/g0_cycles/necklace_gcd_package_l337/leads/rolli_syllable_weights

[[research/g0_cycles/necklace_gcd_package_l337/leads/_index|..]]

***

**Status: open.**

**Where it points.** The
[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/_index|perpetuity/quasimorphism
lead]] reduces to one question -- is there a bounded-defect function
on the word language that is twin-odd and has nonzero
homogenization? -- and names its own attack: weight a counting
quasimorphism by rho-dependent data, so that the class comes from
the free combinatorics while the twin-oddness comes from the
package, and then show the defect stays bounded. Published
mathematics already holds that template. P. Rolli, "Quasi-morphisms
on Free Groups", arXiv:0911.4234 [math.GR], 2009, constructs
non-counting quasimorphisms on free groups and free products by
splitting a word into syllables and weighting the exponents. Its
Section 2 weights every generator by one bounded odd sequence; the
two-weight form on the free group with basis {a, b},

  phi(a^{n_1} b^{m_1} a^{n_2} b^{m_2} ...) =
    sum_i lambda_1(n_i) + sum_j lambda_2(m_j)

for arbitrary bounded odd lambda_1, lambda_2 : Z -> R, is the case of
Section 4's free products with two copies of Z (Proposition 4.1 with
Remark (i), page 10; also Remark (i), page 5). Its explicit defect
bound, three times the larger sup norm of lambda_1 and lambda_2, is
in the proof of Proposition 4.1 (page 9), whose statement says only
that the map is a quasimorphism; the exact defect (Proposition 2.4) is
proved for one weight only. The weights map injectively to classes in H^2_b
(Propositions 2.2 and 4.2), so there are uncountably many linearly
independent nonzero classes, since the bounded sequences have
uncountable dimension; the print itself states the injectivity and
the infinite dimension of H^2_b (Corollary 2.3). The paper is carded
at [[../library/rolli_2009_quasimorphisms_free_groups/_index|Rolli
(2009)]], its arXiv v2 read with claims checked and proofs not
verified; the citation is tier-0 context -- read for navigation,
never verification -- and no standing moves along any edge here.

**What it rests on.** Three matches, each load-bearing.

(a) The defect proof is local at the seam and modular in the
weights. Concatenating two words disturbs only the boundary
syllables -- every interior summand is common to phi(u) + phi(v)
and phi(uv) -- so the defect is controlled by finitely many weight
values at the merged syllables, and the argument consumes only
boundedness and oddness of the lambda, never their formulas. On the
corpus's free word monoid there is no cancellation, only the
additive merge of equal-letter runs (the seam correction is
lambda(n + m) - lambda(n) - lambda(m), bounded by three times the
sup norm), so the defect argument transfers verbatim to the free
monoid -- and the escape hatch the host lead identifies, that
nonzero class is cheap exactly because the language is free, widens
from its single counting example to Rolli's uncountable non-counting
family.

(b) The syllable coordinates are corpus objects. The word language
over {1, 2} carries a canonical syllable decomposition -- run-length
coding -- and the corpus's cognate recoding is
[[theory/spine_potential/L37_vt_transition_structure/_index|L37's (v, t)
alphabet, whose trailing-ones coordinate reads the runs of the
letter 1 exactly: t >= 2 forces v = 1 with t dropping by one,
branching only at t = 1]], while letters v >= 2 remain singleton
symbols. The exponents of the 1-syllables, which Rolli's family
weights, are data the corpus already tracks per step; runs of a
repeated letter v >= 2 are not coded by t and are read off the word
itself.

(c) The host lead prices the weight choice, and only the weight
choice, as the open work. Bare run lengths are letter-sequence data,
which the twin flip leaves untouched, so a split quasimorphism in
bare lengths is twin-blind -- the counting horn of the host lead's
split. The open work is choosing lambda to read per-run cone/rho
data from the package (twin-oddness, in the host lead's
cone-sensitive sense) rather than bare lengths, which Rolli's proof
shape tolerates because it needs only boundedness and oddness of
the weights. What the family adds over the counting example is a
search space: the class survives arbitrary bounded odd weights, so
the hunt for a twin-odd member ranges over a function space, not a
finite list of counting patterns.

**What would upgrade it.** Instantiate a Rolli-type functional on
the corpus word language with rho/cone-dependent bounded odd
weights and run the host lead's pre-registered acceptance test:
defect bound argued on the full language, an exact twin-separating
periodic pair, and a nonadditive homogenized witness -- all three,
since any two are individually cheap. A candidate files its
twin-oddness through the
[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333
consumption battery]] before it is believed, per the host lead's
harness rule.

**Chain.** Toward G0: the host lead is this package's named route
to a sign-seeing bounded-cohomology instrument whose periodic data
are [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261 Theorem B's cycle
cores with their sign law]], feeding
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the cycle kill
L526]]. Navigation only: nothing here asserts standing, and the
instrument does not yet exist.
