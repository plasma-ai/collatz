---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces
title: Composing affordable contact with literal exclusion
desc: |
  A common integer form composes signed relative width and arithmetic
  certificates at their actual prices. Chronological lower jets and
  weight-lattice saturation retain the literal denominator interface.
  Uniform affordable literal escape remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Composing affordable contact with literal exclusion

This is an author-recorded composition by Plasma AI, tier 0. It concerns
the arbitrary-choice logarithmic-depth family inside the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval construction]] and the direct chronological transfer in Section 7.
It gives conditional exclusion criteria and restrictions on the remaining
contact spaces. It supplies neither a uniform selector nor the full
[[theory/spine_potential/L527_g1_tower_kill/_index|L527
exclusion]].

## 1. One literal value and one integer form

Put alpha=log_2(3), and retain every arbitrary choice b_j in {0,1}:

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((alpha-1)d_j)-2+b_j,
w=1^(d_0)0^(g_0)1^(d_1)0^(g_1)... .
```

The membership argument of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Section 6]] places every such word in DIV*/TENDING. Its finite-cluster
irrationality criterion does not cover this whole family. Membership
and seed exclusion are distinct obligations.

Let r_k be the parity position at the start of run k, let
A_k=sum_(j<k)d_j, and put E_k=alpha A_k-r_k. The literal moved
value is y_k=Z_k-1, equivalently the parity-seed value of the tail
beginning at r_k. Under a fixed rational original seed nu, its reduced
denominator divides a fixed odd integer. The self-contained real-growth
argument in
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_proof|L766,
Section 1]] gives

```text
k<E_k<3k,       H(y_k)<=C_nu 2^E_k,
log_2|y_k|=E_k+O_nu(1) eventually.
```

No real infinite sum is identified with its 2-adic value. The lower
bound uses the fixed rational denominator and the literal fact
v_2(y_k+1)=d_k. For a positive integer realizer, y_k>0.

On a constant-depth interval starting at k, use

```text
d=n+6, h=alpha d, a=floor(h)-2,
D=3^d, x=2^a, q=x/D, u=2^d/D,
c_0=1, c_(i+1)=2^(b_(k+i))c_i,
H_M(z)=sum_(i<M)c_i z^i.
```

Then 1/8<q<1/4 and the exact tail identity is

```text
y_k=-(1-u)H_M(q)+q^M c_M y_(k+M).                 (1)
```

For an integral contact pair of degree at most ell and height C,
with QH_M-P divisible by z^K and 1<=K<=M, write y_k=A/B
in lowest terms and homogenize both polynomials to degree ell:

```text
I=B(D-2^d)P^h+A DQ^h,
v_2(I)>=aK,
|I|<=4 H(y_k) C D^(ell+1).                       (2)
```

The real bound uses q<1/4 and the geometric coefficient sum.
The valuation follows directly from (1). Dividing by Q(q) first
would lose v_2(Q(q)); the integer I retains that loss exactly.
Neither a formal unit condition on Q nor small outside prime support
is assumed.

## 2. A common affordable budget

At k=2^n take the longer window and degree cap

```text
M=ceil(16k/d),          L=floor(5M/8),
ell<=L, K=M,           C<=D^(M/4) exp(O(M)),       (3)
```

with a fixed coefficient constant. These windows fit the plateau
eventually. From (2) and E_k<3k,

```text
aM-log_2|I| >= (M/8)h-3k-O(M)-O_nu(1)
            = (2alpha-3)k-o(k) -> infinity        (4)
```

when I is nonzero. The coefficient 2alpha-3 is positive because
3^2>2^3. Thus a cofinal supply satisfying (3) needs only a valid
literal nonvanishing certificate to contradict rational realization.
This budget is distinct from the shorter M=ceil(8k/d) construction
whose coefficient height is exp(O(M)); the two height allowances
cannot be exchanged.

Primitive polynomial reduction is compatible with (4).
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
prices removal of a common factor of degree g and order v at zero
by height multiplier at most 2^L sqrt(L+1), retained contact M-v,
and degree at most L-g. Before this exp(O(M)) height price, the
precision-minus-degree budget improves by

```text
g h-a v = (g-v)h+v(h-a)>=0.
```

The relative inequality must still be tested after division. If the
reduced denominator vanishes at q, coprimality makes the numerator
nonzero there, which itself proves I nonzero.

## 3. Certificates that can be composed with that budget

Each row below is a sufficient interface, with its own hypotheses.
An equality of values at q is not a polynomial identity.

| Certificate | Literal conclusion | Obligation still owed by a selector |
| --- | --- | --- |
| Two affordable rows with determinant nonzero at q | Their two forms cannot both vanish, for either sign of a rational seed | Actual evaluated independence, with both heights paid |
| The proper small comparison model of L758 | I is nonzero for the actual tail, including signed rational seeds | A comparison representation satisfying the degree, height and contact inequalities |
| The denominator growth bound of L759 | I is eventually nonzero for any fixed rational original seed | A useful integral monomial Bezout factor and growth of the surviving evaluated denominator |
| Strict relative escape, directly or through L750, composed with L766's real growth | The approximant has absolute value below 3 and eventually differs from the actual signed rational y_k | An affordable row satisfying the relative inequality, or all of the conditional pole hypotheses |
| The depth-sensitive relative bound of L761 | Fixed literal denominator and growing exact depth force eventual non-equality, for either sign | A cofinal affordable row supply with 2^d eta/(1+eta) tending to infinity |

For the first row, if both forms vanished, then
P_i(q)=-y_k Q_i(q)/(1-u) for i=1,2; their evaluated
determinant would vanish. Formal independence alone does not suffice.

For the second row, the precise sufficient bounds are those in
[[theory/g1_tower/L758_small_model_literal_exit/_index|L758]].
Apply that theorem to the first K blocks when the retained contact is K;
in particular K=M before a contact loss. If the proper comparison has
denominator degree rho, height K_0,
odd constant denominator, R=rho(rho+1)/2 and U=(rho+2)K_0,
they require

```text
K>R,      2^rho U<2^a,
(D-x)2^[a(K-R)-R] > U C D^(ell+1).                (5)
```

The actual logarithmic word eventually changes its one-run depth,
so it differs from every fixed-depth binary continuation used by
that theorem. The first-discrepancy valuation floor proved in
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757]]
is essential to (5). A formal discrepancy can cancel at q when
the separation condition is absent. A comparison model need not
be identical to the original row as a rational function; equality
of their values at q is the stated hypothesis of L758.

For the third row, set J=D^(deg Q)Q(q), N=D-2^d, and
let n_[6] denote the positive part of a nonzero integer after
removing all factors 2 and 3. An integral certificate
UP+VQ=m z^s gives

```text
den_(>3)(-(N/D)P(q)/Q(q))
  >=J_[6]/[m_[6] gcd(J_[6],N)].                   (6)
```

This is the exact bound of
[[theory/g1_tower/L759_denominator_exit_certificate/_index|L759]].
Its right side must tend to infinity on the selected windows.
A raw resultant can overprice m_[6] through common roots at zero
modulo primes where q is a unit. Conversely, a small m_[6] alone
does not establish growth of J_[6]. Neither obligation is a
near-unit assertion about a long aggregate.

For strict relative escape, extend the binary coefficient sequence and set
N(Q)=sum_j |Q_j|2^(-j). The real tail estimate is

```text
|Q(q)F(q)-P(q)|<=N(Q)(2q)^K/(1-2q),
1<=F(q)<=1/(1-2q)<2.
```

Strict relative escape gives |P(q)/Q(q)-F(q)|<1, and hence

```text
0<P(q)/Q(q)<3,       |-(1-u)P(q)/Q(q)|<3.
```

This supplies a signed-rational exit when composed with L766's
real-growth conclusion |y_k|>=c_nu 2^E_k->infinity. The actual
rational value eventually differs from this bounded approximant,
regardless of its sign. This is a composition of the displayed real
tail bound and L766's first conclusion; it is not a sign claim added
to L750 itself. It requires no one-direction hypothesis from the
second part of L766.

L750's weaker radius 1/7 certificate applies on the
cofinal band (1/8,251/2000) only when its common-function and
dimension hypotheses also hold cofinally inside that band. Two
unrelated cofinal sets need not intersect.

The strict relative certificate uses the real-growth composition just
proved. The depth-sensitive certificate below uses the fixed literal
denominator instead. If every arbitrary choice word has a cofinal
family of affordable rows covered by these certificates, with each
denominator or relative limit satisfied on its assigned windows,
then (2)--(4) exclude a fixed signed rational original seed. This
universal supply hypothesis remains open.

### Exact depth permits weaker relative separation

The strict real-error test has a broader literal counterpart in
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]].
For a row of retained contact K with deg P,deg Q<K and Q(q) nonzero,
put

```text
E=N(Q)(2q)^K/(1-2q),       eta=|Q(q)|/E,
xi=-(1-u)P(q)/Q(q),
V=(2q-u)/(1-2q)+(1-u)/eta < 1+1/eta.
```

The real tail estimate gives |xi+1|<=V. The actual literal value,
with y=A/B reduced and B positive odd, has v_2(y+1)=d and hence
2^d<=B|y+1|. Thus equality y=xi forces

```text
B>=2^d/V > 2^d eta/(1+eta).                       (D1)
```

Consequently a cofinal supply of affordable rows with
2^d eta/(1+eta) tending to infinity gives nonzero integer forms
for every fixed signed rational seed. For example,
eta>=2^(-theta d) with a fixed theta<1 suffices. There is no
extra coefficient-height charge. This proof uses exact literal depth
and the fixed denominator directly; it does not need L766's
real-growth conclusion or a sign condition on the candidate.
After any common monomial is removed, eta uses the retained K.

Conversely, if the fixed literal denominator is at most b and
2^d>b, any colliding row must satisfy

```text
eta < b/(2^d-b).                                 (D2)
```

This identifies a smaller range of relative evaluations that a
universal selector must overcome. It does not prove such a selector.
L761's additional conclusion about the depth of xi itself requires
its separate height inequality; that conclusion is not needed for
the literal argument (D1).

The exact denominator obstruction remains distinct. In
[[theory/g1_tower/L762_binary_nonzero_root_control/_index|L762]],
a proper row from a binary word with one finite defect has a common
nonzero root modulo 17, hit by an actual plateau point q. Every
integral certificate UP+VQ=m z^s then has 17 dividing m. Thus removing
only common roots at zero does not justify m_[6]=1. This finite factor
does not establish an asymptotic obstruction to (6), and the witness
itself passes relative escape.

### A priced replacement on one-defect periodic windows

There is an explicit supplier for a restricted class in
[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]].
At k=2^n take the long M=ceil(16k/d) window and put p=M-floor(5M/8).
Suppose its M-1 choice bits differ in at most one position from a
p-periodic word. Splitting at that position and normalizing the longer
coefficient segment gives an offset t and contact K with

```text
0<=t<=floor(M/2),    K>=ceil(M/2),    t+K<=M.
```

The periodic row on that segment has degree p, height at most 2^p,
and candidate value -2<xi<-1. At the recentered literal value y_(k+t),
the same fixed denominator bound and exact depth imply non-equality
as soon as that bound is at most 2^d. In addition its relative ratio
is greater than 2^(K-3).

The original contact M cannot be retained after recentering. Instead,
the integer form has precision aK and height bounded by
4 C_nu 2^[3(k+t)+2] 2^p D^(p+1). Since K-p>=M/8-1,
its precision-minus-height margin is at least

```text
(M/8)h-3k-O(M+d)-O_nu(1)
  = (2alpha-3)k-o(k) -> infinity.                (D3)
```

The segment stays inside the same depth plateau. This supplies a
priced replacement row for the stated one-defect class, even when
the original proper row has a nonzero modular root. An arbitrary
choice word need not contain the required periodic segment; no
universal reduction to this class is asserted.

### Priced binomial divisors and three-run windows

[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]] supplies
strict relative escape when Q(0)=1 and Q is a rational divisor of a
finite product of factors 1-2^s z^p, with 0<=s<=p. The containing
product may have arbitrarily large degree. The degree-L, contact-M
pair is integral with height at most 4^L; removing a primitive common
factor of degree g preserves contact M and lowers the height bound
to 4^(L-g). Its strict relative inequality holds for 0<q<=1/5.
These prices fit (3). Therefore such rows supplied cofinally inside
the same permitted q-band exclude a fixed signed rational seed by
the composition above. Cofinality of the band alone does not supply
rows there.

There is an explicit full-interval class in
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]]. For
M>=64 put t=ceil((M-1)/3) and prescribe the M-1 choice bits
0^t 1^t 0^(M-1-2t). Its coprime row is

```text
G(z)=1+2^t z^t,
Q(z)=(1-z)(1-2z)G(z),
P(z)=(1-2z)G(z)+z^(t+1).
```

It has degree at most t+2<=L, height at most 3*2^t, and contact
at least M. Strict relative escape holds throughout 0<q<=1/4.
Consequently, at the long windows in (3), every logarithmic word
with this pattern on cofinally many windows has no rational literal
seed, of either sign. This conclusion uses the signed-growth
composition; it does not change L752's own stated scope. The
prescribed windows can be placed disjointly cofinally. Arbitrary
choice words need not contain them.

These classes have a decisive supply limit.
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]]
counts all normalized binomial-divisor denominators of degree at
most L by exp(o(L)). Even after common monomials are allowed,
their contact rows cover at most (L+1)exp(o(L))2^L binary words.
At L=floor(5M/8) this is smaller than 2^(M-1) eventually; disjoint
logarithmic windows admit an infinite choice word missed at every
late prescribed window. An unrestricted containing product does
not repair that supplier. L752 also refutes the stronger radius-1/2
coefficient-dominance shortcut.

[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]]
constructs a class beyond this obstruction. For M>=288 set
h=ceil((M+1)/6), and choose a binary polynomial B(t) of degree
1<=p<=floor((M-L-2h-3)/2), with constant and leading
coefficients one. Its prescribed feedback word has the row

```text
t=2z^2,
Q=(1-t)(1-t^h B(t)),
P=(1+z)(1-t^h B(t))+z t^(h-1)(1-t).
```

It is coprime, has contact M, degree delta=2(h+p+1) with
delta+L<M, and height 2^(h+p+1). Throughout 0<q<=1/4,
N(Q)<2 and Q(q)>=55/64. These are the strict relative
and coefficient prices required by the positive-realizer
consumer on the same long windows. No common-factor loss
is needed. A surviving positive pole derived from an algebraic
unit excludes every dyadic-binomial divisor denominator, even
for competing degree-L rows. Thus leaving that denominator
class can produce useful rows. The arbitrary polynomial B
still prescribes most transitions of the full word; it does
not supply rows for arbitrary windows. Maintaining this
family's stronger radius-1/2 cone also cannot cover L752.

The remaining
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection]] uses the weaker condition
sum_(j>=1)|Q_j|7^(-j)<=Q_0, Q_0>0, after any common monomial
is removed. Its relative conclusion uses the smaller cofinal band
(1/8,251/2000) and the retained contact order. Universal feasibility
for the overlapping binary-ratio vectors, and an affordable integer
representative, remain separate open obligations. A continuous
ratio interval is insufficient, and rational feasibility alone
does not pay the integer coefficient height.

The exact
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|overlap
controls]] further reject a fixed local repair rule: an actual
rank-twelve binary word has separating duals at degrees 12
and 13, while either next bit permits an integral primitive
repair at degree 14 with height below 2^23. Its monomial lift
has contact 33, and removing that monomial retains contact 27.
These finite failures do not refute cofinal selection. The
remaining constructive obligation is a bound on total repair
delay within the degree budget together with the integer price.

## 4. A different window removes the full one-direction branch

Under rationality choose any anchors
2^n<=k_n<=3*2^(n-1)-1 and set

```text
M_*=ceil(2E_k/h),
L_*=floor(M_*/2+M_*/sqrt(h)).
```

[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]]
proves that the full rational degree-L_* contact space cannot have
all polynomial determinants zero infinitely often. Its proof supplies
both strict margins: the reduced model is smaller than |y_k|, and
the resulting nonzero integer form is smaller than its forced power
of two. In particular rationality forces the minimum contact degree
into

```text
M_*-L_* <= minimum degree <= floor(M_*/2)
```

eventually. This narrows the hypothetical rational case at these
specific windows to the near-balanced two-direction branch.

The conclusion concerns the full rational space. It does not say
that the affordable rows span it, that two affordable rows evaluate
independently, or that the one-direction branch at the longer M
in (3) is excluded. A transfer between window lengths would need
its own degree, coefficient and contact argument. Likewise L750's
common-function condition on a supplied short subspace is different
from L766's condition on the full rational space.

The distinction is tested by
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]]:
even a supplied subspace of dimension 2L+2-M-O(M/d), generated
inside (3), can lie wholly inside the bad relative slab for every
binary word. A dimension count alone cannot choose a useful row.
This is not failure of the full affordable set or of a cofinal supplier.

## 5. Evaluated arithmetic reduction preserves the integer, not contact

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison|full-profile
calculation]] gives a further compatible price. Eventually the actual
rational moved seed is a 3-unit. For nonzero homogeneous evaluations,
write pi=v_3(P^h), theta=v_3(Q^h). Equality requires pi=theta+d.
If this fails, I is nonzero. If it holds, divide I by the known odd
factor 3^(theta+d). The quotient is integral, retains v_2 at least
aK, and has size at most

```text
(8/3) H(y_k) C D^ell / 3^theta.
```

The same calculation bounds the candidate's real size by
(4/3)C D^ell/3^theta. Thus, with
Z=ell h-theta log_2(3)+log_2 C, the two inequalities

```text
E_k-Z -> infinity,       aK-E_k-Z -> infinity       (7)
```

give signed-rational non-equality and the integer contradiction.
This certificate is independent of the longer-window choice (3),
provided the actual contact and moving height are retained.

Separate polynomial degree reductions can preserve evaluations at q
without preserving QH_M-P modulo z^K. They may be used to price (7),
but must not be inserted as new formal contact rows. Residual valuation
theta modulo d is part of the price and of any backward integrality
test; removing it without its lost digits is invalid.

The shared shifted contact-nine control in
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]]
has the wrong sign for the real-sign test but passes the single
preceding-run congruence. Its nonintegrality is a separate exit.
Longer past comparisons inside the model's already fitted block are
automatic, as the full-profile identity proves. Genuine external
past comparisons impose new integer carries. The first external
step rejects this finite witness, but no uniform survivor bound is
proved. The witness is one control shared by these two accounts,
not two independent exclusion methods or a target-scale counterexample.

## 6. Structured denominators at the shorter window

There is a further sufficient class at the shorter budget

```text
M=ceil(8k/d),       ell<=5M/8+o(M),
log C=o(Md).
```

Here the anchors may satisfy 2^n<=k<=3*2^(n-1)-1. These
coefficient hypotheses are stronger than the general longer-window
allowance (3). For the same infinite set of contact rows, suppose
either of the following holds for Q:

- Its support lies in a fixed number of exponent intervals, each
  of width o(M).
- In its primitive irreducible factorization over the rationals,
  counted with multiplicity, the total degree in factors of degree
  greater than T, divided by M, has limiting upper bound tending
  to zero as T tends to infinity.

The second condition permits dense denominators and a growing number
of bounded-degree factors. It concerns their total degree, not their
count. [[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]]
proves, after removing every factor Dz-x, that

```text
log max(1,1/|Qbar(q)|)=o(Md).
```

Its external premise is the full fixed-dimensional near-unit form of
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]]. The proof prices whole band evaluations,
checks nonvanishing subsums after discarding zero band values, and
uses scalar-product height. The factorization alternative combines
a uniform bounded-degree estimate with a total factor-height budget.
It never calls an arbitrary long aggregate near-unit.

[[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]]
composes this estimate with the same literal form (2) and only L766's
real-growth conclusion. The base-two precision-minus-height margin is

```text
[(3/8)(alpha-1)+o(1)]Md.
```

Under hypothetical rationality that margin first forces I=0. If
Q(q)=0 it therefore forces P(q)=0 as well; dividing their common
factor Dz-x preserves contact and lowers height. Repeating reaches
Qbar(q) nonzero. The resulting model has real logarithmic size
o(Md), whereas log|y_k|>=(log(2)/8+o(1))Md. Equality is impossible
for either sign. No transfer of L766's critical-window branch is used.

The sparse alternative has an exact supply limit. By
[[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|L769]],
the number of length-(M-1) binary choice words having a degree-L,
contact-M real row with at most s nonzero denominator coefficients,
where 1<=s<=L+1, is at most

```text
2^(L-1) sum_(j=1)^s 2^j binomial(L+1,j).
```

For L<=rho M with fixed rho<1 and s=o(M), its fraction among all
words tends to zero exponentially. Thus narrow bands cannot be
supplied unconditionally at every such window, even without a
coefficient-height bound. This does not exclude cofinal selection
on the actual surviving profiles, and it says nothing against the
dense factorization alternative. The remaining large-factor mass
and the connection to external arithmetic histories remain open.

### A simple determinant root gives two different arithmetic exits

[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]]
uses the same shorter M=ceil(8k/d) windows with a different pair
hypothesis. Let v=(P,Q), w=(U,V) be integral contact-M rows, with
actual degrees delta<=beta<=5M/8+o(M), coefficient heights C1,C2,
log(C1*C2)=o(Md), and Q(q)V(q)!=0. Suppose
Delta=PV-UQ is nonzero with a simple root at q. Define

```text
Qh=D^delta Q(q),       Vh=D^beta V(q),
g=gcd(|Qh|,|Vh|),      s=delta+beta-M-1,
S=Delta/[z^M(Dz-x)],   Sh=D^s S(q),
Bstar=g/gcd(g,(D-2^d)x^(M+1)Sh).
```

Contact and the simple root give s>=0, integral S of degree at
most s, and Sh!=0. Artificial degree padding would change this
gcd and is not permitted. If both literal forms vanish at y_k=A/B,
the homogeneous determinant derivative gives Bstar dividing B.
The actual literal denominators divide one fixed odd integer.
Thus unbounded Bstar on the same supplied windows excludes
rationality without a correction of either row.

The alternative uses the value of that hypothetical literal model
to discount a correction's coefficient cost. A centered integer
representative F with F(q)=Vh/(gD^(beta-delta)) makes

```text
w1=[(Qh/g)w-Fv]/(Dz-x)
```

an integral contact-M row, now of degree at most beta-1. The
simple root makes v,w1 independently evaluated. Under literal
equality its height is at most

```text
2(beta-delta+2) C1 [1+C2 D^(delta-1)/(g |y_k|)].
```

Together with L766's signed growth, this pays both literal forms
if

```text
aM-(delta+beta-1)h+log_2 g-log_2(C1*C2)
  -log_2(beta-delta+2) -> +infinity.
```

The unbounded-divisor condition and this correction margin are
alternative sufficient hypotheses. Neither follows from formal
independence, a large top coefficient or contact alone. The
long-window height allowance D^(M/4)exp(O(M)) cannot replace
the little-o height assumption here. Only L766's fixed-denominator
and signed-growth conclusions are consumed; its separate
critical-window branch is not transferred.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/selection_and_repair|exact
repair analysis]] preserves the remaining failure tests. With a
repeated determinant root, Sh=0 and the displayed divisor becomes
1. Numerator-only changes at the fixed degrees preserve Bstar;
proper same-depth backward carries preserve its part outside
{2,3}. A sufficiently large common 3-adic valuation instead rejects
3-integrality of the model. Fresh affordable pairs constrained by
external history, or a paid change of both entries, remain live
suppliers to test. Repeating the divisor-preserving operations
does not establish denominator growth.

### Balanced literal lifts do not give a cheap carry return

[[theory/g1_tower/L764_balanced_literal_orbit/_index|L764]] gives
another representation of the same hypothetical rational orbit on
the longer M=ceil(16k/d) windows. Write h_c for its common model
degree. Under the supplied moving-height bound it has
h_c/M<=3/(16 log_2 3)+o(1)<1/8. The models P_j,Q have
coefficient height below D/2, with a single denominator Q, and
their transition carries C_j have coefficients in {-2,-1,0,1,2}.
With R=Dz-x and K_M=sum_(j<M)c_j z^j C_j, the identity is

```text
QH_M-P_0=-R K_M-c_M z^M P_M.
```

Evaluated lifting therefore does not supply formal contact. The
proposed constrained return R V K_M-W=0 mod z^M gives the
contact row (P_0 V-W,Q V). Its unhomogenized literal form is
-B(D-2^d)W(q), so literal nonvanishing requires W(q)!=0.
For any integer K_M, however, that nonzero value forces

```text
||W|| >= (1-q)x^M/D^e,                 e=deg W.
```

Indeed R V K_M-W=z^M T implies W(q)=-q^M T(q), and
the nonzero integer D^e W(q) is divisible by x^M. At
e<=L-h_c+1, L=floor(5M/8), the resulting logarithmic price
is at least (3M/8+h_c-1)log_2 D-3M-O(1), exceeding even
the quarter-M allowance in (3). Thus the affordable return
has zero literal form. This rejects that constrained numerator
selector for every integer carry series; it does not classify
the actual binary words or exclude a different coupled-carry
construction. The small models remain a necessary arithmetic
representation, with their formal-contact gap intact.

The separate
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/coefficient_selection|coefficient
selectors]] retain two conditional consumers. After removing
powers of z and integer content from a determinant residual,
either insufficient endpoint valuation excludes a factor Dz-x.
Both divisibility tests can pass on an affordable actual binary
pair whose evaluated determinant is nonzero. Likewise, collapse
of one selected pair does not establish collapse of all short rows.

For a normalized gap row, let v be the removed initial monomial
degree and h_g the logarithm of its normalized coefficient
one-norm. Under the stated gap-dominance hypothesis, the retained
contact K=M-v has relative width eta>2^(K-h_g-2). The
condition h_g<=K-2+theta*d, for a fixed theta<1, feeds L761's
signed rational exit. With h_g=O(M), coefficient height at most
2^(L+1+h_g) leaves the actual literal margin
(6 log_2 3-3)k-o(k)>0 on these longer windows. This is a
priced consumer; an affordable binary gap supplier is still open.
Neither local construction is transferred to the chronological
matrix at 2 by this argument.

### Signed width and simultaneous selection

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed-growth
consumer]] weakens the relative hypothesis without changing the integer
form (2). For the actual moved value put
`rho(y)=max(y,-y-2,0)`. Its fixed odd denominator and an exact depth
with 2^d larger than that denominator force entry into one of the two
escaping real components. The affine run map then gives
`rho(y_k)>=c_nu 2^k` eventually. For a contact row at that same
window, with its actual retained order K, the real-tail bound gives

```text
eta=(1-2q)|Q(q)|/[N(Q)(2q)^K],
xi=-(1-u)P(q)/Q(q),       rho(xi)<1/eta.
```

Hence log^+(1/eta)=o(k), or eta>=2^(-theta k) for one fixed
theta<1, implies xi!=y_k eventually, for either sign of the
hypothetical rational seed. The explicit logarithmic family supplies
the unbounded exact depths; no such inference is made from TENDING
alone. This is a nonvanishing consumer and adds no coefficient cost.

For example, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
cone]] consists of

```text
Q=sum_(j=0)^L beta_j z^j(1-2z)^(L-j),
beta_j>=0, not all zero.
```

It gives Q(q)/N(Q)>=4^(-L), so a degree-L order-M contact row
has log^+(1/eta)=O(M)=o(k) at M=ceil(16k/d). Suppose the
same integer row also satisfies

```text
L<=floor(5M/8)+o(M),
log_2 C<=(M/4)log_2 D+o(Md).
```

Then (2) retains the positive margin (2alpha-3)k-o(k), and
the signed consumer supplies its actual nonzero literal integer.
Initial monomial removal leaves eta unchanged and preserves the
priced precision-minus-degree advantage; any other common-factor
removal must retain its own price and final width test.

The required common row is not supplied by combining separate
existence statements. [[theory/g1_tower/L756_renewal_degree_price/_index|L756]]
gives signed renewal contact for every binary word after O(M/d)
extra renewal degrees, with log_2 C<=9Md/128+O(M), but no cone
condition. A nonnegative rational vector in the Bernstein contact
kernel would give the cone condition, but generic minors provide
only an O(M^2) logarithmic integer-height estimate. Neither
statement puts its row inside the other's constrained set.
The tested Bernstein proposal is in the supplied reduced-degree
branch lambda_1<=floor(5M/8); the longer-window one-direction
exceptions retain their separate obligation.

The failed alternatives decide which construction remains worth
testing. [[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]]
gives a primitive canonical signed row that passes the cone but
costs Omega(M^2) bits, while its period replacement is cheap.
L756 forces Omega(M/d) renewal retries on another actual binary
family before a cheap row is available, and its successful period
direction need not span all short contact directions. Separately,
the binary trace and support arguments exclude uniform complete
dyadic-cyclotomic and nonnegative-feedback suppliers at the stated
degree. They do not exclude signed renewal or Bernstein selection.
The retained signed full-window and Bernstein prefix rows witness
those enlargements, without proving uniform feasibility or price.

The arithmetic alternative also needs a fresh supplier.
[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]]
applies to the supplied literal rows
`(-(D-2^d)P,DQ)` and `(-(D-2^d)U,DV)`. Integral polynomial
row changes cannot increase its outside-{2,3} certificate;
unit affine prefix transport and numerator carries preserve it.
These conclusions do not assert preservation of contact or price
under every transport. Constant coefficient-span saturation has
its stated polynomial height bound, but normalized kernel
divisibilities require a separate lattice check. The chronological
version below performs saturation in integer weight coordinates.

## 7. Remaining composition toward the full word class

The logarithmic family still needs an affordable selector covered by
Section 3, or a construction on the two-direction spaces of Section 4,
or a proof that the remaining evaluated profiles satisfy Section 5,
or rows meeting a shorter-window certificate in Section 6.
The exact successors are structural control beyond supplied-subspace
dimension, evaluated denominator/cancellation control beyond raw
resultants, and genuinely external carry histories with their full
precision and horizon paid. None is a universal theorem here.

For all DIV*/TENDING words, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
construction]] has a different matrix, formal variable and degree unit.
Its literal integer is

```text
I=B_s 2^u sum_j W_j y_(s+u-j),
v_2(I)>=N,
|I|<=H(nu)2^u sum_j |W_j| X_(s+u-j).
```

[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]
supplies cofinal rows at s=0 with
`r-log_2(sum_j |W_j|X_(u-j))>=N/400`, where r=N-u,
for every DIV* word. Its coefficient height is at most 2^(2N).
For limiting growth,
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
also supplies a nonzero evaluated pair; all logarithmic-depth choices
have growth rate zero and admit weighted price at most 2^(2N/3).
Nonvanishing of the literal integer remains open even there;
nonzero W or a nonzero evaluated pair alone does not supply it.
The binary-ratio polynomial
certificates above do not automatically
apply to this zero/power-of-three matrix evaluated at 2. Their transfer
must recover the coefficient alphabet, formal contact, denominator
losses and moving-height bound on the same form. TENDING by itself
supplies no fixed-cluster or balanced-window margin.

### A chronological counterpart of the determinant divisor

The determinant mechanism used in L770 has a direct counterpart
at the chronological evaluation point 2. The literal tail strengthens
it to repeated roots without losing N powers of two. This transfer
does not import the local correction price.
Suppose the same cofinal orders N carry two integral chronological
rows (P_i,Q_i), with widths 1<=u_i<N and integer weights W_(i,b).
Use L849's notation for epsilon, O_b and X_b, and suppose

```text
F_N(z)=sum_(j<N) epsilon_j z^j/3^(O_(j+1)),
Q_i(z)=sum_(b=1)^(u_i) 3^(O_b) W_(i,b) z^(u_i-b),
P_i=trunc_(degree<u_i)[Q_i F_N],
Q_i F_N-P_i=0 mod z^N,
2^(u_i) sum_b |W_(i,b)|X_b <=2^(N-eta_N),
eta_N -> infinity,             (Q_1(2),Q_2(2))!=(0,0).
```

Put Delta=P_1 Q_2-P_2 Q_1. If Delta is nonzero with a root of
finite multiplicity mu>=1 at 2, contact and monic division give

```text
Delta=z^N(z-2)^mu S,       S in Z[z], S(2)!=0,
G_mu=gcd(Q_i^[j](2): i=1,2 and 0<=j<mu)>0,
C_mu=G_mu/gcd(G_mu,S(2)).                         (8)
```

Here `Q_i^[j](2)` is the coefficient of t^j in Q_i(2+t).
For a fixed rational literal seed nu=a/c in lowest terms, with
c>0 odd, the two integer forms I_i=cP_i(2)+aQ_i(2) have
v_2(I_i)>=N and |I_i|<=max(|a|,c)2^(N-eta_N). Hence both
vanish eventually. The order-mu Taylor coefficient of
`c Delta=(cP_1+aQ_1)Q_2-(cP_2+aQ_2)Q_1` then shows
`G_mu | c 2^N S(2)`. For the prime 2, extend the literal
series to order K>=N+v_2(G_mu), and set
`E_i=(Q_i F_K-P_i)/z^N`. These polynomials have odd coefficient
denominators. The exact tail gives `v_2(cE_i(2))>=K-N`, while
`Delta/z^N=E_2 Q_1-E_1 Q_2`. Its order-mu Taylor coefficient
therefore gives `v_2(cS(2))>=v_2(G_mu)`: every positive-order
E_i term uses a denominator jet below mu, and the zero-order
E_i terms use the tail bound. Together with the odd primes this yields

```text
C_mu divides c.                                    (9)
```

Thus unbounded C_mu on the supplied windows excludes every
fixed rational seed. For a positive integer realizer c=1,
C_mu>1 cofinally suffices. If Delta(2)!=0, evaluated
independence already supplies the exit. An identically zero
determinant gives no such certificate. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|normalized
jet account]] retains the exact tail derivation and the actual-orbit
control refuting a value-only gcd at repeated roots.

At a common width u, the rank-two integer-weight span can be
saturated without increasing its maximum weighted price or joint
coefficient height. If J is its saturation index, the same account
proves `C_mu | C_mu* | J C_mu`, with every determinant-root
multiplicity preserved. Saturating polynomial coefficients instead
need not preserve integer weights. Common-width embedding also
costs a factor 2^(u-u_i), and its jets must be recomputed.

L849 supplies one affordable row on cofinal N, and L850 gives its
nonzero evaluated pair at limiting growth. Neither supplies a pair
at the same N with a useful normalized lower-jet certificate. These
are precise further supplier obligations. The local centered representative
and division prices use q<1/4 and do not apply
at 2. Any chronological correction must retain the weighted
norm above, including the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier|priced
common-root loss]]. Equations (8)--(9) are an author-recorded
composition, not a universal evaluated-escape theorem.

The retained finite evidence is in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/_index|relative-width checks]],
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|evaluated-residual checks]],
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-profile checks]]
and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence/_index|chronological-contact checks]].
The additional
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/_index|depth-relative checks]]
and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|finite-defect checks]]
retain the exact denominator, modular-root and recentering controls.
These tests check the named controls and algebra, not universal coverage.
The signed relative implications and recentered price are the analytic
compositions in Section 3 and the signed-width argument above.
The chronological divisor implication is the Taylor-coefficient and
literal-tail argument (8)--(9). Its weight-lattice and repeated-jet
controls are retained with the normalized jet account; no finite
control substitutes for the proved conditional implication.

The new claims L749–L754, L757–L764, L766–L770 and L849, and the
composed implications on this page, remain author-recorded, tier 0.
L824's elementary normalization and family-membership fragments are
used within its accepted tier-1 scope; that review does not cover
these new compositions. No full solution of L527, independent
verification of these compositions, repair of L765 or use of L699
is claimed.
