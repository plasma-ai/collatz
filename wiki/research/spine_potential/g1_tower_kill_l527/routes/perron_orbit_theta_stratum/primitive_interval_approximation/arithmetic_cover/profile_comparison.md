---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison
title: Full evaluated profiles and ordered past comparisons
desc: |
  Exact 3-adic valuations give a cheap arithmetic-degree reduction
  and a literal-form price. A shifted proper wrong-sign model
  passes the preceding-run screen, so that screen alone does not
  classify its survivors as positive rational functions.
tags: []
sources: []
created: 2026-10-20T19:50:33Z
updated: 2026-10-20T19:50:33Z
---

# Full evaluated profiles and ordered past comparisons

This is an author-recorded argument by Plasma AI, tier 0.
It develops the full-profile part of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]]. The exact tests and the degree reduction below hold.
Their uniform supply of a nonzero affordable form remains open.

## 1. The literal preceding-run condition

Use a constant-depth interval, and put

```text
D=3^d, e=2^d, G=floor((log_2(3)-1)d)-2,
a=d+G, x=2^a, q=x/D in (1/8,1/4).
```

Use `v_3(0)=infinity` when a comparison numerator vanishes.

The literal value is `y=Z_k-1`. For the preceding bit beta,
the exact run identity is

```text
y=[D y_previous+D-e]/(x 2^beta).
```

If y_previous is 3-integral, then

```text
y=-2^(-G-beta) modulo D,                            (1)
```

and y is a 3-adic unit. Under a hypothetical rational
original seed A/B, the fixed-denominator formula has
3-part dividing `3^max(v_3(B)-A_k,0)`, where A_k is the
number of preceding ones. Thus the preceding values
are eventually 3-integral. This use of rationality
does not impose an integer or positive seed.

For integer P,Q of degree at most ell, write

```text
P^h=D^ell P(q),        Q^h=D^ell Q(q),
xi=-(D-e)P^h/(D Q^h)                  (Q^h nonzero).
```

With

```text
K_beta=D Q^h-2^(G+beta)(D-e)P^h,
```

one has exactly

```text
xi+2^(-G-beta)=K_beta/[2^(G+beta)D Q^h].             (2)
```

Consequently equality with the literal y requires

```text
v_3(K_beta)>=2d+v_3(Q^h).                           (3)
```

If P^h is zero and Q^h is nonzero, xi=0 is excluded
by (1). If Q^h is zero and P^h is nonzero, the literal
cleared form is nonzero. If both are zero, each entry
has the integer polynomial factor `Dz-x`; remove this
common factor first. Its constant coefficient is
nonzero, so this common division preserves formal
contact. Backward coefficient division bounds the
new height by `C/(D-x)`.

For nonzero evaluations put

```text
pi=v_3(P^h),        theta=v_3(Q^h).
```

The model xi can be a 3-unit only when
`pi=theta+d`. Failure of this equality is already a
literal non-equality certificate. If it holds, put

```text
p=P^h/3^(theta+d),       q_0=Q^h/3^theta.
```

Both are 3-units, and (1) is equivalent to

```text
q_0+2^(a+beta)p=0 modulo D.                         (4)
```

These are evaluated valuations. A tied least Newton
face must be summed, including its residues. For
example, with `F(z)=Dz-x+D 3^m`, both terms of
`D F(q)` have individual valuation d, while their
sum has valuation `2d+m`.

If an evaluated integer is known only modulo `3^N`,
division by a known common `3^nu` leaves information
only modulo `3^(N-nu)`. A screen using (4) must retain
the required extra precision; normalization does not
restore discarded digits.

## 2. Cheap reduction of the evaluated arithmetic degree

The full profile also gives a real height discount.
Let `F in Z[z]`, deg F<=ell, coefficient height C,
and `F^h=D^ell F(q)` be nonzero. Put

```text
s=min(ell,floor(v_3(F^h)/d)).
```

There is an integer polynomial F_s such that

```text
deg F_s<=ell-s,     F_s(q)=F(q),
height(F_s)<=C/(1-q)<4C/3.                         (5)
```

Here is an explicit proof. If a polynomial of nominal
degree j has homogeneous evaluation divisible by D,
its leading coefficient f_j is divisible by D,
because x is coprime to D. Subtract

```text
(f_j/D) z^(j-1)(Dz-x).
```

The degree drops by one and the value at q is
unchanged. The new leading coefficient is
`f_(j-1)+q f_j`, an integer. After several drops,
the only changed coefficient is a suffix sum
`f_(j-r)+q f_(j-r+1)+...+q^r f_j`, of magnitude at
most `C/(1-q)`. The homogeneous valuation drops by
d at each step. This proves (5), including leading
zero coefficients.

Apply this separately to P and Q when
`pi=theta+d`. If `theta<ell d`, write

```text
theta=s d+t,       0<=t<d,        delta=ell-s>=1.
```

There are integer polynomials P_*,Q_* with

```text
P_*(q)=P(q),       Q_*(q)=Q(q),
deg P_*<=delta-1,  deg Q_*=delta,
height(P_*,Q_*)<4C/3.                              (6)
```

Their differently homogenized values satisfy

```text
P_*^(h,delta-1)=P^h/D^(s+1),
Q_*^(h,delta)=Q^h/D^s.
```

Both have exact valuation t. Dividing them by `3^t`
gives the p and q_0 of (4), so

```text
xi=-(D-e)p/q_0.
```

This is a proper rational representation of the
evaluated value with an explicit small coefficient
price. It need not be coprime. If `theta>=ell d`,
both entries can instead be reduced to constants;
this is a separate constant-value case, not a
nonzero proper fraction of degree zero.

The separate reductions in (6) generally change
`QH_M-P` as a polynomial. No formal-contact assertion
is made for the new pair. What survives is the exact
evaluated identity and hence the original 2-adic
precision of the literal form.

For `y=A/B`, B positive and y a 3-unit, the form

```text
I=B(D-e)P^h+A DQ^h
```

has the exact normalization

```text
I=3^(theta+d) J,
J=B(D-e)p+A q_0.                                   (7)
```

The division is by an odd integer. Thus a known
`v_2(I)>=aK` gives `v_2(J)>=aK`. Direct evaluation
at the real q, before any polynomial reduction, gives
the useful prices

```text
|xi|<=(4/3) C D^ell/3^theta,
|J|<=(8/3) H(y) C D^ell/3^theta.                   (8)
```

Write `h=d log_2 3`. The effective degree cost in
both inequalities is

```text
ell h-theta log_2 3.
```

It includes the residual valuation t, not just the
integer number of degree drops.

By the real-growth part of
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]],
a hypothetical rational seed has
`log_2|y_k|=E_k+O_nu(1)`. Therefore any sequence of
rows satisfying

```text
E_k-[ell h-theta log_2 3+log_2 C] -> infinity        (9)
```

has xi different from y_k eventually. If also

```text
aK-[E_k+ell h-theta log_2 3+log_2 C] -> infinity,    (10)
```

the nonzero integer J in (7) is impossible. This is
a signed-rational exit for high evaluated valuations.
It is conditional on the displayed degree and height
prices, not on a leading coefficient's valuation.

If a preceding-run screen fails after s_0<d
normalized digits in (4), then
`v_3(J)=s_0` exactly. Indeed the actual y satisfies
(1), while its candidate differs from that residue
at exactly that valuation. Dividing J by `3^s_0`
gives an additional real-height discount. If the
screen passes, only `v_3(J)>=d` is known, and this
includes J=0.

## 3. A shifted wrong-sign model passes the one-run screen

Consider the exact proper row

```text
P=1-9z+16z^2-10z^3+30z^4,
Q=1-10z+24z^2-16z^3+16z^4-16z^5,
H=1+z+2z^2+2z^3+2z^4+4z^5+8z^6+16z^7+32z^8+32z^9.
```

It is coprime and `QH-P=0 modulo z^10`. These are
the degree-five coefficients in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact|proper
contact controls]]. At

```text
d=1990028,       a=3154117,       q=2^a/3^d,
```

exact integer evaluation gives `P(q)<0<Q(q)`.
Shift past its first, bit-zero, block:

```text
P_1=(P-Q)/z=1-8z+6z^2+14z^3+16z^4.
```

The row `(P_1,Q)` is still coprime and proper, has
contact nine to the shifted binary-ratio coefficients,
and `P_1(q)<0<Q(q)`. Its candidate xi_1 is positive.

Homogenize P_1,Q to common degree five. Their
valuations are respectively d and zero, so xi_1 is
a 3-unit. For the actual preceding bit beta=0,
the integer K_beta in (2) has exact valuation 2d.
Thus it passes (3), including the normalized unit
comparison (4).

One can see the valuation without a long division.
The original candidate xi_0 has valuation one, and

```text
xi_1=[D xi_0+D-e]/x,
xi_1+2^(-G)=D(xi_0+1)/x.
```

The second numerator's factor `xi_0+1` is a 3-unit.
This proves precisely the required valuation.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|retained
evidence]] checks the actual depth, signs, polynomial
contact and exact valuation identity. This is a
finite control with contact nine. It is not a
counterexample at the required logarithmic window
length, nor a rational realization of an entire
logarithmic-depth word.

## 4. Longer internal past tests are automatic

More generally suppose `F=P/Q`, Q(0) and Q(q) nonzero, has
Taylor coefficients `c_0,...,c_(N-1)`, with
`c_0=1` and `c_(i+1)/c_i=2^b_i`. For j<N define

```text
F_j(z)=[F(z)-sum_(i<j)c_i z^i]/(c_j z^j),
xi_j=-(1-e/D)F_j(q).
```

The apparent pole at zero cancels. Exact algebra
gives

```text
xi_(j+1)=[D xi_j+D-e]/(x 2^b_j).                   (11)
```

If xi_0 is 3-integral, every xi_j for j>=1 is
a 3-unit. Put `t=D/x`, and, for an ordered past
of j blocks, let

```text
B_i=b_(j-1)+...+b_(j-i),          1<=i<=j,
C_j(t)=sum_(i=0)^(j-1) 2^(-B_(i+1)) t^i.
```

Then

```text
xi_j=(D-e)C_j(t)/x+t^j 2^(-B_j) xi_0.              (12)
```

In particular the comparison to this actual ordered
past holds modulo `3^(dj)`. If F is proper, the
same fact has the formal reversed expansion

```text
-F_j(1/t)/t
  =C_j(t)-t^(j-1)F(1/t)/c_j
  =C_j(t)+O(t^j).
```

Thus even the full reversed coefficient profile
inside a block already matched by the model supplies
no independent positivity conclusion.

For the preceding degree-five example, (12) is
checked at every j=1,...,9 for depths 6,8,12.
The initial candidate has valuation one, so the
error in (12)'s truncation has exact valuation
`dj+1`. At the retained actual-depth point all
F_j(q) are negative, since F(q)<0 and their
subtracted prefix sums are positive.

## 5. An external past comparison as an integer carry

The next comparison can be made directly on coefficients.
Suppose the arithmetic reduction has given
`deg P<=delta-1`, `deg Q=delta`, delta>=1,
and `v_3(Q^(h,delta))=0`. For a proposed preceding
bit beta, put gamma=`2^beta` and

```text
ell_beta=Q_delta+gamma P_(delta-1).
```

The predecessor of `xi=-(1-e/D)P(q)/Q(q)` is
3-integral if and only if D divides ell_beta.
To see this, its rational function before reduction is
`[Q(z)+gamma zP(z)]/Q(z)`. Its degree-delta
numerator has homogeneous evaluation divisible by D
exactly when its leading coefficient is divisible
by D. When this holds, the proper predecessor numerator
is the integer polynomial

```text
P_previous(z)
  =Q(z)+gamma zP(z)
    -(ell_beta/D)z^(delta-1)(Dz-x).                 (13)
```

This is an exact evaluated identity. It is not a
claim that a formal past coefficient has been fitted
unless ell_beta is zero.

If the normalized denominator instead has residual
valuation `0<t<d`, the same integer carry is necessary.
It is sufficient only with the additional test
`v_3(P_previous^(h,delta-1))>=t`.
Discarding this residual test would lose the common
3-power precision required by the full profile.
For example take d=6, x=128,
`P=D-3` and `Q=2+3z`. The denominator's homogeneous
valuation is one and the current candidate is a
3-unit. For beta=0, ell_beta=D and (13) returns
the integer 130, whose valuation is zero.
The predecessor consequently has valuation -1.
This is an arithmetic normalization control,
not a binary-contact row.

For the shifted witness, beta=0 gives
`ell_beta=-16+16=0` and returns precisely P.
At the next, external, step the two leading
expressions are `-16+30=14` and `-16+60=44`.
Neither is divisible by 3. Hence neither preceding
bit gives a 3-integral predecessor. This holds at
every depth d>=6 and rejects the retained witness
as soon as the comparison extends beyond its
fitted past. Constant-bit periodic models survive
their own predecessor transition and serve as
positive controls.

This supports using genuinely external past
information. It supplies no uniform bound on
how many transitions (13) a remaining model can
survive.

Real contraction alone does not give the missing
bound. Backward evaluation obeys
`xi_previous=q 2^beta xi-(1-e/D)`.
For J steps its initial-value contribution is
at most `2^(-J)|xi|`, while the accumulated
constant contribution has absolute value below 2.
The generic degree bound permits
`log_2|xi|<=delta h+log_2 C+O(1)`.
Thus this estimate only forces entry into a
bounded real region after a horizon of that order.
At k=2^n there is only one preceding same-depth
run. Longer same-depth comparisons require a later
anchor, such as `k=3*2^(n-1)-1`, with `2^(n-1)`
runs available in each direction. At every such
anchor the available past length J is less than k,
while `E_k>k`. Whenever that crude
horizon is already smaller than the available
past by a diverging margin, the real-size exit
(9) already applies. Contraction without the
integer carry restriction is therefore not a
new supplier for the remaining large models.

## 6. Consequence for the cover

The rejected inference was that a proper model
passing the preceding-run comparison must have
positive value at q. Reanchoring the explicit
wrong-sign row refutes it. Repeating that comparison
inside the same fitted block cannot repair it,
by (12).

The full-profile route remains useful as a
certificate, as the arithmetic-degree reduction
(5)--(10), and as the exact external transition
(13). To extend it, the integer carry restrictions
must force failure within the available past
horizon, or the survivors must satisfy an additional
priced non-equality condition. The first external
step rejects the retained finite control. No
uniform classification is proved here.

The remaining profiles include balanced unit
valuations `pi=theta+d`, successful past comparisons,
and effective degree too large for (9). A large
leading valuation alone neither puts a row into
(9) nor identifies a one-direction formal model.
These are separate conditions throughout the cover.
