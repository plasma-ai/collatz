---
name: theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_proof
desc: |
  Resolve the strict arrivals into translates of one random
  walk. Its expected occupation changes little under fixed
  translations when the supremum is large. Count each minimum
  once per target still reachable by its deadline.
tags: []
sources: []
created: 2026-12-24T02:10:00Z
updated: 2026-12-24T02:10:00Z
---

# theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_proof

***

For [[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_index|L14519]]
we use the two count estimates for strict arrivals in L14003
and L14423. The walk comparison at five only needs a count
of possible cuts by parity words. Use binary logarithms.

## 1. Strict arrivals and the walk

Take $0<\sigma\le1/128$. For odd $z$ let $K_z(i,f)$ sum
$z/x$ over positive odd $x$ reaching $z$ after $i$ odd and $f$
even departures with
$$
                T^r x>2^{\sigma(i+f-r)}z\quad(0\le r<i+f).
$$
Include the empty path. Write $P$ for the law of $(1,g-1)$
on $Q$. With convolution on $Q$ put
$$
                 E_z=K_z-P*K_z,\qquad
                 G=\sum_{n\ge0}P^{*n}.
$$
Here $P^{*0}$ is a unit atom at the origin. Uniformly in $z$,
$$
                        \sum_{a\in Q}|E_z(a)|\ll_\sigma 1.          \tag{5}
$$
Indeed [[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, §1]]
uses duration $h$ in place of $f$. Its difference at $(i,h)$
is exactly $E_z(i,h-i)$, since adjoining a gap of length $g$
adds one odd and $g-1$ even departures. Use the absolute
tail at zero in
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, (6)]],
which includes periodic terminals at the same tilt. There
are no initial halvings to adjoin here.

Since each step increases the first coordinate by one,
$K_z=E_z*G$ coefficient by coefficient. In particular every
column $\sum_f K_z(i,f)$ is bounded by (5) since
$\sum_f G(j,f)=1$ for $j\ge0$. More generally for $M(A)<\infty$,
$$
 \sum_{a\in Q}K_z(a)\mathbf1_A(u+a)
       =\sum_{a\in Q}E_z(a)U_A(u+a)\ll_\sigma M(A).              \tag{6}
$$
The series after expansion converges absolutely by (5).
All shifts here are nonnegative in both coordinates.

## 2. Counting sites of minima through entry

For a target set $Y$ let $Z$ be the positive odd sites $z$
for which some $l\ge0$ satisfies
$$
 T^l z\in Y,\qquad T^i z\ge 2^{-\sigma i}z\quad(0\le i\le l).       \tag{7}
$$
For $s=0.906311$ choose the tilt as in
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, (4)]].
Under the fiber bound on $Y$ this gives
$$
                 \#(Z\cap[2^k,2^{k+1}))\ll_B 2^{s'k}
                          \qquad(k\ge0)                          \tag{8}
$$
for some $s'<s$. To recall the margin, with $m=k+1$ the zero schedule in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
gives $O(2^{\xi m})$ images at $Km$ for fixed $K$ and $\xi<s$.
Choose $\xi+K\sigma<s'<s$. At $t=\min(l,Km)$ there are at most
$2^{\xi m+o(m)}$ possible images for fixed $t$, since for
$t<Km$ one can have at most $B(Km-t)$ targets per later image.
For $J$ odd departures in the first $t$ steps, the step product gives
$$
 0\le 2^t3^{-J}T^t z-z
 \le z\left(\exp\left(\frac{Km2^{K\sigma m}}{3z}\right)-1\right)
 \ll_K m2^{K\sigma m}.
$$
Indeed $T^i z\ge 2^{-K\sigma m}z$ through date $t$ and the
exponent tends uniformly to zero since $K\sigma<1$. For each
image and pair $(t,J)$ this bounds $z$ to an interval of
length $O_K(m2^{K\sigma m})$. There are $O_K(m^2)$ pairs,
which proves (8).

For a singleton $Y$ there is an alternative without the
image estimate. Write $\theta=\log 3$ and fix
$H_2(1/\theta)<s<1$. Choose the tilt so small that
$b=(1-\sigma)/\theta>1/2$ and $H_2(b)<s$. For
$r=\min(k,l)$ the first $r$ steps have
$J_r\ge br-O(1)$ odd departures. Indeed $T^i z\ge2^{k-i}$ for
$i<r$, so the base two logarithm of the product of the odd
corrections $1+1/(3T^i z)$ is bounded by an absolute constant.
Now use (7). Under independent bits of bias $b$, each such
parity word has probability at least a constant times
$2^{-rH_2(b)}$. If $l\ge k$ each word of length $k$ occurs
at most once in the octave. Two starts sharing the word would
differ by a multiple of $2^k$ since their image difference is
their initial difference times $3^{J_k}2^{-k}$. For $l<k$
each word of length $l$ determines at most one start for the
given target by the same identity. Summing over $r\le k$ gives
(8) with $s'=H_2(b)$. In either version, summing the octaves gives
$$
                    \sum_{z\in Z}z^{-s}\ll1.                      \tag{9}
$$
The constant depends on $B$ in the first argument and on $s$
in the second.

## 3. Separate first visits

On the path from $x$ through its first visit to $y$ take the
earliest minimum of $2^{\sigma i}T^i x$ on $0\le i\le t$.
Write $z$ for its site. It is odd since the terminal is odd
and a halving at any earlier even site decreases tilted height.
The prefix is strict, and the suffix satisfies (7) and reaches
$y$ for the first time from $z$. Thus $z\in Z$ and the suffix
depends only on $(z,y)$. Its count pair $a_{z,y}$ is fixed.
Every site strictly before the cut exceeds $z$. Hence the exact
minimum $w$ on this record is determined by $(z,y)$ and $w\le z$.

If the record qualifies, $z$ itself reaches $y$ by $h_y$.
In particular there are at most $R$ eligible $y$ for each $z$.
No condition is imposed on visits to other targets en route.
For an upper bound discard any restrictions on the strict prefix
except that its pair plus $a_{z,y}$ lies in $A$. By (6) the
cost per $(z,y)$ is $O_\sigma(L/z)$ whenever $M(A)\le L$.
Discarding the restrictions need not preserve first arrival.

For each $(y,w)$ sum these bounds before taking the supremum
in $A$. Use $(\sum b_i)^p\le\sum b_i^p$ for nonnegative terms.
A cut $z$ occurs in at most $R$ pairs $(y,w)$, and
$w^{p-s}z^{-p}\le z^{-s}$ because $p\ge s$. Thus (9) proves
the weighted bound in (3), including its factor $L^p$ for
the enlarged supremum. Restricting to $w\ge D$ gives the tail.

For a singleton every $w$ on a qualifying path is odd by the
same halving argument and itself reaches $y$ by the deadline.
Thus $w\ge m$. On a first visit the odd departures are distinct,
since a repetition would give an earlier visit by determinism.
They all exceed one, since the next odd site after one is one.
Multiplying the steps and using
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889 on these departures]]
gives
$$
 \frac{20}{29x}\le
 \frac{3^q}{2^{q+e}y}
   =\frac1x\prod_{\substack{0\le i<t\\T^i x\ {\rm odd}}}
             \left(1+\frac1{3T^i x}\right)^{-1}
   \le\frac1x .
$$
Use $x=m$ for the lower bound in (4). For the upper bound take
one column $q=j$, use (3) at $p=1$, $D=m$, $R=1$, or apply
the singleton version of (9). For a family the column supremum
at $y$ is at most $\sum_{w\ge m(y,h_y)}P_{y,w}$. Subadditivity
gives the stated tail over the targets. Finally (4) bounds
$m$ uniformly exactly when the column suprema stay uniformly
positive. Bounded $m$ is equivalent to coverage by a finite
list of starts.

## 4. The converse at five

First, for every fixed $a=(i,f)\in Q$ we have
$$
          \sup_{u\in Q}|U_A(u+a)-U_A(u)|=o(M(A))
                     \quad(M(A)<\infty,\ M(A)\to\infty).         \tag{10}
$$
Run the two walks for $n-i$ and $n$ steps respectively, with
$n>i$, so their first coordinates agree. Write $S_j$ for the
sum of $j$ independent copies of $g-1$. The distance in total
variation of $f+S_{n-i}$ and $S_n$ tends to zero. Indeed for
$j\ge1$ the mass function
$$
          \Pr(S_j=r)=2^{-j-r}\binom{j+r-1}{r},\qquad r\ge0,
$$
is unimodal by consecutive ratios, with maximum $O(j^{-1/2})$
by the central binomial bound. Its total variation distance to
its translate by one equals that maximum by telescoping.
Condition on the last $i$ increments in $S_n$ and translate
by the difference from $f$ to get a bound $O((f+i)/\sqrt{n-i})$.
The two early occupation sums cost at most $2n$ in absolute
difference. The remaining expectations test the two laws against
$U_A$, bounded by $M(A)$. First let $M(A)$ grow at fixed $n$,
then let $n$ grow. This proves (10).

Use the singleton count of §2 at $y=5$. Since five reaches
one without returning to five, every arrival there is first.
Consequently each strict prefix ending at $z\in Z$ can be
followed by the unique suffix in (7), yielding exactly the
cut of §3. Put $a_z=a_{z,5}$ and define the signed array
$$
                 E=\sum_{z\in Z}\frac1z\,\delta_{a_z}*E_z .
$$
It has finite absolute sum by (5) and (9). By (6),
$$
                 F_5(A,u)=\sum_{a\in Q}E(a)U_A(u+a)               \tag{11}
$$
for $M(A)<\infty$. For the column $A=\{j\}\times\mathbb Z_{\ge0}$
and $u=0$ the right side sums $E(i,f)$ over $i\le j$.
Letting $j\to\infty$ and using
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169 on the whole line]]
therefore identifies $\sum E=\tfrac12\ln(4/3)d(5)>0$,
with positivity by
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
No initial halvings are included in (11).

Apply (10) to any finite part of (11) and bound the rest by
$M(A)$ times the absolute tail. Uniformly in $u$,
$$
            F_5(A,u)=\tfrac12\ln(4/3)d(5)\,U_A(u)+o(M(A)).
$$
Taking suprema gives (2). For bounded $M(A)$ use (11) above
and the start $x=5$ below, choosing $u\in A$ when $A$ is
nonempty. This gives (1) for finite $M(A)$. For infinite
$M(A)$ cut $A$ to increasing finite squares. The occupation
suprema tend to infinity by monotone convergence at each
starting pair and then the supremum. Apply (1) on the squares.
