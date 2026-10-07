---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy
desc: |
  Open door: census constancy -- the measured D2-collision census
  (five sigma_1 states carrying six collision events in the swept
  boxes) is constant in every measured range and conjectured
  constant; the sharpest single kill-or-confirm numerical target the
  exact-cover program leaves. Includes the second-implementation
  and D2-grading-projection attack recipes.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:47:55Z
---

# research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/_index|..]]

***

**Target.** Decide whether the D2-collision census is constant: in
the swept boxes, exactly FIVE sigma_1 states collide in D2 (six
collision events; one state holds three D2 classes). The companion
one-generation phenomenon (a constant straggler set for the
pure-lattice keys of the boundary-consumption system, L133) shows
the same shape. Constancy is conjectured, not proved; L163
guarantees nonemptiness of the growth, and its thinness remark
explains why sweeps see few collisions (deciding bands of phase
width about 2^(-m')/v) -- but nothing bounds the census from above
or pins its membership. The census figures are measured, not
asserted: the `evidence/main.py` of
[[theory/g2_divergence/c1/L163_affine_filtration_growth/_index|L163]]
sweeps one box (x = 100003, full mode) and prints its count of
colliding sigma_1 states as unasserted information, and the other
swept boxes are not recorded on this page or on L163.

**Why it is the sharpest target.** A proved constancy (or a proved
census formula) would be the first UNIFORM statement about how the
affine filtration's growth is distributed -- exactly the kind of
depth-uniform control the missing-ingredient characterization says
any exact-cover completion must carry. A refutation (census grows
along some box sequence) would kill the strongest reading of the
measured constancy and re-scope the growth conjecture's
quantitative side.

**Attack recipes.** Two are recorded in the earlier record
(unexecuted there): (i) Census second implementation: an independent
re-implementation of the census over independently chosen boxes --
constancy of the five states across genuinely new ranges is the
cheapest kill-or-confirm. (ii) D2-grading versus projection: test
whether the five colliding states survive under the coarser
projections of D2 (drop the grandchild window data, then the drops)
-- if collisions die under projection, the census is a
grading artifact; if they survive, the states are honest. A third is
corpus synthesis, not the earlier record's: (iii) the
realization machinery of
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]] applied
per censused state: each collision event sits at an off-lattice
pivot; constancy would follow from a per-state window analysis
showing exactly one pivot family per state realizes at every scale.
