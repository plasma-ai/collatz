---
name: theory/g2_divergence/L14025_midpoint_and_crossing_rates/_proof
desc: |
  Charge each drop to one logarithmic sum. Count visits
  and incoming branches at a common tilted minimum date.
tags: []
sources: []
created: 2026-12-16T22:25:32Z
updated: 2026-12-16T22:25:32Z
---

# theory/g2_divergence/L14025_midpoint_and_crossing_rates/_proof

[[theory/g2_divergence/L14025_midpoint_and_crossing_rates/_index|..]]

***

## 1. Counting at a common date

Use the notation of the
[[theory/g2_divergence/L14025_midpoint_and_crossing_rates/_index|statement]].
Put $\sigma=1/128$. A strict arrival to $z$ at date $j$
has $T^j x=z$ and $T^i x>2^{\sigma(j-i)}z$ for $0\le i<j$.
Write $G_z(j)$ for the sum of $z/x$ over all these starts,
including initial halvings, and set it to zero for $j<0$.
By [[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1, uniform strict arrivals]],
for odd nonperiodic $z$ prime to three,
$$
         G_z(j)=2cb_z+O((1+j)^{-8})\quad(j\ge0),                \tag{1}
$$
with $b_z\ge b_*>0$ from
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814, (1)]].
For all $z$ the rows are uniformly bounded and have a limit by
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, (4) with both costs one]].

Let $h(x)$ be the first date minimizing $2^{\sigma i}T^ix$
over $i\ge0$, and $D$ the set with $h(z)=0$. A strict prefix
of length $j$ to $z$ has $h(x)=j+h(z)$. Fix an escaping
component $E$. Put mass $1/x$ on the starts $x\in E$ with
$h(x)=k$ and call the resulting measure $m_k$. At each
$z\in D\cap E$ the corresponding part is the strict row
of length $k$ to $z$. The total masses are uniformly bounded
since $\sum_{z\in D}1/z<\infty$ by L14006 after (8).
The images of $m_k$ by $H$ converge weakly to $\eta_E$ by
[[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, (1) and (5), marked strict rows]].
Indeed the finite mark there is exactly $H(x)$ after multiplying
by $H(z)$. The same summable bound permits summation over $z$.

## 2. The cost of successive records

Either proposed decay bound on $M_N$ gives convergence by
[[theory/g2_divergence/L14020_middle_minimum/_index|L14020, the limit of the maximum]].
Remove initial halvings from $x$. If the odd part is a multiple
of three, take one more step. Stop on entry to $\{1,2\}$.
This costs $O(1+\ln x)$ steps and leaves a site at most $2x$
prime to three, possibly even. All later sites are prime to
three. From this site take every strict record low through
entry, including the starting site and the entry itself.

For consecutive records $y_i,y_{i+1}$ let $l_i$ be the time
between them and $k_i$ the odd count there. An even record
has $l_i=1$. For an odd record with $N=l_i-1$ large, every
strict arrival to $y_i$ at $N$ contributes to $A_N(y_i)$.
The preceding sites are strictly larger, and the next $N$
sites are at least $y_i$. By (1),
$$
             M_{l_i-1}\ge G_{y_i}(l_i-1)/y_i\gg1/y_i.
$$
Indeed the record is above two, so it is nonperiodic under
convergence. This gives $l_i\ll y_i^{1/b}$ for power decay
and $l_i\ll(1+\ln y_i)^{1/g}$ for stretched exponential decay,
including bounded lengths after adjusting the constants.

Put $d_i=l_i\ln2-k_i\ln3$. Then
$$
 d_i=\ln(y_i/y_{i+1})+
       \sum_{v\ {\rm odd\ departure\ in\ interval}\ i}
                         \ln(1+1/(3v))>0 .
$$
All departures before entry are distinct. The sum of all
correction terms is $O(1)$ by
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|L13904, (6), reciprocal tails on distinct paths]].
By [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b), separation on the positive side]],
$d_i\ge 2^{-53}l_i^{-25/6}$, also immediate when $k_i=0$.
Thus $l_i\le2^{53}l_i^d d_i$ with $d=31/6$.

In the stretched exponential case use the largest length bound
and $\sum_i d_i\ll1+\ln x$. In the power case the records in
$[Y,2Y)$ have $\sum d_i\ll1$, since their last drop lands at
least at $Y/2$ and their logarithmic drops telescope. Their
total duration is $O(Y^{d/b})$, also $O(Y^{1+1/b})$ by counting
records. Sum over dyadic $Y\le2x$ to give both powers.

### From hitting times to decay

A contribution at $y>1$ requires $\tau(y)\ge N$. Otherwise
one occurs within $N$ further steps, even from an entry at two.
Here are the bounds from
[[theory/g2_divergence/L14020_middle_minimum/_proof|L14020, (5), (8) and the weights in Section 3]].
Write $\theta=\log_2 3$ and $p=127/(128\theta)$.
For $R\le y\le2^{N/128}$ the cut in (5) uses heads
$z\in D$ with $z\ge y$. In $[2^j,2^{j+1})$ their first $j$
steps require at least $pj-O(1)$ odd departures by the
affine estimate in (8). Each parity word occurs once, so the
reciprocal sum on that octave is $O(2^{-23j/500})$ by the
binomial bound, since $1-H_2(p)>23/500$ for binary entropy
$H_2$. The bounded rows in (5) give $A_N(y)\ll R^{-23/500}$.
For $2^{N/128}<y<2^{6N}$ the proof of (8) uses at least
$N/128-O(1)$ fair bits, giving an exponential saving even
after the polynomial sum over dates and octaves. Finally
for $y\ge2^{6N}$ the sum of the coefficients is at most $2^N$
and each denominator $y-C_w/2^N$ is at least $y-3^N\ge y/2$.
Thus $A_N(y)\le 2^{1-5N}$ there.

Under a power hitting bound take $R$ a sufficiently small
positive constant times $N^{1/a}$. Under the bit length bound
take $R=\exp(c_1N^{1/a})$ with $c_1>0$ sufficiently small.
In either case no smaller $y>1$ contributes for large $N$.
This proves the two converse rates.

## 3. Which visits cross a level?

Write $V_v$ for the starts visiting a given odd site $v\in E$.
We first show that
$$
                    m_k(V_v)\longrightarrow c\lambda_v.        \tag{2}
$$
Cut at the first tilted minimum through the visit. The possible
sites $z$ at that cut reach $v$ at a unique date $j_z$ from $z$
with $2^{\sigma i}T^iz\ge z$ through $j_z$. Any strict prefix
to such a $z$ gives this cut. Indeed a second visit to $v$ is
impossible on escape. Thus
$$
 m_k(V_v)=\sum_z G_z(k-h(z))/z,\qquad
 \sum_{T^k x=v}1/x=\sum_z G_z(k-j_z)/z .
$$
The sums use the same $z$ even if the global minimum comes
after the visit. Their common majorant is summable by
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, (7) and (8) for the singleton target]].
Hence the limits agree. Section 4 there identifies the second
limit as $c\lambda_v$.

On each path in $E$ the products $H$ increase strictly at odd
departures and tend to one, by the reciprocal tail in L13904 (6).
In particular
$$
 H(Sv)-H(v)=\frac{H(Sv)}{3v+1}.                                \tag{3}
$$
Thus $H(x)<t$ is equivalent to visiting exactly one odd site
$v$ with $H(v)<t\le H(Sv)$. For now allow multiples of three.
The visitor sets for this list are disjoint. By (2), every
finite subsum of $c\lambda_v$ is at most $\eta_E([0,t))$,
since $\eta_E$ has no atoms.

For the reverse bound, fix $R$. Retain the crossings on the
continuations of all sites of $E$ at most $R$, a finite list.
A path crossing elsewhere has all sites through its crossing
departure above $R$. Its initial product is within $O(R^{-\beta})$
of $t$ for some $\beta>0$, since the sum of the reciprocals of
these distinct departures is $O(R^{-\beta})$ by L13904 (6).
This includes the crossing step. In the upper limit as $k$
increases the omitted $m_k$ mass is at most the $\eta_E$ mass
of the corresponding closed interval about $t$, which tends to
zero with $1/R$. This proves the formula at every $t$, including
equality with a step endpoint. For an odd multiple of three the
only visitors are initial doublings, of density zero.

## 4. Support and local mass

Let $A=(2^\sigma-1)^{-1}$ and $B_0=(1+A)/3$. A strict prefix
to an odd parent $p$ of $y=Sp$ gives
$$
                    H(y)-B_0/p\le H(x)\le H(y) .                \tag{4}
$$
Indeed the earlier reciprocals sum to at most $A/p$, and
$\ln(1+1/(3v))\le1/(3v)$. Take a collection of parents
$p\in U_E$ with disjoint visitor sets, each with its own
successor $y$. If all such marked strict arrivals lie in a
closed interval $I$, then
$$
                 \eta_E(I)\ge 2cb_*\sum_p 1/p.                  \tag{5}
$$
For finitely many parents use strict prefixes of lengths
$k-h(p)$, so all the starts have the same global cut date $k$.
Apply (1) and the closed-set bound for weak convergence.
Then exhaust the collection. In particular arbitrarily large
parents of any $y\in U_E$ put $H(y)$ in the support. Indeed
$2^g y\equiv4,7\bmod9$ gives such $p=(2^g y-1)/3$.

Conversely the first odd site $u$ on a path need not be a
unit modulo three, but $Su$ is one and $H(x)=H(u)$ differs
from $H(Su)$ by at most $1/(3u+1)$. For every fixed $u$ the
$m_k$ mass of starts $2^a u$ tends to zero, since $h(x)=k$
implies $x\ge2^{k/128}$. Thus the limit is supported on the
claimed closure. In particular $1\in K_E$. On an open interval
missing $K_E$, a counted edge from a unit must span the whole
interval, by (3) and the support description. This proves the
assertion on finite lists.

### A path inside a prescribed interval

Fix $0<r\le\operatorname{diam}K_E$ and first take $t=H(y)$,
$y\in U_E$. Put $a=r/64$. We can choose a consecutive segment
of odd sites $y_i$ in $U_E$, possibly infinite, with
$$
        |H(y_i)-t|\le a,\qquad
        \sum_i (H(Sy_i)-H(y_i))\ge 2a/3 .                      \tag{6}
$$
If $1-t>a$, use the path from $y$ through the departure
first exceeding $t+a$ in product, counting that departure.
If $1-t\le a$, take an odd unit with product below $1-a$,
which exists by the diameter condition. Follow it up to the
first odd site with product at least $1-a$ and use the entire
tail from there. By (3) consecutive increments have ratio
$(3v+1)/(3Sv)\ge2/3$. The remaining sum after any increment
is at least twice that increment. Hence the retained tail has
sum at least $2a/3$. Its products are all in $[1-a,1]$.

Put $s=r-a$ and $D_0=1+3B_0/s$. At a selected site $y_i$
parents $p\ge B_0/s$ suffice for (4) to give the required
interval $I=[t-r,t+r]$.

If some $y_i\le D_0$, use only that site. Let $g_0$ be least
positive with $2^{g_0}y_i\ge D_0$, so $2^{g_0}y_i\le2D_0$.
Take all $g\ge g_0$ with $2^g y_i\equiv4,7\bmod9$.
The corresponding parents have disjoint visitor sets because
each leads to the same site without another odd step. The
offsets modulo six are a translate of $\{0,2\}$ since two has
order six modulo nine. Thus
$$
     \sum_p 1/p\ge\frac3{2D_0}
        \frac{2^{-3}+2^{-5}}{1-2^{-6}}=\frac5{21D_0}.
$$
Here $A<128/\ln2<185$ by the first three terms in
$\ln2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$.
So $rD_0<1+186\cdot64/63<4000/21$ and (5) suffices.

Otherwise at each site take one of the two admissible
exponents in $1,\ldots,6$ whose parent is outside the odd
path from the first selected site. There is at most one
predecessor on that path. The chosen parents satisfy the
size test, and $1/p>3/(64y_i)$. Visits to distinct chosen
parents are disjoint since each specifies the first odd site
of entry to the path. By (3) and (6) we have $\sum_i 1/y_i\ge2a$.
Consequently (5) gives at least $3cb_*r/1024>cb_*r/400$.

For general $t\in K_E$, approximate it by actual centers $t_j$
and use the smaller radii $r-|t_j-t|$. The intervals are
contained in the desired interval. This proves the local bound.

## 5. A stronger bound at one

We give a sharper coefficient for the lower limit at the endpoint.
Put
$$
 \alpha=\frac{\log_2 3}{1-\sigma},\qquad
 B=\sum_{i\ge1}3^{i-1}2^{-1-\lfloor\alpha i\rfloor}.
$$
This converges since $3\cdot2^{-\alpha}<1$.
For a strict prefix from $y$ to $z$ of length $h$ with $k$
odd departures, let $h_i$ count steps from the $i$th odd departure
back from the end to the end. Write
$$
 w=3^k2^{-h},\qquad Y=\sum_{i=1}^k3^{i-1}2^{-h_i},
 \qquad z=wy+Y.
$$
By strictness the site at distance $h_i$ from the end exceeds
$2^{\sigma h_i}z$, so $h_i>\alpha i$. For $k>0$ also $h>\alpha k$.
Thus $Y+wB\le B$, since appending the durations
$h+1+\lfloor\alpha i\rfloor$ respects the lower bounds
$1+\lfloor\alpha(k+i)\rfloor$. This holds also for $k=0$.
It follows that with $Q(z)=H(z)(1-B/z)$,
$$
        H(y)\ge Q(y)=H(z)(1-(Y+wB)/z)\ge Q(z).                 \tag{7}
$$

Begin at an odd unit in $E$ and let $z_0$ be its first global
tilted minimum. From $Sz_j$ take the first global tilted
minimum $z_{j+1}$. All these sites are distinct odd units in
$D$, since a halving strictly decreases the tilted value.
Their products and hence their $Q$ values tend to one.
The strict prefix from $Sz_j$ to $z_{j+1}$ gives
$$
 Q(z_{j+1})-Q(z_j)\le Q(Sz_j)-Q(z_j)
 \le\frac{1+B}{3z_j+1},
$$
by (3), $Sz_j\le(3z_j+1)/2$ and $H(Sz_j)\le1$.
Also $z_{j+1}\le Sz_j$. Consequently
$$
       L_i=\sum_{j>i}1/z_j\ge 2/(z_i+1),
$$
by iterating $z_{j+1}+1\le(3/2)(z_j+1)$ and summing.
For small $r>0$ take the last $i$ with $Q(z_i)<1-r$.
It tends to infinity as $r$ decreases to zero. Telescoping gives
$$
 r<1-Q(z_i)\le\frac{1+B}{3}(1/z_i+L_i)
                   \le ((1+B)/2+o(1))L_i.
$$
Every strict row at each later head lies wholly in $[1-r,1]$
by (7). These are distinct global heads. Their limiting masses
add by (1), giving
$$
 \liminf_{r\downarrow0}\frac{\eta_E([1-r,1])}{r}
                  \ge \frac{4cb_*}{1+B}.
$$
Adding the bounds over any fixed finite list of escaping
components is valid even when their product supports overlap.
No upper bound contradicting this estimate is known here.
