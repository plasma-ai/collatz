---
name: research/g0_cycles/normalized_quotient_coupling
desc: "Couple both paid quotient depths, force ordinary balanced relations, and isolate the still-open closed-source carry selector."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:32:47Z
---

# research/g0_cycles/normalized_quotient_coupling

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/normalized_quotient_coupling/bounds|bounds]]: Exact height bounds, thin finite remainders, zero/base guards and the limits of local valuation arguments.

[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|evidence/]]: Exact input words and optimized replay of the finite coupling witnesses; all analytic and ordinary-selector limitations are explicit.

[[research/g0_cycles/normalized_quotient_coupling/transport|transport]]: Closed additive relations, delayed literal exits, adaptive packets and a tested four-way binary compression.

***

The target is exclusion of actual nontrivial positive ordinary binary cycles:
all literal odd-step exponents belong to {1,2}. This remains open. It is a
restricted part of L526, not coverage of arbitrary exponent words. The
arguments below are author-recorded; no independent review or strictly weaker
keystone classification is asserted.

## Source and consumers

For a primitive binary word e let K=|e|, A=sum e and D=2^A-3^K>0.
Its affine content is rho(e)=sum_i 3^(K-1-i)2^(sum_(h<i)e_h).
Native forcing means G=gcd(rho,D), c=D/G, X_i=rho_i/G. It gives a literal
positive 3x+c cycle; it does not give an ordinary source unless c=1.

At cuts before ones, t_j counts the following twos, tau_j=t_(j-1),
s_j=tau_j+1 and u_j=(X_j-c)/(2*3^tau_j).
[[theory/g0_cycles/L12358_binary_one_cut_quotients/_index|L12358 supplies
the positive odd normalized coordinates]] and
[[theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_index|L12544
retains their cyclic seam and conditional target reconstruction]]. In particular

    3^s_j u_j+c=2^(2s_(j+1)-1)u_(j+1),
    4^s_j u_j=3X_(previous cut)-c.

At c=1 all u_j=5 mod6. Both actual preceding depths must be retained in
a difference; raw phase stripping is not the same operation.

For any nonzero paid integral form, strip_6 removes all two and three
factors. An ordinary stripped value d<1 is impossible. If
v2(3d+1)=2 and 1<d<9, then d=1 mod8 gives an immediate contradiction;
equivalently the odd endpoints d,(3d+1)/4 have spacing two and difference
less than two. A positive integer below its least positive residue modulo
2^a3^b is likewise impossible. Zero forms and the literal base 1 require
separate treatment. Native windows of width 2c do not force equality.

## Editable argument

1. Normalize the same complete source at its actual one cuts: held.
2. Use its ordinary product, height and integer subset spacing to obtain
   a nonzero balanced relation at K>=4096, and one within s=1 or s=2
   at K>=32768. At K>=2^26 also retain
   every following-depth count. This is the explicit conditional
   [[theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_index|relation
   theorem]], using the published Rhin bound. No period floor is imported.
3. Transform that relation into the paid base-four carry vector of
   [[theory/g0_cycles/L12663_depth_balanced_integer_carries/_index|L12663]]:
   held, but possibly zero and with no smallness conclusion.
4. **[GAP 1]** Use the entire closed binary seam to select or replace the
   relation so that a nonzero stripped carry meets an integer/residue/return
   consumer. The local assertion is
   [[theory/g0_cycles/L12664_local_ordinary_carry_selection/_index|refuted
   even on one ordinary orbit]]. Count balance does not pay this link.
5. A second consumer is a shorter literal binary cycle from
   [[theory/g0_cycles/L12668_equal_cell_content_compression/_index|an
   admitted higher-arity content average]]. **[GAP 2]** Supply such an
   average or a different binary compression for arbitrary source counts.
   A smaller nonbinary cycle alone does not exclude the binary source;
   it would need global leastness over a larger class.
6. **[GAP 3]** Any use of the explicit large-K relation thresholds in a
   full exclusion must cover the remaining periods with a warranted argument.

The original pair family fails at native scope:
[[theory/g0_cycles/L12665_native_joint_pair_selector/_index|the complete
15601-row witness defeats all three fixed alternatives]]. A balanced triple
repairs that witness. Arbitrary native dissociation is also false, while
[[theory/g0_cycles/L12666_native_unit_gcd_dissociation/_index|G=1 does imply
dissociation]]. At c=1 the dual can have denominator D; the integer dual is
exactly what is lost. Neither failure refutes the ordinary target.

At all-period scope an ordinary-source contradiction selector would imply
ordinary binary exclusion through its consumer, and exclusion would imply
that selector vacuously. This does not classify a stronger native-word
helper as the same target or establish a strictly weaker hard step.

## Best next construction

Retain the full carry vector while varying the depth-and-count-balanced
relation under the full cyclic source. It already gives a stripped value
below c on closed sources where long midpoint transport fails. The next
test must distinguish these closed binary sources from the ordinary
open-orbit witness with stripped carry 5, and must handle all-zero carries
and the literal base. Requiring zero cofactor residue modulo D would restore
the integer dual, but its extra D boxes defeat the current counting proof.
The missing input is unknown, not a theorem of impossibility for this route.

The [[research/g0_cycles/normalized_quotient_coupling/transport|transport constructions]] test delayed exits, adaptive packets
and four-way content compression. The [[research/g0_cycles/normalized_quotient_coupling/bounds|height and guard arguments]]
retain thin subclasses and the exact limits of window counting. These tests
replace failed implications rather than certify a general selection theorem.

## Controls and integrality

The evidence admits positive 3x-1 cycles through 5 and 17, positive 5x+1
cycles through 13 and 17, and negative 3x+1 cycles through -1,-5,-17 at
their exact sign and multiplier scopes. The 3x-1 binary quotient is 1,
not 5 mod6, and its positive cycle has Lambda<0. Negative 3x+1 fails
positivity; multiplier five fails the three-power identities. No control is
excluded. The purely combinatorial midpoint rigidity theorem is an
obstruction to an operation, not a sign-independent cycle exclusion.

Ordinary integrality enters at u>=5, integer subset-sum spacing, paid
carry division, and literal odd endpoint spacing. Every retained finite
counterexample states whether it is native or an actual ordinary open orbit.
The target, selection gaps and nonbinary coverage remain open.
