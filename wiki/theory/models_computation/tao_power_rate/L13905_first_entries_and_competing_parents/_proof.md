---
name: theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof
desc: |
  Cut the path at two minima. Bound the mass for a given
  duration by a short interval in the logarithm of the starting
  value. Sum the contributions of smaller branches at mergers.
tags: []
sources: []
created: 2026-12-16T05:21:10Z
updated: 2026-12-16T05:21:10Z
---

# theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|the statement]].
We first give one estimate shared by the first entry and
parent bounds. It applies even when the starting class is
prescribed. The proof only needs an upper estimate at an
integer duration.

## Strict arrivals at a fixed duration

Let $T$ halve positive even integers and send odd $x$ to
$(3x+1)/2$. On positive odd integers let $S$ be the next
odd iterate of $T$, and $H_j(x)$ the number of steps of $T$
in $j$ returns under $S$, with $H_0(x)=0$. Put $\sigma=1/128$
and $\theta=\log_2 3$. For positive odd $u$ let $\mathcal A_{u,j}$
consist of the odd $x$ with $S^jx=u$ and
$$
         2^{\sigma i}T^ix>2^{\sigma H_j(x)}u
                   \qquad(0\le i<H_j(x)).
$$
For all integers $j,h\ge0$ we have
$$
        \sum_{\substack{x\in\mathcal A_{u,j}\\H_j(x)=h}}
                    \frac ux\ll (1+j)^{-1/2}.
$$
For each $\delta>0$ there is $\eta=\eta(\delta)>0$ such that
for integers $b\ge1$, $0\le d,e\le\eta b$, $A=2^{d+1}3^e$
and any odd $a$,
$$
 \sqrt b\sum_{\substack{x\in\mathcal A_{u,j},\ H_j(x)=h\\
                         2^b\le x<2^{b+1},\ x\equiv a\bmod A}}
                  \frac Ax\ll_\delta u^{-1+\delta}.
$$
Both bounds are uniform in the target and both clocks.

**Position.** Write $K_j$ for the measure giving mass $u/x$
at $\log_2(x/u)$ for each $x\in\mathcal A_{u,j}$. On this set,
$$
 \log_2(x/u)=H_j(x)-\theta j-
        \sum_{i=0}^{j-1}\log_2(1+1/(3S^ix)).
$$
Since $S^ix>2^{\sigma(j-i)}u$ for $i<j$, the sum lies in
$[0,C]$ with $C=1/(3\ln(2)(2^\sigma-1))$. Hence $H_j(x)=h$
puts the position in $[h-\theta j-C,h-\theta j]$.

Let $K_j^a$ restrict $K_j$ to $x\equiv a\bmod A$ and multiply
its masses by $2^d3^e$. Let $\ell$ count the odd inputs in
the first $d+1$ steps fixed by $a\bmod 2^{d+1}$. Let $G$ have
probabilities $2^{-g}$ at integers $g\ge1$. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (7)]],
for an absolute $0<\epsilon_0\le1$, $n\ge1$ and
$\ell+e\le\epsilon_0 n$,
$$
              K_{n+\ell}^a
       = K_n*\mathcal L(d+G-\theta\ell)+O(n^{-7})
$$
against tests bounded by one with Lipschitz constant at most
one. Here $\mathcal L$ denotes law. All constants are absolute.

**Unrestricted rows.** The position formula gives
$u/x\le 2^C3^j2^{-H_j(x)}$. Each list of $j$ positive return
times determines at most one start, since a return of length
$g$ to $y$ inverts to $(2^g y-1)/3$. Summing over the lists
gives $K_j(\mathbb R)\le 2^C3^j$. For $d=e=0$ the comparison
has $\ell=1$ and convolution law $\lambda=\mathcal L(G-\theta)$.
Testing by one and summing the errors from the first admissible
depth gives $K_j(\mathbb R)\ll1$ uniformly. For large $j$,
take $s=\lfloor j/2\rfloor$. Averaging translates preserves
both test bounds, so iteration gives
$$
           K_j=K_s*\lambda^{*(j-s)}+O(j^{-6})
$$
on the same tests. The sum of $m=j-s$ independent copies of
$G$ has mass $\binom{v-1}{m-1}2^{-v}\ll m^{-1/2}$ at $v\ge m$
by the central binomial bound. For any interval $I$ of length
$C$ use the test $\max(0,1-\operatorname{dist}(\cdot,I))$.
Its support meets only $O(1)$ atoms of each translate of
$\lambda^{*m}$. Thus $K_j(I)\ll (1+j)^{-1/2}$, proving the
unrestricted duration bound.

**Prescribed digits.** Apply the comparison once with
$n=j-\ell\ge1$ and $\ell+e\le\epsilon_0 n$. The same test,
averaged over the shift, costs $O(n^{-1/2})$ by the interval
bound for $K_n$, covering length $C+2$ by boundedly many
intervals of length $C$. Hence
$$
       \sum_{\substack{x\in\mathcal A_{u,j},\ H_j(x)=h\\
                        x\equiv a\bmod A}}
               \frac Ax\ll\frac1{u\sqrt n}.
$$
The factor converting $K_j^a$ to these weights is $2/u$.

Take $\eta=\min(\epsilon_0/800,\delta/(4\log_2 6))$.
If $j\ge b/100$ and $b\ge400/\epsilon_0$, then
$\ell+e\le1+2\eta b\le\epsilon_0 b/200$ and $n\ge b/200$.
Restricting the last bound to the octave gives the result.

For $u>2^{b/2}$, the total unrestricted mass gives an upper
bound $O(\sqrt b\,A/u)$, sufficient since
$A\le2\cdot6^{\eta b}$ and $\sqrt b\,A\ll_\delta u^\delta$.
The same total mass suffices for bounded $b$. In the remaining
case $j<b/100$ and $u\le2^{b/2}$, the octave forces $h\ge b/2$
since $T^h x\ge2^{-h}x$. Summing the product bound over
lists of return times and using $\mathbb E(4/3)^G=2$ gives
$$
      \sum_{\substack{x\in\mathcal A_{u,j}\\H_j(x)=h}}\frac ux
         \le 2^C 3^j\Pr(G_1+\cdots+G_j=h)
         \le 2^C 6^j(3/4)^h
$$
for independent copies $G_i$ of $G$. After multiplication
by $\sqrt b\,A/u$ this is $O(1/u)$ since
$6^{1/100+\eta}(3/4)^{1/2}<1$.

## Two sparse sets

For $0<s\le\sigma$ write $p_s(x)$ for the first time
minimizing $2^{si}T^ix$ over $i\ge0$, and $P_s(x)$ for
the site there. Positivity ensures existence. The site is
odd since an even departure decreases the tilted value.
A site $z=P_s(x)$ has $p_s(z)=0$. Call such a site a head
at tilt $s$.

Fix $0.90679804<q<p$. Then for some $0<\tau<\sigma$,
$$
             \sum_{y\in Y}y^{-q}
                +\sum_{z:P_\tau(z)=z}z^{-q}\ll_q1.             \tag{5}
$$
Here we use the finite-place rational Subspace Theorem
and the integer vector checks through
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886, (E) and (D)]].
In both applications take zero corrections. Fix
$0.90679804<q'<q$. By (E) there is a fixed $K$ such that
the number of distinct images of $[1,2^m]\cap\mathbb Z$
at time $Km$ is at most $2^{q'm}$ for large $m$. Indeed
choose a pair in the infimum with limiting upper exponent
strictly below $q'$. This bounds the count from $Y$ by
injectivity of that iterate. For heads use (D) with descent
power $v<1$ close enough to one and error small enough to
give exponent below $q'$. Write $A_0$ for its time constant.
Choose $\tau(A_0+1)<1-v$. Then a head $z\ge2$ satisfies
$T^i z\ge 2^{-\tau i}z\ge z^v$ through
$\lceil A_0\log z\rceil$. Sum the two counts on dyadic
intervals to get (5).

## An estimate for the sites where the path is cut

We use the following two families of positive odd $u$.

* For first entries, $u$ first reaches $Y$ at $y$ in
  $s>0$ steps, and $2^{\sigma i}T^iu\ge u$ at all odd
  sites before that visit, including time zero. Give $u$
  the label $y$.
* For parents take every $\sigma$ head $u$, and give it
  the label $P_\tau(u)$. The same inequality holds forever.

For either family and some sufficiently small $\delta>0$,
$$
       \sum_{\text{labels }v}
          \left(\sum_{u\text{ labeled }v}u^{-1+\delta}\right)^p
                 \ll_p 1.                                      \tag{6}
$$
Group $u$ by $z=P_\tau(u)$, $H=p_\tau(u)$ and the number
$r$ of odd departures to that minimum. When $H=0$ there is
only $u=z$. Otherwise, with $W=3^r2^{-H}$,
$$
  2^{\tau H}z<u\le2^H z,\qquad W<2^{-\tau H},\qquad
  1/u\ll_\tau W/z,\qquad 0\le z-Wu\ll_\tau1.
$$
Indeed, at each odd departure $i<H$ the site exceeds
$2^{\tau(H-i)}z$. Sum the logarithmic corrections as in
the position estimate to bound $z/(Wu)$. For the last
inequality the affine correction is one third of the
sum of suffix multipliers from odd departures. Each such
multiplier is at most $z/T^iu<2^{-\tau(H-i)}$. Thus the
possible $u$ lie in an interval of length $O_\tau(1/W)$.

At fixed $z,H,r$ there are at most $H+1$ labels. In the
first family, if $s\ge H$ the first visit from $z$ fixes
the label. For $s<H$ each $s$ allows at most one $y$ by
injectivity of $T^{H-s}$ on $Y$. The second family has
only label $z$.

Put $L=\lfloor\tau H/2\rfloor$. In the first family with
$s<L$ there are fewer than $2^L$ parity words per label,
each determining at most one $u$ by inversion from $y$.
Their reciprocal sum per label is $O(2^{-\tau H/2}/z)$.
In the remaining cases put $R=\lfloor L/4\rfloor$.
If there is an odd site at some time in $[R,L)$, the first
such site and the preceding halvings give
$T^R u\ge2^{-\sigma R}u$. Since $u\ge2^L$, the total log
correction through $R$ is bounded by summing
$2^{i-L}/(3\ln 2)$ over $i<R$. Hence at least
$((1-\sigma)R-O(1))/\theta$ departures are odd, more than
$3R/5$ for large $R$. Otherwise the bits in $[R,L)$ are
all even. In either case the binomial bound gives
$O(2^{(1-c_0)L})$ possible length $L$ words for an absolute
$c_0>0$. The length $L$ parity word runs bijectively over
all words on each complete period modulo $2^L$, since
changing bit $i$ preserves earlier parities and flips the
parity at $i$. As $1/W\ge2^L$, the interval bound gives
$O_\tau(2^{-c_0 L}/W)$ starts. Their reciprocal sum is
$O_\tau(2^{-c_0 L}/z)$.

In both cases absorb $u^\delta\le2^{\delta H}z^\delta$
by taking $\delta$ small enough that the decay in $H$
is still exponential and $p(1-\delta)>q$. Use
subadditivity of the $p$ power over groups, paying only
polynomial factors in $H+1$ for labels and counts $r$.
Sum by (5). This proves (6).

## First entries

Before a first hit of $Y$ the sites are distinct. The
product of the factors $1+1/(3v)$ over odd departures
on any such segment is bounded by an absolute constant.
Indeed consider sites $v\in I_l$ for $l\ge1$. There are
$O(2^{(1-c_1)l})$ possible $v$ with more than $3l/5$
ones in the next $l$ steps, by parity bijectivity and the
binomial bound, for an absolute $c_1>0$. All other images
at that time are at most
$2\cdot3^{3l/5}+(3/2)^l$ by the affine formula. These
images are distinct after omitting the final $l$ sites
of the segment. The omitted sites contribute at most
$l2^{-l}$ to the reciprocal sum in this octave. Divide the
other counts by $2^l$ and sum over $l$, adding at most one
visit to one. This bounds the reciprocal sum and hence
the product.

If entrance occurs in $H$ steps with $n$ odd departures,
then $H=2n-D$ and the product bound gives
$$
                 \beta n=b+D-\log y+O(1).
$$
There are only a bounded number of pairs $(n,H)$. Entry
at or before the first odd site requires $x=2^a y$ for
some integer $a\ge0$, at most one choice in $I_b$. Its
scaled contribution is $O(\sqrt{\log(2y)}/y)$ since
$b\ge\lfloor\log y\rfloor$. The $p$ powers sum by (5).

Otherwise write $x=2^a v$ for odd $v\in I_{b-a}$, allowing
$I_0=\{1\}$. Starting at $v$, take the first minimum of
$2^{\sigma i}T^iv$ over odd sites strictly before entry.
Its site $u$ has label $y$ in the first family of (6).
The prefix to $u$ is strict. Indeed every earlier even
site has larger tilted height than the next odd site.
The suffix from $u$ has fixed clocks to the first entry.
Subtracting these and the initial halvings fixes the
clocks from $v$ to $u$.

For each such $u$ the strict arrival bound with $A=2$
bounds the number of $v$ divided by $2^{b-a}$ by
$O_p(u^{-1+\delta}/\sqrt{1+b-a})$, also true directly
when $b=a$. On restoring the initial halvings use
$$
    \sum_{a=0}^b 2^{-a}\sqrt{b/(1+b-a)}\ll1,
$$
by splitting at $b/2$. Thus this part of $\sqrt b\, B_y$
is at most a constant times the sum for label $y$ in (6),
independent of $b,D$. This proves (1).

## Summing at mergers

Use the second family of (6) to put mass
$$
        M_z=\sum_{\substack{u=P_\sigma(u)\\P_\tau(u)=z}}
                 u^{-1+\delta}
$$
at $z$. Thus $\sum_z M_z^p\ll_p1$ and $\sum_z M_z<\infty$.
Follow each mass along $S$ until its first cycle site
inclusive, or forever if it never enters a cycle. Write
$V_y$ for the total mass visiting $y$. Each mass visits a
site at most once, so
$$
       V_y=M_y+\sum_{\substack{Sv=y\\v\text{ off cycles}}}V_v.
$$
At a site off cycles with positive incoming mass, choose
$P(y)$ maximizing $V_v$ among the parents, breaking ties
by smaller value. A summable list of nonnegative numbers
of positive sum attains its maximum. If the incoming mass
is zero choose any available parent. On a cycle use the
cycle parent. Put $D_y$ equal to the sum of the incoming
masses on all other edges.

We claim $\sum_y D_y^p\ll_p\sum_z M_z^p$. At a site off
cycles order the positive incoming masses as
$a_1\ge a_2\ge\cdots$. By the tangent bound at $a_1$,
$$
  V_y^p\le M_y^p+\left(\sum_i a_i\right)^p
        \le M_y^p+a_1^p+p\sum_{i>1}a_i^p,
$$
since $a_1^{p-1}a_i\le a_i^p$. Thus
$$
       (1-p)D_y^p\le M_y^p+\sum_i a_i^p-V_y^p,
$$
also valid with no incoming mass. First use finitely
many sources and truncate their paths at a common site
after they merge in each component without a cycle.
Include the full paths up to first cycle entry in every
other component. The positive incoming terms cancel
against the negative terms at the preceding sites, with
unused negative terms at stops. At cycle sites together
$\sum D_y^p\le\sum M_z^p$ by subadditivity, as each source
contributes there at most once. Exhaust the sources and
take the stops beyond any prescribed finite set of visited
sites. For the truncations take a largest incoming mass
afresh. At each site the sum and maximum converge to the
full sum and maximum by summability of the source masses.
Fatou's lemma proves the claim.

## Entries before the minimum

For each odd $u$ put $H=p_\tau(u)$. Give a contribution
$u^{-1+\delta}$ to each odd $y$ first visited from $u$
at a shortcut time $s$ satisfying
$$
  1\le s\le H,\qquad
  2^{\sigma i}T^i u\ge u\quad(0\le i<s,\ T^iu\text{ odd}).
$$
Let $R_y$ be the sum of these contributions. Decreasing
$\delta$ and then the digit allowance $\eta$ if necessary,
we have
$$
       \sup_F\sum_{y\in F}R_y^p+\sum_y R_y^{2p}\ll_p1,           \tag{7}
$$
where $F$ ranges over the sets of odd sites on single
forward paths and also the set of all odd cycle sites.

For the first sum use the proof of (6), grouping by
$z=P_\tau(u)$, $H$ and $r$ as there. One $u$ can now have
several labels $y\in F$. For each fixed $s$ they satisfy
$T^{H-s}y=z$. On the union of cycles there is at most one
such $y$. On one forward path there are at most $H+1$.
Indeed a transient $z$ occurs at most once, and for a
cyclic $z$ there are at most $H-s$ candidates before the
cycle and one on it. There are thus at most $(H+1)^2$
labels at fixed $z,H,r$. Apply the short and long counts
of (6) separately to each label. The additional polynomial
factor is absorbed by the same exponential decay in $H$.

For the second sum restrict $u$ to $I_l$, and let $R_{y,l}$
be the resulting contribution. Since $H\le(l+1)/\tau$,
$$
              \sum_y R_{y,l}\ll_\tau(l+1)2^{\delta l}.
$$
At a fixed $y$, fewer than $2^{1+l/2}$ starts can have
$s\le l/2$, by inversion of their parity words. For $s>l/2$
apply the long count of (6) with $L=\lfloor l/2\rfloor$.
Indeed $u\ge2^L$, all the required odd sites precede the
visit, and $I_l$ consists of complete binary periods.
Thus for an absolute $c_4>0$ at most $O(2^{(1-c_4)l})$
starts occur in either case, giving
$\max_y R_{y,l}\ll 2^{-(c_4-\delta)l}$. Hence
$$
 \sum_y R_{y,l}^{2p}
   \ll_\tau(l+1)2^{[\delta-(2p-1)(c_4-\delta)]l}.
$$
Take $\delta$ so small that the exponent is negative.
Sum the norms by the triangle inequality since $2p>1$.
The site $u=1$ has $H=0$. This proves (7).

## Contributions through different parents

For a first visit in the definition of $C(v)$ take the
first $\sigma$ minimum over odd sites strictly before $y$,
and call its site $u$. The prefix is strict as for (1).
For a fixed $u$ the first visit to $y$ determines the
last parent and both suffix clocks. Subtracting them fixes
both prefix clocks. The strict interval estimate therefore
costs $O_p(u^{-1+\delta})$ independently of the parameters
in the supremum. Even after summing separate suprema for
different parents, each $u$ is charged at most once at $y$.

Write $s$ for the duration from $u$ to $y$ and again
$H=p_\tau(u)$. If $s\le H$ the cost is included in $R_y$
up to a constant. Otherwise $u$ is a $\sigma$ head.
Indeed the no-drop inequality at tilt $\sigma$ holds up
to $H$ at odd sites, hence also at intervening even sites.
After $H$ it follows from the minimum at tilt $\tau$
and $\sigma>\tau$. Thus the cost is included in $M_z$
for $z=P_\tau(u)$, and $z$ occurs strictly before $y$.

Off cycles the latter mass reaches $y$ by the specified
edge in the routing. Consequently
$$
       C_y\ll_p V_y+R_y,\qquad F_y\ll_p D_y+R_y .
$$
Both $V_y$ and $R_y$ are uniformly bounded. For the
product use $D_y\le V_y$ and
$$
 \sum_y(R_yV_y)^p
       \le\sum_z M_z^p\sum_{y\in F_z}R_y^p\ll_p1,
$$
where $F_z$ is the path of the mass from $z$. This uses
subadditivity and (7). The remaining terms are bounded
using $\sum_y D_y^p\ll_p1$ and $\sum_y R_y^{2p}\ll_p1$.

On cycles an arrival through any other parent than the
cycle parent is the first entry into the cycle under $S$.
Hence $F_y\ll_p D_y+R_y$ still holds and its $p$ powers
sum by (7) on the union of cycles. A first visit through
the cycle parent could occur after the routed mass stops,
but $C_y\ll_p R_y+\sum_z M_z$ since each cut still occurs
at most once for this $y$. This proves (2).

If a group off cycles has total weight at least $t$, then
$C_y\ge t$ and $E_y\le F_y\le C_yF_y/t$. On cycles every
arrival counted in $E_y$ is a first visit even when the
group allows repetitions. Thus $E_y\le F_y$ there. Taking
suprema and using (2) proves (3).

## Late minima

Fix $\epsilon>0$ and take $n\ge(1/\beta+\epsilon)b$.
For odd $x\in I_b$ write $J_i(x)$ for the number of odd
departures before time $i$. Outside at most
$O_{p,\epsilon}(2^{(1-c_2)b})$ starts, for some $c_2>0$,
$$
           J_{p_\tau(x)}(x)<(1/\beta+\epsilon)b.                \tag{8}
$$
To see this, use
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (3)]]
on all odds with $B=b+1$, $X=2^B$, binary length one,
no ternary digits and entrance scale $2^{B/2}$.
Restriction from $(X/5,X)$ to $I_b$ costs a bounded factor.
Take $w=\lambda B$ for sufficiently small fixed $\lambda>0$.
For large $B$ this lies in $[\sqrt B,B]$. Outside a
fraction $O(\exp(-c_3 w^2/B))$ we have
$\log P_\sigma(x)\ll w$ and
$|2J_{p_\sigma(x)}(x)-p_\sigma(x)|\ll w$.

Comparing the two minimizing inequalities gives
$$
 0\le p_\tau(x)-p_\sigma(x)\le \tau^{-1}\log P_\sigma(x).
$$
The excess $2J_i-i$ changes by one in absolute value at
each step. Thus its absolute value at $p_\tau(x)$ is
$O_\tau(w)$. The strict path to this minimum has total
log correction $O_\tau(1)$, as in the position estimate.
At $i=p_\tau(x)$,
$$
   0\le\log P_\tau(x)
     =\log x-\beta J_i(x)+(2J_i(x)-i)+O_\tau(1).
$$
Choosing $\lambda$ small enough gives (8). This estimate
was made before prescribing any digits. Shrink $\eta$ so
$A\sqrt b\,2^{-c_2 b}\ll 2^{-cb}$ for some fixed $c>0$.
Thus the exceptional starts in (8) cost $O(2^{-cb})$
in any group.

For a start with $n>J_{p_\tau(x)}(x)$ set $u=P_\sigma(x)$
and $z=P_\tau(x)$. Then $P_\tau(u)=z$, since the earlier
minimum is reached by $p_\sigma(x)\le p_\tau(x)$ and the
tilt before that date cancels in comparing later sites.
The path from $z$ to $y$ takes a positive number of $S$
steps. If $y$ is off cycles, its first visit is its only
visit. If $y$ is on a cycle and the last parent differs
from the cycle parent, this is the first entry into the
cycle under $S$. In both cases the path from $z$ and
both its clocks are fixed.
The leg from $u$ to its first $\tau$ minimum is also fixed.
Subtracting these clocks leaves a single strict row into
$u$. The bound for this row costs $O_p(u^{-1+\delta})$
on the scale of (4). All contributions through other
parents thus cost $O_p(D_y)$. Taking $L_y$ to be a
sufficiently large constant times $D_y$ and using (8)
for the other starts proves (4).
