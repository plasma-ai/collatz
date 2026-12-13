---
name: theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets/_proof
desc: |
  Marking overlaps among three predecessors per target
  gives a disjoint count of first visits.
  At each possible future minimum the upper cutoff for
  measuring its frequency can be chosen separately.
tags: []
sources: []
created: 2026-12-12T23:44:08Z
updated: 2026-12-12T23:51:03Z
---

# theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets/_proof

[[theory/models_computation/tao_power_rate/L13812_first_visits_to_several_targets/_index|..]]

***

## 1. Which visits can overlap

Write $D=2^{H+11}$. Call a positive odd integer prime to
three a unit. For now $Z$ is any nonempty finite set of
units. For each $y\in Z$ choose three integers
$$
       u=\frac{2^a y-1}{3},\qquad
       3\le a\le12,\qquad 2^a y\bmod9\in\{4,7\}.
$$
Indeed in six consecutive positions there are exactly two
allowed exponents since two generates the units modulo nine.
They have the same parity. Thus among the next four positions
at least one is allowed, since the two omitted positions have
opposite parity. Each chosen $u$ is a unit and $Su=y$ with
gap $a$. In particular all the chosen predecessors are
distinct. Give each one weight $1/y$.

Starting at each $z\in Z$ look at its first strictly later
visit to $Z$ under $S$, if there is one. Mark the immediate
predecessor of that visit if chosen. A trajectory reaching
an unmarked predecessor cannot have visited $Z$ at or before
this arrival. Otherwise the last such visit would mark that
predecessor. So the next return is the first visit to $Z$.
In particular the sets of visitors to distinct unmarked
predecessors are disjoint.

Let $W$ be the total unmarked weight. Each chosen predecessor
satisfies
$$
                       2^{a-2} y\le u<2^{11} y .
$$
Under the bounds on $X,e$ in the statement, apply
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
to every unmarked $u$, using the same class modulo $3^e$.
The last odd return from $u$ takes $a+1$ ordinary steps. It
fits both budgets since
$$
          \frac{\ln(u/y)}{\ln(4/3)}
               \ge (a-2)\frac{\ln2}{\ln(4/3)}>2(a-2),
                   \qquad 6(a-2)\ge a+1 .
$$
Summing the counts gives at least $XW/(D3^e)$ starts.

Under (1), the mark made from $z$ costs at most $2/z$.
The total initial weight was $3\sum_{y\in Z}1/y$, so
$W\ge\sum_{y\in Z}1/y$. This proves (2).

For any finite set of units $Z\subset E$ the disjoint count at $e=0$
gives $W\le Dr$ on letting $X\to\infty$, since every
counted start belongs to $E$. Here $r$ exists by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].

## 2. Different choices at different minima

The function $m$ is nondecreasing along each orbit. All units
$y\in E$ with $y<2m(y)$ satisfy (1) together, since an earlier
$z$ in this set has $z<2m(z)\le2m(y)\le2y$. Exhaust by finite
sets. The sum of $1/y$ on these units is at most $Dr$.

Let $\mathcal M=\{d\in E:m(d)=d\}$. Its elements are odd.
For $d>1$ in this set the next odd return $y$ has gap one,
since two or more halvings would give a smaller site. Thus
$d\le y<2d\le2m(y)$, and the images are distinct units.
If $1\in E$, the unit bound applied to $\{1\}$ gives
$1\le Dr$. Charging $2/y$ per image and including one
separately if present gives
$$
                       \sum_{d\in\mathcal M}1/d\le3Dr .         \tag{5}
$$

For each of finitely many $d$ choose any $Y_d>0$. Let $Z$
consist of all units $y\in E$ with $m(y)=d$ and
$Y_d<y\le2Y_d$ at those labels. We can omit the empty case.
A mark between two sites with the same minimum costs at
most $2/z$ against its source $z$. For a change from $d$
to a larger minimum, the path from $z$ to its next visit
to $Z$ must pass through $d$ strictly before that visit.
There is at most one distinct predecessor so marked for
each $d$. It is the predecessor of the first strictly later
visit to $Z$ from $d$. Its weight is at most $1/d$.
Consequently
$$
        W\ge\sum_{y\in Z}1/y-\sum_{d\in\mathcal M}1/d .
$$
By (5) and $W\le Dr$, the first sum is at most $4Dr$.

Write
$$
    B_d=\sup_{Y>0}\sum_{\substack{x\in E,\ m(x)=d\\Y<x\le2Y}}1/x
$$
and use $B_d^*$ for the same supremum restricted to units.
Since the intervals above were chosen independently,
$\sum_d B_d^*\le4Dr$.

For odd $x>m(x)$, its next odd return $y$ has $m(y)=m(x)$.
At a fixed gap $a$ the map is injective and the images of
any such interval lie in an interval of ratio two. Indeed
$y=(3x+1)2^{-a}$. We have $1/x\le4\cdot2^{-a}/y$.
Sum over $a\ge1$ and use (5) for $x=m(x)$. Thus for odd
inputs the sum of the suprema is at most
$4\cdot4Dr+3Dr=19Dr$. Initial powers of two cost a factor
of two since $m(2^i x)=m(x)$. We obtain
$$
                            \sum_d B_d\le38Dr .                  \tag{6}
$$
The intervals $(X/2^{i+1},X/2^i]$, $i\ge0$, give
$F_d(X)\le2B_d$. As $76D\le2^{H+18}$, this proves (3).

## 3. The limits

Let $P(x)$ be the state at the first minimum of
$2^{j/128}T^j x$ over $j\ge0$. Each earlier site is
strictly larger than $P(x)$, so $m(P(x))=m(x)$.
Also $P(x)\in E$ exactly when $x\in E$. By L13778
the law of $P(x)$ on uniform inputs through $X$ converges
in total variation. Restricting to $E$ and taking $m$
therefore gives the limits $p_d$, with total mass $r$.
Now use (3) for dominated convergence to prove (4).
For the moving intervals use partial summation at each
fixed $d$ to get the limit $p_d\ln2$ and use (6) to
sum over all $d$.
