---
name: research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home
desc: |
  Open lead: the Collatz branches compose inside Aff(Z[1/6]),
  whose natural home is the horocyclic product of the
  hyperbolic plane with the 2- and 3-adic trees -- the nonabelian
  object whose translation quotient is exactly L66(4)'s solenoid.
  The +1 survives as the boundary coordinate; the tree and height
  data are provably twin-blind, which is both the lead's sign-site
  and its first fence.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T22:47:23Z
---

# research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home

[[research/wall/foundations/no_affine_linearization_l66/leads/_index|..]]

[[research/wall/foundations/no_affine_linearization_l66/leads/sarithmetic_affine_home/evidence/_index|evidence/]]: Machine evidence for the S-arithmetic affine home lead, on words
with letters in {1, 2, 3}: the product-formula height check and
the twin-identity of the height layer on all 9,840 of length at
most 8 and both signs, the axis endpoint = periodic core
identification with its sign law on the first 2,000 of them, and
the twin cycle transport checks.

***

**Status: open.**

Every Collatz word w = (e_0, ..., e_{k-1}) composes to the affine
map x -> a x + b with a = 3^k/2^E and b = rho(w)/2^E, E the letter
sum: an element of Aff(Z[1/6]) = Z[1/6] semidirect {+-2^i 3^j}.
Embed it diagonally in Aff(R) x Aff(Q_2) x Aff(Q_3). The archimedean
factor Aff(R)^+ IS the hyperbolic plane -- the ax+b group with a
left-invariant metric -- and Aff(Q_p) acts on the (p+1)-regular tree
with Busemann displacement -v_p(a) log p. Three facts, all exact
(machine-checked by evidence/main.py, both signs, on the words with
letters in {1, 2, 3}: facts 1 and 2 on all 9,840 of length at most
8, fact 3 on the first 2,000 of them -- every word of length at
most 6 and part of length 7):

1. **The horocyclic balance is the product formula.** The three
   Busemann heights of a word are log|a| = k log 3 - E log 2,
   E log 2, and -k log 3, and they sum to zero for every word and
   both signs. The "horocyclic product" constraint is not a design
   choice: it is the defining relation of the S-arithmetic lattice,
   satisfied automatically.
2. **The height data is the b-blind coefficient layer.** It depends
   on the word only through (k, E), hence is identical for 3n + 1
   and 3n - 1. This is
   [[theory/models_computation/L48_b_blindness_theorem/_index|L48]] in
   geometric coordinates: any invariant of this geometry built from
   tree or height data alone fails the twin acceptance test by
   construction, since 3n - 1 has the inhabited positive cycles at 5
   and 17 whose exponent words are letter-for-letter the words of
   the 3n + 1 cycles at -5 and -17.
3. **The archimedean seat is the axis endpoint.** For a != 1 the
   word's map is a hyperbolic isometry of H^2 with axis from
   infinity to x*(w) = rho/(2^E - 3^k) on the boundary -- exactly
   [[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] Theorem B's periodic
   core (in L337's D = 2^E - 3^k convention). Its SIGN is an order
   datum on the archimedean boundary that neither tree sees, and
   L261's sign law reads: supercritical words have negative axis
   endpoints, their twin transports positive. "The volume of a
   point" is replaced by position on the boundary circle.

**Relation to the wall.**
[[theory/wall/foundations/L66_no_affine_linearization/_index|L66]](4)'s
solenoid Sigma_6 = (R x Q_2 x Q_3)/Delta(Z[1/6]) is the quotient of
this object by its translation subgroup; the annihilation theorem
says abelianizing trivializes the cocycle. Keeping Aff rather than
its translation quotient is therefore the minimal category change
the
[[research/wall/foundations/no_affine_linearization_l66/doors/nonabelian_home/_index|nonabelian-home
door]] asks for, and it names where the cocycle lives: the
translation coordinate, read on the archimedean boundary as the axis
endpoint. What this does NOT discharge: clause (3) of the
[[research/wall/foundations/no_affine_linearization_l66/doors/remark2_repair/_index|repair
specification]] demands the cocycle be a non-coboundary on the
eventual compact object, and that can only be evaluated once clause
(1)'s object exists -- at the group level the cocycle is
tautologically a coboundary via the unbounded transfer x -> x, so
what stands here is strictly the category fact: the one known
annihilation mechanism (the abelian quotient) cannot act on this
home. Clauses (1), (2) and the rigidity mechanism are untouched and
open: no closed invariant subspace carrying the parity-selected
dynamics has been built, the independence of the second expanding
direction along such a subspace is unproved (L66(3)'s slaved fiber
is the failure to beat), and no theorem here concludes anything
pointwise on the positive-integer trace.

**Pairing price, and the regularity class the obligation needs.**
The height balance of fact 1 is a product-formula pairing, and
[[research/wall/foundations/no_affine_linearization_l66/leads/livsic_direction_grave/_index|the
Livsic direction grave]] prices that shape: any height or
product-formula pairing evaluates the trivial algebraic class, so it
reproduces the window that produced it -- the mechanism behind
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]]'s
self-referentially-vacuous verdict. The consequence for this entry's
upgrade condition is a sharpening, not a new obstruction. In the
algebraic category phi = id always solves the coboundary equation,
so the +1-class is zero there and "non-coboundary" can do no
separating work; the clause is a statement only RELATIVE to a
regularity class of primitives -- continuous or Holder, bounded,
positive -- and an instrument that does not name its class has not
stated the obligation. Stating it needs the comparison, not a single
group: with H^1_reg = Z^1_reg/delta(C^0_reg) for a regularity class
reg, what the conjecture asks about is the kernel of the map
H^1_reg -> H^1_alg -- the classes carrying a primitive that exists
algebraically but not regularly.

**The axis endpoint has three names and one value.** The grave
records the Livsic obstruction at a word w as
phi(x_w) = rho_w/(2^p - 3^k); that is fact 3's axis endpoint
rho/(2^E - 3^k), which is
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] Theorem B's periodic
core. The conventions bridge exactly: a Syracuse letter e_i expands
to one odd T-step and e_i - 1 even ones, so a k-letter word of
exponent sum E is a T-parity word of length p = E with k ones, and
the affine constant is the same integer. So the Holder class of the
Collatz cocycle IS the cycle-core inventory, and any instrument
reading this entry's Archimedean coordinate is pinned at periodic
words to the recorded cycle values -- a calibration the instrument
must meet before it can claim to separate anything. evidence/main.py's
H3/H4 legs already exhibit the values (1, -1, -5, -17 at 3n + 1;
1, 5, 17 at 3n - 1).

**One requirement contains the other.** The grave reopens only with
a transpose-direction rigidity mechanism -- a theorem concluding
pointwise statements on the integer trace from global or
cohomological hypotheses -- and that is exactly the third leg of this
entry's upgrade condition. It is not the whole of it: this card also
demands an Aff-equivariant instrument that reads the boundary
coordinate and separates the twin cycle words, and the grave asks
neither. So the grave's condition is a strictly necessary component,
and any instrument built here inherits the grave's reason for
pessimism about it -- Kalinin's classical direction runs the other
way, a citation to verify at corpus grade before load-bearing use.
Discharging the grave's leg would not discharge this card's
obligation; failing it would sink both.

**Reformulation grade: weaker-but-informative.** Constructing the
geometry implies nothing about Collatz and refutes nothing in L66;
the bridge obligation is the whole repair specification. Adjacent
recorded ideation must be read first: the S-arithmetic
cusp-excursion lead and the anti-diagonal fiber-cocycle lead on
[[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_tower/_index|L527's
tower door]], and the Busemann-point entry on
[[research/spine_potential/no_divergent_orbit_l529/doors/unexplored_leads_cross_gap/_index|L529's
cross-gap door]], and the placement of this amenable pole against
its paradoxical counterpart -- Kohl's CT_{2,3}(Z), where the
parity-branching piece structure closes into a group -- on
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|L526's
ambient sandwich lead]]. No novelty is claimed for the geometry (horocyclic
products of trees with H^2 and S-arithmetic affine lattices are
standard machinery); only its use against this wall is untested.

**Upgrade condition.** Build an Aff(Z[1/6])-equivariant instrument
that reads the boundary coordinate (not the heights), separates the
twin cycle words, and yields a statement about integral points; or
prove that no such instrument exists in this category, which would
extend the wall.
