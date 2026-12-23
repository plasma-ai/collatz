---
name: theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals/_proof
desc: |
  Count arrivals at marked heads in each crossing interval.
  Pull back one odd return to retain a nonnegative ternary
  weight of mean one. Use full periods on long arrivals and
  a reciprocal bound on the remaining small differences.
tags: []
sources: []
created: 2026-12-22T22:23:35Z
updated: 2026-12-22T22:26:22Z
---

# theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14190_signed_ternary_differences_on_short_arrivals/_index|L14190]].
We first estimate the sum without the two restrictions on
$x/P(x)$ and $|\nabla_i(x)|$. The law of the tilted minimum
and the strict arrival estimates give relative counts for
the group. The maximum ternary atom bounds the cost of the
odd return correction. The mean absolute difference over a
period then controls the long arrivals.

## 1. Membership and mass

Write $f=1_G$ and call a site marked if it belongs to $G$.
For now take $D>1$ and $R=m^D$. The first minimum exists since
$2^{j/128}T^j x\ge2^{j/128}$, and comparison with time zero
bounds its date by $128\log_2 x$. We have
$$
                 T^j x+1\le(3/2)^j(x+1).
$$
Since $1+128b<80$, for $x\le2R^2$ the whole path through $P(x)$
stays below $R^{200}$ for large $m$. In the stopped case it
cannot exit by then. Absorption and entry into an internal cycle
preserve the label thereafter. Also for odd $x\le R^2$ the path
to $Sx$ goes first to $Tx\le2R^2$ and then only halves. Thus
$$
 f(x)=f(P(x))\quad(x\le2R^2),\qquad
 f(x)=f(Sx)\quad(x\le R^2,\ x\ \mathrm{odd}).                   \tag{3}
$$
For invariant $G$ both identities hold without size restrictions.

An even start improves at the first step, so $P(2x)=P(x)$ and
every head is odd. Starting again at the first minimum shows
$P(P(x))=P(x)$. The site $Tm$ is marked in either case, since
in the stopped case $m$ and $Tm\le2m$ are below $B$ for large
$m$. Thus $m$ is odd, as otherwise $Tm=m/2<m$. It follows that
$Tm$ is prime to three, as are all its successors. By (3),
$P(Tm)$ is a marked head prime to three and at most $Tm\le2m$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]],
$\pi$ is supported on heads prime to three with $\pi(v)\asymp1/v$
there, and $\pi(G)$ is the density in the invariant case. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 6, (11)]]
there is an absolute $0<\delta\le1$ such that
$$
                 \sum_{v>Y,\ P(v)=v}1/v\ll Y^{-\delta}
                      \qquad(Y\ge1).                           \tag{4}
$$
Let $\mathcal V$ be the marked heads prime to three. Use $P(Tm)$
for a lower bound and (4) at $m/2$ for an upper bound to obtain
$$
           m^{-1}\ll a\asymp\sum_{v\in\mathcal V}1/v
                       \ll m^{-\delta}.                         \tag{5}
$$

## 2. Counting marked starts

For a head $v$ the odd starts with $P(x)=v$ are precisely the
strict arrivals $\mathcal A_v$. These satisfy, for some $r\ge0$,
$$
        T^r x=v,\qquad T^j x>2^{(r-j)/128}v\quad(0\le j<r).
$$
The strict inequalities exclude an earlier tie. The head
condition handles all later dates. For $3\mid v$ only $x=v$
qualifies since the first step from any odd start is prime to
three.

Use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1), (2)]]
with constants $\eta>0$ and $2b_v=v\pi(v)$. For odd $r$ and
integers $0\le d,h\le\eta\log_2(t/v)$,
$$
 \frac{2^d3^h v}t
 \#\{x\le t\mid x\in\mathcal A_v,\ x\equiv r\bmod 2^{d+1}3^h\}
                         = b_v+o(1)                             \tag{6}
$$
uniformly as $t/v\to\infty$. For all $t\ge v$,
$$
 v\sum_{x\le t,\ x\in\mathcal A_v}1/x=b_v\ln(t/v)+O(1),
 \qquad \#\{x\le t\mid x\in\mathcal A_v\}\ll t/v.               \tag{7}
$$
The count follows from (6) with $d=h=0$ for large $t/v$ and
from the reciprocal sum for bounded $t/v$.

For $t\le2R^2$ the marked starts prime to three through $t$
have odd parts in $\mathcal A_v$ for $v\in\mathcal V$, by (3)
and $P(2x)=P(x)$. Sum (7) at $t/2^j$ over the possible initial
halvings $j$, then sum over $\mathcal V$ using (5). This gives
$O(at)$ starts. For $t\le R^2$ the odd marked multiples of three
through $t$ map injectively by $T$ to marked starts prime to
three through $2t$. Hence
$$
 \#\{x\le t\mid x\in G,\ x\ \mathrm{odd}\}\ll at\quad(t\le R^2),
 \qquad
 \sum_{\substack{x\le R^2\\x\in G\ \mathrm{odd}}}x^{-2}
                     \ll a/m .                                 \tag{8}
$$
For the second estimate sum over doubling intervals from $m$.

Choose absolute constants
$$
 C>\max(1,2/\eta),\qquad D>\max(20,20/\delta,12/\eta,6C/b).
$$
For integers $1\le g\le6L$, $1\le i\le L/b$ set
$M=2^{g+1}3^{i-1}$. For odd $r$ write
$$
 N_r(t)=\#\{x\le t\mid x\in G,\ x\equiv r\bmod M\}.
$$
We claim uniformly that
$$
            N_r(t)=(1+o(1))at/M\qquad(R/3\le t\le R^2).        \tag{9}
$$
We count separately at each marked head, since a stopped label
can change after exit.

For $v\le\sqrt R$ we have $t/v\ge\sqrt R/3$, so $g,i-1$ are
both at most $\eta\log_2(t/v)$ for large $m$. By (3) and (6)
each such $v\in\mathcal V$ contributes
$$
            \frac{t}{2^g3^{i-1}v}(b_v+o(1))
                         =(1+o(1))\frac{t\pi(v)}M .
$$
The binary parameter is $g$ since (6) already prescribes odd
parity. The error is uniform and relative since $b_v\asymp1$
on $\mathcal V$. Heads $v\le\sqrt R$ divisible by three give
at most $\sqrt R$ starts. Above $\sqrt R$, (4) and (7) bound
the total number of arrivals by $O(tR^{-\delta/2})$ and the
omitted $\pi$ mass is $O(R^{-\delta/2})$. Since $b>1/2$,
$6+(\log_2 3)/b<9$ and $M\ll m^9$. Even charging every omitted
start to one class, (5) gives
$$
 \left|\frac{MN_r(t)}{at}-1\right|
       \le o(1)+O\left(m^{10}(R^{-1/2}+R^{-\delta/2})\right)
       =o(1).
$$

## 3. Pulling back one odd return

Let $U_i$ be the sum of $\nabla_i(y)/y$ over marked odd $y\le R$.
Write $[E]$ for an indicator and put $\alpha(x)=3x/(3x+1)$.
Condition on $g_1=g$ in the random offset. It has the form
$2^{-g}(1+3Y)$ where $Y$ uses the remaining $i-1$ gaps.
For residue $y$ we need $x=(2^g y-1)/3$ integral and
$Y\equiv x\bmod3^{i-1}$. For odd $y$ each such $x$ is positive
and odd with $Sx=y$ and gap $g$. Since $3/(2^g y)=\alpha(x)/x$,
$$
            \frac{\Pi_i(y)}y
              =\sum_{Sx=y}\frac{\Pi_{i-1}(x)}x\,\alpha(x).
$$
Subtracting the previous density gives
$$
 U_i=\sum_{x\ \mathrm{odd}}\frac{\Pi_{i-1}(x)}x
       \big(\alpha(x)f(Sx)[Sx\le R]-f(x)[x\le R]\big).          \tag{10}
$$
The parents of each $y$ grow at least geometrically in order
of increasing gap, so this expansion converges absolutely.

The maximum of $2^j$ times the residue probability is bounded by
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]].
With the normalization here,
$$
 K_i=\|\Pi_{i-1}\|_\infty\ll(3/2)^{i-1},\qquad
                   K_i/m\ll(3/2)^{-w(m)}=o(1).                \tag{11}
$$
For each $y\le R$ its parents above $R^2$ have reciprocal sum
$O(R^{-2})$. Their total cost in (10) is $O(m/R)=o(a)$ by (5).
On the remaining range (3) lets us replace $f(Sx)$ by $f(x)$.
Removing $\alpha(x)$ costs $O(aK_i/m)=o(a)$ by (8) since
$1-\alpha(x)=1/(3x+1)$. This is the only step requiring the
diverging precision margin in (11).

## 4. The two cutoffs

It remains to sum $f(x)\Pi_{i-1}(x)/x$ over odd $x\le R^2$
with factor $[Sx\le R]-[x\le R]$. At $g>6L$ a crossing requires
$x>R$ and $2^{-g}R<y=Sx\le R$. There is at most one parent
per $y,g$ and $1/x\ll2^{-g}/y$. The reciprocal sum over this
range of $y$ is $O(1+g)$ even if the lower endpoint is below
one. By (5) and (11) these gaps cost
$$
             O\left(m\sum_{g>6L}(1+g)2^{-g}\right)=o(a).
$$

For $1\le g\le6L$ let $V_g=(2^gR-1)/3$. Both $R$ and $V_g$
lie in $[R/3,R^2]$. The gap condition is
$3x+1\equiv2^g\bmod 2^{g+1}$. Together with $x\equiv u\bmod3^{i-1}$
this specifies one odd class $r\bmod M$. In that class the factor
is $[x\le V_g]-[x\le R]$. By partial summation and (9) the
corresponding signed reciprocal sum over marked starts is
$$
 \frac{N_r(V_g)}{V_g}-\frac{N_r(R)}R
       +\int_R^{V_g}\frac{N_r(t)}{t^2}\,dt
   =\frac aM\big(\ln(2^g/3)+o(1)(1+g)\big).
$$
The integral runs backwards for $g=1$. Here
$\ln(V_g/R)=\ln(2^g/3)+O(1/R)$ and the uniform relative error
in (9) is multiplied by at most $2+|\ln(V_g/R)|$.

Multiply by $\Pi_{i-1}(u)$ and sum over $u\bmod3^{i-1}$.
These weights are nonnegative and sum to $3^{i-1}$. Thus the
gap contributes
$$
              a2^{-g-1}\big(\ln(2^g/3)+o(1)(1+g)\big).
$$
The errors sum to $o(a)$ uniformly. Since
$$
       \sum_{g\ge1}2^{-g-1}\ln(2^g/3)
                 =\ln 2-\tfrac12\ln 3=c,
$$
we obtain $U_i=a(c+o(1))$.

## 5. Restricting the sum

For $i\ge2$ the difference $\nabla_i$ vanishes on multiples of
three, since the first summand in either offset is a unit and
the rest vanish modulo three. Thus by (3) all nonzero terms of
$U_i$ have $P(x)\in\mathcal V$. By
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
at precisions $i-1,i$, for every $A>0$,
$$
           3^{-i}\sum_{u\bmod3^i}|\nabla_i(u)|\ll_A i^{-A}.
$$
Using $A+3$ in this bound shows that $|\nabla_i|>i^{-3}$
holds on a fraction $O_A(i^{-A})$ of a full period.

For each $v\in\mathcal V$ cover $2^{Ci}v<x\le R$ by doubling
intervals $(Y,2Y]$ starting at $Y=2^{Ci}v$. In each residue
modulo $3^i$ count the odd arrivals through $2Y$ by (6) with
$d=0$, $h=i$, using the unique odd lift modulo $2\cdot3^i$.
Indeed $i\le\eta\log_2(2Y/v)$ and $2Y/v$ tends uniformly to
infinity. The count is $O(Y/(3^i v))$ per residue. This also
bounds the count for an incomplete last interval. Since
$1/x\le1/Y$, the absolute cost of each interval is at most
$$
             \frac{O(1)}{3^i v}\sum_{u\bmod3^i}|\nabla_i(u)|
                           \ll_A i^{-A}/v .
$$
There are $O(\ln R)=O(L)$ intervals per head. By (5) the total
loss is $O_A(aL i^{-A})=o(a)$ for $A>1/e$.

For $x\le2^{Ci}v$ the reciprocal weight of all arrivals at $v$
is $O(i/v)$ by (7). Removing $|\nabla_i|\le i^{-3}$ therefore
costs $O(ai^{-2})$ by (5).

To collect the errors, let $E_m$ be the supremum of
$|MN_r(t)/(at)-1|$ in (9) at minimum $m$. Then
$$
 \left|W_i/a-c\right|\ll_A
 E_m+\frac{m^2}R+\frac{(3/2)^i}m+(1+L)m^{-4}
                  +L i^{-A}+i^{-2}.
$$
Here $(1+L)m^{-4}$ also covers extending the main gap sum
to infinity. With $A>1/e$ the right side tends uniformly
to zero, proving (1).

Finally for every $i\le L/b$, an odd $x>\sqrt R$ on the short
list satisfies
$$
           P(x)\ge x m^{-C/b}>R^{1/3}
$$
by the choice of $D$. Count all such heads once, including the
unmarked ones. By (4) and (7) the union in (2) has size
$O(\sqrt R+R^{1-\delta/3})$, giving (2) with $\epsilon=\delta/3$.
