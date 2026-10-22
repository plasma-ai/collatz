---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/proof_map
title: Proof map for uniform affordable relative escape
desc: |
  The signed renewal and primitive-model routes, their exact held
  links and failed bridges, and the simultaneous price-and-escape
  statement still needed for arbitrary logarithmic-depth words.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# Proof map for uniform affordable relative escape

***

The theorem sought is the entire supplier in the
[owning sketch](_index.md): for every infinite arbitrary choice
word, cofinally many prescribed logarithmic-depth windows must
have an integer contact pair of degree at most L, coefficient
height D^(M/4)exp(O(M)), and strict relative escape, after every
contact and coefficient price. A refutation would require a
binary infinite-word construction for which every affordable
admissible row fails at every sufficiently late prescribed window.
A failure confined to one cofinal evaluation band would kill only
the route restricted to that band. None of the retained failures
has the full-supplier scope.

All project results below are author-recorded, tier 0. The literal
positive-realizer interface also retains the supplied provisional
L824 height and membership fragments stated in the owning sketch.
No failure of a stronger sufficient condition is treated as a
failure of the theorem.

## Signed renewal construction

| Step | Standing and exact obligation |
| --- | --- |
| Normalize contact and price all cancellations. | Held: L750 and the owning sketch's exact monomial and evaluation-factor calculations. General division requires a new relative test. |
| Convert a signed renewal cone into relative escape. | Held: the survival identity and the radius-1/7 norm estimate in the [renewal construction](renewal_selection/_index.md), on the stated cofinal q band. |
| Recover affordable integer renewal rows. | Held: L756 supplies a row within O(M/d) extra renewal degrees, uniformly in every binary word. It has no asserted cone or evaluated sign. |
| Round a good real direction already in an affordable span. | Held: the [rounding lemma](short_span_rounding/_index.md) costs only exp(O(M)), requires no complete short basis, and permits the leading valuation to change. The signed cone and the larger [positive-generator cone](positive_cones/_index.md) have the required fixed margin. |
| Transfer numerator prefix positivity into that margin. | Held: the [reciprocal bound](reciprocal_selection/_index.md) gives abs(g_n)<=2^n, norm comparison within L+1, and a factor-two relative margin for every contact pair with numerator in C_7. It uses the same joint height. |
| Put real escape in that span before the full degree allowance ends. | Open. The needed binary theorem must control membership and total degree delay, including all valuations. The real direction must belong to the actual affordable span. |

The direct local updates have been attempted at their deciding
points. A [nonzero new discrepancy](renewal_selection/adaptive_contact.md)
can change the rational function while the entire immediate contact
space still misses the cone. [Nonnegative renewal feedback](renewal_selection/nonnegative_feedback.md)
is excluded at every valuation on some windows, independently of
height. Signed feedback supplies a fully retained affordable row
at the actual M=1928 scale, but that finite success gives no
uniform selection theorem.

L755 refutes accepting the canonical first row merely because it
passes the cone: its primitive height can have a quadratic logarithm.
L756 further refutes any bounded-retry price repair, at every
valuation and after every common cancellation. Its counterfamily
requires Omega(M/d) extra renewal degrees, and has a cheap period
row at that degree. These failures replace bounded retries by a
total-delay construction. They do not forbid the required larger
degree allowance.

The surviving open step is real-width selection inside the span of
actually affordable rows. A rational cone row in the full kernel
cannot simply be cleared within the price. A short integer row from
counting cannot simply be assigned the cone. The
[short-span rounding lemma](short_span_rounding/_index.md) composes
these properties once a real direction with twice the target escape
margin lies in the affordable span: height H becomes at most
6sH 2^(2M+L), for s short generators. No bound on the real
combination coefficients, or on rational denominators, is needed.
The signed cone provides much more than that fixed margin on the
same cofinal band. Rounding need not preserve its leading zeros.

L756 still rules out substituting a complete affordable kernel basis:
on its family every affordable row shares the period function and
the span misses Omega(M/d) kernel directions. The period direction
itself is useful. Thus the missing theorem concerns the width of that
particular span, not its equality to the whole kernel.

The [cofactor and saturation attempts](short_span_rounding/selection_attempts.md)
leave this obligation open. Binary cofactor quantization can still
pay a quadratic logarithm; consecutive-column selectors meet L756's
exact lower bound. Division of an already short common factor is
priced, but first creating an evaluation factor from two different
functions introduces an unpriced rational multiplier. The retained
nonbinary comparison excludes a generic price inference from short
contact and determinant multiplicity alone. It does not exclude a
binary selection theorem.

Using many rows does price a large partial span of exact evaluated
cancellations, but it need not price the one quotient direction that
leaves the old span. The same saturation account gives an explicit
nonbinary example with exactly one such missing direction. Closure
under all exact evaluated divisions would imply a common formal
function; that full priced closure remains unproved in the binary
setting. The partial count cannot substitute for it.

## Several short rows and a primitive rational model

| Step | Standing and exact obligation |
| --- | --- |
| Produce many affordable coefficient-independent rows. | Held at the precise partial-span price in the owning sketch; no full short basis is supplied. |
| If they share one rational function, reduce its degree. | Held conditionally: L750 gives a priced primitive model with degree plus valuation at most M-L-1+E, under the stated span premise. |
| Bound that finite binary model's poles, numerator zeros or evaluated sign. | Open in the required linear-degree range. Denominator root radius 1/7 on the fixed band is sufficient by L750; the [reciprocal transfer](reciprocal_selection/_index.md) makes the same numerator radius sufficient with an additional polynomial factor in the numerical inequality. |
| If two functions remain, force relative escape for one of them. | Open. The [renewal determinant bridge](renewal_selection/determinant_bridge.md) gives an exact sufficient inequality, but the available uniform norm bounds cannot certify it. Nonzero evaluated determinant is also not implied by formal independence. |

The attempted finite-model proof used binary continuation to obtain
analyticity on |z|<1/2. The [symmetric-square argument](binary_model_bridge.md)
proves this only at a quadratic contact threshold. L754's explicit
affordable family disproves the proposed linear-contact continuation
shortcut within the small-degree model range. The
[coupled-clock construction](coupled_clock_control.md) has a binary
prefix of quadratic length in its model degree, followed by an exact
ratio three. Thus every fixed linear continuation threshold fails,
even when all admissible rows share one inexpensive rational function.
The attempted unstable clock feedback either violates its first
binary return or retains a denominator degree larger than the whole
contact prefix. A direct finite-window root or sign theorem remains
possible, but is not supplied by these continuation or coupling
shortcuts, or by continuous-ratio bounds.

For the two-function branch, restricting renewal denominator degree
to r+s reduces the determinant quotient degree to s-1. This is a
real algebraic saving. Even granting its nonzero value at q, the
best balance available from the uniform counting norm is of order
M sqrt(d), while the relative estimate supplies only order M in
that calculation. Changing s cannot close this particular bridge.
It needs a binary structural improvement in the selected norm
product or a different real-escape mechanism.

## Direct slab separation

The weighted real dual formula is held in the owning sketch.
It still needs an affordable integer realization outside the
relative-error slab. L749 refutes the dimension-only bridge for
arbitrary large affordable subspaces, including after the prescribed
monomial and exact-zero removals. General gcd removal is a priced
operation, not a selector, and the retained coprime controls exclude
that shortcut as well.

These refuted bridges are not reopened by another finite census.
A successful direct separation proof would have to use the exact
binary overlap structure to control the useful integer direction;
neither a formal kernel residue nor a real dual gap alone suffices.

## Remaining mathematical decision

Uniform arithmetic recovery supplies short renewal rows after
O(M/d) degree slack, and that order cannot be replaced by bounded
slack. The rounding link prices a good real direction inside
their affordable span. A larger sufficient class is now the sum
K=C_7+B_4 of the two cones in
[positive generators](positive_cones/_index.md). Their relative
estimates are explicit and their joint failure has one strict dual,
covering all leading valuations. The theorem still needs nonzero
intersection with the actual S_H, uniformly in the binary word
and before degree L. No price for that membership follows from
full-kernel feasibility.

The [replacement tests](positive_cones/failed_suppliers.md) settle
the narrower global-positivity, binomial-square and critical-prefix
suppliers. They also identify the missing total price in a generic
valuation transfer and the exact limit of a small backward residual.
The binary coefficient structure must do more than the positive
ratio bounds, which admit an explicit strict dual to both new cones.
A priced binary argument excluding that dual in S_H would complete
the real-direction chain. The distinct primitive-model chain still
owes its direct finite-window root/sign theorem and the common-function
alternative. The retained narrower failures do not settle either chain.

There is a second affordable-span target in
[reciprocal numerator coordinates](reciprocal_selection/_index.md):
the numerator projection of S_H must meet C_7 nontrivially.
It contains the denominator-prefix condition, and an exact
exp(O(M))-height binary family separates it from denominator
C_7+B_4 on individual primitive rows. That family still has a
cheap period direction in the earlier cones, so no new uniform
selection case follows from this comparison.

The reciprocal coefficients satisfy |g_n|<=2^n even for positive
ratios at most two. That bound pays the coordinate change and the
relative estimate, but it does not pay a positive integer relation
in the reciprocal tail matrix. The
[exact selection boundaries](reciprocal_selection/selection_boundary.md)
refute nonnegative numerator coefficients on binary three-run words
and refute prefix membership under the positive-ratio relaxation.
In the latter control, evaluation at 1/8 annihilates the entire
numerator contact space while being strictly positive on C_7.
Thus neither reciprocal coefficient growth nor continuous positivity
can replace the binary membership theorem.

For the full kernel, failure of numerator-prefix selection has the
form F_i=sum_t lambda_t g_(t+i), F_0>0 and F_i>7F_(i-1).
For S_H the additional annihilators remain part of the obligation.
A priced binary positive relation, or exclusion of these full
affordable-space separators, is still required. The numerator
certificate requires contact, so its unrestricted inverse image is
not combined with B_4 by assuming a pointwise positive margin.

The [fixed numerator-jet attempt](reciprocal_correction/_index.md)
has an exact price failure. On the L756 family, the canonical
affordable numerator span has annihilator
`[z^(L-p+1)](P/A)`, which is nonzero on every nonzero
constant jet of that length. The contiguous constant jet through
J=L-r must be shortened by at least p-r=Omega(M/d) degrees.
A truncated inverse constructs the positive-prefix repair at
exactly that threshold and exp(O(M)) height. The lower bound
does not apply to arbitrary exception positions: multiplying
the period pair by (1-z)(1-2z) gives a cheap C_7 repair
with only two low-jet exceptions. This
is the same period conductor in reciprocal coordinates, not
a new obstruction to relative escape or new arbitrary-word
coverage. Allowing the whole numerator to move gives a verified
finite short-span construction, but no uniform membership proof.
Thus no arbitrary-word link is discharged by these controls.
