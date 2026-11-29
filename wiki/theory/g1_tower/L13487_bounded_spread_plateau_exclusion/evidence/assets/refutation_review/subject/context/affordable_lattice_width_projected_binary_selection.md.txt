---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection
title: Binary selection from a complete priced contact span
desc: |
  Exact evaluated rank separates the direct cases from one common
  error scalar. A cheap core bounds model degree. Binary transition
  splitting supplies every model with at most four denominator terms;
  weighted state and factor bounds give conditional dense-model exits.
  Complete counterfamilies retain paid exits. General cofinal supply is open.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T22:35:48Z
---

# Binary selection from a complete priced contact span

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|cheap_core]]: An integer-cube argument bounds the degree of a common rational model
by 3M/8+o(M). Primitive reduction keeps a full-contact row inside the
original price. Small denominator degree then supplies literal escape
without a pole-location hypothesis.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|evidence/]]: Saturated complete prefixes are tested for formal and evaluated rank,
exact collinear error, cheap-core membership and full-contact primitive
restoration. Pole and overlap models have priced companions. An odd
divisor certifies a proper span; complete contact lines test weighted
state and sparse-transition bounds, with exact negative boundaries.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate|hankel_certificate]]: Two Hankel blocks give a conditional scalar certificate without a
conditioning price. A complete binary contact-line family refutes
its unweighted version at the coupled scales. Dyadic weighting
passes on that family; the arbitrary-word implication remains open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/model_gluing|model_gluing]]: An overlapping cover with eventually one formal model gives a rational
infinite binary tail and bounded comparison. Failure of this continuation
forces a formally independent cheap core. Evaluated separation and the
availability of the window cover remain separate obligations.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/pole_controls|pole_controls]]: Two entire binary contact lattices refute a pole-free inference from
sub-half model degree. One additional degree supplies explicit cheap
independently evaluated companions. The larger target caps are direct
separation cases, so these controls do not obstruct that supplier.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/proper_span_family|proper_span_family]]: A binary periodic family refutes the formal-rank-to-full-affordability
shortcut throughout the permitted asymptotic price regime. A large
odd divisor imposes one missing direction at a different evaluation
point, while an explicit cheap pair separates at the actual point.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models|sparse_models]]: Four nonzero denominator terms suffice for a uniform scalar and
width bound at the original price. Complete binary families refute
coefficientwise extensions, even with any fixed larger base, while
retaining explicit scalar and width exits. General value control is open.

***

This is an editable proof sketch by Plasma AI. Its arguments are
author-recorded and have no independent verification. The target is
the arbitrary-choice logarithmic-depth family in
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824's
surviving class]], not all DIV*/TENDING words or full L527. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete-prefix construction]]
is the provisional integer-lattice input. Its full saturation and
last-cutoff requirements are retained.

## Target and simultaneous prices

For an arbitrary infinite sequence b_j in {0,1}, set

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((log_2(3)-1)d_j)-2+b_j.
k=2^n, d=n+6, D=3^d, a=floor(log_2 D)-2,
x=2^a, q=x/D, r=2q, u=2^d/D,
M=ceil(16k/d), L=floor(5M/8), H=D^floor(M/4).
```

The windows fit their depth plateaus eventually. Their local
coefficients are c_0=1 and c_(i+1)=2^(b_(k+i))c_i, in the
actual order, and H_M(z)=sum_(i<M)c_i z^i. Let Lambda be
the integer pairs R=(P,Q) of degree at most L satisfying
QH_M-P=0 modulo z^M. Height always means the ordinary
joint coefficient height. Let S_H span **all** such rows of
height at most H.

The complete-prefix theorem gives a finite integer generating list
for V_H with

```text
S_H subset V_H subset S_(F_L H),
F_L=2(L+1)2^ceil(t/2),  t=rank Lambda<=L+1.
```

Formal rank below refers to the integral generators over Q(z),
equivalently their real coefficient span over R(z). It is
distinct from that span's real coefficient dimension.

The basis certificate includes the full rational kernel rank and
an integer right inverse of its denominator matrix. The cutoff is
the last admissible exact Gram length. A cleared rational basis
does not replace this certificate. A second nonempty core, priced
below, is eventually included in S_H.

Retain every original generator. For an individual integer row
with P(q)=Q(q)=0, adjoin z(P,Q)/(Dz-x), repeating until its
evaluated pair is nonzero. Gauss division is integral; contact
and cap are preserved, and joint height contracts by D-x. The
backward coefficient recursion proves the contraction. Thus at
most L divisions per nonzero row suffice. Write V for the
augmented span. Division of an unpriced real relation is not
included in this operation.

The target supplier is the following alternative at the same windows
and prices. Cofinally, either the evaluated pairs have rank two,
or one has Q(q)=0 and P(q)!=0, or their nonzero common ratio
has error rho satisfying

```text
limsup 2^E_k/(2+|rho_k|)=infinity,
E_k=(log_2 3) sum_(j<k)d_j - sum_(j<k)(d_j+g_j),
k<=E_k<3k.
```

A fixed bound |rho_k|<=C 2^(theta k), theta<1, on a cofinal
set of the remaining cases would suffice. No such bound is a
premise. All degree and height enlargements must remain
L<=5M/8+o(M) and log_2 height<=(M/4)log_2 D+o(Md).

## Exact scalar and literal implication

Put J=H_M(q). In normalized denominator coordinates v_j=2^-j Q_j,
let Pi be orthogonal projection onto V and define

```text
e_j=r^j,
f_j=r^j sum_(t=0)^(L-j)c_t q^t,
p=Pi(e), h=Pi(J e-f).
```

Finite convolution gives Q(q)=p.v and Q(q)J-P(q)=h.v.
For the literal form ell_y=yQ(q)+(1-u)P(q), annihilation
of V is equivalent to

```text
[y+(1-u)J]p=(1-u)h.
```

Hence p=0,h!=0, or independent p,h, gives a separating
original or adjoined integer generator for every y. Stripping
excludes p=h=0 on a nonempty list. The only other case is
p!=0 and h=rho p, where

```text
rho=J-P(q)/Q(q),  xi=(1-u)(rho-J).
```

This scalar is independent of the inner product. Polynomial
independence is not evaluated independence.

Under a hypothetical fixed rational seed, the elementary part of
L824 supplies a fixed odd denominator, exact unbounded depths,
and the literal block identity. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed escape argument]]
then gives |y_k|>=c_nu 2^E_k; its actual product of expansion
factors is 2^E_k. The same normalization gives
H(y_k)<=C_nu 2^E_k. These are author-standing premises.
For y_k=A/B_k reduced, every paid integer generator has

```text
I=B_k D^(L+1)[y_k Q(q)+(1-u)P(q)] in Z,
v_2(I)>=aM,
|I|<=4 H(y_k) F_L H D^(L+1).
```

The precision-minus-size margin is at least
(2 log_2 3-3)k-o(k), which tends to infinity. Thus rationality
forces every paid generator's I to vanish eventually. A separating
real direction selects a member of that same list; it requires no
inverse-width rounding price. In the collinear branch equality
requires c_nu 2^E_k<=2+|rho_k|.

The integer weight map is W_j=c_(L+1-j)Q_j. It satisfies all
normalized kernel equations. Its reverse lift multiplies the pair
by c_(L+1)<=2^(L+1), an explicit exp(O(M)) price absorbed
in the same margin. No denominator is assumed a unit and no
valuation loss is discarded.

For comparison, finite convolution also proves
|Q(q)J-P(q)|<=N(Q)r^M/(1-r), where
N(Q)=sum_j |Q_j|2^-j. With gamma=||p||_2^2/||p||_1,
the collinear branch satisfies |rho|gamma<=r^M/(1-r).
Thus limsup 2^E_k gamma r^-M=infinity is sufficient too.
The scalar route does not demand a width bound in the direct cases.

## A cheaper complete core

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|cheap-core proof]]
uses u_0=L+1, r_0=M-L-1, T=floor(sqrt(d)),
h_0=2^(MT), and B=u_0 c_(L+1)h_0. The normalized matrix

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
0<=h<r_0, 0<=j<=L
```

has entries between 1 and 2^h. Every integral W in its kernel
with ||W||_infinity<=h_0 gives a full-contact pair by

```text
Q_j=[c_(L+1)/c_(L+1-j)]W_j,
P=(Q H_M)_(<=L), height(P,Q)<=B.
```

The complete prefix U=V_B is nonempty eventually. Its generators
cost B_0=F_L B, with log_2 B_0=o(Md), so every one belongs
to S_H eventually. This retains all low-height rows; it does not
assume that the whole lattice is affordable.

If U has formal rank one, write its primitive common rational
function as F=P_*/Q_*. Put p=max(deg P_*,deg Q_*), let
m be its actual contact capped at M, and put v=M-m.
An exact cube-fiber count gives

```text
ell=p+v,
ell<=r_0+[r_0 log_2(2u_0)+r_0(r_0-1)/2]/log_2(h_0+1)
    <=3M/8+o(M),
p<=3m/8+o(m).
```

Factor-height control prices the primitive pair at
C_0=2^L sqrt(L+1)B_0=2^o(Md). Restoring precisely the lost
contact gives the integer row z^v(P_*,Q_*) at degree ell,
contact M and height C_0<=H eventually. Thus it lies in S_H;
primitive reduction is not an unpaid division of a real relation.
It cannot vanish in both entries at q. A zero denominator gives
direct separation. Otherwise, in the collinear branch of V,
this row gives its exact common comparison F(q).

If s=deg Q_*, the nonzero integer D^s Q_*(q) gives

```text
|rho|<2+C_0 D^s/(1-q).
```

Consequently s<=eta M on a cofinal set, with
eta<1/[16 log_2(3)], supplies signed exclusion on that set.
In particular s=o(M) suffices. The degree reduction to 3M/8
alone does not supply this substantially smaller bound.

## Sparse models and a factor-sensitive scalar route

The [[theory/g1_tower/L943_sparse_binary_contact_models/_index|sparse binary theorem]]
supplies every primitive common model whose denominator has at most
four nonzero coefficients. Its hypothesis m>p+s holds eventually
because p<=3m/8+o(m) and s<=p. Comparing consecutive binary
tail equations splits each into two exact cancellations. Surplus
contact makes their support relation unique. Three terms are
impossible; four terms have an actual tail row at which all absolute
weighted coefficients balance. After a common sign change this gives

```text
Q_*(0)=1,  |(Q_*)_j|<=2^j,
Q_*(q)>=1/4,  N(Q_*)<=4,
|H_M(q)-P_*(q)/Q_*(q)|<=16r^m/(1-r).
```

The same restored row z^(M-m)(P_*,Q_*) has height at most
4 times 2^p, full contact M, and degree p+M-m. Thus it
belongs to S_H eventually and gives the exact collinear scalar.
Its denominator value divided by its weighted coefficient norm
is at least r^(M-m)/16, which also supplies the weakened
width criterion. This closes this class even when s is
proportional to M. It asserts no cofinal occurrence of sparse
models for an arbitrary word.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models|complete five-term family]]
refutes extension of the coefficient envelope to arbitrary binary
models in the same 3m/8 range. Its entire cap lattice has the
primitive denominator

```text
Q=(1-2z)[1+2^h z^h(1-z)],
|Q_(h+1)|=3 times 2^h>2^(h+1).
```

At h=ceil((M-2)/3) it covers all height enlargements and
nonnegative o(M) cap slack eventually, on cofinal coupled
windows of one binary word. Its actual comparison is nevertheless
in (1,2), and both factors have reciprocal roots of modulus
less than three. This is a failed coefficient implication with
a paid scalar exit, not a negative family for the supplier.

The [[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|periodic-superposition family]]
excludes repair by any fixed larger coefficient base. Its complete
paid contact line has primitive Q_0=1 and Q_2 tending to
infinity on every sufficiently late coupled window. Nevertheless
all reciprocal poles have modulus sqrt(2), and the original
model has comparison in (1,2) and weighted width at least
7/(12 times 2^r), with r=O(log M). This retains both
independent exits and directs the remaining test toward actual
values or root products rather than coefficient envelopes.

A factor-sensitive successor charges the total degree b of
integer irreducible factors whose reciprocal roots are not
controlled by beta. If q<=q_*<1/beta, delta=1-beta q_*,
and Q_*(q)!=0, integer evaluation and the safe root product give

```text
|P_*(q)/Q_*(q)|<=(4C_0/3) D^b delta^(-(s-b)).
```

For beta=7 on the cofinal band 1/8<q<9/64, a bound
b<=eta M, eta<1/[16 log_2(3)], would suffice. A mixed
irreducible factor is charged in full. This binary factor-degree
bound is open; no intersection of unrelated cofinal sets is used.

## A weighted finite-state scalar certificate

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate|finite-state argument]]
uses the true primitive contact m and denominator degree s>=1.
Put t=max(0,deg P_*-s+1), N=m-t-2s+1, and form the
s-by-s Hankel matrices K=(c_(t+i+j)) and
K_N=(c_(t+N+i+j)). The degree bound makes N positive
eventually. Coprimality makes K invertible, and
U=K^(-1)K_N represents the N-step shift. If an invertible W
satisfies ||W U W^(-1)||_F<=beta^N for a fixed beta<4, then

```text
|F(q)| <= (4C_0/3)(1-beta/4)^(-s)=2^o(k).
```

This is a conditional scalar supplier on any cofinal set where
the certificate holds. The proof bounds the poles and then uses
the already paid coefficient height C_0; it needs no additional
bound on the conditioning of W. The actual integer witness stays
z^v(P_*,Q_*), with full original contact and the same weight map.

The [[theory/g1_tower/L942_binary_hankel_weighting/_index|complete binary family in L942]]
refutes automatic use of W=I throughout the coupled scales,
even after every allowed cap or price enlargement. Its entire
contact lattice has one bounded model. Nevertheless its raw
state norm exceeds 4^N eventually. The explicit choice
W=diag(2^i) gives a norm at most 3^N in that family.
The same weighted test passes the retained complete collinear
controls and rejects the two lower-cap pole models. No argument
yet supplies that bound for arbitrary binary contact models.

## Persistent models and paid innovations

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/model_gluing|overlap argument]]
is a replacement for a uniform finite-model pole classification.
Two successive primitive models of degrees p,t and retained
contacts m,n must be exact shifts of one another when their
start difference h satisfies

```text
0<h<m,  p+t<min(m-h,n).
```

The cheap-core degree bound pays for this inequality on a cover
with comparable growing lengths and successive steps at most M/8.
An eventually formally rank-one cover therefore glues to the
actual infinite binary tail. Its comparison lies in [1,2), and
its error is bounded by r^M/(1-r). Otherwise formally rank-two
cheap cores occur cofinally. Formal rank still does not imply
evaluated rank.

A spurious common model with denominator degree t, first binary
disagreement at position tau, and exact cube bound ell<=B_j
cannot persist through an overlapping window starting at

```text
s_j>tau-M_j+B_j-t,  s_j<tau.
```

The retained binary example has M=112,L=70, model degree 30
and tau=125. Its complete cores at starts 0,8,16,24 have formal
rank one. At start 32 an explicit pair of degrees 49 and 63
has full contact 112, heights 32768 and 3644279750656, and
determinant 119415758869495808 z^112. Both rows belong to the
cheap cube's original height bound. They are evaluated-independent
at every nonzero q. This is an actual paid innovation, not a
classification inferred from a sampled basis or a width estimate.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/pole_controls|pole controls]]
refute the stronger attempted lemma that degree below half the
binary contact rules out positive poles in (1/8,1/4), or poles
below 1/7. At their stated lower caps the entire saturated
lattices share the offending models, so inflation cannot repair
that lemma there. At the prescribed 5M/8 caps, explicit cheap
companions instead have nonzero monomial determinants. These
examples therefore do not obstruct the full supplier. They also
have bounded companion comparisons. Neither the stronger
3M/8 remaining case nor a coupled cofinal scalar bound is refuted.

## A proper complete span need not have one common model

The [[theory/g1_tower/L941_proper_binary_contact_spans/_index|L941 family]]
refutes the attempted shortcut from formal rank two to affordability
of the full kernel. Its
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/proper_span_family|complete-span interpretation and post-mortem]]
cover all low-height integer rows, the permitted height inflation,
nonnegative o(M) degree enlargement and every sufficiently late
dyadic window in one infinite binary word. The complete affordable
span has codimension one in the full kernel and formal rank two.
Its explicit cheap pair nevertheless has determinant
alpha^e z^M(z-alpha), where alpha=2^h>1, so it separates at
every actual q. A bounded comparison supplies another exit.

This gives a tested successor: study the affordable determinant
residual at q, without demanding every kernel direction. Given
a paid list with formal rank two, choose a row R_0 whose evaluated
pair is nonzero and put

```text
E_i(z)=z^(-M)det(R_0(z),R_i(z)),
G=gcd over Q[z] of the nonzero E_i.
```

The evaluated image is a line exactly when G(q)=0: all
determinants with a fixed nonzero evaluated pair must vanish.
This is an analytic description of the paid span, not a new row
obtained by dividing a determinant. In L941 its full affordable
residual divisor is z-alpha, which has no zero at the actual q.
For arbitrary binary words, excluding Dz-x as a factor of G,
or paying to escape that factor, is still an open step.

## Exact open links and next deciding test

The fixed windows at k=2^n are eventually disjoint. Applying the
overlap theorem to them would leave a gap. It would require a
separately established literal interface on a genuine overlapping
cover, including the actual depth boundaries. Gluing within one
constant-depth interval is insufficient. The supplier remains
responsible for the fixed-window scalar and paid-direction
problem; extending the literal interface is a separate composition.

The evaluated-line branch asks for a paid saturation at q on a formally
rank-two cheap core whose evaluated image is a line. Write
a_i=D^L Q_i(q) for its integer
rows. An integer relation sum_i m_i a_i=0 in a collinear span
gives a genuine zero-evaluated contact row S=sum_i m_i R_i.
Its price is at most sum_i |m_i| height(R_i), before adjoining
zS/(Dz-x). For a fixed R_0(q)!=0, the new direction is
independent exactly when

```text
sum_i m_i det(R_0(q),R_i'(q)) != 0.
```

Indeed det(R_0(q),zS/(Dz-x)|_(z=q)) is q/D times that
sum. A short relation must avoid this particular functional;
existence of a short relation somewhere is insufficient.
The determinant residual has degree at most 2L-M, but that
degree alone does not pay a relation or a root removal.

The [[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|value-discounted correction]]
and [[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|iterated correction price]]
already give exact conditional ways to remove such roots. Their
relation charges, common evaluated divisors and total product
must still be bounded on the chosen binary span. They are
author-standing conditional tools, not a supplied price bound.
Many short relations may all annihilate the derivative functional;
a pigeonhole argument producing one relation does not suffice.
A constructed relation or quotient must itself be paid and placed
in the chosen complete span; these citations authorize no division
of an arbitrary real relation or determinant.

There are therefore two remaining local branches: a common model
with denominator degree proportional to M and at least five terms,
and a formally rank-two core with collinear evaluations. A binary
bound on the charged factor degree or actual value, or the weighted
state bound, is a sufficient next test in the first branch. A priced
relation avoiding the derivative functional is one in the second.
A scalar bound or a priced
independent evaluated row is still owed on a sufficient cofinal
set of the actual windows. No intersection of unrelated cofinal
sets is assumed. The overlap theorem supplies a conditional
alternative, not the missing fixed-window conclusion.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|executable evidence contract]]
retains all exact witnesses and reconstructs complete spans. Its
same-row checks cover degree, contact, height, actual error,
literal valuation and nonvanishing, and integer-weight membership.
Finite rational cylinder tests do not supply a fixed rational seed
or certify the unbounded conclusion. Every retained result here
remains author-recorded, tier 0.
