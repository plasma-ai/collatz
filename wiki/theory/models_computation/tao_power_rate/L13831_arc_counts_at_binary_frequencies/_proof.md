---
name: theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies/_proof
desc: |
  Distinct jumps give the finite count. Dense families
  force large multiplicities. A local smoothing estimate
  then charges a fixed cost for each passage through a
  half integer at a single frequency cutoff.
tags: []
sources: []
created: 2026-12-13T10:10:14Z
updated: 2026-12-13T10:10:14Z
---

# theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies/_proof

[[theory/models_computation/tao_power_rate/L13831_arc_counts_at_binary_frequencies/_index|..]]

***

## Endpoints and limiting arcs

Use $b_n(x)$ and $b(x)$ from
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof|L13830 (3)]].
Thus the intervals before projection have ordinary
coordinates $[x,x+b_n(x))$ with $0<b_n(x)\le1/3$ for
$x\in E_{n+1}$, $x>1$. Formula (1) follows by integration
in the logarithmic coordinate.

At the target $v$ let $y=x_n(v)$. Then
$$
           x+b_n(x)=\frac{2^{H_{n+1}(x)-H_n(y)}y}{3}.         \tag{3}
$$
All left endpoints are distinct modulo powers of two
since the $x$ are distinct odd integers. All right
endpoints are distinct in the same sense since $y$
determines $v=S^n y$. Their valuations at three are
$-1$, whereas the left endpoints have valuation zero.
Thus the projected arcs have $2(2\cdot3^{n+1}-1)$
different endpoints. A finite family of arcs with
distinct endpoints gives a limiting mean square equal
to the number of endpoints. Expand the square in (1).
Each diagonal term gives one and each cross term
averages to zero by a geometric sum.

Let $f$ count the corresponding arcs for the permanent
sources $x>1$, with widths $b(x)$ in ordinary coordinates.
By L13830 (4) the arcs from $x>Y$ have total length
$O(Y^{-1/80})$ uniformly for $f_n$ and $f$. Every fixed
source stabilizes. Thus $f_n\to f$ in $L^1$ and the inner
limit in (2) is $A_f(K)$.

Use [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|the levels of L13828]].
On each component missing one the permanent sources
are the unique minimizers $x_j$ at the successive odd
levels, one per level modulo the period in a cyclic
component. With their shortcut labels $h_j$ write
$B_j=2^{h_j}x_j/3^j$. L13828 (5) gives
$$
       x_j+b(x_j)=x_j B_{j+1}/B_j
                    =2^{h_{j+1}-h_j}x_{j+1}/3 .              \tag{4}
$$
In particular the successor here is the next level
minimizer. The argument for (3) still separates all
endpoints, since passing to the next level permutes
the permanent sources. If $p<\infty$, there are $p$
arcs and $A_f(K)\to 2p$ by the finite calculation.

## Unbounded multiplicity

If $p=\infty$, the left endpoints of the permanent
arcs remain dense after any finite deletion. Indeed
on escape $B_j$ has a positive finite limit as
$j\to+\infty$ by L13828. Thus $\log_2 x_j$ modulo
one approaches the rotation sequence
$j\log_2 3+\mathrm{constant}$ in circle distance.
The step is irrational.

For infinitely many extra cycles take components
avoiding any prescribed bounded set of units. The
error from rotation at each step in (4) is
$\log_2(1+b(x_j)/x_j)$, uniformly small on these
components. For any open arc a finite segment of the
irrational rotation meets a smaller arc with closure
inside it from every initial point, by density and
compactness. Use that length in a component where
the sum of errors over this many steps is smaller
than the margin, allowing repeated turns of a cycle.
This proves the density assertion also in this case.

Each arc has positive length. Inside any open arc
choose a left endpoint, then restrict to an open
subarc covered by its interval. Repeat with a new
left endpoint each time. This proves that $f$ is
essentially unbounded.

## A local estimate for the integer count

Let $u$ be $f_n$ or $f$. On any arc $I$ of length
$a\le1$ split $u=v+w$ at $X=D/a$, $D\ge2$, keeping
the starts $x\le X$ in $v$. Let $\nu_+$ count the
left endpoints of $v$. For this same split, on every
translate $J$ of $I$,
$$
       \int_J w\ll a D^{-\sigma},\qquad
       \nu_+(J)\ll D,\qquad \sigma=1/80.                      \tag{5}
$$
On a shell $Y<x\le2Y$, $Y\ge X$, arcs have length
$O(1/Y)$. Those meeting $J$ must start in a bounded
number of ordinary intervals of length $O(aY)$ by
rescaling the exponential on one period. L13830 (1)
therefore bounds their total length by
$O(a(aY)^{-\sigma})$. For permanent sources the
same count follows by taking a late enough finite
row for each finite interval. Sum over dyadic $Y$
starting at $X$. For the second assertion normalize
each odd $x\le X$ to $[1,2)$ by a power of two.
The results are distinct points on a dyadic grid
of step $2^{-\lfloor\log_2 X\rfloor}\ge1/X$.
Taking logs preserves separation up to an absolute
factor, including across the seam.

Use two nonnegative kernels $\phi,\psi$ of integral
one on the real line with Fourier transforms supported
in $[-1,1]$. Require $\psi'$ integrable and
$$
       \int_{|t|\ge |z|}\phi(t)\,dt\ll\psi(z).
$$
For example with $\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)$
and value one at zero, normalize
$\operatorname{sinc}^4(t/4)$ and
$\operatorname{sinc}^2(t/2)+\operatorname{sinc}^2((t-1)/2)$,
respectively. The supports follow by convolution of
interval transforms. The second kernel is bounded below
by a positive constant times $(1+t^2)^{-1}$ by the
complementary squared numerators.

Periodize $K\phi(Kt)$ and $K\psi(Kt)$ to $\phi_K$ and
$\psi_K$. Put $g=\phi_K*u$, $q=\psi_K*u$. We claim
$$
 \frac1a\int_I|g-u|\ll
         D^{-\sigma}+\frac{D}{Ka}
                  +\frac1{Ka}\int_I|q'| .                     \tag{6}
$$
For the finite step function $v$ with derivative measure
$dv$, almost everywhere
$$
        |v-\phi_K*v|\ll K^{-1}\psi_K*|dv|.
$$
Indeed on the periodic lift charge the difference
between $v(t)$ and $v(t-z)$ to each intervening
jump. On integration against $K\phi(Kz)$ the weight
at distance $d$ is at most the kernel tail beyond
$Kd$, hence $O(\psi(Kd))$. Sum over all lifts.

The signed derivative is $\nu_+$ minus the counting
measure of right endpoints, so $|dv|\le2\nu_+-dv$.
Consequently
$$
 \begin{split}
 \int_I\psi_K*|dv|
 &\le 2\int_I\psi_K*\nu_+ +\int_I|q'|
                   +\int_I (|\psi_K'|*w)\\
 &\ll D+\int_I|q'|+KaD^{-\sigma}.
 \end{split}
$$
Use (5) on translates and $\|\psi_K'\|_1\ll K$.
Also $\int_I(w+\phi_K*w)\ll aD^{-\sigma}$ by (5).
These bounds give (6) without any assumption on the
spacing of right endpoints.

## The cost of a passage

Parseval and the frequency supports give
$$
             \int_0^1 (|g'|^2+|q'|^2)\le4K A_u(K).             \tag{7}
$$
Every passage of $g$ between $m+1/4$ and $m+3/4$,
in either direction for an integer $m$, costs at least
$c_1 K$ in the integral for an absolute $c_1>0$.
Take a subarc $I$ of length $a$ between the two
values on which $g$ stays in the band. Fix $D$ large,
then $R$ large, so the first two terms on the right
of (6), including their constants, sum to at most
$1/8$ when $Ka\ge R$.

If $Ka<R$, Cauchy–Schwarz gives
$\int_I|g'|^2\ge1/(4a)> K/(4R)$. Otherwise
$|g-u|\ge1/4$ almost everywhere on $I$ by integrality.
Thus (6) forces $\int_I |q'|\gg Ka$, giving
$\int_I|q'|^2\gg K^2 a\ge RK$ by Cauchy–Schwarz.
This proves the asserted cost. In particular (7)
bounds the number of disjoint passages by an absolute
multiple of $A_u(K)$.

For $u=f$ as $K\to\infty$, and for $u=f_n$ as
$n,K\to\infty$ independently, $g$ tends to $f$ in
$L^1$. Indeed $\phi_K$ is an approximate identity
and convolution contracts the error from $f_n-f$.
If $p=\infty$ the maximum of $g$ must tend to infinity
since $f$ is essentially unbounded. The mean stays
bounded. Hence the number of disjoint passages tends
to infinity. This gives both conclusions of (2) in
this case.

For $0<p<\infty$ take pairwise disjoint small
neighborhoods of the $2p$ jumps of $f$. On the two
sides of each jump the constant values differ by one.
The $L^1$ convergence forces a passage in every such
neighborhood for all sufficiently large $n,K$. This
proves the joint lower bound, which is immediate for
$p=0$. Finally the joint lower limit is at most the
iterated limit by choosing a sufficiently late row
at each fixed $K$.
