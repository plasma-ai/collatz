---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_interval_compression
title: "Interval compression: numerator height, order and periodic plateaus"
desc: |
  A long aggregate fails the near-unit height hypothesis, and
  endpoint counts lose the needed precision. Periodic approximants
  exclude infinitely constant-choice plateaus; arbitrary choices
  still require height, denominator and nonvanishing control.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Interval compression: numerator height, order and periodic plateaus

These are author-recorded calculations by Plasma AI, without independent
verification. They attack the surviving family in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_unit_seed_exclusion|the
finite-unit sketch]], using
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824's
normalization and logarithmic-depth bounds]]. The approximation theorem
being tested is the full near-unit form of
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]]. The failures below concern the named compressions;
they do not exclude all interval methods or settle the full horn.

Use alpha=log_2 3, c=alpha-1, and the residual word

```text
d_j=floor(log_2(j+1))+6,
g_j=floor(c d_j)-epsilon_j,       epsilon_j in {1,2}.
```

Depth d=n+6 is constant on the plateau
`2^n-1 <= j <= 2^(n+1)-2`, containing N=2^n runs. Its two gap
values are G and G+1, with `G=floor(cd)-2`. At every run start
the held elementary estimates are `j<=B_j<3j+2`, where
`B_j=log_2(1+Xhat_(r_j))`. The excess per run,
`rho_j=cd-g_j`, lies in [1,3).

## 1. Attempt: aggregate the interval into one near-unit

Take M consecutive runs within one plateau and normalize at their
first run start k. Let l_i be the elapsed position before local run i,
so l_0=0 and `l_(i+1)=l_i+d+g_(k+i)`. The exact aggregate of the
M signed pairs is

```text
W = sum_(i=0)^(M-1)
      2^(l_i+d)(2^g_(k+i)-1)/3^((i+1)d)
  = N_M/3^(Md),

N_M = sum_(i=0)^(M-1)
      2^(l_i+d)(2^g_(k+i)-1) 3^((M-1-i)d).
```

With Z_k the normalized distinguished tail, `Z_k+W` is the exact
omitted tail. Its valuation is `e=l_M+d_(k+M)`. This looks like a
two-coordinate application of the source theorem, if W were a
near-unit.

It is not. Put `R_i=sum_(t<i)rho_(k+t)`. The i-th real summand is
`2^(-R_(i+1))(1-2^(-g_(k+i)))`. Thus, uniformly over all choices,

```text
1/16 < W < 1.                                         (1)
```

The first term of N_M uniquely has minimum 2-valuation, so
`v_2(N_M)=d`. At 3, the last term uniquely has minimum valuation:
all earlier terms are divisible by 3^d, whereas

```text
tau=v_3(2^g_(k+M-1)-1)<d.
```

The latter follows already from `2^g-1<3^d`. More precisely tau=0
for odd g, and tau=`1+v_3(g/2)` for even g, hence tau=O(log d).
The even-g formula follows by expanding `(1+3)^(g/2)-1` and
successively separating factors of 3.

Write h_2 for base-two log height and h_(S,2) for the corresponding
outside-S height. For `S_0={infinity,2,3}`, W is an S_0-integer,
and (1) gives the exact height comparison

```text
h_2(W)=(Md-tau)alpha,
h_(S_0,2)(W)+h_(S_0,2)(1/W)
   =log_2 N_M-d-tau alpha
   =h_2(W)+log_2 W-d
   >h_2(W)-d-4.                                     (2)
```

The outside-S height approaches the *entire* height as M tends
to infinity. It is not a small coefficient cost left over after
removing the powers of 2 and 3.

This is fatal to this precise compression, not merely an unmet
technical estimate. With one compressed coordinate, Theorem 4
requires delta>3 epsilon and
`outside-height(W)<epsilon h(W)`. Its smallness inequality would
therefore require

```text
e > h_2(Z_k)+delta[h_2(Z_k)+h_2(W)]
  > 3 [h_(S_0,2)(W)+h_(S_0,2)(1/W)].                 (3)
```

But

```text
e=l_M+d_(k+M)
  =alpha Md-sum_(i<M)rho_(k+i)+d_(k+M)
  <=alpha Md+d+1.
```

Together with (2), the ratio of this error exponent to the
outside-S height is at most 1+o(1), not greater than 3.
Thus no choice of the source's epsilon and delta repairs the
one-aggregate application for long intervals.

Enlarging S by a fixed finite set does not make the proposed
uniform compression true. On the allowed constant-gap intervals,
put A=3^d and B=2^(d+g). Then exactly

```text
N_M=2^d(2^g-1)(A^M-B^M)/(A-B).                       (4)
```

For each fixed odd prime p different from 3,
`v_p(N_M)log_2 p=O_p(d+log M)`. To see this, if the order t of A/B
modulo p does not divide M, the power-difference contribution is
zero. Otherwise t<=p-1 and

```text
v_p(A^M-B^M)=v_p(A^t-B^t)+v_p(M/t),
```

by the binomial expansion at a p-adic unit congruent to 1. The
first term is O_p(d), using the ordinary size of A^t-B^t.
The factor 2^g-1 also has valuation O_p(d); division by A-B can
only lower it. Summing over any fixed S gives

```text
outside-height(W)=alpha Md-O_S(d+log M).
```

The contradiction between the required factor 3 and the actual
factor 1 persists. S cannot vary with the plateau. Constant-gap
intervals are sufficient to refute the proposed claim that this
aggregate is uniformly a near-S-unit for the arbitrary-choice
family.

## 2. Attempt: retain the counts, forget the order

The interval's endpoint unit depends only on the number of long
gaps. Its carry does not. This fails at the first adjacent swap.

Put `q=2^(d+G)/3^d` and `u=2^d/3^d`. A short-gap block contributes
q-u and multiplies the following terms by q; a long-gap block
contributes 2q-u and multiplies the following terms by 2q.
The two orders, short-long and long-short, have identical total
length, total ones, long-gap count and endpoint multiplier. Their
aggregates differ by

```text
[(q-u)+q(2q-u)]-[(2q-u)+2q(q-u)]
  =q(u-1)
  =2^(d+G)(2^d-3^d)/3^(2d).                         (5)
```

Its 2-valuation is exactly d+G. Appending the same remaining runs
to both two-block prefixes preserves this difference, because
their endpoint multipliers agree. Therefore an approximation
depending only on endpoint exponents or counts cannot approximate
both arbitrary orders beyond precision d+G=O(log k). The required
moving-height scale is B_k>=k. This disproves the proposed
order-forgetting compression at the needed precision, not merely
as a literal identity.

The order can be displayed exactly. Write b_i=0 or 1 for short or
long gaps, `s_i=sum_(t<i)b_t`, and

```text
H_b(z)=sum_(i=0)^(M-1) 2^s_i z^i.
```

Then

```text
W=q^M 2^s_M-1+(1-u)H_b(q).                          (6)
```

Its coefficient log heights are at most M, but evaluation at q
creates denominator 3^(d(M-1)). Its numerator is odd and not
divisible by 3: the first term determines its residue at 2 and
the last term its residue at 3. Also `1<=H_b(q)<2`. Consequently
its outside-{2,3} numerator height equals its entire scalar height.
Simply treating H_b(q) as a near-unit therefore repeats the
height failure in Section 1.

## 3. Positive partial: constant-choice plateaus

The periodic rational approximation does work on an exact
subclass, showing why the failure above is a failure of the
compression, not an obstruction to excluding the word.

Suppose infinitely many whole plateaus have constant epsilon_j.
On such a plateau of N=2^n runs, beginning at k=N-1, let

```text
d=n+6,   g=floor(cd)-epsilon,   L=d+g,
v=1^d 0^g.
```

The actual tail begins with v^N. Its periodic comparison seed is
the explicit rational number

```text
xi=nu(v^infinity)=-(3^d-2^d)/(3^d-2^(d+g)).
```

The denominator is positive and odd, because cd-g>=1.
Also `H(xi)<=3^d`. Under a hypothetical rational original seed,
the seed y_k of the shifted tail has fixed denominator dividing b
and `log_2 H(y_k)<=B_k+O_nu(1)`, by the same normalization as
L824 (subtract 1 from Z_k).

The common prefix gives `v_2(y_k-xi)>=NL`. The difference cannot
be zero: equality of 2-adic seeds forces equality of their parity
words, whereas the true tail has unbounded one-run lengths and
v^infinity has fixed run length d. This uniqueness follows directly
from the first differing parity position and the seed sum.

Clearing the two odd denominators therefore gives

```text
NL <= log_2 H(y_k)+log_2 H(xi)+1
   <=3N+alpha d+O_nu(1).                            (7)
```

But `L>=d+1=n+7`, contradicting (7) for arbitrarily large n.
Thus every residual word with infinitely many constant-choice
plateaus has irrational seed, regardless of choices on the other
plateaus. This is a labelled partial, not a conclusion for all
arbitrary choices. Bounded-period plateau choices admit the same
construction, but that extension was not needed for the test.

## Post-mortem and next discriminating construction

The attempted uniform near-unit compression fails because adding
the terms transfers nearly all interval height into numerator
primes outside S. A low-dimensional tuple is obtained, but its
near-unit allowance costs more than the available 2-adic error.
Keeping only endpoint exponents also fails, by (5), because order
changes affect precision after just one block. These failures do
not rule out an order-sensitive rational approximant.

Balanced Padé approximation supplies a useful defect control for
the exact polynomial family H_b in (6). Take polynomials P,Q
of degrees at most m with

```text
Q(z)H_b(z)-P(z) divisible by z^(2m+1),
```

One must not assume Q(0) is odd before cancelling common powers of z:
there is an immediate allowed defect control. Take the prefix-count
coefficients to be 1 through index m+1 and 2 from index m+2 through
2m (one long-gap choice at index m+1, all other choices short).
For m>=2, the Padé equations at degrees m+1,...,2m successively force
`q_0=...=q_(m-2)=0`, and `q_(m-1)+q_m=0`. The approximant reduces
to `1/(1-z)` after cancelling z^(m-1), with retained approximation
order m+2. A strict unreduced Q(0)-unit requirement is therefore
false.

This defect is not itself fatal: cancelling z^t changes the order
from at least 2m+1 to at least 2m+1-t and the maximum degree from
at most m to at most m-t. The precision-minus-degree advantage
remains at least m+1. Primitive normalization still needs a
coefficient bound. An exact minimum-degree order basis retains a
monomial determinant, but the 512-run changing-bias witness in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval approximation]] fails its sufficient height inequality
even after actual error and evaluated gcd cancellation are priced.

That construction instead permits degrees L=floor(5M/8) at formal
order M. An explicit normalized window kernel and pigeonhole
argument give one integer row with logarithmic coefficient height
O(M), uniformly over arbitrary ordered choices. Clearing its integer
linear form accounts for denominator loss without assuming Q(0)
odd. At M comparable to k/d its height inequality eventually beats
the moving rational height. Exact retained wider-degree rows also
repair the finite changing-bias failure.

Nonvanishing is a separate necessary obligation. Under the
hypothetical rational seed, the shifted value itself has fixed
denominator and height 2^O(k). A generic coefficient budget of
that size can contain the constant rational approximant equal to
this value. High approximation order then forces equality rather
than a contradiction. The fixed-unit least-valuation proof does
not automatically survive arbitrary polynomial coefficients. A
useful Padé construction must therefore rule out that equality
or classify it into a word family already excluded, as the
periodic approximation does explicitly.

The remaining link is quantitative nonvanishing selection in that
explicit kernel. Leading coefficients at 3, the literal preceding
run, and the real sign give sufficient tests, but no uniform
selection theorem is proved. Formal independence of two rows does
not imply different evaluated ratios. A proposed linear-contact
classification of proper approximants into infinite dyadic
continuations is false by an explicit quadratic-delay family;
properness alone also fails to give the required sign at an
actual plateau value. Those controls and the successor are
retained on the linked construction.

Even a nonzero top-coefficient image ideal need not contain a
value of 3-valuation below the plateau depth. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/_index|binomial
crossing construction]] proves this on explicit admissible windows
whose height margins are positive, and through a growing band of
allowed degrees. A small periodic row excludes those same words
when the windows recur cofinally, using its exact sign and parity-tail
non-equality. This extends the periodic partial to periods growing
with the plateau, but does not classify arbitrary bad arithmetic
profiles as periodic. A uniform successor must provide an arithmetic
row or a certified small model within the available height.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|integer-selection
alternative]] replaces a failed modular-lift prescription with
bounded saturation from a full integer coefficient span. Its
polynomial-module argument says that such a span either supplies
two independent evaluated pairs, or all rows represent one reduced
rational function of degree below M-L-v and contact M-v.
Uniform short spanning at L=floor(5M/8) is refuted by the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor
counterfamily]]: even a pair spanning only the evaluated image
can require coefficient logarithm Omega(M^2). This lower bound
holds in the two-dimensional module branch.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|residual
successor]] repairs those witnesses, and all two-run periodic
models of period p=M-L, with a small nonconstant determinant residual and
sublinear extra degree. Degree slack also supplies short formal
pairs for arbitrary choices in the two-dimensional branch.
Their evaluated independence is still missing. A nonbinary
counterexample proves that small root multiplicity and coefficient
height alone do not give an affordable correction; the binary
adjacent-ratio condition must be used.
The remaining one-direction rational exceptions at that window
length also need a nonvanishing argument.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|literal-exclusion
composition]] puts evaluated independence, small comparison models,
denominator growth and strict relative escape on the same cleared
integer form. It pays general primitive-factor removal and retains
each certificate's actual contact order. Strict relative escape
bounds the approximant in absolute value; the real-growth part of
L766 then gives non-equality for signed rational seeds. A separate
height-adapted window excludes its full one-direction branch.
Neither result supplies a uniform selector at the longer window,
and the distinction between the two window budgets remains essential.
Exact growing depth and the fixed literal denominator also permit
L761's weaker relative threshold 2^d eta/(1+eta) tending to infinity.
L763 pays the contact loss and moving height of a replacement row
on one-defect periodic windows; it leaves arbitrary-word supply open.
At the shorter window, L767-L768 give a further conditional signed exit
for denominators with narrow exponent bands or a tight distribution of
irreducible factor degrees, with logarithmic coefficient height o(Md).
L769 rules out unconditional sparse supply; the dense factor class and
its connection to the surviving arithmetic profiles remain open.

The rational interface includes eventual removal of the seed
denominator's 3-part, a one-run shift into a plateau at a bounded
prefix cost, and the necessary modulus loss after a common leading
3-power is divided out. These reconcile the arithmetic tests with
the moving seed; they do not establish their coverage.
The arbitrary-choice family remains open. For the all-word
extension, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|run-prefix
normalization]] gives an exact integer contact matrix at variable
depths, with simultaneous actual-error and affine-height bounds.
Splitting into single odd steps removes its varying odd-denominator
profile and prices the remaining matrix by ordered zero-gap
discrepancy. This retains order rather than aggregate counts.
Its positive margin under balanced-window hypotheses is conditional.
Those hypotheses are not universally supplied by DIV*/TENDING, as the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|literal
controls]] prove. They also disprove a universal bound on immediate
gap slope, without disproving the actual optimized height price.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
successor]] retains each parity position, prices the global height
directly and supplies exact cube and rectangular contact counts.
Its rectangular construction has an all-DIV* supplier in
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]:
cofinal integral contact rows with coefficient height at most
2^(2N) and weighted global-height saving at least N/400.
The universal cube-profile condition is unnecessary for this result.
For limiting growth,
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
pays a nonzero evaluated pair by removing common roots together
with a proved power of three. This covers all arbitrary choices in
the logarithmic-depth family, with weighted price at most 2^(2N/3)
and coefficient height at most 2^(5N/6). The remaining requirement
there is literal nonvanishing, not merely a nonzero evaluated pair.
The nonlimiting-growth evaluated-pair supplier also remains open.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|composed
selection problem]] admits a weaker real certificate:
log^+(1/eta)=o(k) suffices for signed literal escape, using the
fixed rational denominator and the explicit unbounded run depths.
A Bernstein denominator gives this estimate, but its simultaneous
binary contact and integer price remain open. Signed renewal
contact has an affordable uniform height bound after O(M/d) degree
slack; its row is not thereby in a real cone. The canonical
first-row and bounded-retry rules have actual binary conductor
counterfamilies. The successor must supply both properties on one
row, or a useful lower-jet certificate on a paid chronological pair.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/_index|affordable-span rounding construction]]
separates the real direction from an unnecessary cone-preservation
requirement. If the span of the actual short integer contact rows
contains a normalized denominator with width gamma, rounding gives
the same contact at coefficient price 10sH2^L/gamma, where
s<=L+1. The literal comparison is bounded by 4/gamma. At the
longer local window, log_2(1/gamma)=o(k) pays this charge and
gives eventual signed literal nonvanishing. A Bernstein direction
supplies gamma=4^(-L), with no small-span requirement for the
rounded output. Uniform membership of such a direction in the
actual affordable span remains open; full real-kernel feasibility
alone does not supply it.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|primitive border and complete-prefix construction]]
captures every original affordable row inside a span with an
additional exp(O(M)) generator price. Exact projection tests
that entire covered span and rounds a successful direction on
the same integer contact row. Its universal binary-width bound
is still missing; even the proposed factor-2q estimate for one
new contact has a finite binary counterexample. The successor
requires an amortized projected-loss estimate or a separate
paid literal exit.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/_index|literal-span
consumer]] selects one original priced integer generator from a
separating real direction, without rounding that direction. Exact
signed expansion makes limsup 2^E_k gamma_k (2q)^(-M)=infinity
sufficient; a fixed exponential width loss can therefore be allowed
without paying its reciprocal in height. An exact projected-error
test separates independent evaluated pairs first and requires a
scalar bound only in the collinear branch. The new binary border
control refutes a proposed charge of large losses to new common
valuations. Uniform binary width, collinear error control and a paid
replacement remain open. The whole-plateau version uses its own
integer weights and price, never a transferred coefficient allowance.

The [numerator-cone composition](primitive_interval_approximation/affordable_lattice_width/numerator_width_interface.md)
supplies another sufficient width certificate for that complete
span. With M>=64, L=floor(5M/8) and
1/8<q<=251/2000, a nonzero contact numerator in C_7 gives
gamma>=63(2q)^L/[1004(L+1)^2]. The reciprocal-series
norm transfer, exact projection and signed rounding pay only
O(M) logarithmic height loss on the same row. This remains
conditional on cone membership in the priced span on a cofinal
subset of the actual windows in that band. It supplies no new
arbitrary-word coverage or whole-plateau relation price.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau
descent]] prices a direct local rank-two alternative: at
r=ceil(7M/d), actual integer weights up to 2^(4M) fit the literal
margin, and shifted root division preserves those weights. The
full affordable module has a small index defect, but this does
not supply a cheap selecting relation. Its generic full-module
relaxation has an exact nonbinary conductor control; the discrete
binary selecting theorem and bounded-model alternative remain open.

Weight-lattice saturation can strengthen the chronological lower-jet
certificate at no
increase of its maximum price, but supplies neither the pair nor
unbounded certificates. These are precise remaining constructions,
not a near-unit compression of the aggregate.
