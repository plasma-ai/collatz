---
name: research/g2_original_source_carry/original_arithmetic/rational_base
title: Nearest-integer and local integer constraints
desc: An exact positive-path dictionary, a published E(alpha) implication, and finite real
  and CRT tests that retain their original-integer limits.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Nearest-integer and local integer constraints

***

[[theory/g2_divergence/L11548_nearest_integer_dictionary/_index|L11548]]
proves the existence equivalence

$$
\exists\theta>0\ \forall n\ge0:\|\theta(p/q)^n\|\le1/p
\quad\Longleftrightarrow\quad
\exists h_0\in\mathbb Z_{>0}\ \forall n:
qh_{n+1}=ph_n+(p-q)s_n,\ s_n\in\{0,1\}.
$$

Its coordinate is $h_n=qk_n-s_n$, where $k_n$ is the nearest
integer. The expression $pk_n-s_n$ is the next path state, not
the same-time coordinate. The positive path $h_0=1$ at $p/q=3/2$
already refutes that erroneous same-time converse.

At $9/8$ this gives an exact equivalence with whole native
$\{110,101\}$ realization. The other alphabets retain cosets:

| Ordered blocks | Coordinate | Preserved coset |
| --- | --- | --- |
| $1110110,1101110$ | $(115z+136)/36$ | $106\pmod{115}$ |
| $11110111000,11110110100$ | $139(z+16)/128$ | $0\pmod{139}$ |

Dropping either coset would enlarge the problem. The proof establishes
all required integrality and finite-prefix qualifications.

## Published-problem implication

Let
$E(\alpha)=\inf_{\xi\ne0}\limsup_{n\to\infty}\|\xi\alpha^n\|$.
Then the exact implication is

$$
\mathrm{L528}\ \Longrightarrow\ B_{9/8}
\ \Longrightarrow\ E(9/8)\ge1/9.
$$

Here $B_{9/8}$ denotes exclusion of every positive whole path in that
native alphabet. The first implication follows from growing block gain
and bounded native odd runs. If the second conclusion failed, a real
$\xi\ne0$ with limsup below $1/9$ would, after a finite shift and
changing its sign if necessary, supply the positive $\theta$ forbidden
by L11548. Conversely $E(9/8)>1/9$ would suffice for $B_{9/8}$;
equality alone would not. There is no reverse implication to L528,
or equivalence to Mahler's $3/2$ problem, proved here.

Determining $E(\alpha)$ outside the Pisot and Salem cases is explicitly
posed in the introduction of Hajime Kaneko,
[*Distribution of geometric sequences modulo 1*](https://www.math.tsukuba.ac.jp/~kanekoha/Res_math_2008.pdf),
Results in Mathematics 52 (2008), 91–109. Its equations (1.3)–(1.4)
record the earlier Dubickas bound
$E(p/q)\ge p^{-1}E_1(q/p)$, where

$$
E_1(X)=\frac{1-(1-X)\prod_{i\ge0}(1-X^{2^i})}{2X}.
$$

This is a historical source comparison, not a proof premise or a
claim to have surveyed all later literature. The author-copy
introduction and those two equations were checked on 2026-10-29;
the cited bound's proof is not re-derived here. The displayed
L528 implication is instead supplied by the elementary proof above.

## Real pruning and what it forgets

With $R=p-q$, a digit tail is encoded by
$\phi_n=(R/p)\sum_{j\ge0}s_{n+j}(q/p)^j$.
Its error is $(\phi_{n+1}-s_n)/p$; at width $1/p$ every binary
word is admissible after integer constraints are discarded.

For a smaller bound $\delta$, prepend a zero to a tail interval after
intersecting it with $[0,p\delta]$, or prepend a one after intersecting
with $[1-p\delta,1]$. Then apply $t\mapsto(Rs+qt)/p$.
The branch images lie in $[0,q\delta]$ and $[1-q\delta,1]$.
The exact length-fourteen counts at $9/8$ are:

| $\delta$ | retained finite words |
| --- | ---: |
| $1/16$ | 508 |
| $1/15$ | 4142 |
| $1/12$ | 16230 |
| $1/10$ | 16384 |
| $1/9$ | 16384 |

For each retained word, its forward integer guard is one residue
modulo $q^{14}$. Choosing a positive representative and an admissible
$\phi_0$ realizes that finite word jointly with the real bounds.
These different representatives do not assemble an infinite ordinary
path.

## Two-sided original constraints

For a word of $j$ digits, write
$D=\sum_{i=0}^{j-1}R s_i p^{j-1-i}q^i$.
A prescribed past and future of length $j$ constrain the central
integer by

$$
h=D_{\rm past}q^{-j}\pmod{p^j},\qquad
h=-D_{\rm future}p^{-j}\pmod{q^j}.
$$

CRT gives a unique residue modulo $(pq)^j$. For $p<2q$, choosing
its positive representative in $(0,(pq)^j]$ gives a positive past:
each integral backward step $(qh-Rs)/p$ is positive since
$q-R>0$. The future is positive as well. Prescribing a coset modulo
$R$ adds an independent CRT condition and permits a representative
at most $R(pq)^j$. All $4^j$ words give distinct central integers,
since both the forward digit and backward digit are unique when they
exist ($0<R<q<p$).

The evidence checks all $4^7$ words at $9/8$, and all $4^5$ words
at each other ratio with its exact coset. This proves no impossibility
for any finite two-sided word.

For one fixed source, $h_n<(h_0+1)(p/q)^n$. A two-sided residue pins
its actual height only after a window with

$$
j>\frac{\log(h_0+1)+n\log(p/q)}{\log(pq)}.
$$

The original-dependent constant cannot be dropped. Pinning a height
does not force repeated contexts; no complexity bound giving those
repetitions is supplied.

The finite census of 8,191 positive canonical thirteen-digit origins
has ambiguous three-digit futures at all $2^j$ past contexts for
$1\le j\le10$, and 281 comparisons where the actual height makes
past pinning valid. On the one retained 247-block original, the first
empirically unambiguous past length is 18; only cuts 123 and 124
admit the tested height-qualified two-sided window of length 123.
Those finite facts prove neither prediction nor escape at all times.

The [[theory/g2_divergence/L11550_signed_newton_carry_family/_index|signed Newton carries]]
provide another exact coordinate for the original. Their exponential
family prevents replacing the full carry by a polynomial-size state.
The [switch arithmetic](switches.md) keeps the primitive odd cofactor
instead. All three unrestricted exclusions remain open.
