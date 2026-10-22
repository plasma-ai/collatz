---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding
title: Affordable-span rounding for signed literal escape
desc: |
  Real evaluation width inside the actual affordable span can be rounded
  with linear additional logarithmic height. Signed orbit growth removes
  the need to preserve a Bernstein cone or restrict the span dimension.
tags: []
sources: []
created: 2026-10-21T07:50:00Z
updated: 2026-10-21T08:03:37Z
---

# Affordable-span rounding for signed literal escape

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/evidence/_index|evidence/]]: Fixed binary contact spaces test width-preserving rounding, loss
of a Bernstein cone face, integer weight membership and literal
valuation. A bounded signed model guards the depth hypothesis.

***

This conditional construction by Plasma AI combines
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/_index|rounding inside a short-row span]]
with the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed orbit-growth consumer]].
It replaces an integer cone-selection price by a width-preserving rounding
price. A good real direction must still belong to the span of the actual
affordable integer rows. Uniform existence of that direction is open.
Every statement here is author-recorded and unreviewed.

## Rounding at an arbitrary positive width

Let M>L>=0, c_0=1 and 0<c_n<=2^n for 0<=n<M, and put
H_M(z)=sum_(n<M)c_n z^n. Fix 1/8<q<1/4 and define

```text
N(Q)=sum_(j=0)^L |Q_j|2^(-j).
```

Suppose integer contact pairs R_i=(P_i,Q_i), 1<=i<=s, have
degrees at most L, joint coefficient height at most H>=1, and
Q_i H_M-P_i=0 modulo z^M. If their real span contains a pair
R_*=(P_*,Q_*) with

```text
N(Q_*)=1,     |Q_*(q)|>=gamma,     0<gamma<=1,              (1)
```

then an integer combination R=(P,Q) of these same rows has

```text
QH_M-P=0 mod z^M,     max(deg P,deg Q)<=L,
|Q(q)|>(gamma/2)N(Q)>0,
height(P,Q)<=10sH 2^L/gamma.                               (2)
```

Dependent generators can first be discarded, giving s<=L+1: Q
determines P by contact and deg P<M. There is no requirement that
these rows form a basis of the entire contact lattice.

Write R_*=sum_i alpha_i R_i, set

```text
T=ceil(8sH/gamma),     n_i=floor(T alpha_i+1/2),
R=sum_i n_i R_i=T R_*+E.
```

Every coefficient of E is at most sH/2 in absolute value. Thus
N(E_Q)<=sH and |E_Q(q)|<=sH. It follows that

```text
|Q(q)|-(gamma/2)N(Q)
 >=T gamma/2-(1+gamma/2)sH
 >=(5/2)sH>0.                                             (3)
```

For each 0<=n<=L the normalization in (1) also gives

```text
|(Q_*)_n|<=2^n,
|(P_*)_n|<=sum_(j<=n)|(Q_*)_j| c_(n-j)
           <=2^n N(Q_*)=2^n.
```

Therefore the rounded height is at most
(8sH/gamma+1)2^L+sH/2<=10sH2^L/gamma. This proves (2)
simultaneously with exact integrality, degree, contact and width.
Large coefficients alpha_i and their cancellation introduce no further
height charge: the estimate uses T R_*+E. No rational denominator
bound on the alpha_i is needed.

Neither an initial valuation nor a cone face need survive rounding.
The inequality in (3) is for the resulting row at its original
order M and original degree cap. Removing joint integer content is
optional and preserves its width and contact without increasing height.
No unpriced common polynomial division is part of the construction.

## The literal comparison needs width, not a cone

For any row in (2), finite convolution and q<1/4 imply

```text
|P(q)|
 <=sum_j |Q_j|q^j sum_(t=0)^(L-j)c_t q^t
 <=N(Q)/(1-2q)<2N(Q).
```

For 0<u<1, its real comparison value consequently satisfies

```text
xi=-(1-u)P(q)/Q(q),     |xi|<4/gamma.                     (4)
```

This bound uses only a finite polynomial identity. It never equates
the convergent real comparison series with a literal 2-adic seed.

For the actual logarithmic-depth word, a hypothetical fixed signed
rational seed supplies the moving values y_j=Z_j-1, whose reduced
denominators divide a fixed odd B, with finite exact depths
v_2(y_j+1)=d_j and

```text
y_(j+1)=t_j(y_j+1-u_j),     t_j>2,     0<u_j<1.
```

These are the provisional normalization interfaces of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824]]
and the signed-growth account. Since d_j is unbounded, some fixed
j_0 has 2^d_j0>B. The nonzero integer B(y_j0+1) then has
absolute value at least 2^d_j0, so y_j0 lies outside [-2,0].
Writing rho(y)=max(y,-y-2,0), direct substitution in each of the
two components gives rho(y_(j+1))>=t_j rho(y_j). Consequently

```text
|y_k|>=rho(y_k)>c_nu 2^k       eventually,                (5)
```

for a positive constant depending on the hypothetical seed. If
log_2(1/gamma)=o(k) along the selected starts, (4)-(5) give
xi!=y_k eventually. This works for either sign of the seed.
Unbounded exact depths and the fixed denominator are essential;
TENDING alone is not substituted for either hypothesis.

## Price, valuation and actual weight membership

Use the same local window throughout:

```text
k=2^n, d=n+6, M=ceil(16k/d),
D=3^d, a=floor(d log_2 3)-2, x=2^a, q=x/D, u=2^d/D,
L<=5M/8+o(M),
log_2 H<=(M/4)log_2 D+o(Md),
log_2(1/gamma)=o(k).                                      (6)
```

The window fits the depth plateau eventually. Since M=O(k/d)
and s<=L+1, the rounded coefficient height C still satisfies
log_2 C<=(M/4)log_2 D+o(Md).

For y_k=A/B_k in lowest terms, homogenize P,Q to degree L.
The exact literal integer from the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|literal interface]]
is

```text
I=B_k(D-2^d)P^h+A D Q^h
 =B_k D^(L+1)Q(q)(y_k-xi),
v_2(I)>=aM,
|I|<=4 H(y_k) C D^(L+1),
H(y_k)<=C_nu 2^E_k,     k<E_k<3k.                         (7)
```

The valuation in (7) keeps the entire denominator loss; it does not
divide first by Q(q) or assume that its value is a unit. Equations
(4)-(6) prove I!=0 for the same rounded row. Equation (7) gives

```text
aM-log_2|I|>=(2log_2 3-3)k-o(k) -> infinity.               (8)
```

Thus a cofinal uniform supply satisfying (1) and (6) would exclude
fixed signed rational realization of the entire logarithmic-depth
family, conditional on the stated author normalization interfaces.
It would not establish full L527 on all DIV*/TENDING words.

Actual normalized integer weights can also be exhibited, when that
interface is requested. Assume the binary ratios c_(i+1)/c_i are
1 or 2 and M>L+1. For

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
0<=h<M-L-1, 0<=j<=L,
W_j=c_(L+1-j)Q_j,
```

the contact equations give AW=0 with W integral. Its standard
conversion back to a contact row is
Q'_j=c_(L+1)W_j/c_(L+1-j)=c_(L+1)Q_j, and
P'=c_(L+1)P. This scalar costs at most 2^(L+1) in height
and leaves |Q(q)|/N(Q) unchanged. It is already absorbed by
the o(Md) allowance in (6). This is an explicit paid membership
map, not coefficient-lattice saturation. The literal integer
remains nonzero and (7)-(8) still apply after this scalar.

## The resulting selection problem

Let S_H be the real span of ALL integer contact pairs at the cap L
with height at most H. Put

```text
sigma_q(S_H)=max { |Q(q)| : (P,Q) in S_H, N(Q)<=1 }.
```

The maximum exists because Q determines P and the coefficient ball
is compact. It is enough to prove sigma_q(S_H)>=gamma with
the quantitative bounds (6), uniformly in the actual binary word
on a cofinal set of its windows. This asks for a property of that
particular affordable span, not the entire real contact kernel.

A sufficient construction finds a real direction in S_H with
nonnegative, nonzero coefficients in the degree-L basis
z^j(1-2z)^(L-j). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein width bound]]
then gives gamma=4^(-L). Formula (2) has the explicit price

```text
C<=10sH 2^(3L),     s<=L+1.                              (9)
```

The rounded row need not retain nonnegative Bernstein coordinates.
The signed literal comparison (4)-(5) only uses its surviving width.
Therefore this implication has no small-span requirement such as
s=o(sqrt(d)). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|cone-preserving minor construction]]
remains valid for its stronger output; its dimension-dependent price
is not required for the signed consumer used here.

The missing premise is unchanged in kind and weaker in scope:
a good direction must lie in S_H at the same affordable H.
An arbitrary pair missing the cone, a costly canonical cone row,
or a cone point in the unrestricted real kernel does not decide
this premise. The retained moment obstruction concerns selected
proper spans, not every affordable row. Neither a large dimension
nor a generic lattice bound forces the desired width.

The whole-plateau weighted descent uses a different near-full degree
window and a different height allowance. The local price (6) cannot
be transplanted to that selector, and its rank-two literal-escape
gap remains separate. This construction also supplies no extension
to arbitrary nonlimiting TENDING profiles.

## Controls, post-mortem and standing

The [exact evidence](evidence/_index.md) checks rounding on fixed
binary contact spaces, including a row that leaves the Bernstein
cone and a row that retains width (2) while failing the earlier
strict relative inequality. It verifies an explicit weight lift,
the literal integer's finite valuation and a bounded signed
fixed-point control. Those finite checks do not establish uniform
membership in S_H or the asymptotic conclusion in (8).

The obstruction from preserving every cone inequality is avoidable
for this consumer. Rounding may perturb a cone boundary, but a
quantitative evaluation inequality survives at the price (9).
The successor is to construct that real width inside the full
affordable span, or to produce an actual all-affordable-span
counterfamily at the stated degree and height. A failed arbitrary
pair does not supply that counterfamily. All inherited premises
retain their author standing; no whole-family exclusion is claimed.
