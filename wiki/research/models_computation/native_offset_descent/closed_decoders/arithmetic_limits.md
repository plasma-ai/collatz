---
name: research/models_computation/native_offset_descent/closed_decoders/arithmetic_limits
title: "Arithmetic limits of source-closed decoder selection"
desc: "Reduced-denominator roots, repeated mechanical cancellation, a failed norm estimate, resonant quotient residues and exact residual height inequalities."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Arithmetic limits of source-closed decoder selection

## Reduced denominators and the ordinary-only branch

Let $x=u/d$ in lowest terms with d odd and coprime to three. For
$v=v_2(x+1)$, the neighbor $y=(x+1)/2^v$ has reduced denominator
exactly d. If $D=2^E-3^n$ and $D'=2^{E-r}-3^n>0$, then

$$
D'y\in\mathbb Z\quad\Longleftrightarrow\quad d\mid D',
\qquad
\gcd(D,D')=\gcd(D,2^r-1).
$$

Thus at $r=1$, integrality of the target numerator is equivalent to
ordinary integrality of the source. At larger r it need not be.
Changing type does not break the denominator invariant of
[[theory/models_computation/L9695_high_denominator_class_roots/_index|L9695]].
That theorem's high nonmechanical class roots refute same-type coprime
coverage above every fixed rational label floor. They do not refute an
ordinary-only predicate, arbitrary prime-power tests, or adaptive floors.

Literal cross-type examples separate the additional hypotheses:

| Source and cut | Proposed decrement and neighbor | Exact limitation |
|---|---|---|
| $(1,2,2)^{17}$ at $23/5$ | $r=4$, $y=7/5$ | Integral target numerator, but first positive peel fails; r is even and width matching would require incoming zero. |
| The 12-phase denominator-31 cycle at $13/31$, repeated twice | $r=5$, $y=11/31$ | Incoming width matches; after first peel 6, residual $9155288491<3^{22}$. Some source labels are below one. |
| The denominator-23 cycle through $41/23$, repeated seven times | $r=11$, $y=1/23$ | Every source label exceeds one, but width matching would require incoming $-3$; positive decoding also fails. |

The last two cycles' explicit native words are retained in the executable
evidence. These examples do not refute the $r=1$ ordinary-only implication.

Closed identities of affine functions
$F_{\rm out}H_s=H_tF_{\rm in}$ preserve global type: all state slopes
telescope, and unique factorization forces equal total odd counts and
exponent sums. A changed-type construction must use more than these
function identities, for example an equality specific to the actual
closed source. Source-dependent coefficients do not remove the slope
constraint while the equalities still hold as functions.

## Level relations and the failed norm repair

[[theory/models_computation/L9696_word_level_relations/_index|L9696's two-generator congruence]]
repairs the nonprimitive domain of the primitive level relation.
It also distinguishes primitive coprimality from full-conductor
coprimality. The mechanical word $(2,2,1)^2$ has conductor 295,
numerator 2183 and gcd 59. Its reduced denominator is the primitive
conductor 5. Consequently a proper divisor class root can be mechanical.
The high nonmechanical roots in L9695 use a separate nonempty-class
construction; they do not assume this false generalization.

For primitive type let $\theta^n=2$, and let
$R(\theta)=(\theta-1)\sum_i2^{k_i}\theta^i$ be reduced modulo
$\theta^n-2$. Evaluation at the unit t of L9696 maps
$\mathbb Z[\theta]$ onto $\mathbb Z/D$. The element
$3-2\theta^{E-n}$ lies in its kernel. Its norm has absolute value
$D=2^E-3^n$, since $\gcd(n,E-n)=1$. The principal ideal it generates
and the evaluation kernel both have index D, so they coincide.
Hence $D\mid N$ implies $D\mid|\operatorname{Norm}(R)|$.

The proposed estimate $0<|\operatorname{Norm}(R)|<D$ on every
nonmechanical divisor-class minimum is false. At type $(7,12)$,
$D=1909$, the least-height word in the class $23\mid N$ is, up to
rotation,

$$
(3,2,1,3,1,1,1),\qquad
k=(0,2,1,1,1,0,0),\qquad
R(T)=1-3T+2T^2+T^5.
$$

Its norm is 9821, larger than D. The evidence enumerates all positive
compositions of this one type to verify class minimality, and computes
the norm exactly. It needs no saved search table. This disproves the
general estimate on rational class roots, not a bound established only
on their ordinary subdomain. No unbounded complexity exclusion or
replacement norm estimate is asserted.

## Resonance needs the quotient residue

For an inverse cut $z=(Ax+B)/C$ and an ordinary source $x=N/D$,

$$
z\in\mathbb Z\quad\Longleftrightarrow\quad CD\mid AN+BD.
$$

At $p\mid\gcd(C,D)$, the extra input is the actual quotient $N/D$
modulo $p^{v_p(C)}$; generally this needs N modulo
$p^{v_p(D)+v_p(C)}$. Source integrality modulo $p^{v_p(D)}$ does
not determine it.

The proposed relaxation using a p-integral rational source whose whole
height is below p fails exactly:

$$
\begin{aligned}
\text{source }&(1,1,3)^2,\quad x=19/5,\quad M=152/5,\\
\text{target }&(1,2,2,2,1,2),\quad z=1549/295,\quad M'=7708/295,\\
&z=(x+306)/59,\qquad D=295,\qquad59>M>M'.
\end{aligned}
$$

Every source label exceeds one and is 59-integral, while the target
is not 59-integral. The source cut is 51 modulo 59, whereas the required
residue is $-306\equiv48$. This affine relation is not claimed to be
one of L9693's literal inverse rules. The ordinary coefficient-one
resonant selector remains open.

## Complete height in the peeling residuals

If the proposed numerator $R_0=D'y$ successfully peels to
$b_1,\ldots,b_n$ of total $E'$, let $B_j$ be the prefix exponent sum
and $R_j$ the remaining suffix numerator. Its phase $y_j$ satisfies

$$
2^{E'-B_j}y=3^{n-j}y_j+R_j.
$$

For source maximum odd label X, strict whole-height descent is exactly

$$
R_j>2^{E'-B_j}y-3^{n-j}X\qquad(0\leq j<n).
$$

For ordinary odd labels the equivalent bound is $y_j\leq X-2$.
Every halving is below its unhalved production. An actual translated
path used in a different construction still needs its own prefix
envelope; this cycle-only formula does not charge that path.

The two matched-width controls have opposite outcomes:

| Source cut and word | Target cut and word | Complete maxima |
|---|---|---|
| $1469/1319$, $(1,2,1,2,3,2)$ | $697/1319$, $(1,1,1,1,2,5)$ | $14444/1319\to27980/1319$ |
| $4823/6005$, $(1,2,1,1,1,5,2)$ | $2707/6005$, $(1,1,2,1,1,2,5)$ | $141728/6005\to107492/6005$ |

Both decode positively and natively. Integrality of a proposed numerator,
a smaller anchor and matching width do not imply the residual lower
bounds needed for descent.
