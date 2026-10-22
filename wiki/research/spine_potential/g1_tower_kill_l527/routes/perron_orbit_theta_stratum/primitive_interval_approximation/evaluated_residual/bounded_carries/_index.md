---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries
title: Small polynomial models with bounded transition carries
desc: |
  Balanced homogeneous lifting represents a possible literal orbit
  in degree below M/8. Five-valued carries retain the gap between
  equality at the rational point and formal binary contact.
tags: []
sources: []
created: 2026-10-20T23:22:20Z
updated: 2026-10-20T23:22:20Z
---

# Small polynomial models with bounded transition carries

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/continuation_controls|continuation_controls]]: Exact controls separate evaluated lifting from formal contact,
long binary contact from continuation, and a valuation recurrence
from an actual rational recurrence.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/_index|evidence/]]: Exact balanced digits, finite integer orbits, endpoint carries,
contact-transfer failures and two continuation controls.

***

This author-recorded construction by Plasma AI addresses the
remaining signed literal-value case in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]]. It gives a smaller arithmetic representation
of that case. Evaluated nonvanishing and the price of the local
multiplier of a collapsed pair remain open. A constrained
carry construction below supplies a short order-M row whose
literal form is forced to vanish at that price. This
closes that proposed return from the carry series, while
leaving the bounded-carry representation available.

## The object being represented

Use the supplied logarithmic-depth normalization

```text
k=2^n, d=n+6, D=3^d, a=floor(d log_2 3)-2,
x=2^a, q=x/D in (1/8,1/4), N=D-2^d,
M=ceil(16k/d).
```

At successive run starts write the literal variables as
y_j=Z_(k+j)-1=A_j/B, using one positive odd denominator B.
Under a hypothetical fixed rational original seed, B can
be chosen independently of k. Once its finite 3-denominator
has disappeared and one further run has occurred, B and
all A_j are 3-units. The exact run equation is

```text
x 2^b_j A_(j+1)=D A_j+B N,  b_j in {0,1}.         (1)
```

The L824 normalization and moving-height fragments retain their
accepted tier-1 scope. Their use with the local telescope and the
new bounded-carry construction here remains author-recorded, as
stated in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|editable
sketch]]. With a fixed common denominator they give
H_0=max(|A_0|,B)<=C'_nu 2^(3k+2), after absorbing its fixed
rescaling into C'_nu. No real boundedness of y_j is assumed.

[[theory/g1_tower/L764_balanced_literal_orbit/_index|L764]]
constructs one Q and polynomials P_0,...,P_M such that

```text
deg Q=h, deg P_j=h-1, max(||P_j||,||Q||)<D/2,
D^h Q(q)=BN, D^h P_j(q)=-D A_j,
-(N/D)P_j(q)/Q(q)=y_j.                            (2)
```

The construction is explicit balanced homogeneous division.
Q depends only on B,d,h, not on the individual numerator
A_j. It has odd constant coefficient and nonzero evaluation.
No coprimality of P_j and Q is asserted.

## Degree and carry prices

Equation (1) bounds all the finite numerators by
3*8^M H_0. The degree in (2) can therefore satisfy

```text
h <= 2+[log_2(3H_0)+3M]/log_2 D,
h/M <= 3/(16 log_2 3)+o(1) < 1/8.                 (3)
```

The strict last inequality uses log_2 3>3/2. This is an
eventual assertion for the stated logarithmic schedule and
a fixed rational-seed constant. The coefficient logarithm
in (2) is only O(d).

There are integer polynomials C_j with

```text
P_j-Q-2^b_j z P_(j+1)=(Dz-x)C_j,
deg C_j<=h-1,  (C_j)_i in {-2,-1,0,1,2}.          (4)
```

The coefficient bound follows by dividing a polynomial of
height at most 2(D-1) by Dz-x. It is independent of the
literal numerator height. Moreover, if t=Q_h, the top
coefficient of C_j is zero for b_j=0 or even t, and equals
-sgn(t) for b_j=1 and odd t. This is an exact use of the
discrete ratios one and two.

The construction thus replaces the large evaluated values
by a bounded alphabet of polynomial transition errors. This
is a necessary representation of a hypothetical rational
literal orbit, not a classification of all such words.

## The remaining formal-contact obligation

Put c_0=1, c_(j+1)=2^b_j c_j and

```text
K_M(z)=sum_(j<M)c_j z^j C_j(z).
```

The exact telescoping identity is

```text
QH_M-P_0=-(Dz-x)K_M-c_M z^M P_M.                  (5)
```

Consequently the model (P_0,Q) has order-M formal contact
if and only if z^M divides K_M. The factor Dz-x disappearing
at q says nothing about this divisibility. An explicit
constant binary word in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/continuation_controls|controls]]
has nonzero carries and a canonical lift that fails contact
already at its constant coefficient.

In the supplied two-dimensional module branch,
lambda_0+lambda_1=M and lambda_1<=floor(5M/8), so every
nonzero order-M row has degree at least
lambda_0>=M-floor(5M/8). Thus (3) would make a zero weighted
carry residual impossible. A proof that forces that
divisibility on the actual remaining literal class would
close this branch by contradiction. No such implication
has been proved.

The constrained construction below uses K_M to obtain
order-M contact within the stated degree and height bounds.
Its proposed nonzero numerator is ruled out at that price;
K_M itself is not the required row either.

## Dividing a collapsed pair changes the series

The models do give an inexpensive division of a collapsed
pair, provided the change of series is kept explicit. Let
(S_i,T_i), i=0,1, be integer order-M rows for H_M, of
degree at most ell and height C, whose nonzero evaluations
represent P_0(q)/Q(q). Then

```text
U_i=(Q S_i-P_0 T_i)/(Dz-x)
```

is integral, has degree at most ell+h-1 and height less
than 2(h+1)C. Integrality follows from the evaluated
equality and primitivity of Dz-x; the coefficient bound
uses the height below D/2 in (2) and inequality (4) of
L764's proof. Combining the two contact identities gives

```text
U_i+T_i K_M=0 mod z^M.                            (6)
```

If S_0 T_1-S_1 T_0=z^M E, the transformed rows
(-U_i,T_i) for K_M have determinant

```text
-Q z^M E/(Dz-x).                                 (7)
```

Thus a simple determinant root is removed at this small
coefficient price. The degree and coefficient calculations
are genuine, but these are rows for K_M. They are not
independently evaluated rows for H_M. The finite number
K_M(q) has no fixed-denominator or moving-height interface
of the required size, and an infinite divided series
would introduce a derivative value not supplied by the
rational literal seed. Equation (7) therefore does not
close the commissioned link. Returning it as a literal
certificate would repeat the coordinate-division failure.

There is a conditional return that avoids assigning an
unsupported arithmetic value to K_M. Its numerator price
is the decisive failure test below.

## The constrained carry return and its price obstruction

Let V,W be integer polynomials with

```text
R V K_M-W=0 mod z^M.
```

Combining this with (5) returns the original-series row

```text
(P_new,Q_new)=(P_0 V-W,Q V),
Q_new H_M-P_new=0 mod z^M,
B N P_new(q)+A_0 D Q_new(q)=-B N W(q).            (8)
```

Thus W(q)!=0 suffices, including when V(q)=0. It is a
condition on the polynomial numerator, not on an assumed
rational value of the carry series.

The formal contact and its price can be obtained uniformly.
Put L=floor(5M/8), r=L-h, n=r+1 and m=M-r-2. Eventually
0<=r<=M-2 and

```text
(n-m)/M = (2r+3-M)/M
        >= 1/4-3/(8 log_2 3)-o(1) > 0.           (9)
```

By the carry bound, |[z^i]K_M|<2^(i+2). Imposing the
zero coefficients of R V K_M at r+2,...,M-1 is therefore
an m by n homogeneous integer system with entry bound
H=D 2^(M+2). L764's pigeonhole construction gives V!=0
and W with

```text
deg V<=r,  deg W<=r+1,
||V||<=J,  ||W||<=nHJ,
J=ceil((2nH+1)^(m/(n-m))).                        (10)
```

Equation (9) bounds m/(n-m) by an absolute constant
eventually, so both coefficient logarithms are O(M+d+log M).
The returned row in (8) has degree at most L and height
at most ((h+1)(D-1)/2+nH)J. Its logarithmic height is
O(M), hence within the prescribed longer-window allowance.
This is an existence construction, with its finite integer
search bound stated explicitly; no practical search over
that box is proposed.

Suppose W(q)!=0. The literal cleared integer, using common
degree L, is

```text
I=-B N D^L W(q),
v_2(I)>=aM,
|I|<=B N D^L ||W||/(1-q).                        (11)
```

The valuation follows from order-M contact and the exact
finite literal orbit. In the size bound the large numerator
A_0 has canceled. With B fixed and (10), the sufficient
margin is

```text
aM-L log_2 D-log_2(BN||W||/(1-q))
  >= (3M/8)log_2 D-O(M+d+log B)>0                 (12)
```

eventually. A selection with W(q)!=0 would therefore
contradict a rational literal seed at the stated price.
But that selection is impossible already on the much
weaker hypothesis that K_M is an integer polynomial.

Indeed write R V K_M-W=z^M T with T integral. At q,
W(q)=-q^M T(q). Hence, if e=deg W and W(q)!=0,
the nonzero integer D^e W(q) is divisible by x^M.
Consequently

```text
||W|| >= (1-q)x^M/D^e,
log_2||W|| >= aM-(r+1)log_2 D+log_2(1-q)
             >= (3M/8+h-1)log_2 D-3M-O(1).       (13)
```

This exceeds even the allowed (M/4)log_2 D+o(Md)
coefficient logarithm. In particular every row supplied
by the O(M) bound in (10) has W(q)=0. This conclusion
holds for any integer K_M; it is not new information
about the actual binary literal class. The attempt to
select a nonzero numerator inside that box is refuted.

If W=R W_1, cancellation leaves an ordinary order-M row
(W_1,V) for K_M. It loses the denominator constraint used
in (8). The constant-word control shows why nonvanishing
cannot be inferred merely from the existence of (10): for
K_M=1+...+z^(M-1) and r+2<M, every such constrained row
has R dividing W, whatever its coefficient height. That
control is outside the supplied formal-degree branch and
does not by itself refute uniform selection. Inequality
(13), which does not need that control, rules out the
particular cheap constrained return.

The post-mortem is to discard this numerator selector at
the stated price. Passing from an ordinary carry row to
one with denominator divisible by R restores the full
precision cost, regardless of how that row was found.
The independent evaluated pair in (7) cannot bypass (13).
This does not rule out a literal exit obtained from a
different use of the coupled carries or from a reduced
comparison model. Such an exit needs a separate argument;
the generic forced common factor itself supplies none.

## Post-mortems and the retained arithmetic question

The direct multiplier estimate still loses an exponent
proportional to the original row degree. Substituting the
fixed-denominator direction of a colliding value removes
that direction from its two homogeneous evaluations, but
does not bound their remaining scalar ratio at the required
price. Scalar division of a literal linear form by Dz-x
also changes the approximated series; it cannot be used as
an order-M row for H_M without a new argument.

The balanced construction supplies actual small comparison
models, but transferring evaluated equality to formal
contact fails for its canonical lift. Replacing this gap
by a height-independent linear continuation theorem fails
as well: the controls have fixed coefficient height,
degree 68T and binary contact 611T, followed by a ratio
three. Those models nevertheless have bounded positive
real value. Thus continuation is a stronger demand than
the literal exit needs.

A valuation-only recurrence also loses information: the
same controls exhibit a nonperiodic binary word satisfying
a fixed order-four minimum-twice condition forever, without
an exact rational recurrence. A periodicity theorem needing
minimality of that tropical sequence cannot be used without
proving the missing hypothesis.

The retained next question is therefore about the full
integer carries in (4), with the fixed denominator, exact
growing depth, actual binary word and supplied short-pair
branch all retained. An elimination that avoids the
constrained-return price (13), or a
bounded-value conclusion for the surviving carries, would
advance the missing supplier. No claim is made that the
carry representation alone reduces the difficulty of that
elimination, or that finite tests establish its existence.

## Standing

L764 and the exact controls are author-recorded. They add
an arithmetic interface and reject the stated intermediate
inferences. Uniform evaluated selection, the complementary
formal-degree branch and L527 remain open. No source
theorem, independent verification or change to the existing
row-price allowance is used.
