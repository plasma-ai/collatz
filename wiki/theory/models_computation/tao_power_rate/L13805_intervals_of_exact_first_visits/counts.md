---
name: theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts
desc: |
  Count starts with one fixed pair of times. Keep the lower
  bound before summing over binary residues.
tags: []
sources: []
created: 2026-12-12T18:40:15Z
updated: 2026-12-12T19:01:18Z
---

# theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts

[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|..]]

***

Use the map and logs of the statement. A unit is a positive
integer prime to three. Write $\theta=\log 3$, $\nu=2-\theta$.

## 1. A single length in the inverse count

For every odd unit $t$, all sufficiently large integers $k$
and integers $H,E$ with
$$
     .001\sqrt k\le H-2k\le.02\sqrt k,\qquad 0\le E\le c_1 k,
$$
each class modulo $3^E$ has $\gg 2^H3^{-k-E}/\sqrt k$
positive odd starts $Y$ satisfying
$$
        T^H Y=t,\qquad J_H(Y)=k,\qquad
              0<t-3^k2^{-H}Y\le A .                          \tag{1}
$$
Here $c_1,A>0$ are absolute.

Use the bounded inverse path of
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_proof|L13795]]
from $t$ to the site used there for counting, including
the last gap to that site. Let its lengths be $s$ odd
steps and $F$ shortcut steps. Both are absolutely bounded.
Put $k'=k-s$, $n'=H-F-\theta k'$. Uniformly for large $k$,
$$
      0<n'/\nu-k'=(H-2k+2s-F)/\nu<.06\sqrt{k'},\quad
      n'\ge2^{27},\quad E\le n'/2048
$$
for small enough $c_1$. In
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|Sections 9 and 10 of the count]],
$1.128p\le n'/\nu<1.254p$ puts $k'$ in the interval
$[n'/\nu-.2\sqrt p,n'/\nu]$. The corresponding total is
$\lfloor n'+\theta k'\rfloor=H-F$. The weighted sum before
adding lengths exceeds $.002/\sqrt p$ with weight
$3^{k'+E}2^{F-H}$ per start. This gives the stated number
since $p\asymp k$. Write $t_*$ for the counted site, with
$t=3^s2^{-F}t_*+D$ and $0\le D<3^s$. The same count gives
$0<t_*-3^{k'}2^{F-H}Y<1$. Thus
$$
      t-3^k2^{-H}Y=D+3^s2^{-F}(t_*-3^{k'}2^{F-H}Y)
$$
is positive and absolutely bounded, giving (1).

## 2. Many lifts of a single residue

Fix any sufficiently small constant $\eta>0$. There exists
$c_2>0$ depending on $\eta$ with the following property. Take
large $j$, $|h-2j|\le c_2 j$, $1\le u\le c_2 j$ and any
unit $z$. Put $l=\lfloor\eta j\rfloor$, $v=2l$,
$Y_*=2^h3^{-j}$. There exists a **single** residue modulo
$2^v$ containing at least
$$
              \gg \frac{Y_*}{2^v\sqrt j}                     \tag{2}
$$
integers $y$ with
$$
               (z-1/2)Y_*+2^u<y<zY_*-2^u
$$
such that every $3^a y+b$, $0\le a\le u$, $|b|\le2^u$,
first visits $z$ at shortcut time $h$ with $j-a$ odd
departures. The corresponding ordinary visit is a first
visit too.

First choose an absolute integer $g_0$ with
$2^{g_0}>8(1+3A)$. Take $g\in[g_0,g_0+11]$ for which
$t=(2^g z-1)/3$ is an odd unit off all cycles. Indeed two
gaps six apart give $2^g z\equiv4\bmod9$ since two has
order six. Each resulting $t$ leads to $z$ in $g$ steps
with only the first departure odd. At most one can be
periodic, since a periodic $z$ has a unique nearest strictly
preceding odd site and gap on its cycle. This works also
when $z$ is even.

Choose a residue of $y$ modulo $2^l$ merging the family
at time $l$ with equal adjusted counts, as in
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]].
We can require $|J_l(y)-l/2|\le l/8$. The binomial tail
is at most $2\exp(-l/32)$ and the merger probability is
at least $\exp(-C(1+u^2/l))$, larger for small enough
$c_2$ and large $j$. The binomial law follows since
adding $2^i$ preserves the first $i$ parities and toggles
the next. Append $l$ bits to make $j_0=J_v(y)$ satisfy
$$
      .005\sqrt j\le h-2j-v-g+2j_0+2\le.010\sqrt j.           \tag{3}
$$
This interval permits an integer $j_0$ with
$|j_0-l|\le l/8$, since $c_2$ is small relative to
$\eta$ and $g$ is bounded. The extra count lies in
$[0,l]$ so such bits exist.

For lifts of this residue the common image is
$Y=T^v y=3^{j_0}2^{-v}y+w$, $0\le w<3^{j_0}$, with
$J_v(3^a y+b)=j_0-a$. The offset bound follows by adding
the single-step offsets. The image runs over a class modulo
$3^{j_0}$. Set $H=h-v-g$, $k=j-j_0-1$, $E=j_0$. For
$\eta$ sufficiently small, $k\ge.9j$ and $E\le c_1 k$.
By (3), $H-2k$ is in the range of (1). Apply (1) in
the indicated class and recover $y$ for every resulting $Y$.

Writing $U=t-3^k2^{-H}Y$ gives
$$
 z-3^j2^{-h}y=2^{-g}(1+3U)+3^{j-j_0}2^{v-h}w .
$$
This lies between $2^{-g}$ and $1/4$ for large $j$,
since the last term is below $3^j2^{v-h}=o(1)$.
Thus the lifts are large and positive and both margins
hold as $2^{h}3^{-j}$ grows faster than $2^u$.
The number in (1) is of order at least (2) since
$k+E=j-1$ and $g$ is bounded.

All tracks reach $t$ at time $h-g$. A visit to $z$ before
$t$, even on an intermediate ordinary step, would make
$t$ periodic. An odd site on an ordinary cycle is periodic
also for the shortcut map, which only skips even sites.
After $t$ all intermediate ordinary states are $2^d z$
with $d>0$. This proves first arrival in both conventions.
