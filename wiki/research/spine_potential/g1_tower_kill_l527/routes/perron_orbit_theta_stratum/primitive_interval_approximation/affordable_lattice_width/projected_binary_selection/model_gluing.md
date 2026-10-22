---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/model_gluing
title: Overlapping complete cores glue their common models
desc: |
  An overlapping cover with eventually one formal model gives a rational
  infinite binary tail and bounded comparison. Failure of this continuation
  forces a formally independent cheap core. Evaluated separation and the
  availability of the window cover remain separate obligations.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# Overlapping complete cores glue their common models

***

This author-recorded argument by Plasma AI gives a structural alternative
to classifying the poles of each finite binary model. It uses the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|cheap complete core]]
at its stated standing. It does not assume that the fixed dyadic-start
literal interface already supplies the overlapping cover below.

## 1. A finite overlap identity

Let c_0=1 and c_(i+1)/c_i in {1,2} be an infinite binary-product
sequence. At an integer start s write

```text
H_s(z)=sum_(i>=0)(c_(s+i)/c_s) z^i.
```

This formal series converges for |z|<1/2. Suppose coprime rational
functions F=P/Q and G=A/B, of maximum numerator/denominator degrees
p and t, have contact m and n with H_s and H_(s+h), respectively.
Their denominators are nonzero at zero. Assume

```text
0<h<m,
p+t<min(m-h,n).                                      (1)
```

Let C_h=sum_(i<h)(c_(s+i)/c_s)z^i and
lambda=c_(s+h)/c_s. Since F agrees with those first h
coefficients, P-Q C_h is divisible by z^h over Q[z]. Set

```text
F^[h]=(P-Q C_h)/(lambda z^h Q).
```

After that exact division its numerator has degree at most p:
before division its degree is at most max(p,p+h-1).
Its denominator has degree at most p. It has contact m-h
with H_(s+h). Therefore the polynomial numerator of F^[h]-G
has degree at most p+t and vanishes to order at least
min(m-h,n). By (1) it is zero, and

```text
F(z)=C_h(z)+lambda z^h G(z).                         (2)
```

This is equality of rational functions, not equality at one
evaluation point. The shift here identifies an analytic model;
it does not transport an unpriced row into a literal lattice.

## 2. The complete-core degree bound pays for substantial overlap

Consider windows starting at s_j, with lengths M_j, caps
L_j=floor(5M_j/8), and cheap complete cores as on the cited
page. Suppose M_j and the scale parameter both tend to infinity,
and M_(j+1)/M_j tends to one. When a core has formal rank one,
its primitive common model has some degree p_j and retained
contact m_j=M_j-v_j, with

```text
p_j+v_j<=3M_j/8+o(M_j),  v_j>=0.                    (3)
```

If 0<h_j=s_(j+1)-s_j<=M_j/8, then consecutive rank-one
models satisfy (1) eventually. Indeed

```text
m_j-h_j-p_j-p_(j+1)
 >=5M_j/8-3M_(j+1)/8-h_j+v_(j+1)-o(M_j)
 >=M_j/8-o(M_j)>0,

m_(j+1)-p_j-p_(j+1)
 >=5M_(j+1)/8-3M_j/8+v_j-o(M_j)>0.
```

Common powers of z therefore do not invalidate the overlap
test. Their degree loss is recorded together with their contact
loss in (3).

## 3. An eventually rank-one cover has bounded comparison

Assume s_j tends to infinity, the preceding overlap conditions
hold, and every sufficiently late core has formal rank one.
Equations (2) glue these models along the whole cover. Fix one
late start s_J. The corresponding rational function agrees with
the actual binary coefficients through each subsequent covered
window, hence to arbitrarily high order. Consequently

```text
F_J=H_(s_J) in Q[[z]].
```

The same holds for every later model. Since the actual infinite
binary series converges for |z|<1/2, its reduced rational
representative has no pole in that disk. For every real
q in (1/8,1/4),

```text
1<=F_j(q)=H_(s_j)(q)<=1/(1-2q)<2.                   (4)
```

The independently priced primitive full-contact row lies in
the original complete span at its own window. If that span
is evaluated-collinear, (4) is its common comparison. With
J_j the original M_j-term polynomial at that start,

```text
rho_j=J_j(q)-F_j(q),
- (2q)^M_j/(1-2q)<=rho_j<0.                         (5)
```

Thus the scalar supplier holds throughout an eventually
rank-one overlapping cover, wherever the same-window literal
consumer is available. This conclusion uses infinite binary
continuation only after it has been proved by the overlap
identities. A single long finite prefix does not supply it.

Equivalently, for every such binary cover, either (4)--(5)
hold eventually, or there are arbitrarily late cheap cores of
formal rank two. This formal alternative by itself does not
give evaluated rank two at the prescribed q.

## 4. A finite deadline for a spurious model

There is also a finite version. Let B_j denote the exact upper
bound for ell in the cube-fiber inequality (1) of the cheap-core
proof, with the chosen cube side. Suppose a chain of rank-one
models satisfies the strict overlap test (1). They are then
shifts of its first model. Let t be that model's reduced
denominator degree, and suppose its first disagreement with
the actual binary coefficients is at absolute position tau.

At a later start s_j<tau, the shifted model remains coprime
and has the same denominator degree t. If its window reaches
the disagreement, its primitive contact and required restoring
valuation are exactly

```text
m_j=tau-s_j,  v_j=M_j-tau+s_j.
```

In all cases, therefore,

```text
t+max(0,M_j-tau+s_j)<=p_j+v_j<=B_j.                 (6)
```

Consequently a connected chain cannot remain formally rank
one through a start satisfying

```text
s_j>tau-M_j+B_j-t,  s_j<tau.                       (7)
```

At or before that point a nonempty cheap core must have formal
rank two. The two formal directions retain their certified
coefficient price and full contact. Their evaluated rank must
still be tested. This argument records exact contact loss; it
does not estimate the projected energy lost at a border.

## 5. A complete binary innovation certificate

For a finite test with an explicit infinite continuation, put
w=2z^2. Choose each successive pair of binary transitions to
be 10 when its index n satisfies n=-1 modulo 7 or modulo 9,
and 01 otherwise. Then c_(2n)=2^n, and
c_(2n+1)=2^n times either one or two. The actual generating
function is, by inclusion and exclusion,

```text
H(z)=(1+z)/(1-w)+z w^6/(1-w^7)+z w^8/(1-w^9)
     -z w^62/(1-w^63).
```

Let F be the sum of the first three terms. Its reduced denominator
is (1-w^7)(1-w^9)/(1-w), of degree 30; its numerator has
degree 29. The first coefficient at which F disagrees with the
actual binary word is tau=125. Thus this model has a long genuine
binary prefix, but it is not the actual infinite tail.

Use M=112, L=70, d=16, and the complete cheap core with
h_0=2^112 and B=71 c_71 h_0 at each shifted window. This
finite control uses T=1; the exact cube inequality applies at
every T>=1. Its integer upper bound is ell<=50, because

```text
(2^112+1)^9 <=142^41 2^820 <(2^112+1)^10.
```

The bound (7), with t=30, forbids a connected formally rank-one
chain beyond s=33. The exact complete-span calculation gives:

| Start s | Full kernel rank | Core rank | Formal rank | Evaluated rank | Primitive contact when formal rank is one |
| --- | --- | --- | --- | --- | --- |
| 0 | 41 | 41 | 1 | 1 | 112 |
| 8 | 41 | 41 | 1 | 1 | 112 |
| 16 | 38 | 38 | 1 | 1 | 109 |
| 24 | 30 | 30 | 1 | 1 | 101 |
| 32 | 30 | 30 | 2 | 2 | Not applicable |
| 40 | 30 | 30 | 2 | 2 | Not applicable |
| 48 | 30 | 30 | 2 | 2 | Not applicable |
| 56 | 30 | 30 | 2 | 2 | Not applicable |

The evaluated ranks in the table use the prescribed q at d=16.
At start 32 there is a stronger certificate, independent of this
point. Shift F by 32 actual coefficients and put it in primitive
integral form (A,B). Its contact is exactly 93. The row

```text
R_0=z^19(A,B)
```

has contact 112, degree 49 and height 32768. The retained
integer row R_1 has degree 63 and height 3644279750656, and
the exact identity is

```text
det(R_0,R_1)=119415758869495808 z^112.               (8)
```

Both full coefficient lists are in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|evidence contract]]'s
control asset. Their heights are below the original cheap bound
71 c_71 2^112, so both belong to S_B and hence to the complete
core. All its certified generators are themselves inside the
original H=3^448 budget. Equation (8) gives independent evaluated
pairs at every q!=0, including every prescribed rational point.
For each possible literal seed at least one of this pair separates;
because the pair is in the complete core, at least one original
paid core generator also separates. Full contact 112, rather than
the primitive contact 93, enters that same row's literal valuation.
The evidence checks the integer-weight lift and two exact rational
cylinders on selected original generators and on the explicit pair.

This is a finite success of the paid-innovation successor. It does
not assert that every model failure produces a companion with this
price or monomial determinant. This periodic example also has an
independent bounded-model exit: its displayed actual infinite
H(q) lies in [1,2). The test isolates the finite spurious model
and the arrival of a paid direction; it is not a negative family
for the full cofinal supplier.

## 6. Exact residual obligations

The logarithmic windows starting only at k=2^n are disjoint
eventually. They do not meet (1) and cannot be used as the cover
in this theorem. Arbitrarily assigning a different finite model
to each of them is not ruled out by the proof.

To use this successor for the fixed target, two links remain:

1. Supply an overlapping family of windows to the literal
   consumer, with its actual depth transitions, full contact,
   coefficient price and exact normalization checked. Windows
   wholly inside one constant-depth interval can only glue
   models within that interval. A gap between successive such
   intervals is not an infinite-cover argument.
2. On the cofinal formally rank-two alternative, obtain an
   independent evaluated pair at the full admissible price,
   or bound its common scalar if the evaluated image is a line.

Neither link is inferred from polynomial rank or from the
existence of short integer relations. The fixed-window scalar
problem remains open until these obligations or a different
supplier are proved.
