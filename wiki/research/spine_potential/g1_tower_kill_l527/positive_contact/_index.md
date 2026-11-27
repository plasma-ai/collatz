---
name: research/spine_potential/g1_tower_kill_l527/positive_contact
desc: Positive finite-source evaluation removes an affine root alternative, while projected contact counting leaves nonzero specialization and cofinal gain open.
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# research/spine_potential/g1_tower_kill_l527/positive_contact

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/positive_contact/controls|controls]]: Actual ternary, signed and quinary cycles and a positive nonword source delimit the finite contact consumer.

[[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/_index|evidence/]]: Exact checks of 38 complete integer contact kernels, 50 fibre witnesses, finite parameter inequalities, and signed and quinary controls.

***

This is an incomplete route to
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The target concerns
depths **tending to infinity** at late pd times, not merely unbounded depths.
The finite lemmas have author standing, tier 0. No whole-target proof or
strictly weaker keystone is claimed.

## The route and its exact gaps

1. Hold one original positive integer coordinate $Y$. A finite word source
   $f$ has nonnegative integer coefficients and satisfies
   $f(2/3)+Y\equiv0\pmod{2^N}$. The original prefix or bank change must be
   included in this statement. A different finite realizer at each cutoff
   does not supply one integer for the infinite argument.
2. Construct integer coefficient polynomials with
   $H=P f+(3q-2)\sum_{j=2}^r C_jf^j-B=O(q^N)$ and
   $\deg P,\deg B\leq n$. By
   [[theory/g1_tower/L3588_positive_contact_root_consumer/_index|L3588]],
   a nonzero image $(a,b)=3^n(P(2/3),B(2/3))$ gives, with
   $g=\gcd(a,b)$ and $(\alpha,\beta)=(a,b)/g$,
   $$
   |\alpha f(2/3)-\beta|\leq R_w\leq R_0,
   \qquad R_w=\frac{3^n}{g}\sum_k|H_k|(2/3)^k,
   \quad R_0=\frac{3^n}{g}(2/3)^N\|H\|_1.
   $$
   The condition $R_w<1$ excludes positive integer roots of
   $\alpha Y+\beta$. The sharper sufficient test is $\alpha=0$ or
   $R_w<|\alpha|(f(2/3)+1)$.
3. For a root-free image, ordinary integrality and the congruence give
   $$
   G=\frac{2^{N-v_2(g)}}{|\alpha|+|\beta|}\leq Y.
   $$
   Thus cofinal root-free images with $G\to\infty$ contradict that same $Y$.
   **[GAP 1]** Such an economical nonzero image has not been supplied on
   arbitrary integer H1 words.
4. [[theory/g1_tower/L3589_projected_contact_sections/_index|L3589]] supplies
   projected high-contact sections with subexponential coefficient bounds
   when the individual even-letter count $J=o(n)$. Quadratic sections reach
   $N=\lfloor14n/5\rfloor$; fixed higher degree permits larger contact
   ratios. These exceed the unit-radius threshold
   $\log_2(3)/(\log_2(3)-1)=2.7095\ldots$.
   **[GAP 2]** The economical section may have $(a,b)=(0,0)$. Dividing
   the common $3q-2$ of $P,B$ introduces an unprojected nonlinear term;
   it does not preserve this affine consumer.
5. **[GAP 3]** H1 does not imply $J=o(n)$: shallow bursts between the
   selected deep runs can carry positive even-letter density. A cofinal
   selection or extension must pay their original-prefix coefficient cost.

The complete H1-restricted supplier in step 3 would settle the target and
is equivalent by contradiction and vacuity. No quantitative equivalence
between this residual norm and other lift norms has been proved. The tool
aimed at the equivalent form is a source-dependent construction of changing
primitive quotient directions with their full norms and prefix costs paid.

## What the tests decide

The ordinary linear bivariate dimension count has
$v=(n+1)(D+1)$ and $m=(N-n-1)(D+J+1)$. Its sufficient condition $v>m$
forces $N<2n+2$, so increasing $D$ alone cannot reach the unit-radius
threshold. This does not exclude more efficient linear constructions
using dependencies among equations.

The projected nonlinear count repairs that dimension deficit but leaves
GAP 2. The [[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/_index|retained finite checks]]
include 38 full integer kernels and 50 exact fibre lifts. All 202 displayed
nonzero directions have $|\alpha f(2/3)-\beta|\geq1$, so no correction
inside any of those fixed fibres can pass the unit-radius test. This
lower bound is exact and does not assert that a numerical minimum was found.
Nevertheless the directional test certifies 198 rows, including 65 genuine
finite-word rows with $G>1$.

Odd-denominator reconstruction can improve a residual norm while preserving
the primitive image, its complete dyadic loss, and $G$ exactly (L3588).
It may use large raw coefficients. Thus the next construction must change
or estimate useful primitive directions for cofinal gain. Other routes
using a coefficient-lift norm can behave differently on the same fibre;
they are not ruled out by this fixed-direction observation.

The [[research/spine_potential/g1_tower_kill_l527/positive_contact/controls|controls]]
retain actual positive and signed cycles and a positive nonword source.
They identify where positivity, the actual word coefficient rule, and one
ordinary integer are indispensable. Neither generic rank nor the finite
root certificates close GAP 1, GAP 2, or GAP 3.
