---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/repairs
desc: "Exact limits of loss accounting, first jets, nonprefix escape, root division and quantitative pd recurrence."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/repairs

## Accounting is the consumer, not an impossibility theorem for the strategy

For an escaping integer polynomial with proved $W\le v_2(J(C))$, let
$g$ be its full content, $H=J/g$, $V=W-v_2(g)$, and put

$$
\sigma=v_2(J(C))-W,\quad \beta=\operatorname{odd}(|H(C)|),\quad
\rho=\|H\|_C/|H(C)|.
$$

Then the exact margin is $-\sigma-\log_2\beta-\log_2\rho\le0$.
This is the intended integer contradiction. To prove L527 one must derive
an incompatible strict bound from H1; this accounting identity does not
rule out doing so. It also does not control changes to the selected image.
Under [[theory/g1_tower/L12226_full_prefix_price/_index|L12226's complete transport of one class]],
$\sigma$ stays fixed, $\beta$ is divided by a power of the odd multiplier,
and $\rho$ cannot increase when $C>0$ and the prefix intercept is nonnegative.
These gains telescope. A new band or row can replace the class entirely.

A nonzero constant has primitive norm one and $V\le0$, not necessarily
$V=0$: $J=4,W=1$ gives $V=-1$. Conversely nonconstant positive-$V$
boundary classes exist by L12230. Unbounded endpoint factors do not imply
unbounded multiplier-free factors: $m=3^i$ is already an arithmetic
counterexample to that inference. No S-unit height estimate is consumed here.

## First jets need their own price

For $S(z,Y)=\sum Q_j(z)Y^j$, set
$K_1=J'(C)$, $K_2=3^D(z\partial_zS)(2/3,-C)$ and
$\theta=(2/3)F'(2/3)\in\mathbb Z_2$. Differentiating an order-$N$
contact and evaluating gives

$$
K_2-\theta K_1\equiv0\pmod {2^N}.
$$

But $K_2$ is not a functional of the original polynomial. Take the positive
integer realizing $(O^9EOE^2)^3$, namely $x=530676453887$, $C=x+1$,
and the contact $R=(1-8z^{10})Y-z^9-6z^{10}$ of order 22. At cap 11,

$$
S_t=(Y+C)R+t(3z-2)R
$$

has one fixed nonzero captured original polynomial, whereas
$K_1=80965837246169088$ and $K_2=-161931674492338176t$.
The contact $(Y+C)^2R$ has nonzero original image and both jets zero.
An original-image bound supplies neither a bound on $K_2$ nor its nonzero guard.

The complete coefficient price
$B(S)=\sum_{j,a}|q_{ja}|2^a3^{D-a}C^j$, **including $Q_0$**, repairs
the bound: $|K_1|\le4B/C$, $|K_2|\le DB$. Two such jet pairs have
determinant divisible by $2^N$, and $(8D/C)B(S_1)B(S_2)<2^N$ would force
that determinant to vanish.

The usual all-column weighted row-product estimate cannot force this.
Put $\alpha=\log_2 3$, $\beta=\alpha-1$, $t=N/D$, $s=b_0/D$,
$a_j=b_j/D$, $u=\sum_{j=1}^4a_j$, $v=\sum a_j^2$.
For $0\le s,a_j\le1$, $u+s>t>1$, its optimistic leading exponent is

$$
h=\alpha+\frac{\beta(t^2-s^2-v)}{2(u+s-t)}.
$$

One always has $2h-t>0$. Multiplying by $u+s-t$ and using $v\le u$
gives the lower expression
$(\alpha+1-t)u+\alpha t^2-2\alpha t+2\alpha s-ts-\beta s^2$.
For $t\le\alpha+1$, use $u>t-s$ to obtain the positive
$\beta(t-s)(t+s-1)$. For $t>\alpha+1$, use $u\le4$ and concavity
in $s$; the two endpoint quadratics have discriminants
$16-12\alpha^2<0$ and $25-16\alpha^2<0$ since $\alpha>3/2$.
Endpoint effects and row boxes below one only worsen this specified
estimate. This is not a lower bound on the best actual contacts.

## An interior zero run does not force prefix capture

The same actual source has
$F=z^9+6z^{10}+8z^{19}+48z^{20}+O(z^{29})$.
At $n=12,N=22$, $Q=1-8z^{10}$ and $P=z^9+6z^{10}$ give
$QF-P=O(z^{22})$. The cut lies inside the zero run beginning at 21,
but $P/Q$ is not the completed prefix of degree 20. Its original
polynomial is $-23040-152571X$, full gcd three, and

$$
H=-7680-50857X,\qquad H(C)=-12273\,2^{41},\qquad
\|H\|_C=26988612415389696.
$$

It escapes but is too expensive even with its exact valuation. The same
finite word for multiplier five gives $x=234207670101$, $C=702623010304$,
$J=-43520-48787165X$, gcd five, and no positive margin. Every factor
$5^D$ is kept. Prefix collapse is valid under the stronger assumptions
$\deg P_0<n$ and $F=P_0+O(z^{2n-2})$; an arbitrary interior cut does
not meet them. Qualitative escape from
[[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462 has no height bound at the same cuts]].

## Captured contacts have the same leading homogeneous allowance

Use [[theory/g1_tower/L12232_integral_actual_root_division/_index|L12232's integral series $U=(F+C)/(2-3z)$]].
On a divergent positive source,
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|L11053 bounds the real prefixes by $O_C(k^{1/6})$]].
Since $u_k(2/3)^k=(C+F_{\le k}(2/3))/2$, positivity gives, for $0\le j\le3$,

$$
|[z^k]UF^j|=O_C((k+1)^{2/3})(3/2)^k.
$$

Take four $A_j$ of degree at most $n-2$, put
$B=[U\sum A_jF^j]_{<n-1}$ and cancel rows $n-1,\ldots,N-1$.
There are $4(n-1)$ variables and $N-n+1$ equations. The integer box
count gives a nonzero coefficient contact with

$$
\log_2\|A\|_1\le
\frac{\beta(t^2-1)}{2(5-t)}n+O_C(\log n),\qquad N=\lfloor tn\rfloor,
\quad1<t<5.
$$

Indeed the leading sum of row exponents is
$\beta[N(N-1)-(n-1)(n-2)]/2$ and the dimension difference is $5n-N-5$.
Reconstruction yields $Q_0$ cap $n-1$, other caps $n-2$, and
$\sum_{j\ge1}\|Q_j\|_1\le(C+1)\|A\|_1$. It is captured by construction;
nonzero coefficients do not even guarantee a nonzero original polynomial.
Bare homogeneous counting therefore supplies no escaping advantage.

## Quantitative pd recurrence: preserve the quantifiers

A uniform fixed depth $V$ for which every positive source has a later pd
time of depth at most $V$ would imply L527, by shifting to any late H1 tail.
L527 itself supplies no such uniform $V$ here. An effective bound on the
first such time need not be logarithmic in the source. Thus a dichotomy
between an effective fixed-$V$ recurrence bound and an ineffective L527
proof is not established.

Finite pd certification is exact without presuming cycle termination.
For the shortcut map, $2(Tx+1)\le3(x+1)$, so

$$
2^{3d_t-2t}\le(27/32)^t C^3.
$$

Once $27^H C^3<32^H2^b$, all later scores are strictly below $b$.
Checking the earlier finite scores decides a pd candidate including ties.
The replay certifies first shallow pd times $(x,V,L)$ equal to
$(7,1,2)$, $(5673,1,47)$, $(626331,1,61)$, $(655961,2,44)$,
$(756086,3,39)$ and $(756086,4,38)$. No asymptotic rate is inferred.

The seed-seven guard $\Delta(s)=9(s-7)/4096$ retains its root. Signed
cycles retain actual-root classes. The degree-four equal-band ternary
allowance uses $\log_2 3<\sqrt5$; replacing three by five makes that
window empty. Integral $U$, positive real coefficients, residual membership
and frame escape alone do not recover this distinction or the missing H1
metric input.
