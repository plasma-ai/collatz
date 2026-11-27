---
name: theory/g0_cycles/L2935_unbounded_ordinary_carry/_proof
desc: "An exact ordinary-prefix family and the limitation of its height-compensated seam."
tags: []
sources: []
created: 2026-10-27T20:54:00Z
updated: 2026-10-27T20:54:00Z
---

# theory/g0_cycles/L2935_unbounded_ordinary_carry/_proof

[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|..]]

***

This is an author-recorded proof. All examples are finite segments of
positive integer orbits. They need not close, so the conclusion does not
exclude a restriction imposed by full ordinary cyclic closure. The target
clock takes exactly $s+2$ odd steps at each source label $s$. A selector
using another start or a different allocation of odd counts is not refuted.

## Ordinary source cylinders

For $R_s=(1^s,2,2)$, $s\in\{0,1,2\}$, the coordinate $x=18w+1$ gives

$$
2^{s+4}w'=3^{s+2}w+d_s,
\qquad (d_0,d_1,d_2)=(0,1,5).
$$

For a finite label word $W$, compose these equations as
$2^Aw_{\rm end}=3^Kw_0+D(W)$. The numerator is computed recursively by
$D_{\rm new}=3^{K_i}D_{\rm old}+2^{A_{\rm old}}d_i$.
Choose

$$
w_0=\bigl(-D(W)3^{-K}\bmod 2^A\bigr)+2^A.
$$

The inverse exists since three is odd. The final coordinate is an integer;
reducing the full equation modulo each prefix's power of two shows that
every prefix coordinate is integral. All coordinates are positive, because
$w_0>0$ and every row has positive slope and nonnegative constant.

The corresponding exponent words are native. More generally, if a
positive odd integer and a positive odd integer endpoint satisfy an affine
word with positive exponents, every intermediate value is an integer:
a dyadic denominator at an intermediate cut cannot disappear under the
remaining odd multipliers. Every intermediate value before the endpoint
is odd, since an even value followed by a positive prescribed division
would create such a denominator. Thus every division exponent is exact.
Apply this to each $R_s$, whose endpoints $18w+1$ are odd.

## The negative-intercept entry

Let $P=022102$. From $Y=14w+1$, the following identities align the target's
number of odd rows with the source's at every label:

| Source label | Target word | New $p$ | New $b$ |
|---|---|---:|---:|
| $0$ | $22$ | $14$ | $1$ |
| $2$ | $1211$ | $28$ | $3$ |
| $2$ | $1131$ | $28$ | $3$ |
| $1$ | $111$ | $112$ | $9$ |
| $0$ | $21$ | $224$ | $11$ |
| $2$ | $1222$ | $112$ | $-1$ |

Here $Y=pw+b$ at each boundary. Coefficient and constant comparison
proves every row identically in $w$. For example, the whole source has
$(K,A,D)=(19,31,443870704)$, while the target has length $19$, sum $28$
and affine numerator $4783492933$.

All slopes in the table are even integers and all intercepts are odd.
Hence an ordinary source gives odd integer target boundaries; the preceding
endpoint argument supplies all intermediate integrality and native
valuations. Positivity follows by iterating positive-forcing steps from
the positive initial value. The final value is $112w-1$.

## Arbitrarily large negative relative carry

Fix $r\ge1$ and append $0^{2r}2^r$ to $P$. On a source zero, the target
word $11$ takes $pw-1$ to $4pw'-1$. Its boundaries are odd integers,
so the identity is native. The $2r$ zeros leave

$$
p_*=112\,4^{2r},\qquad b_*=-1.
$$

The next source label is two. Its row $64w'=81w+5$ makes its incoming
$w$ odd. Consequently
$v_2(Y+1)=v_2(p_*w)=4+4r$.
If $v_2(Y+1)=\ell$, a positive odd integer has exactly $\ell-1$
initial exponent-one steps, since an exponent-one step sends
$Y+1$ to $3(Y+1)/2$. Thus the next $4r$ target steps are all ones.

The repeated source twos satisfy

$$
64^r w_{\rm out}=81^r w_{\rm in}+D_r,
\qquad D_r=\frac{5(81^r-64^r)}{17}.
$$

This is a positive odd integer. The target word $1^{4r}$ now gives

$$
\begin{aligned}
p_{\rm out}&=112\,4^{3r},\\
b_{\rm out}&=-1-112D_r,\\
\frac{b_{\rm out}}{p_{\rm out}}
&=-\frac5{17}\left(\left(\frac{81}{64}\right)^r-1\right)
  -\frac1{112\,4^{3r}}.
\end{aligned}
$$

All intermediate slopes are even integers and intercepts odd integers.
For any fixed positive integer $Q$, write $w=q+Qt$ with $0\le q<Q$.
Then $Y=L t+c$, where $L=pQ$ and $c=pq+b$ are integers. Its relative
carry is

$$
m=\left\lfloor\frac cL\right\rfloor
 =\left\lfloor\frac{q+b/p}{Q}\right\rfloor.
$$

Since $q$ stays in $[0,Q)$ while $b/p$ tends to minus infinity,
$m$ tends to minus infinity, independently of the chosen ordinary
realization. The cylinder construction supplies such realizations for
every $r$. Positivity only gives $t+m\ge0$, a condition depending on
the actual source height.

## Keeping the source above its initial value

Prepend $2^q0$ with $q=6r+10$. The first two-label uses target word
$1211$ and takes $(p,b)=(14,1)$ to $(28,3)$. Further twos use
$1131$ and preserve $(28,3)$. The final zero uses $14$ and restores
$(14,1)$. These identities preserve both total counts. Thus the preceding
unbounded-carry calculation applies unchanged after this prefix.

All homogeneous source prefix multipliers exceed one. They increase
through the first run of twos. After that run the smallest multiplier
before the final increasing run occurs after the $2r$ zeros and equals

$$
\left(\frac{81}{64}\right)^{6r+10}
\frac9{16}\frac{3^{19}}{2^{31}}
\left(\frac9{16}\right)^{2r}
=\frac{3^{61}}{2^{95}}
 \left(\frac{3^{28}}{2^{44}}\right)^r>1.
$$

To check the location of that minimum, the six multipliers inside $P$
are products of $9/16,81/64,81/64,27/32,9/16,81/64$.
Their smallest product occurs at its fifth label. The ratio of the
displayed multiplier to that fifth-label product is
$(81/64)(81/256)^r<1$ for $r\ge1$.
The final run of twos increases the multiplier again.
The strict inequalities above follow from $3^7>2^{11}$ and
$3^{12}>2^{19}$. Nonnegative affine source constants therefore make
every later boundary strictly greater than the initial boundary.

Within $R_s$, exponent-one steps strictly increase a positive value above
one, and the final two exponent-two steps strictly decrease it. The minimum
is at one of the boundary values. Every subsequent individual odd source
state is consequently greater than the initial state as well.

For the augmented word, the source totals are
$(K,A)=(32r+61,50r+95)$ and the target division sum is $44r+92$.
At $r=32$ these are $(1085,1695)$ and $1500$; the canonical cylinder
above gives carry $-8$ at $Q=64$. The formula, rather than this finite
replay, proves unboundedness. The final dyadic phase is $h=3+6r$ in
$p=14\,2^h$, so a polynomial bound in phase alone also fails on this family.

## A height-dependent repair and the remaining seam

Put $u=(b+1)/p$ and $v=w+u=(Y+1)/p$. For an aligned source row
$2^Aw'=3^Kw+D$ and a legal target chunk of length $K$, sum $a$ and
numerator $\rho$, let

$$
J=\rho+2^a-3^K\ge0.
$$

Indeed $\rho\ge3^K-2^K$ and $a\ge K$, with equality for the
all-ones word only. Exact transfer gives

$$
p'=p2^{A-a},\qquad
u'=\frac{3^Ku-D+J/p}{2^A},\qquad
v'=\frac{3^K}{2^A}v+\frac{J}{p2^A}.
$$

During the final twos of the family, $J=0$, so

$$
\frac{w+u}{w+5/17}
=\frac{w_{\rm in}}{w_{\rm in}+5/17}\in(0,1)
$$

is invariant. It remains bounded while the relative carry diverges.
Thus a domain depending on source height is a genuine surviving repair
of the failed fixed bound.

The first return to a non-one target row can also be computed uniformly.
Append one further source label two and construct its ordinary cylinder.
At the preceding endpoint $v_2(Y+1)=4$, so three target ones follow.
The next numerator is

$$
\frac{81p}{8}w-1134D_r-2.
$$

Since $D_r=5\pmod8$, the second term has valuation three, while
the first has valuation $1+6r>3$. The next target exponent is therefore
exactly three. This source row has target word $1113$ and preserves the
phase $h=3+6r$; its new intercept is

$$
b'=-\frac{1+7D_{r+1}}4<-1.
$$

Thus exact compression of the long target-one stretch reaches a native
non-one row but does not automatically repay any phase. This is a tested
first-return interface, not a negative conclusion about later returns.

It does not by itself choose a cyclic target. Around a whole source lap
with both phases closed and common totals $K,A$, requiring the target
also to close is, by composition of the $v$ recurrence, exactly

$$
\left(1-\frac{3^K}{2^A}\right)v_0
=\frac{\rho_{\rm target}+2^A-3^K}{p_0 2^A}.
$$

Substitution of $p_0v_0=Y_0+1$ gives precisely
$(2^A-3^K)Y_0=\rho_{\rm target}$. Nonnegative $J$ supplies only
the lower bound $Y_0>-1$ when the common division sum exceeds the odd
count. A source-conditioned choice of legal target words, full phase
repayment, intercept closure and strict original rank are additional
obligations. None follows from this identity or projective boundedness.

## Controls

The construction uses the positive unit forcing and the displayed
paired-source constants. It proves existence of ordinary open segments;
it does not exclude cycles for $3x-1$, $5x+1$ or negative $3x+1$.
The negative intercept $-1$ shadows the negative fixed point while the
actual target remains positive. The evidence replays all seven signed,
multiplier-five and negative cycle controls without contradicting them.
