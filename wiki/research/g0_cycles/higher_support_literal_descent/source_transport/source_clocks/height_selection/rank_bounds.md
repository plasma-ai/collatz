---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/rank_bounds
desc: "Exact source-value bounds beyond minima, a complete positive-cover failure, and a signed dyadic repair coupled to full-D selection."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/rank_bounds

***

The purpose of a majorant is to certify the rank of a separately
admitted power-of-two forcing profile. A mixed forcing vector is not
itself presented as a literal Collatz target.

For a candidate integer height h put q_i=2^h_i and A_ij=2^(H^j_i).
All columns have actual source clocks R^j_i=A_ij x_(i+j).

## Individual and positive bounds

The least shift of source column j that dominates h is
c_j*=max_l(h_l-H^j_l). Therefore

    y_i <= min_j 2^(H^j_i+c_j*-h_i) x_(i+j).

The inequality is strict when the chosen majorizing vector differs from
q. This certifies some targets outside the minimum class, but its best
maximum bound on the hard native example is5098>3397.

Allowing c>=0 and Ac>=q gives the stronger per-phase bound

    B_i(c)=sum_j c_j A_ij x_(i+j)/q_i.

The evidence minimizes these quantities with rational linear programming
on three exact inputs, then verifies every primal and dual inequality and
their matching objectives directly. The retained primitive target
111112121251113 is outside every shifted minimum presentation but passes
all the positive-cover phase bounds. Thus this is a strict extension of
that rank method.

The hard native target still fails. Anchored at187, its height is

    (0,0,0,0,0,-2,-1,-1,-1,0,-1,-1,-2,-1,-2,-2,-3).

At phase10 the actual value is2773, but every nonnegative cover has
bound at least5098. The single-coordinate dual in
[[theory/g0_cycles/L10596_native_height_obstruction/_index|L10596]] proves
this for all coefficients and every target rotation, with no optimizer
premise. Nonnegative clocks are too restrictive even as rank certificates
on that specific existing target.

## Signed source-value majorants

[[theory/g0_cycles/L10597_signed_source_majorant/_index|L10597]] proves
the same bound for any signed rational c satisfying Ac>=q. Positivity
of bL^(-1) applies to Ac-q, so negative coefficients cause no defect
in the comparison. If the tested source matrix A is nonsingular, compute
w=A^(-1)q, round to dyadics w_tilde, and set

    delta=max(0,max_i(q_i-(A w_tilde)_i)),
    c=w_tilde+delta*e_0.

Column zero is the all-one vector, making Ac>=q. Conditional on a
strictly lower actual maximum, sufficiently fine dyadic rounding proves
that bound at every phase. The finite implementation tests precisions0
through32 and reports singularity or cap failure explicitly. No universal
nonsingularity, precision bound or admission theorem is claimed.

On the hard target anchored at187, precision7 uses six negative
coefficients and bounds every phase by182203/64<3397. This repairs the
exact positive-cover failure; it does not create the target or its
full-D admission. Literal linear rows and the cyclic seam are checked
for the majorant, separately from the target's nonlinear valuations.

## Coupling back to a source-only closed constructor

The combined constructor takes only the source, an actual-value band,
finalQ and a radius. It joins the full-D height residues, imposes positive
target exponents and rejects source rotations. It then computes the signed
source-value bound, before decoding any target values. Only after that
bound passes does it iterate the actual odd numerators and verify closure.

The hard native input has no candidate at radius one. At radius two it
returns the known lower class in the rotation beginning643. Its height is

    (2,2,2,3,3,1,2,2,3,5,5,4,1,1,4,4,3),

with C_h=2611899436,D=5077565 and r_0=2572. This rotation admits a
precision-zero signed majorant with six negative coefficients and largest
bound12429/4<3397. Source-only selection, full-D admission, rank
certificate and literal closure are all present on the same instance.

The combined construction also returns the retained rational five-cycle
atQ13, 5x+1 through13 to the ordinary cycle through17, and a lower
ordinary offset59 return. It returns no certified target in its stated
window for retainedQ1, terminal multiplier-five, least offset59, or the
two positive3x-1 controls. Such failures are retained with their exact
finite scope, not converted into a proof that no other constructor works.

The hardest open input is a source-forced nonempty intersection of the
full-D admitted power-of-two profiles with a strict original-rank region.
Signed span and dyadic approximation concern a candidate already supplied;
they cannot replace that existence statement. The tested combined method
provides a concrete way to check a proposed source identity or adaptive
displacement argument without relying on long transients.
