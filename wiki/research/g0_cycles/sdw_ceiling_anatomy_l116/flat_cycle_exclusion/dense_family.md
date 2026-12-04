---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/dense_family
desc: |
  An explicit primitive dense rational cycle family with bounded runs,
  first-positive cells and spread exponential in the square root of the
  odd period. A scope test for polynomial confinement, not an integer cycle.
tags: []
sources: []
created: 2026-10-26T19:44:28Z
updated: 2026-12-04T04:00:22Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/dense_family

This supplies the formal-family test used by the
[flat-cycle ruling](_index.md). The construction has positive rational
values and exact 2-adic exponent words. It does not establish the ordinary
integer condition of FCE or L526.

Use the circuit words $A=(1,2)$ and $B=(2)$. Their maps on an odd
rational value $x$ are

$$
A(x)=\frac{9x+5}{8},\qquad B(x)=\frac{3x+1}{4}.
$$

On $y=x+1$ both have the same additive part:

$$
A:y\longmapsto\frac98y+\frac12,\qquad
B:y\longmapsto\frac34y+\frac12.
\tag{1}
$$

Put $p=\ln(9/8)>0$, $q=\ln(4/3)>0$. For integer $t\ge5$ take
$a=t^2$ and $b=\lceil ap/q\rceil$. The ratio $p/q$ is irrational:
a rational equality would imply $3^{2u+v}=2^{3u+2v}$ for positive
integers $u,v$. Consequently the total multiplier satisfies

$$
Q=(9/8)^a(3/4)^b=e^{-\epsilon},\qquad 0<\epsilon<q.
$$

Start the token word with $t$ copies of $A$. Set $r=a-t$ and $N=r+b$.
For $0\le j<N$, let its remaining token be $A$ exactly when

$$
\left\lfloor\frac{(j+1)r}{N}\right\rfloor
-\left\lfloor\frac{jr}{N}\right\rfloor=1,
$$

and $B$ otherwise. Replace each token by its exponent word. This gives

$$
m=a+b,\qquad K=2a+b,\qquad n=3a+2b=K+m.
\tag{2}
$$

Every odd run has length at most two and every even run has length one.
Thus $m$ is proportional to $K$. Moreover
$0<n-K\log_2 3=\epsilon/\ln2<1$, so this is a first-positive cell:
$n=\lceil K\log_2 3\rceil$.

The balanced suffix contains at most three consecutive $A$ tokens,
because $r/b<3$; the latter follows from $p/q>1/3$, which is
$2187>2048$. Its first token is $B$. After allowing the final suffix
$A$ tokens to join the initial run across the cyclic seam, there is exactly
one $A$-run longer than three. Hence the token necklace, and its uniquely
decoded exponent word, is primitive.

The full affine map on $x$ has positive additive part and multiplier
$Q<1$, so it has a unique positive rational fixed point. Explicitly it is
$\rho(w)/(2^n-3^K)$. The numerator and denominator are odd. Every rotation
has the same form, and the rotation identities show that the prescribed
exponents are exact valuations in $\mathbb Z_2$; in particular these are
closed rational cycles, not just homogeneous walks. Their least odd period
is $K$, since a shorter period would repeat the exponent word.

The first $t$ circuits give
$x_t>(9/8)^t x_0$. Both endpoints are run starts, so their run-start
spread satisfies $R>e^{pt}$.

An upper bound makes the scale precise. Let $S_i$ be the sum of the
logarithms of the circuit multipliers before position $i$. Initially
$S_i=ip$. In the suffix,

$$
S_{t+j}=tp-\frac{j(tp+\epsilon)}N
+\left(\left\lfloor\frac{jr}N\right\rfloor-\frac{jr}N\right)(p+q).
$$

Thus the range $H$ of the prefixes is less than $tp+p+2q$. Every
cyclic arc product is between $e^{-H-q}$ and $e^H$. Solving (1) around
the cycle expresses each $y_i$ as $1/(2(1-Q))$ times a sum of $m$
such products, including the empty product. It follows that
$y_{\max}/y_{\min}\le e^{2H+q}$.

The minimum positive $x$ must be preceded by $B$, since $A(x)>x$.
The equation $x_{\min}=(3/4)x_{\rm prev}+1/4$ gives
$x_{\min}\ge1$. Therefore $y_{\min}\ge2$ and

$$
e^{pt}<R\le2e^{2H+q}<2e^{2pt+2p+5q}.
\tag{3}
$$

Equations (2) and (3) prove $\log R=\Theta(t)=\Theta(\sqrt K)$.
For every fixed $c>0$, eventually $R>m^c$. This establishes that
polynomial confinement reaches dense bounded-run formal cycles. It says
nothing probabilistic about a uniformly random word or an actual integer
cycle ensemble.

The [exact finite checks](evidence/_index.md) construct the following
three cases, verify the least period and every rational rotation, and
test ordinary nonintegrality separately.

| $t$ | $K$ | $n$ | $m$ | Certified spread | Flat at $c=1$? |
| ---: | ---: | ---: | ---: | --- | --- |
| 64 | 9869 | 15642 | 5773 | $2^{11}<R<2^{12}$ | yes |
| 96 | 22206 | 35196 | 12990 | $2^{16}<R<2^{17}$ | no |
| 128 | 39476 | 62568 | 23092 | $2^{22}<R<2^{23}$ | no |

The smaller case records that the eventual asymptotic exclusion need not
start at the first tested parameter. All three checked cycle quotients are
nonintegral. No universal nonintegrality assertion about this whole
constructed family is needed or established here.
[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_index|L13498 (tier 0) proves non-integrality for a related family]]:
with `floor(log2 K)` copies of the first circuit in place of about
`sqrt K`, at cells whose quotient is reduced and is not a convergent,
every member is flat and no point of it is an integer.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|A report beside the tower-kill door builds, from the same two circuits, cycles that also pass the divisibility tests at any prescribed finite set of primes at every rotation, and reports a denominator bound for its large members from the inequality of L13519]].
A second reader judged the first statement to stand; no second reader
has read the denominator bound.

The flat t=64 instance also tests a proposed structural bridge. It has
4096 circuits of type A and 1677 of type B, so more than seventeen
circuits differ from any chosen single base type. At the prefix of
2t=128 odd steps its height is 3t=192, and

$$
|192K-128n|=107328>3K=29607.
$$

Every rotation of a balanced word at slope n/K has prefix discrepancy
strictly below one. Two signed unit seam moves can change any prefix
height by at most two. Thus this flat word is also outside every such
two-move shell, even at its own first-positive cell. Flatness alone does
not imply either bounded-defect hypothesis on formal rational words.
An implication restricted to positive integer cycles would require
additional arithmetic; this example does not refute that restricted
implication.

Multiplying all values by their common odd denominator produces a positive
integer cycle of a $3x+d$ map. That operation changes the additive constant.
It is useful for checking which hypotheses a proposed argument retains,
but supplies no positive integer $3x+1$ counterexample and no full-domain
strictness witness for FCE.
