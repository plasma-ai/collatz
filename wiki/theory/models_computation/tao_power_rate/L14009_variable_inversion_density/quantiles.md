---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/quantiles
title: "Using the distribution of conditional failure"
desc: |
  A bound on all quantiles leads to a convex maximization with a
  finite list of vertices. A four-mark prefix supplies additional starts.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Using the distribution of conditional failure

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [six receiver tests](receivers.md) with their conditional
scores and the [four variance tests](growth.md) on 600-trit sets.
This argument uses an estimate for all quantiles at once. It works with
any growth estimates that apply to arbitrary subsets of the fixed
native address.

## A constraint on the whole distribution

Write $f(y)$ for the conditional failure probability of $F_q$ given a
native 600-trit residue $y$. All averages here give those residues equal
weight. We have
$$
 U_q=M(y)+X'+R',\qquad
 M\le A_0,\qquad \mathbb EM\ge m_0,\qquad \mathbb E[X'\mid y]=0,
 \qquad \|X'\|_2\le\sigma,\quad\|R'\|_1\le\eta,
$$
where $U_q<s_q$ defines failure, $m_0=.88521066643466(8.2-4\cdot10^{-10})$,
$A_0$ is the cap for counts 450 through 519, $\sigma=.041750169$ and
$\eta=3\cdot10^{-9}$. Set $s=s_q$, $c=A_0-s>0$.
For any $L>0$ define
$$
 H=4Lc,\qquad d(t)=\min\{1,(1/t-1)/H\}\quad(t>0),\qquad d(0)=1,
 \qquad T(v)=(1+Hv)^{-1}.
$$
Then $t\le T(d(t))$ on $[0,1]$ and
$$
 \mathbb E d(f)\ \ge\ \rho_L=\frac{m_0-s-L\sigma^2-(1+H)\eta}{c}.       \tag{1}
$$
Indeed, for $f>1/(1+H)$, the centered failure indicator divided by $f$
has conditional second moment $1/f-1$. Averaging over failures, writing
$b=\mathbb E[(X')^2\mid y]$, $r=\mathbb E[|R'|\mid y]$ and applying
Cauchy–Schwarz gives
$$
 M-s\le\sqrt{b(1/f-1)}+r/f\le Lb+c\,d(f)+(1+H)r.
$$
For the remaining $y$ use $M-s\le c=c\,d(f)$. Averaging proves (1).

## Paths to nested quantiles

Choose $0=p_0<p_1<\ldots<p_m<p_{m+1}=1$. For $1\le i\le m$ let $t_i$ be the least $t$ with
$\Pr(f\le t)\ge p_i$. Write $G_i=\{y:f(y)\le t_i\}$.
At common input precision $n$ and shortcut count $C$, let $Z_i$ bound
the failure fraction for paths to $G_i$ on either unit digit. Such paths
use exactly $n-600$ odd inversions. Only a coarse growth law evaluated at
the lower bound $p_i$ on the size of $G_i$ is needed. Replace each
$Z_i$ by the minimum through index $i$ by nesting, and set $Z_0=1$.

For each coarse input choose an available path to the least possible
index. After adjoining $q-600$ trits the additional output trits are
uniform by the [inverse word identity](nested.md).
The conditional failure bound is therefore $t_i$ if the first available
index is $i$, or 1 if none is available. Put $u_i=d(t_i)$, $u_0=1$.
Averaging, then increasing the failure tails to $Z_i$ and the thresholds
to $T(u_i)$, bounds the fine failure fraction at $(n+q-600,C)$ by
$$
           Z_m+\sum_{i=1}^m (Z_{i-1}-Z_i) T(u_i).             \tag{2}
$$
Since $d$ of the increasing quantile function is decreasing, its upper
sum together with (1) gives
$$
 1=u_0\ge u_1\ge\ldots\ge u_m\ge0,\qquad
 \sum_{i=0}^m(p_{i+1}-p_i)u_i\ge\rho_L .
$$
This holds even with ties among the thresholds.

For $p_1<\rho_L<p_m$ we can maximize (2) on the equality face since it
decreases in each coordinate. The objective is convex, so a maximum occurs
at a vertex. Two distinct constant blocks of values strictly between 0
and 1 would permit small opposite perturbations preserving the sum in
both directions. Thus each vertex has $u_i=1$ up to an index $b$, then
$u_i=v$ up to $k$, and 0 thereafter, with
$$
 0\le b<k\le m,\qquad p_{b+1}\le\rho_L\le p_{k+1},\qquad
 v=\frac{\rho_L-p_{b+1}}{p_{k+1}-p_{b+1}}.
$$
Allowing $v=0$ or 1 covers all binary vertices. Thus a bound for (2) is
$$
 \max_{b,k}\Big[T(1)+(T(v)-T(1))Z_b+(1-T(v))Z_k\Big].          \tag{3}
$$
Each $L$ gives a separate valid bound, so we take their minimum.

## Integer evaluation

The [driver](evidence/util/receivers.py) rounds the grid fractions in [receivers.py](evidence/util/receivers.py)
down to multiples of $2^{-40}$ before applying the coarse laws.
The [coarse wrapper](evidence/util/fast.cpp) keeps every third depth starting at
714 and every second tick starting at 28 for which the last quantile's
coarse bound satisfies $Z_m<1/16$. This restriction merely omits some
rows from the calculation. All success bounds supplied by the coarse
calculation are multiples of $2^{-36}$. The script rounds $T(v)$
and $T(1)$ upward to multiples of $2^{-52}$, valid since their
coefficients are $Z_b-Z_k\ge0$ and $1-Z_b\ge0$.
The [evaluator](evidence/util/quantile.cpp) uses unsigned 128-bit integers for
the sum of products, at most $2^{104}$. It stops a maximum early if
the current price $L$ can no longer improve on an earlier price.
The final conversion uses [`at_least`](evidence/util/nested.py) as in
the [nested transfer](nested.md).

The output columns are $n+q-600,C,x$, bounding failures by
$2^{-x/65536}$ on each unit digit. The driver keeps rows with
$x\ge 2\cdot65536$ improving the previous printed bound for that
$(q,n)$ by more than 150. With the
four-mark prefix below this gives 121324 entries, including a deficit
of at least $785274/65536>11.98$ at 3249 trits and 18538 shortcuts.

## Combining the address and coarse estimates

At $R=36+13k$ odd inversions use the address bounds from
[the address starts](evidence/util/receivers.py) at input precision $41+R$.
Round the displayed clock up to a multiple of 31, spending any extra
shortcuts on initial doublings. Round success fractions down to a
multiple of $2^{-36}$. Keep these entries up to 200 ticks and propagate
them together with the four-window law on the target of precision 41
up to 510 trits, so a main test only occurs at precision at least 177.
For each quantile of relative size at least $p_i$, adjoin 559 trits and
multiply each address success bound by $p_i$ rounded down to a multiple
of $2^{-40}$. As in the address argument, fix an available path to the
address before adjoining the new trits, which are then permuted at the
output. The product is therefore a lower bound on success for this
quantile's 600-trit target. Round it down to the $2^{-36}$ grid, then
run the four-window law at precision 600. The rest of the calculation
is unchanged.

## A four-mark prefix

Assume the [111-mark patch](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandData.lean#L5214) of length 246 supplies $B$ distinct
numerators modulo $3^{152}$, all with the same low 11 trits. Here
$$
 B=1308982066009466638238882209356222760515781612317493182994590234844.
$$
We combine it with a different support bound. For $d$ positions,
[prefix.cpp](evidence/util/prefix.cpp) enumerates all four-element subsets. For
$0\le w<x<y<z<d$ mark
$$
              27\cdot2^w+9\cdot2^x+3\cdot2^y+2^z\bmod 3^{15}.
$$
The bits are enumerated by increasing $z$. Count each numerator class
just once, separating the two possible low unit digits. The inner
integer sum is below $28\cdot3^{15}$, within signed 32-bit range.
For $d=250$ this covers all $3^{14}$ classes on each digit. At $d=188$
the smaller count is $4\,756\,107$.

For each $d$ with counts $a_d,b_d$ in [prefix.txt](evidence/assets/prefix.txt),
we have a lower bound at 156 trits after $d+246$ shortcuts of
$$
               p=\min(a_d,b_d) B / 3^{155}.
$$
Indeed combine the two blocks into a numerator $2^{246}u+3^4 v$.
The low 15 trits determine the four-mark class $u\bmod 3^{15}$,
since the low 11 trits of $v$ are fixed. Choose one $u$ per class.
Subtracting its contribution determines $v$ modulo $3^{152}$, giving
the product count. This is the argument of [Support.extend](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderPatch.lean) with $R=4$,
$k=11$, $g=111$, $h=141$, followed by the same singleton address count.

The [extra starts](evidence/util/receivers.py) take the address step with $R=115$
initially, using the displayed success probability rounded down to
multiples of $10^{-10}$ before the step. Add $13$ to $R$ and $m+123$
shortcuts at a time, with $m=13+\lfloor(40+R)\log_2 3\rfloor$ evaluated
before increasing $R$. Round up to a 31-shortcut boundary only when
exporting an entry. Each entry, including the initial bound, is rounded
down on the $2^{-36}$ grid. Insert all these 41-trit starts alongside
the earlier starts up to tick 200. The earliest starts are at tick 12.
Propagate as before, beginning the time loop at tick 12. Overlaps are
handled by taking maxima. Any omitted tests or cells use only a
previously valid bound or zero.
