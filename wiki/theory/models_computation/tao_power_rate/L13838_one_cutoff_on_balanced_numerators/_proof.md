---
name: theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators/_proof
desc: |
  Use a tilted minimum for the upper bound
  and prepend strict arrivals for the lower
  bounds. For emptiness two extra gaps suffice.
tags: []
sources: []
created: 2026-12-13T12:44:13Z
updated: 2026-12-13T12:44:13Z
---

# theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators/_proof

[[theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators/_index|..]]

***

Use the notation of the statement and write $Sx=(3x+1)2^{-g(x)}$
for the odd return, where $g(x)=v_2(3x+1)$ and
$H_j(x)=\sum_{i<j}g(S^ix)$.

## Exactly one word from each source

The positions of the ones specify the successive odd gaps
of total $2n$. The congruence in (1) guarantees integer
inversion from $v$ one gap at a time. Every inverse
$(2^g v-1)/3$ when integral is positive odd and gives the
exact prescribed gap at that inverse. Thus the count uses
one word from each odd $x>0$ with $S^n x=v$, $H_n(x)=2n$,
where $S$ is the odd return and $H$ counts shortcut steps.
There is no need to require $3\nmid x$. For any total
$h$ use $A=P/2^h$ and $W=3^n2^{-h}$. Multiplying the
one-step formulas gives
$$
   v=A+Wx,\qquad 1-A/v=Wx/v
           =\prod_{j<n}\frac{3S^jx}{3S^jx+1}.                 \tag{3}
$$
Use $h=2n$ for the full word and the corresponding total
on any subword. Thus (1) tests $v((1-A/v)^{-1}-1)\ge L$. A fixed positive
fraction of the terminal suffices at a high site. At a
bounded site the reciprocal deficit must grow with $L$.

On any segment with distinct odd departures the reciprocal
sum is bounded absolutely and its part above $B$ is
$O(B^{-\eta})$ for some absolute $\eta>0$. Indeed in
$[2^l,2^{l+1})$ omit the last $l+1$ odd departures of
the segment. Sites with more than $3l/5$ odd departures
in their next $l$ shortcut steps cost $O(2^{lH_2(3/5)})$
by parity lifting, using binary entropy. The others have
shortcut outputs of size at most $3\cdot 3^{3l/5}$ by
the affine formula. These outputs are distinct since
equality would give equal next odd sites strictly before
the end. Both counts save a fixed power on $2^l$.
In particular the right hand side of (3) has an absolute
positive floor on simple segments.

## Two estimates on the balanced count

Uniformly at any **nonperiodic** odd $v$ the unrestricted
count, keeping just the congruence, satisfies
$$
      \#\{x:S^n x=v,\ H_n(x)=2n\}
                  \ll v W^{-1}/\sqrt n .                      \tag{4}
$$
In the other direction fix an odd $y$ prime to three.
For $i\to\infty$ and $h=2i+o(\sqrt i)$ the strict arrivals
at $y$ in $i$ odd steps and $h$ shortcuts number at least
$$
                       c\, 2^h 3^{-i}/\sqrt i              \tag{5}
$$
with an absolute $c>0$ eventually. Here a strict arrival
from $x$ in $h$ shortcuts has $T^r x>2^{(h-r)/128}y$
for every $0\le r<h$.

For (5) and the corresponding strict upper bound at arbitrary
$h$, use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814]] (7)–(8).
The strict measure projected to total duration satisfies
$$
 K_j(h)=\sum_{\substack{S^j x=y,\ H_j(x)=h\\
                       x\ {\rm odd},\ {\rm strict}}} y/x,\qquad
 \|K_{j+1}-K_j*\lambda\|_1\ll j^{-7},\qquad
 \lambda(g)=2^{-g}\quad(g\ge1).
$$
This uses the proof of (7), since a Lipschitz estimate
on log positions alone would not suffice. With $d=e=0$,
use any bounded function of $H_p+u+v$ in that notation.
The replacement there already permits this factor, and
the comparison of positions is unnecessary. The total
mass tends uniformly to $\kappa_y\asymp1$ for units and
is uniformly bounded for all $y$. Telescope from
$\lfloor i^{1/4}\rfloor$ with total error $o(i^{-1/2})$.
At the short length $j$ the part of total above $10j$
is exponentially small since $y/x\ll3^j2^{-H_j}$ on
strict paths and the free geometric sum has exponential
moment $(4/3)^{H_j}$ of mean $2^j$. Here the bound on
$y/x$ follows also by (3), since a strict path cannot
repeat a departure. The remaining convolution has
unimodal masses $\binom{h-1}{r-1}2^{-h}$ for $r$ free
gaps. Stirling gives the uniform upper bound $O(i^{-1/2})$
and a lower bound $\gg i^{-1/2}$ in the stated central
range. At fixed $h$ each weight $y/x$ is comparable
to $3^i2^{-h}$ by (3). Dividing by this weight gives
(5) with no factor of $y$.

For (4) choose the first minimum of $2^{t/128}T^t x$
among odd sites through the arrival at $v$. Call it $z$,
at odd date $i$, with $d=n-i$. The incoming part is
strict even at even sites since the tilted quantity
decreases on a halving. For fixed $z$, the remaining
odd length $d$ is unique since $v$ is nonperiodic.
Thus the incoming duration is fixed too. The tail
satisfies
$$
        2^{H_j(z)/128} S^j z\ge z,\qquad 0\le j\le d.           \tag{6}
$$
We claim $\sum_z 1/z\ll1$ for these possible minima.
For $d=0$ this is trivial. If $z\le2^{d/128}$ then
(6) continues at all later dates just by positivity.
Use L13814 (11)
for the sum over such global minima, counted once.
Otherwise $z>2^{d/128}$. Terms with $H_d(z)>10d$
cost at most
$$
    C v^{-1}3^d\sum_{h>10d}\binom{h-1}{d-1}2^{-h}
                    \ll v^{-1}(6(3/4)^{10})^d
$$
by (3) on the suffix. For $H_d(z)\le10d$ the possible
$z$ occupy $O(1+d)$ binary octaves, since
$c v(2/3)^d\le z\le v(2^{10}/3)^d$ for an absolute $c>0$.
At $l=\lfloor d/256\rfloor$ shortcut steps (6) still
implies $T^l z\ge 2^{-l/128}z$ by monotonicity between
odd sites. As $z>2^{d/128}$, the bound
$T^l z\le3^{J_l}(2^{-l}z+1)$ forces $J_l>3l/5$
for large $d$, where $J_l$ counts odd shortcuts.
Parity lifting in each octave therefore bounds the
reciprocal cost by $O((1+d)e^{-c'd})$ for some $c'>0$.
This proves the claim.

For $i\ge n/100$ strict upper bounds now suffice, since
the incoming $z/x$ weights at fixed duration sum to
$O(n^{-1/2})$ for each $z$, and $W/v\le1/x$.
For $i<n/100$, the choice of the minimum gives
$z\le 2^{2n/128}v$. Also $x\gg v/W$ by (3).
Hence the incoming duration is at least $n/3$ for
large $n$. The strict mass at each $z$ is at most
$C6^i(3/4)^{n/3}$ by the same exponential moment,
and therefore negligible. This proves (4).

## Both implications

Under convergence all the $v>1$ are nonperiodic.
For $v>CL$, (4) bounds the normalized count by $O(1/C)$.
For $v\le CL$, (1) forces $A/v\ge1/(1+C)$.
By the reciprocal tail bound this requires an odd departure
below a fixed bound depending only on $C$. Under convergence
its entire remaining orbit belongs to a finite list of
bounded sites. Hence $v$ is bounded, contradicting (1)
for large $L$ by the absolute positive floor in (3).
Let $C\to\infty$.

In an escape fix a unit $y$ on it. Take the first
$v=S^d y\ge 3yL$. Then $v\le(9yL+1)/2$, $d=o(\sqrt n)$
by the sparse count on distinct sites above, and
$H_d(y)=O_y(d)$ by the affine formula or (3). For this
suffix alone the ratio $A/v$ is at least $1/(3y+1)$,
so it passes (1), also after any earlier arrival at $y$.
Prepend the arrivals in (5) with $i=n-d$,
$h=2n-H_d(y)$. The normalized count is at least
$$
      c\frac{L}{v^2}\,3^d 2^{-H_d(y)}
                \gg L/(yv)\gg_y 1
$$
by (3).

For a cycle other than one, fix a site $v$ of period $p$
and lap duration $b$. Put $r=3^p2^{-b}\in(0,1)$ and
take the least $j$ with $r^j\le v/(v+L)$. These laps
have $jp=O_v(\ln(2+L))$. Their offset alone satisfies
(1), and $r^j>rv/(v+L)$. Prepend (5) with $y=v$,
$i=n-jp$, $h=2n-jb$. The normalized count is at least
$cLr^j/v^2\gg_v1$. Deleting repeated visits would
remove this part of the argument.

In both lower bounds $v\le L^2$ eventually. This also proves
the restricted criterion.

## Emptiness without arrival estimates

For $v\le CR$ and $L=R$ the argument under convergence
excluded all lengths at once. In the other direction
use only the escape segment or repeated laps just chosen,
with $L=R$. Write $y$ for the initial site, $d$ for its
odd length and $v$ for its endpoint. We have $v\le CR$
for some fixed $C$ and $d=o(R)$, $d\to\infty$. Also
$$
                 m=2(d+2)-H_d(y)\to\infty .
$$
Indeed on an escape (3) gives $H_d(y)\le d\log_2 3+O_y(1)$.
On an extra cycle $2^b=\prod(3+1/u)<4^p$ over a lap.

Prepend two odd gaps of total $m$. Of the six possible
last gaps $a=1,\ldots,6$, the three with $2^a y\equiv1\bmod3$
have the same parity. Their $2^a y$ run through $1,4,7\bmod9$.
Hence $z=(2^a y-1)/3$ can be given the residue making
$2^{m-a}z\equiv1\bmod3$, since the parity of $m-a$ is fixed.
For $m>6$ this gives a positive odd $x=(2^{m-a}z-1)/3$.
The two gaps are exact and the resulting word with
$n=d+2\le R$ has duration $2n$. By (3) the cutoff is
preserved under prepending. This proves the assertion.
