---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual
title: Evaluated residuals and rational comparison models
desc: |
  Signed orbit growth weakens the relative-width requirement.
  Cyclotomic values meet it, but binary trace words refute their
  uniform supplier. Bernstein feasibility in a small span has a
  proved price, but short pairs can resist positivity after shifts
  and evaluation-factor cancellation. Adaptive selection remains open.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-21T06:26:04Z
---

# Evaluated residuals and rational comparison models

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/arithmetic_exit|arithmetic_exit]]: A denominator-growth certificate complements small rational
comparison models. A binary-prefix row shows why a raw
resultant can overprice evaluated cancellation, and a shifted
wrong-sign row tests the preceding-run alternative.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|bernstein_price/]]: Feasibility inside a small span of short integer rows has an
explicit integer price. An integral separator refutes automatic
feasibility for an arbitrary primitive formal pair.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|bernstein_selection]]: Nonnegative Bernstein coordinates give relative-width loss O(M),
with no factorization restriction. Exact local rows survive the
earlier class obstructions; uniform existence and price remain open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/_index|bounded_carries/]]: Balanced homogeneous lifting represents a possible literal orbit
in degree below M/8. Five-valued carries retain the gap between
equality at the rational point and formal binary contact.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/coefficient_selection|coefficient_selection]]: Primitive determinant endpoints give sufficient non-collapse tests.
A gap-row dominance condition also supplies the signed relative-width
exit, but neither test includes a uniform row supplier.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|cyclotomic_selection/]]: Products of cyclotomic polynomials at dyadic monomials have enough
relative width for signed literal exclusion. A binary trace family
refutes their uniform availability, even with degree slack.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|evidence/]]: Exact finite controls for discrepancy valuation, a generated
colliding row, the necessary separation hypothesis, rational
continuation models and literal parity-seed separation.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/_index|finite_defect/]]: A finite binary change preserves the eventual model's localized
ideal but can create nonzero modular roots in a shorter proper row.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed_growth]]: A fixed rational denominator forces eventual escape from a bounded
real interval. Expansion then permits relative width exp(-o(k))
in the signed literal nonvanishing test.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/_index|span_selection/]]: Affordable formally independent pairs can have a sign-changing
shifted span even after cancellation at the actual evaluation point.
An explicit inflated family illustrates the remaining adaptive choice.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/_index|width_and_depth/]]: A weaker relative evaluation condition gives signed literal
nonvanishing through the fixed rational-denominator interface.

***

This is an author-recorded investigation by Plasma AI of the
nonvanishing link in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval approximation]]. Its object is the full arbitrary-choice
logarithmic-depth family, not a periodicity restriction on that family.
The target [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
remains open.

The attempted theorem is the local uniform supplier: under the
supplied lambda_1<=L_0 hypothesis, construct rows in the degree and
height range below whose literal integer form is nonzero. A pair
can supply this by evaluated independence; a single row can supply
it by proved signed literal non-equality. A deciding obstruction to
a proposed supplier must cover every row it proposes at those
parameters, rather than one badly chosen pair.

## Literal interface

Write alpha=log_2(3). At a shifted plateau start k=2^n put

```text
d=n+6,  G=floor((alpha-1)d)-2,  a=d+G,
D=3^d,  x=2^a,  q=x/D in (1/8,1/4).
```

The choice bits b_i are arbitrary in {0,1}. Put c_0=1,
c_(i+1)=2^b_i c_i and H_M(z)=sum_(i<M)c_i z^i. The literal
shifted seed is y=Z_k-1. The fixed-denominator, symbolic-height and
family-membership fragments of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824]]
are used within that claim's accepted tier-1 scope. Together with
the elementary local run telescope, the literal interface is

```text
y=-(1-2^d/D)H_M(q)+q^M c_M y_after,
H(y)<=C_nu 2^(3k+2)
```

under a hypothetical fixed rational original seed nu. Its reduced
denominator divides a fixed odd integer; y_after is odd in Z_2.
The exact current run depth also gives v_2(y+1)=d.
That input proves DIV*, literal TENDING and strict subcriticality
for every choice sequence, without proving its seed irrational.

For an integer row (P,Q) with QH_M-P divisible by z^M, degree ell
and coefficient height C, write y=A_y/B_y in lowest terms with
B_y positive and odd. Homogenization to degree ell gives

```text
I=B_y(D-2^d)P^h+A_y DQ^h,
v_2(I)>=aM,
|I|<=2H(y)(ell+1)C D^(ell+1).
```

The required conclusion is I nonzero. Independent evaluated rows
supply it for every rational y. A positive P(q)/Q(q) supplies it
for positive realizers only. A signed-rational conclusion requires
actual non-equality with y.

Every contact-order hypothesis below uses the retained order.
Removing a common z^v lowers it from M to M-v. Removing a
common Dz-x preserves it. A small-model or relative-width
criterion must be checked with the resulting order.

## Supplied formal pair and the unresolved price

Let lambda_0<=lambda_1 be the reduced degrees of the order-M
polynomial module; their sum is M. The supplied author-standing
degree-slack input has the precise hypothesis
lambda_1<=L_0=floor(5M/8). Under it there are two formally
independent integer rows with

```text
ell<=L_0+O(M/sqrt(d)),   log_2 C=O(M sqrt(d)).
```

This input is a premise here, not a newly verified theorem.
After cancelling any factor Dz-x common to the two entries of
either row, its evaluation is nonzero. Their determinant is z^M E.
A root q of E has multiplicity mu=O(M/sqrt(d)). For a local
multiplier f=F/S with deg F<mu, S positive, and
T=max(S,||F||_infinity), exact elimination gives

```text
R_new=[F R_0+S R_1]/(Dz-x)^mu,
deg R_new<=ell-1,
C_new<=(mu+1)C T/(D-x)^mu.
```

The existence of f over Q does not bound T. At
M=ceil(16k/d), which fits for n>=11, the sufficient total price is

```text
ell<=5M/8+o(M),
log_2 C_new<=(M/4)log_2 D+o(Md).
```

It leaves the eventual margin (2 alpha-3)k-o(k) after the
universal prefix height. The fixed-degree full-span assertion is
false at these height prices and is not used. A full span at
unrestricted height is a different statement. The branch
lambda_1>L_0 and extension to all DIV*/TENDING words remain
separate obligations.

## Editable construction

The construction has discrepancy, denominator and relative-width
interfaces, a priced finite-defect test family, and a small polynomial
representation of possible literal orbits. Signed orbit growth supplies
a stronger width consumer. A cyclotomic value class meets it, but the
attempt to use that class uniformly is refuted. A Bernstein cone
supplies a broader candidate with a precise integer construction gap.
Coverage remains open.

First,
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757]]
transfers a separated first coefficient discrepancy at index j
to the exact collision price

```text
v_2(Q(q))>=a(M-j)-tau,
2^(a(M-j)-tau)<=C D^ell/(1-q).
```

Here tau is the discrepancy valuation. Its value must be
less than a plus a common valuation floor for all later
coefficients. A Dz-x pulse refutes omission of that
separation hypothesis.

For a proper comparison model A/B, degree h, odd B(0),
and coefficient height K, the discrete ratios one and two
provide the required floor whenever

```text
2^h(h+2)K<2^a.
```

Put R=h(h+1)/2 and U=(h+2)K. If M>R and

```text
(D-x)2^(a(M-R)-R)>U C D^(ell+1),
```

then
[[theory/g1_tower/L758_small_model_literal_exit/_index|L758]]
proves that a model representing the row's value must have
an infinite binary-ratio Taylor sequence. Its fixed-depth
parity word differs from the literal logarithmic-depth tail.
This gives actual non-equality for signed rational seeds.
Every fixed model satisfying the algebraic hypotheses
eventually meets these inequalities at the longer-window
price. Growing models with h+log_2 U<a and h^2=o(M)
are also covered.

Second, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/arithmetic_exit|denominator
construction]] uses an integral certificate
UP+VQ=m z^s. If J=D^(deg Q)Q(q), and n_[6] removes
the factors 2 and 3 from |n|, then
[[theory/g1_tower/L759_denominator_exit_certificate/_index|L759]]
gives

```text
den_(>3)(xi)>=J_[6]/[m_[6] gcd(J_[6],D-2^d)],
xi=-(1-2^d/D)P(q)/Q(q).
```

If this lower bound tends to infinity along selected
windows, xi cannot equal literal y with its fixed
rational-denominator bound. An exact binary-prefix row
shows how common roots at zero modulo an odd prime can
be removed from m, even when its raw resultant is large.

Third, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/_index|relative-width
construction]] uses the exact current depth and fixed rational
denominator. Put

```text
E=N(Q)(2q)^M/(1-2q),   N(Q)=sum_j |Q_j|2^(-j),
eta=|Q(q)|/E.
```

[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]]
proves that equality of xi=-(1-u)P(q)/Q(q) with literal y
forces

```text
den(y)>=2^d/V>2^d eta/(1+eta),
V=(2q-u)/(1-2q)+(1-u)/eta<1+1/eta.
```

Consequently 2^d eta/(1+eta) tending to infinity along
selected windows gives signed literal non-equality, with
no added row cost. For example eta>=2^(-theta d), theta<1
fixed, suffices. The stronger relative sign test eta>1
meets this condition too. Positivity alone, without a bound
on the value, remains a distinct and weaker input.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed
growth argument]] uses more of the literal interface. For
rho(y)=distance(y,[-2,0]), the fixed rational denominator and
unbounded exact depths force rho(y_j0)>0 at some fixed index.
Each later literal run expands rho by a factor greater than two.
Since L761 also gives rho(xi)<1/eta, a collision requires

```text
eta*rho(y_j0)*product_(j_0<=j<k)[1/(q_j 2^b_j)]<1.
```

Therefore log^+(1/eta)=o(k) suffices for signed non-equality;
the depth-only eta>=2^(-theta d) condition is unnecessary when
this full orbit interface is used. The row's height price is
still required separately.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|cyclotomic
construction]] proves this width bound for
Q=gamma z^w product Phi_m(2^u z^v), with integral u and
positive v,m. It uses a stated two-logarithm specialization
of Matveev's published Corollary 2.3. However, an exact
binary trace family has no such denominator at degree
5M/8+o(M), at any coefficient height, and has a phase in
lambda_1<=L_0. Its small denominator modulo 3 also need
not lift modulo 9. This refutes that proposed universal
supplier, not the general arithmetic-or-literal alternative.

The replacement by all
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/positive_feedback|nonnegative
feedback recurrences]] also fails. Binary endpoint ratios force every
active lag to repeat the constrained tail, so such a row supplies a
dyadic binomial row at the same degree. The trace family excludes it.
The argument permits common initial powers of z with their actual
contact loss; it does not treat continuous ratios as binary choices.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
construction]] permits mixed feedback signs. For

```text
Q=sum_(j=0)^L beta_j z^j(1-2z)^(L-j),
beta_j>=0,   beta nonzero,
```

it proves |Q(q)|/N(Q)>=4^(-L), hence relative-width loss O(M)
and eventual signed literal non-equality. The remaining construction
is a nonnegative integer vector in the explicit binary contact
kernel, with the required coefficient price. Exact local rows include
one outside the cyclotomic class. They do not prove uniform
feasibility. A generic rational basic solution has only a quadratic
logarithmic height bound, so feasibility alone does not pay the price.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|small-span
selection lemma]] gives a different price mechanism. If t independent
integer rows of height C_0 and degree L have a real span meeting the
cone, an integer cone row in that span has height at most
t! C_0^t 3^(L(t-1)). Consequently t=o(sqrt(d)) supplied short
rows with log_2 C_0=O(M sqrt(d)) pay only o(Md), once their
cone feasibility is established. Shifts through degree s=o(sqrt(d))
of a supplied formal pair are one possible such span. The lemma
does not assert their feasibility. An exact primitive, coprime
pair whose denominators all integrate to zero on [0,1/2]
refutes that assertion for an arbitrary frozen pair, while the
same binary word has another cheap cone row.

The new selection obligation is to choose a feasible small span
with its coefficient bounds, rather than solve the entire cone
and charge for an arbitrary rational vertex. A finite-difference
formulation gives an exact strict-dual test. An explicit punctured
four-run family has a cone row with full order-M contact, degree
5M/8+O(1), and logarithmic height O(M); it cannot serve as a
conductor counterfamily to the price. These facts do not establish
coverage of arbitrary binary choices.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/_index|moment
construction]] rules out a stronger arbitrary-pair recipe at the
actual asymptotic price. For every word in the supplied degree branch,
it produces a formally independent pair with degree
L_0+ceil(M/ceil(sqrt(d))) and logarithmic height
(3/32+o(1))M sqrt(d), whose denominators have many zero moments.
Even after cancelling each maximal common Dz-x power, all nonzero
combinations with polynomial multipliers through degree
floor(ceil(M/ceil(sqrt(d)))/16) have sign-changing denominators on
(0,1/2). The separating weight is an even power of Dz-x. This
does not assert polynomial coprimality or persistence under other
common-factor cancellations. It leaves adaptive span selection open.
Replacing the normalized pair A,B by A,A+(Dz-x)B forces identical
nonzero evaluations at one additional degree while preserving the
moment obstruction. It does not obstruct arithmetic correction or
prove a relative-width bound fails at the single point q.

A different proposed obstruction, inserting a central zero into each
long block of ones decorating a fixed word, also has an explicit exit.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/inflation|endpoint-factor
inflation formula]] supplies contact22t, degree13t and logarithmic
height O(t), with nonnegative Bernstein coordinates. Truncation gives
degree13M/22+O(1) at every sufficiently large requested length M.
It is a restricted family supplier, not coverage of arbitrary choices.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/_index|one-defect
diagnostic]] refutes the assumption that odd common roots
of short binary rows all occur at zero:
[[theory/g1_tower/L762_binary_nonzero_root_control/_index|L762]]
has a proper row whose nonzero root modulo 17 is hit by an
actual q. This does not refute the arithmetic-or-literal
alternative. For every window differing in at most one bit
from a p-periodic word, p=M-floor(5M/8),
[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]]
selects a periodic segment of length K>=M/2 at offset
t<=M/2. Its row has degree p, height at most 2^p and a
candidate value between -2 and -1. The same longer-window
margin survives the reduced contact and recentered literal
height. Arbitrary binary words need not have this segment.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/_index|balanced
orbit construction]] gives another arithmetic interface for
the remaining literal case.
[[theory/g1_tower/L764_balanced_literal_orbit/_index|L764]]
represents every numerator A_j of a hypothetical rational
finite orbit by a proper polynomial P_j, with one shared Q,
coefficient height below D/2 and

```text
-(N/D)P_j(q)/Q(q)=A_j/B,
P_j-Q-2^b_j zP_(j+1)=(Dz-x)C_j,
||C_j||_infinity<=2.
```

The common degree satisfies
h/M<=3/(16 log_2 3)+o(1)<1/8 on the stated longer windows.
The weighted carry sum K_M=sum_(j<M)c_j z^j C_j obeys

```text
QH_M-P_0=-(Dz-x)K_M-c_M z^M P_M.
```

Thus evaluated lifting does not supply formal contact:
the latter requires z^M to divide K_M. The exact controls
show why neither canonical lifting, linear continuation
at fixed coefficient height, nor a valuation-only
periodicity inference removes that obligation. A constrained
carry row

```text
(Dz-x)V K_M-W=0 mod z^M
```

returns (P_0 V-W,Q V), whose literal form is nonzero
exactly when W(q)!=0. With deg V<=L_0-h, a pigeonhole
construction supplies the contact and coefficient logarithm
O(M); the returned degree is at most L_0. However, every
integer carry series forces a nonzero W(q) to have
coefficient logarithm at least
(3M/8+h-1)log_2 D-3M-O(1). This exceeds the allowance:
the cheap constrained return always has zero literal form.
The next carry argument must use the coupled transition
structure and avoid that transfer of precision. A forced
common factor supplied for every integer series does not
classify the binary words.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/coefficient_selection|coefficient
selectors]] give two additional precise consumers. Primitive
determinant endpoints certify non-collapse if their 2-adic
or 3-adic valuation is too small for Dz-x to divide them.
Both tests can fail on an affordable pair that is nevertheless
evaluated-independent. A gap-row dominance condition implies
the signed relative-width exit after the actual contact loss.
Neither observation supplies the missing uniform selection.

The open step is uniform selection: obtain one of these
certificates, another literal non-equality class, or an
affordable local multiplier from every collapsed short pair.
No uniform bound on the surviving odd factors, a useful
monomial Bezout price, or relative width has been proved.
The narrower remaining case is a pair whose common value
could meet the fixed-denominator constraint, exact growing
depth and eventual exponential distance from [-2,0]. The
positive nonbinary conductor's bounded common value is
outside this case. The trace obstruction shows that a new
selector must permit factors beyond the tested cyclotomic
class, as the Bernstein construction does, or supply a priced
correction directly. Neither the
modular recurrence nor its high-order pole is an evaluated
certificate for the original row.

The continuously ratio-bounded conductor and the one-jump
absolute evaluation failure remain controls at their actual
scopes. Proper rational functions can have the wrong sign,
and linear dyadic contact does not force infinite dyadic
continuation. Those facts are not replaced by a positivity
assumption in this sketch. Moreover,
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]]
has the wrong sign and passes the preceding-run 3-adic
congruence. Its nontrivial denominator supplies a different
exit. Its fixed short contact is not a target-scale
counterexample.

## Proof alternatives and their deciding steps

The following are alternatives for the same local theorem, not
independent proofs of L527. Every local result and supplied
construction here remains at author standing.

| Route | Held steps | Deciding step and present result |
| --- | --- | --- |
| Correct a collapsed formal pair. | The supplied degree-slack pair and exact division formula retain degree and height control up to T. | Bound the primitive local multiplier using the actual binary word. Signed growth improves a scalar bound by k bits, but the estimate below still exceeds the price. No binary counterexample to every permitted correction is proved. |
| Select a row with a controlled real value. | L761's real tail bound and signed orbit growth make loss o(k) sufficient. The cyclotomic-composition class has loss O(M log d). | Both the uniform cyclotomic supplier and its nonnegative-feedback replacement are refuted, including degree slack. A general gap-row supplier remains open; the generic count below does not force its leading coefficient at the required price. |
| Construct a nonnegative Bernstein kernel vector. | The cone has relative-width loss O(M). A feasible span of t short rows has height at most t! C_0^t 3^(L(t-1)); t=o(sqrt(d)) at the supplied short-row height pays o(Md). | Select a feasible short span adaptively, or price a full-kernel cone point by another construction. Affordable moment-constrained pairs resist small polynomial shifts even after evaluation-factor cancellation. This is not an obstruction to another pair or the full cone. The punctured-period and central-zero inflation candidates have explicit linear-height exits. |
| Use the fixed rational denominator through an exact model. | L759 supplies a denominator lower bound from a monomial Bezout certificate; L758 supplies a separated small-model exit. L764 represents a literal orbit by balanced polynomials. | A useful Bezout price or a small model with actual formal contact is missing. The generic carry return is too expensive when nonzero. The trace family's small mod3 model fails its normalized mod9 lift, so that modular model supplies no replacement integer contact. |

For the first route, consider even a simple bad root and homogenize
two degree-ell rows to integers (p_i,q_i). If their nonzero
evaluations share the literal ratio, write

```text
(p_i,q_i)=g_i(r,s),   gcd(r,s)=1,
r/s=P_i(q)/Q_i(q)=-(D/N)y_k,   N=D-2^d.
```

Signed growth gives |r|>=|y_k|>=c_nu 2^k eventually, for
some positive constant c_nu. The direct scalar correction
f=-g_1/g_0 therefore has, after reduction, the upper bound

```text
T<=C D^ell/[(1-q)c_nu 2^k].
```

Using this in the simple-root correction gives only

```text
log_2 C_new<=2 log_2 C+(ell-1)log_2 D-k+O_nu(1).
```

At ell=5M/8+o(M), log_2 C=o(Md), this leading cost is
(5 log_2(3)/8-1/16)Md. The required leading cost is
(log_2(3)/4)Md. Thus this bound does not certify the
correction. It is a failed estimate, not a lower bound on
the actual multiplier. A binary-specific common divisor of
the scalars, or additional local structure for higher
multiplicity, is still needed.

For the second route, shorten contact to K if useful and
set r=K-ell-1. Force a gap after a designated leading
coordinate in the normalized kernel. When that leading
coordinate is not identically zero on the kernel, the
subspace on which it vanishes has codimension one.
The generic outside-subspace count consequently has
exponent one and a sufficient coefficient logarithm

```text
r(r-1)/2+r log_2(2u),
```

where u is the number of retained coordinates. In this
method, the literal size inequality already requires
r>=(3/(16 log_2 3)+o(1))M, even before paying a new
coefficient height. Hence the count returns a quadratic
logarithmic price, beyond O(Md). Merely shortening the
window does not repair that argument. If the designated
coordinate vanishes identically, it does not even give the
desired gap relation. Neither case refutes a different
binary-specific selection theorem or the adaptive choice
of the leading coordinate.

For the fixed-denominator route, a generic resultant bound from degree
O(M) and coefficient logarithm O(M sqrt(d)) costs
O(M^2 sqrt(d)); it cannot certify the useful monomial
Bezout price against an evaluated denominator of size
exp(O(Md)). The low-degree modular model supplies no
missing bound: its failed lift is an exact warning against
that inference. The balanced-literal construction likewise
supplies evaluated equality without the required formal
contact.

The remaining supplier must therefore control an actual
integer row outside the refuted cyclotomic class, or pay
for evaluated correction using additional binary structure.
The scalar-gcd price, the affine gap selection, and the Bernstein
cone's feasibility and integer price are specific remaining
obligations. No field inverse, sampled
determinant or modular rank calculation is being treated as
their uniform certificate.

## Standing

The L824 fixed-denominator, symbolic-height and family-membership
inputs retain their accepted tier-1 scope. The formal-pair input,
the new polynomial-row arguments and L757–L764 remain
author-recorded, tier 0.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|comparison
evidence]], [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/_index|width
evidence]] and [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|finite-defect
evidence]] and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/_index|balanced-carry
evidence]] retain their exact controls. Signed growth and
the cyclotomic-class and Bernstein arguments are also author-recorded;
the cyclotomic binomial estimate consumes its stated published logarithmic-form
bound. Their [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|trace
and value evidence]] checks the specified finite instance.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence/_index|moment
and inflation evidence]] retains the exact new controls; the associated
unbounded statements also remain author-recorded.
This page is an editable argument with an open uniform selection link.
It supplies no independent verification, whole-family
exclusion, repair of L765, or use of L699.
