---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/signed_selection
desc: "Backward descent, local realization and exact zero relations preserve the unresolved norm-selection input."
tags: []
sources: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T20:25:41Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/signed_selection

***

The target remains exclusion of every nonterminal positive integer 3x+1
cycle. Work on one complete source with original D=2^A-3^K>0, all rotations
x_i=rho_i/D, and all maximal-block quotients. Write
M(F)=2^v_2(F)3^v_3(F), sigma(F)=|F|/M(F), and use the crude affine size
S(F)=sum |v_i|x_i+|c| for a representation F=sum v_i x_i+c.
Every result here is author-recorded; none forces a nonzero norm below one
on an ordinary integral source.

## Backward descent retains a simultaneous size bound

For integer v_i,c let E=max e_(i-1) on the support, with E=0 for empty
support. The actual predecessor recurrence gives

    2^E F=3 sum_i v_i 2^(E-e_(i-1))x_(i-1)+C',
    C'=2^E c+sum_i v_i 2^(E-e_(i-1)).

Rotations are three-adic integers. If 3 does not divide C', then
v_3(F)=0. Otherwise F'=2^E F/3 is an integer affine form on the
predecessors and v_3(F')=v_3(F)-1. Its norm equals that of F.
For nonzero F, repeated successful divisions therefore count its exact
three-adic depth using the coefficients and word.

For positive 3x+1 sources, put d_i=2^(E-e_(i-1)). Positivity and the
source recurrence give

    S(F')=(2^E/3)sum |v_i|x_i
           -(sum |v_i|d_i)/3+|2^E c+sum v_i d_i|/3
         <=(2^E/3)S(F).

Since M(F')=(2^E/3)M(F), the normalized crude ratio does not increase.
This is a conditional monotonicity statement, not a guarantee that the
ratio crosses one before the available depth is exhausted.

For the [[theory/models_computation/L9657_bounded_crude_supplier_counterexample/_index|971-letter source]] the supplied form
F=q_970-x_11+x_968 has depth three and norm below one. Clear its quotient
denominator first. The four successive crude ratios remain greater than
1629, although they decrease. Thus descent preserves an existing norm
certificate but does not rescue the bounded crude-size supplier.

The positive additive term matters for this monotonicity. On the native
3x-1 cycle (5,7), the form 5-2=3 descends to 7-3=4; its crude ratio
increases from 7/3 to 10/4. Positive 5x+1 sources still satisfy the
analogous monotonicity, so it does not by itself separate those controls.

## Local integer realization and its precise scope

For a=n/D>0 with n,D odd and D prime to three, let r be its unique odd
representative modulo M=3^b in [-M,M). If |r|>a, set
t=r-sign(r)M. Then t is even, F=a-t is odd at two and nonzero,
v_3(F)>=b, and

    a+|t|=a+M-|r|<M.

This is an odd affine crude certificate. Substituting the exponent-one
unit gives literal mass at most 1+5|t|, height at most 1+3|t| and support
at most three. It does not give height-two coefficients on nearby blocks.

Conversely suppose an odd affine form sum v_i a_i+c is divisible by M
and its crude size is below M. If all corresponding least odd residues
satisfy |r_i|<=a_i, then sum v_i r_i+c is an odd integer divisible by M.
Its magnitude is both at least M and strictly below M, a contradiction.
At least one coordinate must fail this local realization. For even
forms that integer can be exactly zero, so this converse does not apply.

On the unchanged [[theory/models_computation/L9653_two_block_local_sparse_failure/_index|41-letter locality source]], q_12 has representative
148777 at M=3^11=177147; its height is below 2530. Thus t=-28370 works,
with literal mass bound 141851. Nevertheless every bounded odd triple
in the two-block windows fails. This is the exact counterexample to
turning local realization failure into an adjacent bounded certificate.

If |r_b|<=a for every b, only finitely many odd integers can occur as
r_b. One recurs at unbounded depths and hence equals a, since D is
prime to three. Conversely an odd positive integer a always has
|r_b|<=a. Thus all-depth local realization is exactly ordinary odd
integrality of that coordinate. Forcing its failure reintroduces the
ordinary-source nonintegrality gap. All native integral controls have
no failure at any depth; their finite replay checks depths one to fifteen.

## Matching windows give a conditional pair criterion

For two distinct rotations of a primitive word, let r be their common
forward prefix length, S_r its exponent sum, and e,f their first unequal
exponents. Then

    v_2(x_i-x_j)=S_r+min(e,f).

Along the common prefix the difference multiplies by 3^r/2^S_r.
At the first mismatch, 3 times the difference is a difference of two
numbers of distinct two-adic valuations e,f; the successors are odd.
This proves the formula. A common backward block of b exponents similarly
gives v_3(x_i-x_j)>=b. Consequently

    2^(S_r+min(e,f))3^b>x_i+x_j

is a sufficient pair crude certificate, with mass two and height one.
The pair is nonzero because equality of rotations fixes all subsequent
valuation letters and would contradict primitivity. Equal-length block
quotients inherit the formula after subtracting that block length from
the two-adic valuation. Terminal repetitions require a separate zero
test and are not covered by this nonzero argument.

The full rotation-pair test gives no certified pair on the 41-letter or
971-letter source; the shadow with n=20,t=4 has 374. This extends the
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/block_transport|identical-run criterion]] but does not handle the two pair-failing sources.
The corresponding native p-adic identities hold for the controls too.

## The exact lattice of zero relations

Adjoin a constant coordinate of value one. The K source relations have
rows 2^e_i E_(i+1)-3E_i-E_*. The cyclic determinant and recurrence show
that their signed maximal minors, up to a common sign, are

    (rho_0,...,rho_(K-1),D).

Their gcd is g=gcd(D,rho_0). In fact the row lattice has index g in the
full integral kernel of evaluation. To see this directly, a unimodular
change of coordinates sends the primitive evaluation vector
(rho_0/g,...,rho_(K-1)/g,D/g) to a coordinate vector. The transformed
relation matrix consists of a square integer matrix and a zero column;
the absolute determinant is both the kernel index and the gcd of the
maximal minors. This proves the assertion without assuming saturation.

Eliminating the constant using an exponent-one unit preserves this index.
Adding all quotient relations multiplies the index by 2^(sum k_s):
their diagonal quotient coefficients are 2^k_s, and the original full
numerators remain integers. Saturating at two removes precisely those
powers of two, leaving the odd index g. Neither operation proves g<D.
Exact determinant tests cover the 41-letter source, (1,1,2,2,2), the
four native controls and terminal repetitions.

## What the repair establishes and what remains

[[theory/models_computation/L9658_signed_cut_transfer/_index|Signed cut transfer]] reduces an existing form using its actual
signs and gives a finite winding repair once its norm is below one.
An interior weighted average is insufficient: the five-edge
counterexample has no coherent cut, and zero relations can make all
fixed cut costs arbitrarily large while preserving the image.

[[theory/models_computation/L9659_dual_carry_two_fibre_constructor/_index|Dual carries]] instead construct literal vectors directly and
count the exact zero fibre. They produce D-g strict-band vectors at
explicit word cost. On an ordinary source g=D, so that count is zero.
Odd parity moves the collision to the unit boundary. The condition g<D
is not a new available premise; the earlier
[[theory/models_computation/L5530_literal_rounding_residual/_index|literal rounding constructor]] has the same collision guard.

The complete [[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|15601-letter source]] refutes the combined pair-or-bounded-odd-triple
norm assertion. It retains a balanced mass-four norm certificate and
successful growing-coefficient affine families. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded-transfer sketch]] replaces the bounded family with exact
finite channel orbits and a source-local literal compiler. Forcing a
band visit from the complete recurrence and positive heights remains
open. Its pointwise analogue is false at 151/5, while a finite
source-dependent horizon has passed its stated first tests.

[[theory/models_computation/L9661_balanced_residual_interface/_index|The rotation-lattice calculation]] gives R/U_0 cyclic of order g
and a costed balanced unit for the full source list. Evaluation factors
through the quotient, but coefficient cost does not: on (1,2,2), the
zero vector and (-7,2,3) have the same class and different masses.
The index calculation therefore does not rule out all further linear
selection arguments. The exact balanced image lattice is (2g/D)Z,
which still leaves the ordinary case g=D unresolved.

No recognized external open-problem implication of this exact remaining
gap is known here. The unrestricted ordinary-source supplier is equivalent
to the stated cycle-exclusion target by its integrality consumer and vacuity.
