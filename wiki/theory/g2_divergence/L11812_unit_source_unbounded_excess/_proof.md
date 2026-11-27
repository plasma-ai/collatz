---
name: theory/g2_divergence/L11812_unit_source_unbounded_excess/_proof
title: "Proof of the unit-source reserve and unbounded excess"
desc: "The exact three-step integer shadow cut, its cycle growth, and an explicit ordinary paid family."
tags: []
sources: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Proof of the unit-source reserve and unbounded excess

***

Throughout, $T$ is the positive shortcut map, and $O_t$ counts odd letters
in the source prefix of length $t$. An output has odd excess $A-O_t$ if
it reaches $T^t(n)$ with $A$ odd letters.

## A reserve at every pre-descent position

Suppose $v\ge1$ is an integer, $n=1\pmod{3^v}$ and $n=3\pmod{16}$. Its literal
first word is $1100$, and
$$
x_3=T^3(n)=\frac{9n+5}{8},\qquad x_4=\frac{9n+5}{16}<n.
$$
The values at clocks one through three exceed $n$. These classes have
$n\ge19$, so all inequalities have their asserted strict signs.

Any join at a clock $t<3$ extends along the actual source suffix to clock
three, preserving $A-O_t$. It therefore suffices to exclude payment at
$x_3$ with $A\le v+2$. Write its inverse states as
$$
y=\alpha(n-1)+\beta,\qquad
(\alpha,\beta)=(9/8,7/4)\quad\hbox{initially}.
$$
Before each odd inverse within this budget, $\alpha(n-1)$ is divisible
by three in $\mathbb Z[1/2]$. Indeed its 3-adic valuation is at least
$v+2-A\ge1$ before that letter. The odd step is legal exactly when
$(2\beta-1)/3$ stays in $\mathbb Z[1/2]$. The complete inverse tree
through length three is

| Inverse length | $(\alpha,\beta,A)$ |
|---:|---|
| 0 | $(9/8,7/4,0)$ |
| 1 | $(9/4,7/2,0)$ |
| 2 | $(9/2,7,0)$, $(3/2,2,1)$ |
| 3 | $(9,14,0)$, $(3,4,1)$, $(1,1,2)$ |

All corresponding actual values are at least $n$. Thereafter $\beta$
is a positive integer along any legal path within the reserve: even
steps double it, and a legal odd step from a positive integer maps it to
a positive integer. Also $\beta/\alpha$ never increases, because an odd
inverse changes that ratio to $\beta/\alpha-1/(2\alpha)$. Thus
$\beta/\alpha\le14/9$.

If $\alpha(n-1)+\beta<n$, then $\beta\ge1$ implies $\alpha<1$.
Consequently $\beta<14/9$, hence $\beta=1$. The literal forward shadow
from this inverse endpoint must reach one of the cut constants $14,4,1$.
The orbit of one stays in $\{1,2\}$, so only the cut constant one is
possible. Its cut coefficient is one. Each inverse return from one to
one is a complete $(1,2)$ cycle and multiplies that coefficient by
$4/3$. It cannot produce $\alpha<1$. This proves the reserve exclusion
at every length and at all four pre-descent source clocks.

The shadow is arithmetic bookkeeping for the same ordinary $n$. It is
never substituted for the required positive integer output.

## Every fixed allowance beyond the reserve fails eventually

Fix an integer $J\ge0$. A hypothetical paid inverse path with
$A\le v+2+J$ either already contradicts the reserve theorem, or first
passes through total odd count $v+2$. At that state, after some length
$L\ge3$,
$$
y_0=\alpha(n-1)+\beta,\qquad
\alpha=\frac{2^{L-3}}{3^v},\quad
\beta\in\mathbb Z_{>0},\quad \frac\beta\alpha\le\frac{14}{9}.
$$
There are at most $J$ subsequent odd inverses. An odd inverse multiplies
$y+1$ by $2/3$, and an even inverse does not decrease $y+1$. Therefore
$$
m+1\ge(2/3)^J(y_0+1).
$$
Since $m+1\le n$,
$$
\alpha<\frac{n}{n-1}(3/2)^J\le(3/2)^{J+1},\qquad
1\le\beta<\frac73(3/2)^J. \tag{1}
$$
Let $B_J$ be the largest integer strictly below the final upper bound.
Let $S_J\subseteq\{1,\ldots,B_J\}$ consist of exactly the integers
whose actual positive $T$-orbits reach one. It is finite and nonempty.
For $b\in S_J$ let $\ell_b,\tau_b$ be its length and odd count on
first reaching one. Define
$$
\tau_J=\max_{b\in S_J}\tau_b,\qquad
c_J=\min_{b\in S_J}2^{\ell_b-2\tau_b}>0.
$$
This definition assumes no convergence for integers outside $S_J$.
The particular $\beta$ of a purported paid path necessarily reaches
one of $14,4,1$, each of which reaches one. Thus $\beta\in S_J$.

If its cut is $(9,14,0)$, its shadow has $v+2$ odd steps before the
cut and five further odd steps from 14 to one. Hence
$\tau_\beta=v+7$. If its cut is $(3,4,1)$, then
$\tau_\beta=v+1$. These are first-entry counts: neither 14 nor 4 is
reachable after entry into the $(1,2)$ cycle. Both cases are impossible
once $v>\tau_J$.

The remaining cut is $(1,1,2)$. Its shadow reaches one with $v$ odd
steps and $L-3$ total steps. After first entry to one, only whole
$(1,2)$ cycles are possible. Therefore
$$
L-3=\ell_\beta+2(v-\tau_\beta),\qquad
\alpha=2^{\ell_\beta-2\tau_\beta}(4/3)^v
 \ge c_J(4/3)^v.
$$
Choose $v_J>\tau_J$ with
$c_J(4/3)^{v_J}\ge(3/2)^{J+1}$. For every $v\ge v_J$ this contradicts
(1). This proves the all-$J$ exclusion. The existence argument is
unconditional; its threshold definition need not be effectively decidable.

For the following explicit finite domains the evidence certifies every
integer up to $B_J$ reaches one, making the thresholds effective:

| $J$ | $B_J$ | $\tau_J$ | $c_J$ | Sufficient $v_J$ |
|---:|---:|---:|---:|---:|
| 0 | 2 | 0 | 1 | 2 |
| 1 | 3 | 2 | 1 | 3 |
| 2 | 5 | 2 | 1 | 5 |
| 3 | 7 | 5 | 1 | 6 |
| 4 | 11 | 6 | 1 | 8 |
| 5 | 17 | 6 | 1 | 9 |
| 6 | 26 | 7 | 1 | 10 |
| 7 | 39 | 41 | $1/4096$ | 42 |
| 8 | 59 | 41 | $1/4096$ | 42 |
| 9 | 89 | 42 | $1/4096$ | 44 |
| 10 | 134 | 44 | $1/4096$ | 45 |

These are sufficient thresholds, not optimal ones. The elementary reserve
already proves $J=0$ for every $v\ge1$.

## Explicit paid ancestors

For $v\ge1$ put
$$
B=3^{v-1},\qquad a=\min\{h\ge1:3^h>2^{h+B}\}.
$$
Let $u$ be the least positive residue of
$(3\cdot2^B+1)(3^a)^{-1}$ modulo $2^{B+4}$, and define
$$
n_v=\frac{3^au-1}{2^B},\qquad m_v=2^au-1.
$$
The residue $u$ is odd, and its congruence makes $n_v=3\pmod{16}$.
Since $B=3^{v-1}\ge v$ and $(3/2)^v<2^v\le2^B$, the defining
inequality forces $a>v$. The identity
$$
v_3(2^{3^{v-1}}+1)=v
$$
follows by induction from $x^3+1=(x+1)(x^2-x+1)$: when $x=-1\pmod3$,
the second factor has valuation exactly one. Thus
$v_3(n_v-1)=v$ and $v_3(n_v)=0$.

Both outputs are positive. Moreover
$$
m_v=\frac{2^{a+B}}{3^a}n_v+(2/3)^a-1<n_v.
$$
The output word is literally $1^a0^B$. After its odd letters the value
is $3^au-1=2^Bn_v$, which has exactly the requisite $B$ following
even letters, since $n_v$ is odd. In reverse, after the $B$ doublings
and $j$ odd inverses the value is
$$
2^j3^{a-j}u-1>0,\qquad 1\le j\le a.
$$
Every inverse guard belongs to this same $n_v$:
$$
n_v=-(2^B)^{-1}\pmod{3^j},\qquad 1\le j\le a.
$$
It follows that $T^{a+B}(m_v)=n_v$, a complete actual join.

There is therefore at least one paid ancestor already at clock zero.
The minimum of $A-O_t$ over all paid ancestors meeting some $t<4$ is
well-defined: $A\ge0$, $O_t\le2$, and the set is nonempty. For every
fixed $J$ the exclusion above puts this minimum above $v+J$ eventually.
Subtracting $v_3(n_v-1)=v$ gives the claimed divergence of excess.

The first examples are $(v,a,n_v,m_v)=(1,2,67,59)$,
$(2,6,5923,4159)$, $(3,16,661927411,515964927)$ and
$(4,47,363344426878323153167155,258130433356404677935103)$.
The first five formula-generated examples are fully checked into the
$(1,2)$ cycle. At each tested source, the complete depth/envelope pair is
$(2,6)$, and at its next point it is $(1,3)$. No all-$v$ convergence or
present-domination claim is needed or asserted.

## Controls and scope

For $3x-1$ the unit-reserve assertion is false: if $n=1\pmod3$ and
$n>1$, then $(2n+1)/3$ is an odd positive smaller predecessor of $n$.
The evidence checks $n=1+2\cdot3^v$, $v=1,\ldots,4$.
Positive-sign reserve bookkeeping also survives for multiplier five;
its finite tests at $n=1+2\cdot5^v$ do not exclude that map's cycles.
Thus a sign-sensitive obstruction is not itself a control-excluding
supplier.

Every $n_v$ descends at clock four. None can be a least original in a
divergent H2 grand orbit. The result rules out local fixed-budget repairs,
including a fixed allowance after the shifted valuation, without refuting
the whole divergent-minimum acquisition statement.
