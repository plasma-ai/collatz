---
name: theory/models_computation/tao_power_rate/L13845_common_inverse_offsets/_proof
desc: |
  At a fixed real argument remove all infinite
  representations by a positive transfer operator.
  Control deep predecessors of most ordinary targets
  by counting collisions on finite unions of paths.
tags: []
sources: []
created: 2026-12-13T16:13:35Z
updated: 2026-12-13T16:13:35Z
---

# theory/models_computation/tao_power_rate/L13845_common_inverse_offsets/_proof

[[theory/models_computation/tao_power_rate/L13845_common_inverse_offsets/_index|..]]

***

## 1. The contribution of infinite words

For $r>0$ write
$$
 \begin{aligned}
 B(r)&=m\{v:r\in K_v\},\\
 D(r)&=m^*\{v:\text{some infinite word admitted at }v
                              \text{ has real sum }r\}.
 \end{aligned}
$$
Every prefix of an infinite word must be admitted.
Outer measure suffices in the second line. Both functions
are set to zero for nonpositive arguments for this calculation.

By the first section of [[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|L13826]] the graph
of the sections has zero product volume. Thus $B=0$
Lebesgue almost everywhere. Also $B$ is upper semicontinuous
on the positive half-line by reverse Fatou for closed sets.
For almost every $v$, the sum over levels of the suprema
of admitted weights is finite, by the same proof. At each
such address, every point in the closure is a finite offset
or the sum on an infinite word. Indeed take a sequence of
approximating words and fix gaps successively on subsequences.
If the word ends or the next gap tends to infinity the limit
is the preceding finite offset. In the latter case every
bounded number of further terms vanishes and the deep tails
are uniformly small. Otherwise use the uniform tails for
the infinite word.

One has $B(r)\ll (1+r)^{-2}$. For a word with at least
two gaps, discard its last gap. The remaining prefix has
a ternary unit as residual since it admits a further gap.
Its last weight is at most three times its offset. The
discarded term is therefore at most $3/2$ times that
offset. Single gaps give at most $1/2$. Apply
[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]] to the supremum over prefixes with
unit residual. The same bound applies on taking closures.

Use the positive operator on functions extended by zero,
$$
             LF(r)=\tfrac13\sum_{g\ge1} F((2^g r-1)/3).
$$
Then $D\le LD$. Indeed a first gap $g$ in an infinite
representation leaves a strictly positive real residual.
The corresponding inverse address is $(2^g v-1)/3$, and
the forward map on addresses multiplies outer measure by
$1/3$. Use the countable union bound. A finite termination
at residual zero would invalidate this step.

By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] there is a pointwise fixed density
$f$ for $L$ with $f(r)\asymp (1+r)^{-2}$ on $r>0$.
Hence $A=\sup_{r>0}D(r)/f(r)$ is finite. Choose a
continuous piecewise linear $0\le\psi\le1$ supported
inside $(1,2)$ with positive integral, and a lower bound
$c>0$ for $f$ there. Then
$$
                      D\le Af-Ac\psi+B\psi .
$$
The function $B\psi$ has nonnegative continuous piecewise
linear majorants supported inside $(1,2)$ with arbitrarily
small integral. Use the maxima on adjacent closed mesh
cells as the values at the vertices, interpolate and apply
dominated convergence using upper semicontinuity and
almost everywhere vanishing. By L13786 (1) applied to
these majorants after normalization, $L^n(B\psi)\to0$.
Apply $L^n$ to the displayed inequality. Since $D\le L^nD$,
the same convergence on $\psi$ gives
$$
                     D\le Af\left(1-c\int\psi\right).
$$
Taking the supremum of the ratio gives $A=0$.

For a fixed $r>0$, membership therefore requires a finite
representation outside a null set of addresses. All such
representations give nested cylinders, each specified by
$v\equiv r\bmod 3^j$ at its own length $j$. This proves
(1) and the assertion about the shortest word. Zero always
has the empty representation. In a class of $k$ trits a
point outside the right side of (2) thus has conditional
membership probability at most $1/3$, while every point
on the right occurs at every lift.

## 2. Very distant ordinary predecessors

Use binary logs and $b=\lfloor(\log Z)/2\rfloor$.
For odd $v\in[Z,2Z)$ the ordinary predecessors on each
admitted word are
$$
           x_i=(v-Y_i)/w_i,\qquad x_0=v .
$$
Indeed $x_i=(2^{g_i}x_{i-1}-1)/3$ is integral by the
prefix congruence, then positive odd by induction.
The corresponding $g_i$ halvings after $3x_i+1$ are
exact since $x_{i-1}$ is odd.

We show that outside $o(Z)$ choices of $v$,
$$
                 \sup_{j>b,\ {\rm admitted}}(Y_j-Y_b)=o(1).
                                                               \tag{4}
$$
The supremum is zero if empty. For $d$ shortcut steps
with $J$ odd departures, the affine expansion gives
$T^d x\le3^J(2^{-d}x+1)$. The parities are bijective
modulo $2^d$ by successive lifting, since each new binary
digit enters with an odd multiplier. The number with
$J>.55d$ in one period is at most $2^d e^{-d/200}$ by
the binomial tail bound.

For later use, in the union $U$ of finite walks from
$s$ seeds one has $|U|-|T(U)|\le s$, since $U$ apart
from its seeds is contained in $T(U)$. The deficit is
monotone under passage to subsets. Thus any finite set
of sites on forward paths from $s$ seeds loses at most
$ds$ sites on applying $T^d$. Truncate the walks after
covering those sites and their next $d$ iterates and
apply the one-step observation $d$ times.

For inputs through $Z^{1+1/10000}$ take $d=b$.
Apart from $O(Z^{.998})$ inputs the images are at most
$Z^{.94}$ for large $Z$, since $.55\log 3<.872$ and
$1+1/10000-1/(400\ln2)<.998$. Counting exceptional
inputs as well, the entire image has $O(Z^{.998})$
sites. This also bounds the image of $[Z,2Z)$.
All descendants of the inputs after at least $b$
shortcuts lie on paths from these $O(Z^{.998})$ seeds.
Their intersection with $[Z,2Z)$ has size $O(Z^{.999})$
by applying the deficit estimate with $d=b$ and using
the image bound for this shell. Remove those targets.
This removes every periodic target in the shell and
every target having a predecessor in $[1,Z^{1+1/10000}]$
at distance at least $b$ shortcuts.

For each remaining odd target select one arbitrary
finite inverse path. In the parts $i>b$ every $x_i$
exceeds $Z^{1+1/10000}$. Each site occurs on at most
$b$ such paths. Indeed the selected targets it reaches
on its single forward path occur at dates of span less
than $b$. No path repeats a site. In each shell $[U,2U)$,
$U$ a power of two, the number of distinct selected
sites is
$$
                        O(U^{.994}+Z\log U).
$$
Use $d=\log U$ in the parity bound. The typical images
number $O(U^{.872})$, there are $O(U^{1-1/(200\ln2)})$
exceptions, and the deficit estimate costs $O(Z\log U)$
by using the initial sites of the forward walks as seeds.
Thus, summing over dyadic $U$,
$$
 \sum_v\sum_{i>b}1/x_i
 \ll b\sum_{U>Z^{1+1/10000}/2}(U^{-.006}+Z(\log U)/U)
 \ll Z^{-1/10000}(\log Z)^2 .
$$
The choices were arbitrary, so one may take the supremum
at each target by finite approximation. Now $w_i\le2Z/x_i$
and Markov's inequality give (4), for example with a
bound $Z^{-1/30000}$ for both the tail and the exceptional
fraction up to absolute constants.

## 3. Returning to a fixed trit class

Write $K_v^{(j)}$ for the closure using depths at most $j$.
It depends on only $j$ trits and adds no points beyond
the finite offsets, by the bounded-depth gap argument in
Section 1. For fixed $j\ge k$ the distribution of these
trits on the prescribed ordinary sample tends to uniform
on the specified class. For strict arrivals this follows
by subtracting the counts of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] at the
shell ends. The conditioning retains a fixed positive
fraction of all odd inputs in the shell.

Before conditioning, the first $b$ trits of a uniform
odd input in the shell can be coupled to Haar trits
except with probability $O(3^b/Z)=o(1)$, by counting
odd representatives. For a Haar address the total tail
of the suprema of weights beyond $j$ tends almost surely
to zero as $j$ grows, by Section 1. This controls the
distance of each offset through $b$ to its truncation at
$j$, uniformly in $b\ge j$. After conditioning, the
exception probabilities cost at most a fixed factor.
Together with (4), this proves that for each fixed $r$,
the distance from $r$ to $K_v$ converges in law on the
ordinary sample to that distance at a conditional Haar
address. Indeed use depth $j$ first, then let $j$ grow.

The closed event of distance zero gives the upper bound
in (3). For the lower bound use the cylinder of a shortest
finite word, whose conditional proportion converges by the
fixed-trit calculation. If there is no word the lower
bound is zero. This proves (3). The conditional upper bound
$1/3$ from Section 1 outside the finite set of depths in
(2) now gives arbitrarily large ordinary lifts omitting
each such point, proving (2) in both ordinary versions.
