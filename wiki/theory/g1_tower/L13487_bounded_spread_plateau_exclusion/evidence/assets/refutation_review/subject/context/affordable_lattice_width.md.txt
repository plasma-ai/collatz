---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width
title: A complete affordable span with a priced width test
desc: |
  A verified reduced integer basis captures every affordable contact row
  with linear additional logarithmic height. Exact projection supplies
  a positive width certificate or an upper bound on the entire original
  affordable span. Uniform binary width remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T22:35:48Z
---

# A complete affordable span with a priced width test

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence/_index|evidence/]]: Prescribed binary words test saturated integer contact bases,
the affordable-prefix price, projection and signed rounding.
All literal and weight checks use the same resulting row.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/numerator_width_interface|numerator_width_interface]]: A numerator-prefix direction gives an explicit projection-width bound
in the complete priced span. Literal separation selects an original
paid generator; fixed-jet correction fails while uniform binary
cone membership remains open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|projected_binary_selection/]]: Exact evaluated rank separates the direct cases from one common
error scalar. A cheap core bounds model degree. Binary transition
splitting supplies every model with at most four denominator terms;
weighted state and factor bounds give conditional dense-model exits.
Complete counterfamilies retain paid exits. General cofinal supply is open.

***

This construction by Plasma AI makes the span in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/_index|the signed rounding consumer]]
accessible by a finite, exact construction. Its output contains every
contact row below a specified height, and its generators cost only
an additional exp(O(M)) factor. It does not assume that a full basis
of the contact lattice is affordable. The construction and its proof
are author-recorded; no independent tier is asserted.

The attempted conclusion is a uniform width bound for arbitrary binary
windows. That conclusion is still unproved. The proved result below is
the complete generator and its quantitative certificate, including its
composition with the literal consumer. The finite controls test the
generator on previously difficult words, not the uniform conclusion.

## 1. The actual integer lattice

Let M>L>=0, u=L+1, c_0=1 and c_(i+1)/c_i in {1,2} for
0<=i<M-1. Put H_M(z)=sum_(i<M)c_i z^i. Work with the lattice

```text
Lambda={ (P,Q) in Z[z]^2 : deg P,deg Q<=L,
                              Q H_M-P=0 mod z^M }.
```

Identify a row with its 2u coefficients, including trailing zeros,
and use their ordinary Euclidean norm. Its coefficient height is
the maximum absolute coordinate. Write t for the lattice rank.
The denominator determines the numerator, so t<=u. Always
t>=2L+2-M, which is positive at L=floor(5M/8).

There is an exact saturated basis construction. Form the integer
tail matrix

```text
A_(n,j)=c_(n-j),     L+1<=n<M, 0<=j<=L.
```

Find an integer unimodular U with B=U A^t in row Hermite form.
The rows of U indexed by zero rows of B form an integer basis of
ker A. Indeed, write any integer Q uniquely as an integer combination
of the rows of U. Its product with A^t vanishes precisely when all
coefficients on the independent nonzero rows of B vanish. For each
kernel row Q, set P=(Q H_M)_(<=L). This gives a basis of Lambda.

The unimodularity and matrix product are part of the certificate.
A rational nullspace with individually cleared denominators need not
give this lattice. Neither a polynomial order basis over Q[z] nor
rowwise removal of integer content supplies the omitted saturation.

An incremental primitive construction avoids a large unreduced Hermite
transformation. Start at contact L+1 with the u rows whose denominators
are 1,z,...,z^L and whose numerators are their products with H_M
truncated at L. At the next coefficient n, compute each discrepancy
delta_i=(Q_i H_M-P_i)_n. If all vanish, the current basis already
has contact n+1. Otherwise put a nonzero discrepancy in the first
position. For a pair of discrepancies a,b with b nonzero, take
g=gcd(a,b)>0 and integers s,t with sa+tb=g. Replace their rows by

```text
R_0' = s R_0+t R_i,
R_i' = -(b/g)R_0+(a/g)R_i.
```

The transformation has determinant one and discrepancies g,0.
After all such updates, discard the sole nonzero-discrepancy row.
The remaining rows are the entire integer kernel of this new
functional, because g times the first integer coordinate can vanish
only when that coordinate is zero. This proves the induction even
when some contact equations are dependent. Integral lattice reduction
can be performed between updates. No degree or contact loss occurs.

There is a smaller independent saturation certificate for the final
output. Let K be its t by u denominator matrix. Check

```text
A K^t=0,     t=u-rank_Q(A),     K J=I_t
```

for an explicit INTEGER u by t matrix J. The last identity implies
independence and saturation: if an integral v in the rational row
span is v=alpha K, then alpha=vJ is integral. Thus these checks
prove that K is the whole integer kernel, without computing the
determinant of an enormous intermediate transformation. Such J is
obtained from row Hermite reduction of K^t once the basis is reduced.
The numerator graph is checked separately. These certificates, not
an implementation's declared normal form, establish completeness.

## 2. A complete prefix of a reduced basis

Let b_1,...,b_t be an integer basis of Lambda. Write b_i^* for its
orthogonalized vectors, s_i=||b_i^*||_2^2, and mu_(i,j) for the
coefficients in b_i=b_i^*+sum_(j<i)mu_(i,j)b_j^*. Require the exact
rational checks

```text
|mu_(i,j)|<=1,      s_i>0,      s_(i+1)>=s_i/2.       (1)
```

Such a basis can be constructed without a hypothesis on the word.
For example, integral size reduction to |mu|<=1/2 followed by
adjacent swaps until
s_(i+1)+mu_(i+1,i)^2 s_i >= (3/4)s_i gives (1).
Termination follows from the positive integer potential
product_(j=1)^t det(<b_a,b_b>_(a,b<=j)): each swap multiplies
it by a factor less than 3/4, while size reduction preserves it.
All transformations are unimodular. This argument proves existence;
no claim about practical running time is needed. An implementation
may propose another reduced basis, provided that it is a certified
integer basis and the exact conditions (1) are checked.

Fix H>=1, put B_0^2=2u H^2, and define

```text
j_* = max {j : s_j<=B_0^2}, or 0 if the set is empty,
V_H = span_R(b_1,...,b_(j_*)),
F_L = 2u 2^ceil(t/2).
```

Let S_H be the real span of ALL members of Lambda of height at
most H. Then

```text
S_H subset V_H subset S_(F_L H).                     (2)
```

To prove the first inclusion, write a nonzero lattice vector v as
sum_i m_i b_i, with integral m_i, and let j be its last nonzero
index. Projection perpendicular to b_1,...,b_(j-1) gives

```text
||v||_2 >= |m_j| ||b_j^*||_2 >= sqrt(s_j).
```

A row of height H has norm at most sqrt(2u)H. Hence j<=j_*.
This proves inclusion for every such row, not only a sample.

For the other inclusion, (1) implies, for i<=j_*,

```text
s_i <= 2^(j_*-i) B_0^2,
||b_i||_2^2 <= sum_(h<=i)s_h < 2^j_* B_0^2.
```

Thus every displayed generator has coefficient height at most
2^(t/2)sqrt(2u)H<=F_L H. Its degree and original contact order
are unchanged. In particular log_2 F_L=O(M).

The cutoff is the LAST admissible orthogonalized length. Stopping
at the first long row, or filtering by the ordinary lengths without
the preceding argument, does not prove (2). The output is not
claimed equal to S_H: the interval between H and F_L H is explicit.

## 3. Exact pointwise width of the constructed span

Fix a rational 1/8<q<1/4. For a denominator Q put

```text
N(Q)=sum_(j=0)^L |Q_j|2^(-j),
sigma_q(V)=max{ |Q(q)| : (P,Q) in V, N(Q)<=1 }.
```

Write R_i=(P_i,Q_i) for the selected generators, s=j_*. Their
denominators are independent. Form the rational columns and vector

```text
a_i=(2^(-j)(Q_i)_j)_(j=0)^L,
e=((2q)^j)_(j=0)^L,
U=[a_1 ... a_s],     G=U^t U,     b=U^t e.
```

For s>0 the matrix G is positive definite. Set

```text
p=U G^(-1)b,       kappa^2=b^t G^(-1)b=||p||_2^2.
```

For s=0 put p=0 and kappa=0. These are exact rational
computations; no numerical rank tolerance is used. If p!=0, then

```text
gamma=kappa^2/||p||_1,
kappa/sqrt(u) <= gamma <= sigma_q(V_H) <= kappa.     (3)
```

Indeed e-p is orthogonal to the selected columns. The denominator
whose normalized coefficient vector is p/||p||_1 belongs to V_H,
has norm N=1, and evaluates to gamma. Cauchy--Schwarz gives the
first inequality. For any v in that column span with ||v||_1<=1,
|e dot v|=|p dot v|<=kappa. This proves the last one.

Consequently a positive gamma certifies a real direction in a
span generated at height F_L H. In the other direction,

```text
sigma_q(S_H)<=kappa.                                (4)
```

A small kappa is therefore a bound on ALL rows at the original
height H. It is not merely a failure of a chosen pair or a sampled
basis. Comparisons against a rational threshold can use kappa^2
and need no square-root approximation. The loss between the lower
and upper width certificates is at most sqrt(u). A negative
certificate at one H does not control S_(F_L H) or every height
allowed by the asymptotic slack. Refuting the full supplier would
require the bound to persist through that allowed slack.

For an additional paid denominator a, put a_perp=a-proj_V(a)
and r=e-p. If a_perp is nonzero, the exact update is

```text
kappa_new^2=kappa^2+(r dot a_perp)^2/||a_perp||_2^2. (5)
```

This follows by orthogonal projection onto the newly added line.
It explains why individual-row evaluation scores can miss a useful
cancelling combination. It does not price a row outside (2).

## 4. The same-row literal and weight interfaces

At the logarithmic scales use

```text
k=2^n, d=n+6, D=3^d, x=2^(floor(d log_2 3)-2), q=x/D,
M=ceil(16k/d), L<=5M/8+o(M),
log_2 H <= (M/4)log_2 D+o(Md).
```

If the constructed span has log_2(1/gamma)=o(k) on a cofinal
set of these windows, the signed rounding construction gives an
integer contact row of height

```text
C <= 10s F_L H 2^L/gamma,
|Q(q)| > (gamma/2)N(Q),
xi=-(1-2^d/D)P(q)/Q(q),       |xi|<4/gamma.          (6)
```

The price is still log_2 C<=(M/4)log_2 D+o(Md). Large
rational coefficients in the projection are not cleared before
rounding and introduce no condition-number charge.

The actual real error also stays on this row. For any infinite
binary-ratio extension F of H_M, the contact equations and
c_j<=2^j give

```text
|Q(q)F(q)-P(q)| <= N(Q)(2q)^M/(1-2q).
```

This is a real convergent-series bound, not an identification of
F(q) with a 2-adic seed. The literal integer below instead uses
the finite block identity and the actual moved seed.

Under the fixed signed rational seed and exact-depth hypotheses
of the signed consumer, the actual moved value has |y_k|>c_nu2^k
eventually. Thus xi!=y_k for this SAME row. With y_k=A/B_k
reduced and B_k odd, the literal integer is

```text
I=B_k(D-2^d)D^L P(q)+A D^(L+1)Q(q),
I!=0,        v_2(I)>=aM,
aM-log_2|I| >= (2log_2 3-3)k-o(k) -> infinity.       (7)
```

Here a=log_2 x. Every denominator is cleared before the valuation
estimate; Q(q) is not assumed a unit. These deductions consume
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824's fixed-denominator normalization]]
and the signed consumer at their author standing.

The normalized integer weight interface is also literal:
W_j=c_(L+1-j)Q_j satisfies the normalized contact matrix.
Conversion back multiplies (P,Q) by c_(L+1)<=2^(L+1).
That additional factor is exp(O(M)) and is absorbed in (7).
There is no free coefficient saturation or polynomial division.

Thus a uniform lower bound in (3) would exclude arbitrary
logarithmic-depth choices. This construction supplies the complete
span and its price, not that bound, and not full L527.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/_index|literal-span
consumer]] needs a weaker output than (6). Under rationality every
original priced generator must have zero literal form by the size
bound. A separating real direction therefore selects one of those
original generators, without rounding it. Exact signed growth gives
|y_k|>=c_nu2^E_k, and it suffices that

```text
limsup 2^E_k gamma_k (2q)^(-M)=infinity.
```

For example gamma_k>=(2q)^M 2^(-theta k), with one fixed
theta<1 cofinally, would suffice with no inverse-gamma height charge.
Its projected-error alternative tests exact independence of evaluated
pairs first and requires a scalar bound only on the collinear branch.
Uniform binary supply remains open under either sufficient condition.

A sufficient direction can also be specified by its numerator.
The [numerator-cone composition](numerator_width_interface.md)
uses the reciprocal coefficient bound to compare N(P) and N(Q)
within L+1. At L=floor(5M/8), M>=64 and
1/8<q<=251/2000, a nonzero numerator-C_7 direction in V_H
therefore implies the rational lower certificate

```text
gamma >= Gamma = 63(2q)^L/[1004(L+1)^2].
```

Its logarithmic loss is O(M), which (6)-(7) pay on the same
rounded row for either sign of the fixed rational seed. Cone
membership is required cofinally within that evaluation band
for the actual word. Neither the reciprocal norm estimate nor
the complete-prefix construction proves that membership.

## 5. The whole-plateau version keeps its own currency

The same prefix lemma applies directly to the integer WEIGHT
lattice in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau descent]].
Use its normalized integer matrix, Euclidean weight norm, u=L+1,
and B_0^2=u H_0^2. For H_0=2^M, the selected generators have

```text
||W||_infinity <= 2^(t/2)sqrt(u)H_0
                <=2^(3M/2+O(log M)).                (8)
```

Their real span contains every weight row of height at most 2^M.
The rows and generators are rational, so real-span inclusion is
also rational-span inclusion. Taking Q[z] spans preserves it.
In the branch where the full base-height module has rank two,
this explicitly generated larger module also has rank two and
index degree O(M/d^2+1): its index polynomial divides the former
one, since both are full-rank submodules of the contact module.
This does not assert that the base module always has rank two.

Equation (8) leaves at least (5/2)M-O(log M) logarithmic
weight-height slack within the 2^(4M) literal budget. It does
not price relations or repeated root removal in that slack.
The generic conductor controls still prohibit such an inference.
This is a weight-lattice statement proved anew; the coefficient
price in (6) is not transplanted to the whole plateau.

## 6. Controls, failed inference and next question

The [evidence](evidence/_index.md) checks exact saturation, primitive
border updates, the prefix certificates, projection, rounding,
weight membership and a finite literal integer. A periodic control
has M=128, L=80, d=6 and choices repeating 1^23 0^25. Its
full lattice has rank 34, while the selected prefix has rank 33
at H=3^192. Every selected row has at most 24 coefficient bits,
so all its generators are already below H. Both inclusions in
(2) consequently give S_H=V_H in this control. Its exact
affordable span has dimension 33, and the resulting projection
certificate exceeds 1/2.
The missing full-kernel direction is not needed for width.
This is a finite algebra control, not a logarithmic-window scale.

Other controls include the three-run, punctured-period, overlapping
binary and quadratic-delay patterns, and specified prefixes of the
retained changing-bias inputs. The near-dependent constant-word
control has individually tiny evaluations and a cancelling span
with width greater than 1/2. None is an all-word experiment.

The universal proof attempt stops at an exact place. Reduction
controls the integer price and proves coverage (2); it gives no
bound on the angle between the normalized denominator space and
e. The projector supplies that angle without a conditioning loss,
but computing it on selected words is not a proof for every word.
No additional arbitrary-choice class is excluded by these tests.

The successor is to use the ordered binary contact equations to
bound (3) for this complete, priced prefix, or to produce a
binary family with a small upper certificate (4) and determine
whether a separate paid literal exit covers it. The construction
removes the need to enumerate all short vectors and the ambiguity
of a sampled span. A bound on reduction lengths alone, or another
unrestricted short vector, cannot discharge the missing geometric
estimate. Real positivity cones remain sufficient alternatives;
this pointwise construction does not require one.

## 7. The next contact does not have the guessed angle cost

One attempted induction was to charge each new binary contact
at most the factor 2q in kappa. This would give a total
logarithmic width loss O(M). It is false even when the entire
contact lattice has a basis of coefficient height two.

Fix L=5, q=16/81 and coefficients

```text
c=(1,1,2,4,8,16,32,32),      bits=0111110.
```

Compare contact 7 on the first seven coefficients with contact
8 on all eight, at the same degree cap and height H=2.
Saturation and the displayed height bound in the evidence prove
that both affordable spans are the entire corresponding real
contact kernels. Their squared projection widths are

```text
kappa_7^2=53465159817402900581/72945992754341572806,
kappa_8^2= 6155217438227501056/60788327295284644005,
kappa_8^2/kappa_7^2
 =15381634581159936/111339358220330905 < (32/81)^2.
```

The exact update explains the missing operation. Let V be the
normalized denominator space before a new contact equation,
p=proj_V e, and g=proj_V ell, where ell is that equation's
coefficient vector. If g!=0, its new kernel has

```text
p_new=p-g (p dot g)/||g||_2^2,
kappa_new^2=kappa^2-(p dot g)^2/||g||_2^2.
```

Unlike adding a paid generator in (5), a primitive border update
removes a direction. Binary entries and a cheap basis alone do
not give the proposed factor 2q. This finite control is not a
counterexample to a weaker uniform factor, an amortized O(M)
loss, or the final width supplier. The successor must control
the accumulated projected losses, including any changes of the
priced prefix, from the ordered binary equations. Repeating the
failed one-step inequality or discarding the removed direction's
contribution cannot supply that estimate.

Nor can the large losses simply be charged to new common powers of z.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/binary_border_loss|unchanged-valuation
control]] has full height-four bases at contact 11 and 12, cap 7,
and q=128/729. Both minimum valuations are zero while the width
again loses more than the factor 2q. That control's evaluated pairs
are independent; it does not refute the final literal supplier.
