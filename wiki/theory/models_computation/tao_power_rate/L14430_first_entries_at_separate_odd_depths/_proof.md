---
name: theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_proof
desc: |
  Cut at the first minimum of tilted height over the whole future.
  A bound for inverse paths with a prescribed loss pays for the
  distance from a first entry to a later minimum.
tags: []
sources: []
created: 2026-12-23T03:04:30Z
updated: 2026-12-23T03:04:30Z
---

# theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_proof

***

For [[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_index|L14430]]
we first count possible minima using L14098. We then use the
restricted inverse sum of L13779 to bound the mass assigned to
each minimum. Only the last section uses the fixed-target
and product estimates. Write $\log=\log_2$.

## 1. Minima over the full future

Set $a=0.906311$. By
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098 Section 6]]
with the zero correction schedule, there are a positive integer
$K$ and $\xi<a$ such that
$$
             \#\{T^{Km}z:1\le z\le2^m\}\le2^{\xi m}
$$
for every sufficiently large integer $m$. Choose a rational
$0<\sigma<1$ with $\xi+K\sigma<a$. We use this strict margin
even at $p=a$.

For each positive start $x$ take the first minimum of
$2^{\sigma t}T^t x$ over all $t\ge0$, and call its site $z$.
The expression tends to infinity by positivity. An even site
would give a smaller value one step later, so $z$ is odd.
For the set $\mathcal H$ of all possible $z$ we have
$$
       T^h z\ge 2^{-\sigma h}z \quad(h\ge0),\qquad
       \sum_{z\in\mathcal H}z^{-a}<\infty .                        \tag{3}
$$
Indeed the first inequality follows by comparing with later
dates. For $2^{m-1}<z\le2^m$ in this set write $J$ for the
number of odd departures in $Km$ steps. Multiplying the step
ratios gives
$$
 0\le \frac{2^{Km}T^{Km}z}{3^J}-z
 \le z\left(\exp\left(\frac{Km\,2^{\sigma Km}}{3z}\right)-1\right)
 \ll_K m2^{\sigma Km}.
$$
The exponent inside the exponential tends uniformly to zero.
Fixing the image and $J$ confines $z$ to an interval of the
displayed length up to a constant. There are at most $Km+1$
counts. Thus the shell contributes
$O_K(m^2 2^{(\xi+K\sigma-a)m})$ to the sum in (3) for large $m$.

For the alternative proof of (1), fix
$H_2(1/\log 3)<a'<1$. We can obtain (3) with $a'$ in place
of $a$ without L14098. In $[2^m,2^{m+1})$ use only the first
$m$ steps. Since $T^i z\ge2^{m-i}$ for $i<m$, the binary
logarithm of the product of the odd corrections is at most
$\sum_{i<m}2^{i-m}/(3\ln 2)=O(1)$. The inequality in (3)
requires at least $((1-\sigma)m-O(1))/\log 3$ odd departures.
Choose $1/2<u<1/\log 3$ with $H_2(u)<a'$ and then $\sigma$
small enough that $(1-\sigma)/\log 3>u$. The parities run
once through the binary words of length $m$ on this interval.
Indeed two starts with the same parities have image difference
equal to their initial difference times an odd number divided
by $2^m$, so they coincide modulo $2^m$. At most $2^{mH_2(u)}$
words have at least $um$ ones, since each has probability at
least $2^{-mH_2(u)}$ under independent bits of bias $u$.
This gives the required summability.

## 2. An inverse path allowed to fall below the threshold

Read a path backwards from an odd target $y=x_0$ through odd
sites $x_i$ with $Sx_i=x_{i-1}$ for $1\le i\le j$. Write
$$
 h_i=\sum_{r=1}^i g(x_r),\qquad w_i=3^i2^{-h_i},\qquad
 Z_i=\frac13\sum_{r=1}^i w_r .
$$
Then $h_0=Z_0=0$, $w_0=1$ and $y=w_i x_i+Z_i$ by substitution.
For $A\ge1$ retain paths with
$$
                   x_i\ge 2^{\sigma h_i}y/A\quad(0\le i\le j).
$$
At each prescribed length $j$, uniformly in $y$ and $A$,
$$
                    \sum_{\rm retained} w_j
                       \ll_\sigma A(1+\log A)^2 .                 \tag{4}
$$

In fact $w_i\le A2^{-\sigma h_i}$, so $Z_i\ll_\sigma A$ since
$h_i\ge i$. Choose a sufficiently small rational $0<c<\sigma$
as in [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 proof (2)]].
Cut the inverse path where $w_i2^{c h_i}$ is largest, including
$i=0$ as a candidate. A tie between two distinct indices would
equate a positive power of three to a power of two after clearing
the denominator of $c$. The maximum is at least one, whence
$$
                    i\le h_i\le\frac{\log A}{\sigma-c}.
$$
At each fixed pair $(i,h_i)$ the cut site
$x_i=(y-Z_i)/w_i$ lies in an interval of length $O_\sigma(A/w_i)$.
This also bounds the number of integers there since $w_i\le A$.
Each integer determines the path forward to $y$, so the sum of
the prefix weights $w_i$ at that pair is $O_\sigma(A)$.

Starting again at $x_i$, every nonempty inverse prefix of the
remaining $j-i$ gaps has tilted multiplier strictly below one
with tilt $c$. The offset $Z'$ of that remainder, with indices
restarted, satisfies $Z'\equiv x_i\bmod 3^{j-i}$ because its
multiplier is $3^{j-i}$ divided by a power of two and its last
site is integral. Thus L13779 proof (2) bounds the sum of the
remaining multipliers by a constant depending only on $c$.
The empty remainder has multiplier one. Multiplying by the
prefix weight and summing the $O_\sigma((1+\log A)^2)$ pairs
proves (4), also at $j=0$.

On a whole path back from a minimum $z$ the condition holds
with $A=1$, since every earlier site has at least the minimum
tilted height. With $y=z$ we obtain
$$
 \frac1{x_j}=\frac{w_j}{z}
             \prod_{i=1}^j\left(1+\frac1{3x_i}\right)
          \ll_\sigma \frac{w_j}{z}.                               \tag{5}
$$
The natural logarithm of the product is at most
$\sum_{i\ge1}2^{-\sigma i}/(3z)$. We will use (5) on the whole
path even when (4) is applied to just part of it.

## 3. First entries on either side of the minimum

Fix an odd entrance depth $j$ and target $y\in Y$. Group the
starts counted at $(y,j)$ by their full-future minimum site $z$.

If the minimum is at or before entry, the first visit from $z$
to $Y$ specifies both $y$ and the number $d$ of returns from
$z$ to $y$. This includes $d=0$ when $z\in Y$. The earlier
path has prescribed length $j-d$ in odd returns, with no
contribution if $j<d$. By (4) at $A=1$ and (5) its reciprocal
mass is $O_\sigma(1/z)$. Each $z$ has at most one such label
$y$, independently of $j$.

If the minimum is later, let $\ell\ge1$ be the number of odd
returns from the entry to the minimum. For fixed $y,\ell$,
$$
 z=S^\ell y,\qquad s=H_\ell(y)\ge\ell,\qquad w=3^\ell2^{-s}.
$$
The first minimum was not yet attained at entry, so
$y>2^{\sigma s}z$. The inverse path of length $j$ from $y$
satisfies the condition of (4) with $A=y/(2^{\sigma s}z)>1$,
since $x_i\ge 2^{\sigma(s+h_i)}z$. Also $wy\le z$ gives
$wA\le2^{-\sigma s}$ and $A\le2^s$. The full multiplier to
$z$ is $w_j w$. By (5) and (4) the reciprocal mass for this
$y,\ell,j$ is at most
$$
 C_\sigma\frac{wA}{z}(1+\log A)^2
 \ll_\sigma \frac{(1+s)^2 2^{-\sigma s}}{z}
 \ll_\sigma \frac{2^{-\sigma\ell/2}}{z}.                           \tag{6}
$$

Both majorants are independent of $j$. For each $y$ bound the
supremum by the sum of its majorants. Raise to $a<1$, using
subadditivity for nonnegative sums, and sum over $y$. If all
iterates are injective on $Y$, each pair $(z,\ell)$ in (6)
has at most one label $y$. We get
$$
 \sum_{y\in Y} L_Y(y)^a
 \ll_\sigma \sum_{z\in\mathcal H}z^{-a}
       \left(1+\sum_{\ell\ge1}2^{-a\sigma\ell/2}\right)<\infty .
$$
The right side is independent of $Y$.

For finite $Y$ injectivity at depth $L$ implies it at every
smaller depth, since equal images remain equal. For $\ell>L$
there are at most $M$ labels, so the extra cost inside the
parentheses is $O_{a,\sigma}(M2^{-a\sigma L/2})$. Take
$C_p\ge 2/(a\sigma)$ to bound this uniformly. Finally for
$p\ge a$ use
$\sum_y L_Y(y)^p\le(\sum_y L_Y(y)^a)^{p/a}$.
The alternative argument works identically with
$H_2(1/\log 3)<a'<\min(p,1)$ throughout.

## 4. Loss through other last edges on an escape

For an odd site $u$, a list of $j$ backward gaps determines at
most one path ending at $u$. Hence
$R_j(u)\le 3^j(\sum_{g\ge1}2^{-g})^j=3^j$. Every unit $u$
admits a unit predecessor. Choose $g\ge1$ with
$2^g u\equiv4\bmod 9$, possible since two generates the units
modulo nine. Then $(2^g u-1)/3$ is a positive odd unit mapping
to $u$. Thus $R_j(u)>0$ on the units for all $j$, and $Su$ is
a unit for every positive odd $u$. This makes the ratios on the
card well-defined.

For the escaping unit $v$, all paths to $v$ are first visits.
Otherwise $v$ would be periodic. The sum of $1/x$ over
$S^j x=v$ tends by
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169 on the whole line]]
to $\tfrac12\ln(4/3)$ times the visitor density, positive by
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
For any such path the odd departures are distinct and exceed
one. Its slope divided by $v$ is
$$
      \frac{3^j 2^{-H_j(x)}}v
       =\frac1x\prod_{h<j}\left(1+\frac1{3S^h x}\right)^{-1}.
$$
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
the product of the uninverted factors is below $29/20$.
Hence $\inf_{j\ge0}R_j(v)>0$, using positivity at the finitely
many small depths.

Take $Y=\{y_i:i\ge0\}$. Its sites are distinct and every iterate
is injective on it. At depth $k+1$ into $y_{i+1}$ the share
through $y_i$ equals $b_k(y_i)$ by factoring out the last slope.
A path through any other last parent must first enter $Y$ at
$y_{i+1}$, since a prior visit would force the path to follow
the ray and use $y_i$. Its slope divided by $y_{i+1}$ is at
most its source reciprocal. Thus the other slopes sum to at
most $y_{i+1}L_Y(y_{i+1})$.

For $k\ge i$ extend every history of depth $k-i$ into $v$ by
the $i+1$ returns along the ray. The same product estimate
on this last segment yields
$$
 \frac{R_{k+1}(y_{i+1})}{y_{i+1}}
 \ge\frac{R_{k-i}(v)}{v}
       \prod_{r=0}^{i}\left(1+\frac1{3y_r}\right)^{-1}
 \ge \frac{20}{29v}\inf_{j\ge0}R_j(v)>0 .
$$
Consequently $\sup_{k\ge i}(1-b_k(y_i))\ll_v L_Y(y_{i+1})$.
Apply (1) to conclude (2).
