---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models
title: Binary transition splitting and the sparse-model supplier
desc: |
  Four nonzero denominator terms suffice for a uniform scalar and
  width bound at the original price. Complete binary families refute
  coefficientwise extensions, even with any fixed larger base, while
  retaining explicit scalar and width exits. General value control is open.
tags: []
sources: []
created: 2026-10-21T22:35:48Z
updated: 2026-10-21T22:35:48Z
---

# Binary transition splitting and the sparse-model supplier

***

This author-recorded argument by Plasma AI serves the common-model
branch of the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary supplier sketch]].
The four-term theorem below is unconditional under its stated
contact and sparsity hypotheses. Existence of such a model on
a cofinal set of arbitrary binary windows is not asserted.
The formally rank-two span with collinear evaluations is separate.

## 1. A binary structural link

Use the actual binary coefficients c_0=1,
c_(i+1)/c_i in {1,2}, the polynomial H_M, and a primitive
common model F=P/Q. Put p=max(deg P,deg Q), s=deg Q,
and let m be its contact capped at M. The
[[theory/g1_tower/L943_sparse_binary_contact_models/_index|sparse-model theorem]]
proves the following when m>p+s and Q has at most four terms.

```text
Q_0=1 after a common sign change;
Q has one, two or four nonzero coefficients;
Q_j in {0,+2^e_j,-2^e_j},  0<=e_j<=j;
height(P,Q)<=4 times 2^p;
Q(q)>=1/4, N(Q)<=4,                  0<q<1/4;
|H_M(q)-F(q)|<=16(2q)^m/(1-2q).                    (1)
```

Its proof uses every tail equation on the actual support.
Surplus contact makes their kernel one-dimensional. Comparing
consecutive equations partitions the terms into those multiplied
by one and by two; each part cancels separately. Three terms
are impossible. For four terms, compressing consecutive
proportional rows produces three independent consecutive
classes. Their four binary column profiles have relation
(2,-2,-1,1); the middle row balances all four absolute
weighted coefficients. This gives the dyadic coefficient bounds.
No spectral norm or matrix conditioning estimate is used.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|complete cheap-core reduction]]
gives p<=3m/8+o(m), so m>p+s holds eventually in its
formal-line branch. The denominator degree can remain
proportional to M; it is the number of nonzero terms that
is restricted here.

## 2. Full price, width and signed literal composition

Put v=M-m and R=z^v(P,Q). The complete-core reduction
gives p+v<=3M/8+o(M). Independently of its general
factor-height estimate, (1) prices this integer row by
4 times 2^p. It has full original contact M and fits the
cap L=floor(5M/8) eventually. At the stipulated scales

```text
k=2^n, d=n+6, D=3^d,
M=ceil(16k/d), H=D^floor(M/4),
```

its height is below H. Therefore R belongs to S_H and
to the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|certified complete priced span]].
No assumption that the full contact kernel is affordable is made.

In a collinear evaluated span, R gives the actual common error
rho=H_M(q)-F(q). Since m>=M-L and m tends to infinity,
(1) bounds rho uniformly and in fact makes it tend to zero.
Under the author-standing exact normalization and signed-growth
premises in the supplier sketch, |y_k|>=c_nu 2^E_k,
E_k>=k. Thus

```text
y_k R_Q(q)+(1-u)R_P(q)
 =q^v Q(q)[y_k+(1-u)F(q)] != 0,     u=2^d/D,       (2)
```

eventually. Here |F(q)|<=2+16(2q)^m/(1-2q). This is
the same full-contact row: the literal integer retains its
aM valuation. Its weights are the integers
c_(L+1-j)(R_Q)_j, and the reverse lift costs at most
2^(L+1). All are within the original permitted enlargement.
Because R lies in the complete span, a nonzero literal on R
selects a nonzero literal on an original paid generator, with
that generator's own height, degree, contact and weights.

There is also a direct width certificate:

```text
|R_Q(q)|/N(R_Q)>=(2q)^v/16.
```

The complete-span projection inequality gives
gamma>=(2q)^v/[16 sqrt(L+1)]. Consequently
2^E_k gamma (2q)^(-M) tends to infinity along such
windows. This uses an already paid row; it does not impose a
rounding price or transfer a width to an original generator.

Thus cofinal sparse-model cases are supplied on the same
windows. There is no intersection of unrelated cofinal sets.
The conclusion remains conditional on the inherited literal
premises and on occurrence of these cases for a given word.

## 3. A complete five-term counterfamily for the coefficient bound

The attempted extension was that strict binary contact and
p<=3m/8+o(m) alone force |Q_j|<=|Q_0|2^j.
This would supply the general common-model branch on any cofinal
band q<=q_*<1/4: putting r=2q, the geometric sum gives

```text
|Q(q)|>=|Q_0|(1-2r)/(1-r),
N(Q)<=|Q_0|(s+1),
|H_M(q)-P(q)/Q(q)|<=(s+1)r^m/(1-2r).
```

It is false even with only five denominator terms, on an entire
complete contact lattice throughout the allowed prices and caps.

Fix h>=3, alpha=2^h and t=h+2. Define

```text
Q=(1-2z)[1+alpha z^h(1-z)]
 =1-2z+alpha z^h-3alpha z^(h+1)+2alpha z^(h+2),
P=(Q+z^t)/(1-z).
```

The quotient is integral because Q(1)=-1. More explicitly,
P_0=1, P_i=-1 for 1<=i<h, P_h=alpha-1 and
P_(h+1)=-2alpha-1. The pair is coprime:
(1-z)P-Q=z^t and Q(0)=1 exclude any common factor.
Its joint degree is p=h+2 and its height is 3alpha.

The exact rational series is

```text
F=P/Q=1/(1-z)+z^t/[(1-z)Q].
```

Its coefficients through the first failure are

```text
f_i=1,                         0<=i<t;
f_(t+j)=2^(j+1),               0<=j<h;
f_(t+j)=2^j,                   h<=j<2h;
f_(t+2h)=2^(2h+1).
```

Indeed expand

```text
1/[(1-z)Q]
 =1/[(1-z)(1-2z)]
  -alpha z^h/(1-2z)
  +alpha^2 z^(2h)(1-z)/(1-2z) + O(z^(3h)).
```

The binary prefix has transition word
0^(h+1) 1^h 0 1^(h-1), and its first nonbinary
ratio is four, at coefficient 3h+2. Meanwhile

```text
|Q_(h+1)|=3 times 2^h>2^(h+1).                    (3)
```

For any M<=3h+2 and p<=L with p+L<M, every
degree-L contact-M row is a polynomial multiple of (P,Q):
its determinant with this pair has degree below its contact.
Since Q_0=1, integral rows are exactly the integer polynomial
multiples. The shifts z^j(P,Q), 0<=j<=L-p, are a saturated
integer basis, with an integer right inverse from their
unit triangular initial denominator block. For every
H>=3alpha, S_H is the entire contact space.
Individual stripping at a rational q stays on this formal line.

At the coupled scales take h=ceil((M-2)/3) and
L=floor(5M/8)+Delta, Delta>=0. Then

```text
p=M/3+O(1),   M-(p+L)=M/24-Delta+O(1).
```

Every nonnegative Delta=o(M) therefore satisfies the strict
degree inequality eventually. Any positive height with
log_2 H=(M/4)log_2 D+o(Md) pays the whole basis.
Every span between S_H and S_(F H), F>=1, is already
that same full space. The finite binary prefixes fit every
sufficiently late disjoint dyadic window of one infinite binary
word. Thus (3) refutes the coefficient implication with its
complete-span, price-enlargement, cap-slack and cofinal quantifiers.

This is not a failure of the scalar supplier. For 0<q<1/4,
Q(q)>1/2, and

```text
1<F(q)<4/3+(8/3)4^(-t)<2.                         (4)
```

The original integer model is paid at height 3alpha, has
contact M, and retains the literal and weight interface of
Section 2. Since 1<H_M(q)<2, its exact error has magnitude
less than one. This independent bounded-model exit is part
of the counterfamily's scope.

## 4. Increasing the fixed coefficient base does not repair the link

The [[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|periodic-superposition theorem]]
refutes every fixed envelope |Q_j|<=|Q_0|A^j, on a complete
binary family with the same degree, price and cofinal quantifiers.
It takes r pairwise coprime periods t_i, puts T=2z^2, and uses

```text
G_i=1+T+...+T^(t_i-1),  U=product_i G_i,
Q=(1-T)U,
P=(1+z)U+z sum_i T^(t_i-1) product_(j!=i) G_j.
```

The rational coefficients alternate between 2^j and
2^j[1+sum_i 1_(t_i divides j+1)]. They remain binary
until the first period intersection. An explicit factorial
choice of periods gives p=M/3+o(M), contact M, and an
entire paid shift basis at every sufficiently late coupled
window, including all permitted cap and price inflation.
It has Q_0=1 and Q_2=2(r-1) tending to infinity.

Thus replacing the base two in the failed implication by any
fixed larger base is also a dead route. It fails because early
coefficients aggregate many harmless factors: every reciprocal
root in this family has modulus sqrt(2). No bad-factor degree
or large actual comparison follows from the coefficient failure.

The theorem instead gives, on the same full-contact row,

```text
1<P(q)/Q(q)<2,
|rho|<1,
Q(q)/N(Q)>7/(12 times 2^r),      r=O(log M).
```

Both the scalar exit and the weakened width criterion are paid.
This tests the successor on a family with an unbounded number
of factors, in addition to the five-term control. It supplies
no classification of arbitrary dense binary models.

## 5. A tested factor successor and its remaining gap

The failure in (3) comes from multiplication of harmless
factors: the two contributions at degree h+1 add. It does
not locate a pole near q. On |z|<=1/3,

```text
|alpha z^h(1-z)|<=(2/3)^h(4/3)<1.
```

Thus the second factor of Q has all reciprocal roots of
modulus less than three; the first has reciprocal root two.
Both the actual comparison (4) and the factor test succeed.
Repeating the coefficientwise argument with five terms would
therefore address a false implication.
The periodic-superposition family rules out repair by a larger
fixed coefficient base, while passing the same factor-sensitive test.

A more flexible sufficient condition for an arbitrary primitive
cheap model is an integer factorization

```text
Q=a Q_safe Q_bad,      a in Z\{0}, deg Q_bad=b,
```

where all reciprocal roots of Q_safe have modulus at most
beta, and q<=q_*<1/beta. Put delta=1-beta q_*>0 and
let C be the ordinary joint height of P,Q. If Q_bad(q)=0,
coprimality gives direct vertical separation. Otherwise, since
q=x/D is reduced,

```text
|Q(q)|>=delta^(s-b) D^(-b),
|P(q)/Q(q)|<=(4C/3) D^b delta^(-(s-b)).             (5)
```

The first inequality uses the integer constant term of Q_safe
and the nonzero integer D^b Q_bad(q). The numerator estimate
is the ordinary height bound. Selecting unrelated algebraic
roots does not give an integer Q_bad; a rational irreducible
factor containing one uncontrolled root is charged in full.
This factorization is analytic bookkeeping and creates no new row.

For example beta=7, q_*=9/64 gives delta=1/64.
The band 1/8<q_n<9/64 is cofinal by the irrational-rotation
argument in [[theory/g1_tower/L750_primitive_pole_certificate/_proof|L750]].
If the total charged factor degree satisfies b<=eta M on
a sufficient set of cases in that band, with
eta<1/[16 log_2(3)], then (5) and C=2^o(Md) give
|F(q)|<=2^(theta k) for some fixed theta<1.
The same restored row supplies the literal exit.

The required bound on b is unproved. A second unrelated
cofinal set cannot simply be intersected with this band.
The four-term theorem bypasses (5) on its class, and the
five-term counterfamily has b=0, but neither proves the
factor or actual-value condition for arbitrary dense models.
The next structural question is whether transition splitting
can control those models without demanding the false
coefficient envelope.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|retained evidence]]
tests the exact hypotheses, complete lattice constructions,
failure boundary and same-row prices. All conclusions here
remain author-recorded.
