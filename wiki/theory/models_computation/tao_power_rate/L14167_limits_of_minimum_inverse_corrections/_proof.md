---
name: theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections/_proof
desc: |
  Along an escaping orbit the sets of unit visitors increase
  to all units in the component. For nonescaping targets
  exclude the finite forward images of small nonescaping starts.
tags: []
sources: []
created: 2026-12-22T05:55:06Z
updated: 2026-12-22T05:55:06Z
---

# theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections/_proof

***

For [[theory/models_computation/tao_power_rate/L14167_limits_of_minimum_inverse_corrections/_index|L14167]]
we use the unit support identity and attainment at each
depth. We derive the part of `endpoint_moving` needed for
`endpoint_test` in `paper/parts/p04_backward_tree/profile_endpoints.tex`
by taking infima along one escaping orbit at a time.

## First visits and fixed targets

For $y\in U$ the weak limit on the card exists by
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
The support identity for odd targets, `arrival_support`(a)
in `paper/parts/p04_backward_tree/arrival_profiles.tex`, gives
$$
 \operatorname{supp}\mu_y
   =\overline{\{D_x^{(y)}:x\in U\cap P(y)\}},\qquad
 m(y)=\inf_{x\in U\cap P(y)}D_x^{(y)}.                         \tag{1}
$$
Thus the infimum uses just the units although the measure
counts all positive visitors. For a unit first reaching $y$
in $d$ odd returns, the $d$ odd departures are precisely the
ones counted before the first shortcut hit. Multiplying
$3u+1=2^{g(u)}Su$ with $g(u)=\nu_2(3u+1)$ gives
$D_x^{(y)}=Q_d(x)^{-1}$, also for $d=0$.

Put $f(u)=1+1/(3u)$. Every unit $v$ has a unit predecessor.
The first six positive powers of two are $2,4,8,7,5,1$
modulo nine, so choose $g\ge1$ with $2^gv\equiv4\bmod9$.
Then $u=(2^gv-1)/3$ is a positive odd unit and $Su=v$. By
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]],
`rank_ordering` in `paper/parts/p04_backward_tree/inverse_duration.tex`,
some unit attains $M_n^*(y)$ at every depth. Prepending a
predecessor multiplies its product by $f(u)>1$. Hence
$a_{n+1}(y)<a_n(y)$.

If $y$ is nonperiodic, a second hit would force a period.
Thus (1) gives $m(y)=\inf_{n\ge0}a_n(y)$, proving the limit.
If $y$ is periodic, every odd site of its cycle is a unit
since $S$ maps every odd integer into $U$. Follow the cycle
backwards for $n$ odd returns. With $c>1$ the smallest value
of $f$ on its odd sites, $M_n^*(y)\ge c^n$. This gives
limit zero, including at one where $a_n(1)=(3/4)^n$ since
$f\le4/3$ and $S1=1$.

## Two uniform bounds

After $t$ shortcuts with $j$ odd departures from a start $x$,
the image is $3^j2^{-t}x+Y$ with $0\le Y\le(3/2)^j-1$.
Indeed an even step halves $Y$ and an odd step sends it to
$(3Y+1)/2$, starting from zero. At the end of $n$ returns
the linear term is $y/Q_n(x)$. This proves `endpoint_offset`
for the winner,
$$
             0\le1-a_n(y)\le\frac{(3/2)^n-1}{y}.              \tag{2}
$$
In particular $a_n(y)\to1$ as $y\to\infty$ at each fixed $n$.

The distinct-site estimate `lemma_reciprocal_bound_distinct_sites`
in `paper/parts/front_matter/conventions_and_engines.tex` gives
absolute $K,\beta>0$ such that on any segment of distinct
shortcut sites $v_i$ and for any $R\ge1$,
$$
                    \sum_{i:v_i>R}1/v_i\le K R^{-\beta}.       \tag{3}
$$
To see the uniformity, count sites in $[2^l,2^{l+1})$ for
integer $l\ge1$. Set aside at most $l$ final sites. For the
others with $j\le3l/5$ odd departures in the next $l$ steps,
the images are distinct and below $3\cdot3^{3l/5}$ by the
affine bound above. Equal parity words of length $l$ force
the starts to agree modulo $2^l$ by the same affine formula,
since the offset depends only on the word. Hence at most one
start per word occurs in this interval. For $j>3l/5$ weight
each word by $(3/2)^{j-3l/5}>1$. The sum over all words is
$((5/2)(2/3)^{3/5})^l$. The two exponential bases have fifth
powers $27$ and $3125/108$, both less than $2^5$. The count
is therefore $O(q^l)$ for some $1<q<2$. Summing against
$2^{-l}$ from $\max(1,\lfloor\log_2 R\rfloor)$ gives (3).

Since $\ln f(v)\le1/(3v)$, the product over odd departures
above $R$ on such a segment is at most $\exp(KR^{-\beta}/3)$.
Including the possible site one separately gives a common
positive lower bound on reciprocal products. This applies to
all first hits, since any repetition would give an earlier hit.
It also applies to infinite escaping paths by truncation.
In particular (1) bounds all $m(y)$ away from zero, so both
extremes on the card are finite at every depth.

## Escaping targets

In an escaping component $C$ write $D_\infty(x)=\lim_k Q_k(x)^{-1}$
for $x\in C\cap U$. The reciprocal products decrease and
have the common lower bound just proved. Each component contains
a unit by taking one return from an odd site. The first factor $f(x)>1$
therefore gives $0<b_C<1$. For $y\in C\cap U$ and every unit
visitor $x$ we have $D_\infty(x)=D_x^{(y)}D_\infty(y)$.
Taking the infimum in (1) yields
$$
 b_C\le D_\infty(y)m(y)
       =\inf_{x\in U\cap P(y)}D_\infty(x),\qquad
 \frac{a_n(y)}{m(y)}\le\frac1{b_C}.                            \tag{4}
$$

Choose $z\in C\cap U$ and put $y_i=S^iz$. The sets
$U\cap P(y_i)$ increase to $C\cap U$, since any meeting
can be continued to an odd site. Thus the infima in (4)
decrease to $b_C$. Also $D_\infty(y_i)=D_\infty(z)Q_i(z)\to1$,
so $m(y_i)\to b_C$. The distinct integers $y_i$ tend to
infinity. With $n$ fixed, (2) gives $a_n(y_i)\to1$.
Consequently the supremum of the ratio on $C\cap U$ is
$1/b_C$ at every depth.

## Nonescaping targets and the extremes

The nonescaping starts at most $R$ have only finitely many
forward images in total. For any nonescaping $y$ outside
that finite set, every site through the first visit to $y$
exceeds $R$, since a site at most $R$ would itself be a
nonescaping visitor. By (1) and (3), $m(y)\ge\exp(-KR^{-\beta}/3)$.
Thus $m(y)\to1$ through nonescaping targets as $y\to\infty$,
including targets on cycles. Since $a_n(y)\le1$, for each
$\epsilon>0$ the ratio is at most $1+\epsilon$ outside a
finite set of these targets, uniformly in $n$. On that finite
set the fixed-target limits give the same upper bound for
all sufficiently large $n$.

There are arbitrarily large nonescaping units above one.
Take $y=(4^k-1)/3$ with $k\ge2$ and $3\nmid k$. These are
units since $4$ has order three modulo nine, and $Sy=1$.
At every fixed $n$ their ratios tend to one by (2) and the
nonescaping estimate. Together with (4) and the limits along
escaping orbits, this gives the stated limit of the supremum,
also when there is no escape.

If there is no other cycle, every unit above one is nonperiodic,
so $a_n(y)\ge m(y)$ there. The same predecessors of one give
infimum one at each depth. Otherwise an odd site of another
cycle is a unit above one. Its ratio tends to zero, forcing
the infimum to tend to zero as well.
