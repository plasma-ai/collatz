---
name: research/models_computation/weak_proper_interpretations/affine_growth_boundaries
desc: "Periodic finite numerals, residue phases, uniform expansion and orthogonal drift give exact filters without a general affine classification."
tags: []
sources: []
created: 2026-10-27T23:04:00Z
updated: 2026-10-28T04:59:07Z
---

# research/models_computation/weak_proper_interpretations/affine_growth_boundaries

## Place in the boundedness argument

The [[research/models_computation/weak_proper_interpretations/signed_affine_construction|affine construction sketch]]
seeks one actual digit representation z(1)=s, z(2m+b)=A_b z(m)+c_b
and a positive definite Q such that W(n)=L(n)+Q(z(n)) is weak on
every native shortcut edge. Its properness is structural. No maps
and four actual companion invariant sets are supplied.

The results below restrict that construction, at author standing.
They neither prove boundedness nor show that every weak proper value
has such a finite representation. In particular, an obstruction to a
representation is not an obstruction to bounded positive orbits.

## Periodic words retain their actual prefix phase

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_index|Periodic transport and residue spans]]
give a literal finite-integer comparison. For a block w of length t,
value a, and D=2^t-1, suppose 0<a<D and 3a is not divisible by D.
After at most two bottom blocks the carry becomes j*=floor(3a/D).
For a fixed suffix u,

    3(p w^k u)+2=(3p+j*) (w')^(k-tau) u',

where w' has value 3a mod D. This is a comparison of actual positive
integers with their actual leading prefixes.

If the homogeneous digit matrices are invertible on their reached
span V, the eventual subspaces V(3^j,c) stabilize at some finite
level J. They need not equal V: the exact representation
X(n)=e_(n mod9) has common dimensions 9,3,1,1,... . There is no
effective bound on J or rule for declaring a finite observed plateau
final. A sufficient condition for all phases to equal V is that each
digit matrix be a polynomial in every positive power of itself.
Unipotence and the stated absence of power resonances imply this.

At a stabilized level, the spectral rate of a block is defined on its
prefix phase using a power that preserves that phase. Weakness gives
a one-sided comparison under

    (w,c) -> (w',3c+j*).

Equality follows on cycles of this combined map. A cycle of block
values alone need not close the prefix phase. Fixed suffix factors
can also erase growth when singular: diag(0,1) kills the growing
e1 direction after diag(2,1)^k. Dropping either qualification would
turn a necessary filter into an unsupported exclusion.

Under residue blindness, the homogeneous word radii agree around
the multiplication-three block cycles. The alternating boundary
word supplies the separate inequality

    rho(B_01|V) >= max(rho(B_0|V),rho(B_1|V))^2.

Thus expansion on the pure-one word also forces expansion on a
boundary word. Cycle rates equal to one do not themselves prove
polynomial growth or boundedness of arbitrary products.

## The expanding reduction and its missing converse

[[theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/_index|Uniform expansion and common conformal layers]]
are excluded or removed under explicit quantitative hypotheses.
If every inverse word product has norm at most C sigma^(-length),
sigma>1, and rho(A1)<sigma^(log_2 3), no weak quadratic format exists.
The actual finite segments 2^k-1 -> ... -> 3^k-1 and the occurrence
of every finite leading binary pattern in their endpoints force
a uniformly convergent inverse-product series to vanish on every
continuation. Both digit maps must then fix s, which fails 3->5.

A common rho-conformal quotient, rho>1, is removed if the full
all-ones source states are O(rho^k). For a common conformal top
subspace, all lower products must have a uniform bound
C eta^length with 1<eta<rho. The normalized upper series then puts
every actual state in one affine graph. The invariant reached
affine hull has smaller dimension, and restricting and completing
Q restores the same weak format.

Neither reduction supplies its own structural hypotheses.
Individual lower generator radii do not supply a uniform product
bound: the two shears (1,2;0,1) and (1,0;2,1) each have radius one,
while their product has eigenvalue 3+2sqrt(2)>4.
A varying invariant bundle has no proved affine-hull reduction here.

The open rigidity route would need to pass from all required
periodic rate relations to a common conformal layer together with
the full-source or uniform slower-product bound. A conformal flag
without those bounds would not finish the reduction. No such
rigidity implication is established.

Its finite first test is retained in L8297: all 729 three-state
weighted permutation pairs with six logarithmic weights in
{-1,0,1} are filtered by whole-space cycle equalities at lengths
3,5,7,8,10,12. The counts are 171,34,11,11,11,11; every survivor
is a common scalar times permutations after diagonal conjugacy.
These are **unclipped linear** equalities. A common positive
rescaling removes clipping but does not establish residue
blindness. This tests that equality system in a finite family;
it neither excludes the unshifted critical family nor proves
rigidity from general combined-phase inequalities. Numerical
fits and a finite successful filter have no all-length force.

## Orthogonal drift needs the full native inequalities

[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_index|Orthogonal affine obstructions]]
exclude every commuting orthogonal pair and every pair in dimension
at most two. If v is the fixed component of the odd translation,
long odd tails give

    <v,z(3m+2)-z(m)> <= ||v||^2.

Complement tails give

    <v,P_bar(3h)v> <= <v,P_bar(h)v>.

In the commuting and two-dimensional cases these force R0 v=v.
The even tails then produce a scalar digit value with an impossible
positive cycle. This includes irrational planar rotations.

The implication from complement tails alone to a common fixed
drift is
[[theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_index|false in dimension five]].
Let R1 send e_r to e_(2r mod5), R0 send it to e_(2r+1 mod5),
and v=e0. Then P_bar(h)v=e_(h mod5), so every displayed tail
comparison is equality, although R0v!=v. Centering v by subtracting
the common fixed vector does not repair the inference.

Full native covariance does exclude that fixed pair. Positive
rational weights on 63 actual edges have zero length balance and
Gram sum diag(0_10,P^T P), P=I+R1+R1^2+R1^3. Weakness forces
P c1=0, hence bounded odd affine powers and failure of properness
on the all-ones segments. Two other fixed pairs have 20- and
34-edge certificates: a three-cycle with a transposition, and
rational rotations about distinct axes with cosine 3/5. Each
certificate is for the specified Euclidean readout, arbitrary
seed and translations. Keeping the matrices fixed while changing
the quadratic form is not covered.

The [[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|native carry-variance theorem]] supplies a general exclusion when the
three-carry cross-moment operator has spectral radius less than one.
Its variance argument uses actual leading prefixes and bounded conditional
first moments; no parity-decorrelation hypothesis is inserted.
[[theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_index|All O(3) pairs]] are excluded by classifying peripheral sections in the
irreducible case and treating the reducible odd drift directly.

Above dimension three, peripheral sections can occur. The modulo-five
pair restricted to its four-dimensional sum-zero space supplies an exact
example. The
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale theorem]]
nevertheless excludes every orthogonal affine quadratic format. It retains
the actual initialized covariance support and turns a one-sided weak bound
into zero rewards on every finite path. Signed multiplication-by-three
cycles then contradict odd drift. The
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|resonant-carry first tests]]
retain narrower potential identities and the precise limits of assuming
strict contraction. The all-dimensional exclusion is author-recorded.

## Construction boundary and next concrete tests

The singular critical branch excludes zero rank at most one (L8288), all
two-dimensional unipotent odd maps (L8289), and maximal odd degree for
idempotent zero maps (L8290). The
[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_index|cube-zero projection theorem]] excludes arbitrary dimensions, ranks,
seeds and translations when P^2=P and (A_1-I)^3=0. Its positive
covariances do not assume that the readout kernel is invariant.
The [[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|fourth-power-zero projection theorem]]
extends this boundary to (A_1-I)^4=0 with four different exact native
identities. Their direct reuse at order five has an explicit counterexample.
[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_index|Jointly nilpotent homogeneous increments]] are excluded at every finite
degree by a different arithmetic endpoint argument.

The remaining singular candidates include nonidempotent zero maps in at
least three dimensions and nilpotency orders above four for idempotent zero
maps. [[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|Reached-space visibility]] supplies necessary periodic comparisons
without making every ambient mode visible. A surviving state map must
then satisfy full PSD covariance constraints and all four actual
comparison invariants. No such map and invariant sets are supplied.

For isometries, [[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_index|a uniform phased-product contraction]] supplies an exact arithmetic
boundary for a parity-gain argument. The gain estimate remains open;
[[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_index|fixed-cycle averaging is false]]. The native carry-variance theorem
bypasses that step for its strict-contraction class. The
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale exclusion]]
bypasses it for all orthogonal pairs, using
[[theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_index|the common-drift exclusion]]
for the nonzero-mean case. The separate parity-gain assertion remains open.

For expanding maps, [[theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_index|explicit twisted Fourier decay]] gives the actual-offset lower bound
under a positive Perron form, invertibility and comparable readout. The
necessary averaged inequality forces 1<rho<=2, leaving that interval and
the all-length conformal rigidity input unresolved. Finite periodic
examples, residue-observability counterexamples, and exact carry evaluation
are in the [[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|arithmetic continuation sketch]].

Every branch retains the finite numeral of one positive integer. Changing
starts between identities is not a divergent native orbit. Constants
remain weak on bounded 3x-1 and 5x+1 cycles; global weak properness for
either control would need its own boundedness premise.
