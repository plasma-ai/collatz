---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources
title: "Paying the full source across induced returns"
desc: "A strict rank for one fixed block family, exact word cancellation and the open cost of changing normalization."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T21:53:04Z
---

# Paying the full source across induced returns

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/evidence/_index|evidence/]]: Exact guarded-return, fixed-family rank, normalization and polynomial-cancellation checks.

***

The ordinary common-coast target remains open: for every nonempty
positive-closing A/B word, D does not divide C*S, where

    a=3^266, b=2^422,
    C=310369601280422700989674066019429196920747677297323405336958853511641,
    K=5C.

Letter x sends z to 3^(266+x)z/2^(422+x)+C at exact input valuation
422+x. The original phase is Z=5z. This is the t=159,160 slice;
other return classes remain separate. Replacing C*S by K*S would
strengthen the target and is not done here. The one-block closing case
remains included.

The useful payment is a strict rank on a specified common-multiplier
family. It does not yet cover the variable-count induced returns of an
arbitrary source. The exact obstruction to the attempted extension is
**coverage and paid change of normalization on the actual fixed-radius
zero-source path**. No universal payment at that link is supplied.

## Complete proof sketch and its standing

1. A hypothetical ordinary cycle supplies a closed walk of complete actual
   sources at a sufficiently large fixed radius, with every endpoint
   5z<M and all next-input guards. This uses
   [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906's complete-source interpretation]],
   including its single-period closing case.
2. Reconstruct that one walk at its conserved primitive offset delta,
   delta dividing C, and its sole scale C/delta. Both the finite past and
   the complete future remain fixed by the source. This is
   [[theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays/_index|L11919's exact primitive-path characterization]].
   Denominator growth is unavailable.
3. Induce on all A landings, keeping the additional lattice guard
   p=3delta modulo 3a-2b, p>3delta, every skipped landing and every
   affine term. [[theory/g0_cycles/shifted_gcd/L11928_guarded_a_return_lattice/_index|L11928 proves this guarded reconstruction]].
   It corrects the domain; it is not itself a saving.
4. On the fixed family U=xi01sigma,V=xi10sigma, use the shared complete
   past and the next input to force an integral normalized coordinate y.
   [[theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment/_index|L11929 gives a strict rank until its constant-block case]].
   This is a genuine source-conditioned payment, with the original endpoint
   bounds retained. Mixed cycles in this family cannot occur at C.
5. [GAP 1] Cover every hypothetical cycle by valid paid transitions, and
   pay every change of multiplier or normalization. For two normalizations,

       J Jprime(yprime-y)
          =(Dprime J-D Jprime)z-C(S_Vprime J-S_V Jprime).

   The source-height term has no proved compensating estimate on the actual
   fixed-radius graph. [[theory/g0_cycles/shifted_gcd/L11931_source_normalization_obstructions/_index|L11931 gives ordinary actual-source counterexamples to free extension and free switching]],
   with complete asymmetric contexts and original endpoint bounds. They are
   not counterexamples to the stronger fixed-radius domain.
6. If a strict rank or a sufficient residence bound survives every valid
   future on that actual graph, it contradicts the hypothetical closed walk.
   This implication is conditional; step 5 does not supply its premise.

The quantitative distinct-source alternative remains
[[theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_index|L11924's qualified consumer]]:
for j>=1625, every segment of pairwise distinct valid-input phases in
I={Z>0:5|Z, Z=K modulo a}, all below 2^((4218/5)(j+1)+1), has at most
6000(j+1)+600000 phases. The last counted phase must itself be an allowed
input. Its range reduction and m>2^3254 bound retain the published-Rhin
premise through L11923 and the certified continued-fraction calculation.
The present rank proves no universal supplier for this statement.

## What the source tests decide

The physical source of
[[theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_index|L11927 tests the full induced debt]].
Its selected low returns B^4 A, B^2 A and B^5 A^2 have three different
multipliers. The last return includes a^2*K/[b*(3a-2b)] transported from
the intermediate landing. Paying that landing restores the correct path
but does not put the returns in one common-multiplier family.

On that source the blocks 01|10 have strictly decreasing paid ranks;
the next valid block 11 increases the same rank. A separate actual-C
source, defined by window 100110010001 at position 2, follows 01|10|01.
Every boundary is its least complete-context source and satisfies 5z<M.
At one unchanged source, switching from family 01/10 to family 001/010
raises the rank although both subsequent family steps are valid. These
are exact ordinary finite paths, not fixed-radius zero paths or cycles.
They refute precisely the two free-extension shortcuts.

Making a whole hypothetical cycle into one block leaves y=C, at zero rank.
An adjacent virtual reference has full price C*J/gcd(D,C)>=J; its reduced
denominator cannot be dropped. Coprime-count words also cannot be divided
into more than one equal-count block: such a block count must divide both
length and B count. The positive rational word 011 illustrates this
combinatorial coverage issue, not an actual-C countercycle.

## Full cancellation as a parallel route

[[theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation/_index|L11932 separates the full polynomial factor from the numerical gcd]]
for every word, including noncoprime counts. It writes D=G_alg*D_res,
S=G_alg*S_res without losing prime multiplicity. The exact remaining
arithmetic target is D_res not dividing C*S_res.

Primitivity alone does not protect the top cyclotomic factor: the primitive
30-letter word in that claim has structural factor Phi_6. Nor does a
polynomially uncancelled factor remain numerically uncancelled: its exact
compressed adjacent-swap control cancels a whole 843-bit factor.
[[theory/g0_cycles/shifted_gcd/L11930_two_run_full_gcd/_index|L11930 repairs that particular numerical obstruction with a full gcd bound]]:
for U^ell V^(g-ell), gcd(D,S) divides q^gcd(g,ell)-p^gcd(g,ell), so the
remaining denominator exceeds C. This bound needs no external logarithm
estimate. It does not bound general arrangements of arbitrary blocks.

Under the inherited published-Rhin premise, the residual factor also has
D_res>2^((408n-113)deg R), since A0-B0>2^(408n-113) and every root of R
has modulus one. This retains L11923's external-premise qualification;
it is no bound on gcd(D_res,S_res). The latter is [GAP 2]. The arithmetic
and source-payment routes meet at the need for information beyond exact
denominator clearing.

## Other executed repairs

The complete context residue is linear in the offset. In a retained-source
extension z=C*R-L*h, the exact numerator update has the form
B*h_next=h+C*k. Thus h_next=B^(-1)h modulo C, with no growing denominator.
The delta=1 class has h=0 modulo C throughout. A residue-only rank does not move
there, though this does not refute ranks that also use the actual height.

An unrestricted coincidence bound
log2(M/rho_C)<=lambda*|ctx|+kappa with lambda<421.6 would suffice, but
no such constants are proved. [[theory/g0_cycles/shifted_gcd/L11933_long_periodic_source_criterion/_index|L11933 identifies the exact periodic quantifiers]]:
on windows of w^infinity with radius j>=|w|-1, the strict bound
log2(M/rho_C)<423(j+1) is equivalent to the target. Its residual equation
D*rho_C-C*S=M*y supplies the bound when y!=0; ruling out y=0 is still
the target. This equivalence is not a strictly weaker keystone.

The digit-run repair gives another exact identity. For a finite path
Q_N*z_N=P_N*z_0+d*U_N and a valid next input, let
F=log2(Q_N)+s_N and r=d*U_N modulo 2^F. The consecutive run of ones
immediately below bit F in P_N*z_0 has length F-ceil(log2(r)) when r>0,
and zero when r=0. The physical fixture has 15 prescribed runs of length
190 through 195, while the declared shifted probes have median one and
maximum nine. This is explained by the exact residue r, not by a proved
independence or size estimate. All 24 transient rays and four periodic
controls satisfy the same identity.

Approximating the affine path by one uninterrupted pure multiplication
also loses the offsets: after a closed lap the odd-core drift is larger
than 1/a on all four retained periodic controls. Resetting at each landing
pays the offsets but changes the anchor, leaving a new uniform bound to
prove. Adjacent B-run counts k0,k0+1 with a balanced schedule return to
already balanced original words: all 456 tested positive schedules have
original gcd one and induced gcd gcd(D,3a-2b). This is no new arbitrary-word
supplier. These tests decide the named shortcuts, not every possible
refinement of digit or renormalization methods.

## Integrality, controls and the remaining input

Every actual application uses one positive ordinary physical source,
Z=2^17(3^82*u+N), u=2 modulo 243 and 5|u, with unchanged K. Primitive
delta divides C and its scale is exactly C/delta. Both complete contexts,
every original valuation, and 5z<M at every claimed endpoint remain
explicit. Rational phases do not automatically supply the integer y
lattice.

The 24 retained transient rays have C<delta<b-a, so none has delta dividing
C. Their exact exits and all 68 signed ternary/native quinary persistence
checks remain intact. The 456 changed-offset mixed periodic controls have
delta>=p+q>C; the all-A fixed control remains in the constant-source case.
Thus no source-free rank is being used to discard these controls.

A continuation needs either a compensated potential that pays the entire
source-height transition charge under the fixed-radius endpoint bounds,
or a source-conditioned full numerical-gcd estimate beyond the paid
families. Their elementary versions have been tested and fail as stated;
neither repair has a constructed universal supplier. A larger fixed-family
sample or radius census would not close either gap.
