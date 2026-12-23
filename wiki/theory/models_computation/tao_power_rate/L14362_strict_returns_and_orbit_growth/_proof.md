---
name: theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_proof
desc: |
  Expand a strict excursion at each odd branch, sum the signed input
  classes and transfer moving cutoffs to first-passage levels.
  Invert Gaussian averages before separating components. A uniform
  estimate for two cutoffs recovers the missing positive moments.
tags: []
sources: []
created: 2026-12-23T00:44:29Z
updated: 2026-12-23T00:44:29Z
---

# theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]].
The inputs are the tilted minimum law of L13778, the comparison
of three input classes in L13856 and the distinct path bound in
L13858. Write $\beta=\theta-1$ and use brackets for indicators.

## 1. Components and first passages

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
every bounded invariant function $f$, meaning $f(Ty)=f(y)$,
has natural mean
$$
                  \bar f=\sum_A d_A f(y_A),
$$
with any fixed representative $y_A$ per component. Indeed the
first state minimizing $2^{i/128}T^iy$ stays in the component,
and its law on uniform positive starts through a growing bound
converges in total variation to a probability. Thus the densities
sum to one. Each is positive. After an odd departure the image
is prime to three. Starting there, the tilted minimum stays
prime to three and must be odd since the next halving would
reduce the tilted value. Restarting at this minimum gives the
same minimum at date zero, so it lies in the positive support
of the limiting probability.

Put $\tau_j(y)=\inf\{t\ge0:D_t(y)=j\}$ for $j\ge0$, with
$\tau_0=0$ and $\inf\varnothing=\infty$. At finite $t=\tau_j$
write
$$
 Z_j(y)=\theta j/2-\gamma t,\qquad
 P_t(y)=\prod_{\substack{i<t\\T^iy\ {\rm odd}}}
                    (1+1/(3T^iy)).
$$
At every time $t$,
$$
         \log T^t y=\log y+\theta D_t(y)/2-\gamma t+\log P_t(y). \tag{1}
$$
An odd departure from one before a first passage can occur
only on the last step, since the later excesses would alternate
between two levels already reached. At other odd sites the
factor before halving is at most $10/3$. Therefore
$$
     1\le (6/5)y\,2^{-t}(10/3)^{(t+j)/2},\qquad
     \tau_j(y)\ll j+1+\log y                                  \tag{2}
$$
on finite passages. On a path missing one the inequality without
$6/5$ holds at every time with $j=D_t$. Hence $D_t\to\infty$
and every level is reached. Visitors to one reach only finitely
many positive levels.

On an escape the sites are distinct, so
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_proof|L13858, Section 5, (12)]]
gives $\sum_{i\ge0}1/T^iy\ll1$. Thus $P_t$ is bounded and
$Z_j\to+\infty$ by (1), since a nonrepeating positive path tends
to infinity. On an extra cycle of period $n$ and odd count $k$,
$2k-n>0$ by the drift just proved, and $n-\theta k>0$ by (1)
around a lap with $P_n>1$. The excess increases by $2k-n$ per
lap. Thus throughout its basin
$$
                 Z_j(y)=-\frac{n-\theta k}{2k-n}\,j+O_y(1).    \tag{3}
$$

## 2. The strict excursion identity

Let $g$ indicate a fixed union of components, possibly all of
them. For real $s$ and nonnegative integers $t,j$ set
$$
 \begin{aligned}
 H_g(s)&=2^{-s}\sum_{y\le2^s}g(y),&
 F_t^j(s)&=2^{-s}\sum_{y\le2^s}g(y)[\tau_j(y)=t],\\
 Y_s&=3\cdot2^{s-1},&
 \sigma_s(y)&=2^{-s}\left([y\le Y_s+1/2,\ y\equiv2\bmod3]
                            -[y\le Y_s]/3\right).
 \end{aligned}
$$
All starts in the sums are positive integers. For $j,t\ge1$
splitting by the first parity gives
$$
 F_t^j(s)=\tfrac12F_{t-1}^{j+1}(s-1)
       +\tfrac12F_{t-1}^{j-1}(s+\beta)
       +\sum_y\sigma_s(y)g(y)[\tau_{j-1}(y)=t-1].             \tag{4}
$$
Indeed odd starts give exactly the class $2\bmod3$ up to
$Y_s+1/2$ and $g$ is invariant. The boundary values are
$F_0^0=H_g$, $F_t^0=0$ for $t>0$, and $F_0^j=0$ for $j>0$.

For a simple symmetric walk $S$ from zero let
$$
 K_k(r)=\Pr(S_i>0\ (1\le i\le k),\ S_k=r)
       =\frac r k\Pr(S_k=r),\qquad k,r\ge1 .
$$
The formula follows by reflecting paths that touch zero after
the first positive step, or by subtracting the two resulting
binomial counts. Set $K_k(r)=0$ for $k\le0$. The probability
of a first return at $N$ strictly positive in between is
$$
 p_N=4^{-m}\binom{2m-2}{m-1}/m,\qquad
 w_N=\sqrt{\pi m}\,p_N\sim\frac1{2N},                         \tag{5}
$$
by the same reflection on the interior steps and Stirling's
formula.

Let $A_g(b)$ be $2^{-b}$ times the count of strict returns
through $2^b$ weighted by $g$. The mandatory first step is even,
so $A_g(b)=F_{N-1}^1(b-1)/2$. For a log displacement $h$ put
$$
 \begin{aligned}
 S_g(h)&=(\ln2)\sqrt{\pi m}\int_{-\infty}^{\gamma N+h}A_g(b)\,db,\\
 L_h(s,y)&=\sqrt{\pi m}\sum_{\substack{j\ge0\\t=\tau_j(y)<\infty}}
       K_{N-1-t}(j+1)[s+\beta+Z_j(y)\le h].
 \end{aligned}
$$
Then
$$
 S_g(h)=w_N(\ln2)\int_{-\infty}^h H_g(s)\,ds
       +(\ln2)\int_{\mathbb R}\sum_y
                    \sigma_s(y)g(y)L_h(s,y)\,ds .            \tag{6}
$$
To see this, iterate the two half-weight terms in (4) until
first return or time exhaustion. A surviving prefix of $k$ steps
and deficit $r=-D_k>0$ has log ceiling
$s=b-\gamma k-\theta r/2$, since its odd count is $(k-r)/2$.
At a contribution from the last term in (4), $r=j+1$ and
$k=N-1-t$. Substitution in $b\le\gamma N+h$ gives the indicator
in $L_h$. All such prefixes together weigh $K_k(r)$. The only
nonzero boundary terms are first returns at $N$ with ceiling
$b-\gamma N$, giving the first integral. At fixed $N,h$ the
expansion is finite and the source vanishes for $s<-\beta$.

If $W_g(h)$ denotes the sum of $\sqrt{\pi m}\,g(x)/x$ over
strict returns through $X2^h$, direct integration also gives
$$
        W_g(h)=S_g(h)+\sqrt{\pi m}\, A_g(\gamma N+h).           \tag{7}
$$
Indeed $S_g$ assigns the weight
$\sqrt{\pi m}\,g(x)(1/x-2^{-\gamma N-h})$ to each such start.

## 3. Cancellation before integration

The binomial estimate
$$
 K_k(r)\ll r k^{-3/2} e^{-a r^2/k}\ll r^{-2}                 \tag{8}
$$
holds with absolute $a>0$. For instance, the central mass is
$O(k^{-1/2})$ by Stirling and successive masses at $r,r+2$
have ratio $(k-r)/(k+r+2)$ in the outward direction.
The sum defining $L_h$, even without its indicators, satisfies
$$
                  L_h(s,y)\ll\sqrt{1+\log y}.                \tag{9}
$$
When $N\ll1+\log y$ sum $r^{-2}$. Otherwise take the threshold
on $N/(1+\log y)$ large enough that (2) gives $k\ge N/2$ at
$j\le a'N$ for small absolute $a'>0$. Sum the Gaussian estimate
there and $r^{-2}$ for $j>a'N$. These bounds also show that
for fixed $y$ the part with $j>M\sqrt N$ has vanishing upper
limit as $M\to\infty$.

The bound (9) alone is insufficient since the absolute mass
of $\sigma_s$ does not decay. First take $g=1$. For large $s$
put $b=\log Y_s$, $d=\lfloor b/2\rfloor$. Terms with $t\le d$
use only $y\bmod2^d$. Indeed adding $2^d$ preserves all $d$
parities by induction and changes the endpoint by $3^{J_d}$.
Thus the two lifts to the next power of two have opposite next
parities, so every word occurs once per complete block of $2^d$.
Over complete blocks of $3\cdot2^d$ the two signs in $\sigma_s$
through $Y_s$ cancel for these early terms.

All later first passages together are determined by
$$
              \big(D_d,\max_{0\le i\le d}D_i,T^d y\big).
$$
Only levels above the recorded maximum can qualify, and the
endpoint determines the future. By
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
the signed law of this triple through $Y_s$ has first norm
$O_B(b^{-B})$ for every $B>0$, with the fixed normalization
factor $Y_s/(3\cdot2^s)=1/2$. The incomplete early block
and half-unit endpoint cost $O(\sqrt{1+s}\,2^{d-s})$ by (9).
Consequently, uniformly in $N,h$,
$$
 \left|\sum_y\sigma_s(y)L_h(s,y)\right|
         \ll_B (1+s_+)^{-B}\quad(s\ge-\beta)                 \tag{10}
$$
for every $B>0$, by using the class bound at a higher power.
This integrable domination for $B>1$ survives differences and
probability averages of ceilings.

For general $g$ the late terms still depend only on the triple,
since $g(y)=g(T^dy)$. The early cancellation may fail. For
$h\le N^{2/3}+O(1)$ use instead $d=\lfloor b^{1/4}\rfloor$
at large $s$. The class estimate at this depth follows from
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856, proof Sections 1 to 3]].
In detail, for $1\le d\le b/2$ its (6) has error $O(2^d/Y_s)$
and progression norms at most $1+3\cdot2^d/Y_s$. Under fair bits
the part with fewer than $d/4$ ones is exponentially small in
$d$. For each larger odd count $p$, the retained gap law has
weight at most one depending on its total, so (7) there with
power $B+1$ costs $O_B(p^{-B-1})$. Summing gives
$O_B(d^{-B}+2^d/Y_s)$ for the triple. Thus the signed late
terms retain integrable domination.

For each early time $0\le t\le\min(d,N-2)$ cover the starts
through $Y_s+1/2$ by complete blocks of $2^d$. The absolute
source mass of $\{\tau_j=t\}$ is bounded by a constant times
its fair probability $\Pr(\tau_j^*=t)$. Inserting a fair
downstep immediately after the positive prefix gives
$$
       \sum_{j\ge0}K_{N-1-t}(j+1)\Pr(\tau_j^*=t)\le 2p_N.
$$
Indeed the inserted step costs $1/2$ and leaves deficit $j$.
The remaining $t$ steps must first hit zero from $j$, which
has the stated probability by symmetry. This includes $j=t=0$.
By (5) the scaled early sum is $O((1+d)/N)$. It vanishes
unless $s\le h+\gamma d-\beta$, so its integral over large $s$
is $O(N^{-1/6})$. On bounded $s$ use (9). At fixed $s$ the
early terms tend to zero, by (8) at bounded $j,t$. This
justifies passage to the limit for the two smaller ceilings
also with the component restriction.

## 4. The two masses

Use one of the displacements
$$
           h=-z\sqrt N\ (z\ge0),\qquad N^{2/3},\qquad
                  (1-\gamma)N ,
$$
each allowing a bounded additive shift. In the third case take
$g=1$. For each fixed $s,y$ a visitor to one gives a vanishing
contribution to $L_h$ by (8). On a miss put $r=j+1$,
$u=r/\sqrt N$, $k=N-1-\tau_j$. For bounded $u$, (2) gives
$k=N+O_y(\sqrt N)$, and $k\equiv r\bmod 2$ since $\tau_j\equiv j$.
By Stirling, uniformly in this range,
$$
             \sqrt{\pi m}\, K_k(r)
                =\frac{u e^{-u^2/2}+o_y(1)}{\sqrt N}.         \tag{11}
$$
The parity factor in the binomial mass is two. Every level
qualifies by parity, so the spacing of $u$ is $1/\sqrt N$.
The tail after (9) allows passage to a Rayleigh integral.

For the two upper displacements all bounded $u$ pass eventually
because $Z_j\le\beta j$. At $-z\sqrt N$ the sum on escape
tends to zero even for $z=0$, since $Z_j\to+\infty$. In an extra
cycle basin, (3) gives the integral over $u>z/|t_A|$. The
possible boundary has zero Rayleigh mass. Thus $g(y)L_h(s,y)$
has an invariant limit $f(y)$ independent of $s$. It is $g$
times the indicator of missing one at the upper displacements.
At the lower displacement it equals
$g\,e^{-z^2/(2t_A^2)}$ in $A\in\mathcal C$ and zero elsewhere.

For any such limit write $H_f(s)=2^{-s}\sum_{y\le2^s}f(y)$.
Splitting the input by parity and using invariance gives
$$
    \sum_y\sigma_s(y)f(y)
       =H_f(s)-\tfrac12 H_f(s-1)-\tfrac12 H_f(s+\beta).
$$
Integrating up to $M$ yields
$$
 \tfrac12\int_{M-1}^M H_f(s)\,ds
       -\tfrac12\int_M^{M+\beta}H_f(s)\,ds
                   \longrightarrow \gamma\bar f .           \tag{12}
$$
By Section 3 and dominated convergence after summing the signs,
the second integral in (6), including its factor $\ln 2$, tends
to $c\bar f$. The fair term vanishes at the two smaller ceilings.
At the largest it tends to $(1-\gamma)(\ln2)/2=\ln(3)/4$ by
(5) and $H_1(s)=1+O(2^{-s})$ for $s\ge0$.

The same limits hold for $W_g(h)$. Indeed for every fixed $a>0$
$$
             S_g(h)\le W_g(h)\le S_g(h+a)/(1-2^{-a}).
$$
Take $m\to\infty$ before $a\to\infty$. In particular, the
cumulative mass through $X2^{-z\sqrt N}$ tends to
$c\sum_{A\in\mathcal C}d_Ag(y_A)e^{-z^2/(2t_A^2)}$. This
continuous tail vanishes as $z\to\infty$ by summability and
gives the asserted weak limit on $(-\infty,0]$. Subtract its
mass at $z=0$ from the limit through $U$ to obtain the mass
on $(0,\infty)$. This proves (1) of the statement. Positivity
of each $d_A$ gives the zero measure criterion.

## 5. Moving tests on the positive side

For each escaping component use one fixed $y_A$. For $j\ge1$ put
$$
        v_{A,j}=(Z_j(y_A)/j)_+,\qquad
        0\le v_{A,j}\le\beta,\qquad
        v_{A,j+1}\le v_{A,j}+\frac{\beta}{j+1}.              \tag{13}
$$
Indeed $\tau_{j+1}\ge\tau_j+1$ implies
$Z_{j+1}-Z_j\le\beta$. On $[0,\infty)$ define
$$
   \nu_N=c\sum_{j\ge1}\frac jN e^{-j^2/(2N)}
            \sum_{A\in\mathcal E}d_A\,\delta_{jv_{A,j}/\sqrt N}.
                                                                    \tag{14}
$$
We show that on each bounded continuous test this measure
differs by $o(1)$ from the restriction of $\mu_m$ to $z>0$,
viewed on $[0,\infty)$ so that mass can approach zero.

Let $f$ be nondecreasing and Lipschitz, zero through zero and
one from one onwards. For $h\ge0$, $r\to\infty$ and
$h+r=o(N^{2/3})$, average $S_1(N^{2/3})-S_1(h+tr)$ against
$df(t)$ on $[0,1]$. This gives
$$
       \int_{z>0}f((z\sqrt N-h)/r)\,d\mu_m(z)+o(1).          \tag{15}
$$
Indeed replacing $S_1$ by $W_1$ gives the integral exactly.
At the upper end the error tends to zero by Section 4. At
the lower end its fraction of the reciprocal weight at $x$
is bounded, for $a=\log(x/X)-h$, by
$$
       \int_{0\le t\le1,\ rt\ge a}2^{a-rt}\,df(t)
                       \le\frac{\|f\|_{\rm Lip}}{r\ln 2}.
$$
Here $\|f\|_{\rm Lip}$ is the Lipschitz constant. The total
mass through $U$ is bounded.

In (6) the fair term of the difference is $O(N^{-1/3})$.
For fixed $s,y$, at bounded $(j+1)/\sqrt N$ the upper
indicator passes eventually on a miss. The averaged difference
of indicators is $f((Z_j+s+\beta-h)/r)$. The fixed shift
$s+\beta$ costs $o_{s,y}(1)$ in the sum by (9).
Use (11), the tail after (9) and (3). The local sum tends to
zero on eventual cycles. On escape it equals, up to $o_{s,y}(1)$,
$$
      B_N(y)=\sum_{j\ge0}\frac{j+1}{N}e^{-(j+1)^2/(2N)}
                                     f((Z_j(y)-h)/r).
$$

On any subsequence extract a further one where these bounded
sums converge for all fixed escaping $y$ simultaneously.
Their limit, extended by zero to all other starts, is invariant.
Indeed if the first step changes $D$ by $\epsilon=\pm1$, then
$\tau_j(y)=1+\tau_{j-\epsilon}(Ty)$ for $j\ge2$. This shifts
$Z$ by a constant. Shifting the unimodal weights by one costs
$O(N^{-1/2})$ in sum norm. The remaining change of the argument
of $f$ costs $O(1/r)$. Apply (10) to the averaged difference,
then (12) to this invariant limit. Since the component masses
sum to one, (15) differs by $o(1)$ from
$$
                       c\sum_{A\in\mathcal E}d_A B_N(y_A)
$$
on the extracted subsequence and hence on the full sequence.

Replace $j+1$ by $j$ in the weights with the same sum norm
error. For $0\le a<b$ take $h=a\sqrt N$, $r=(b-a)\sqrt N$
and $f(t)=\min(1,\max(0,t))$. This proves the comparison
with (14) for every linear ramp on $[a,b]$, since negative
$Z_j$ and zero have the same test value. It holds for constants
by Section 4 and the Rayleigh integral. By (13) the measures
$\nu_N$ have uniform Gaussian tails. Ramps far to the right
give tightness also for the positive restrictions. Approximation
by piecewise linear functions on compact intervals, extended
constantly to the right, gives the comparison on every bounded
continuous test, including tests nonzero at zero.

## 6. Recovering individual growth rates

The negative restriction already converges. Hence convergence
of $\mu_m$ is equivalent to convergence of $\nu_N$. To subtract
the negative restriction from a convergent sequence, extend
each test on $[0,\infty)$ constantly to the left.

On an escape (1) gives
$$
        \frac{\log T^t y}{t}
              =\frac{\theta D_t(y)}{2t}-\gamma+O_y(1/t).
$$
Thus existence of either orbit limit is equivalent to that of
the other. Both exist on every eventually periodic orbit.
A limiting escape rate $\lambda_A$ gives
$D_t/t\to 2(\gamma+\lambda_A)/\theta>0$, so at $t=\tau_j$,
$$
          v_{A,j}\longrightarrow
             \frac{\theta\lambda_A}{2(\gamma+\lambda_A)} .
$$
Riemann sums in (14) and truncation to finitely many components
give the escaping contribution to the claimed mixture, including
its possible atom at zero.

For necessity take moments of **$\nu_N$**. Its Gaussian bound
gives uniform integrability at every fixed order. If $\nu_N$
converges then for each integer $k\ge1$, with
$M_k(j)=\sum_{A\in\mathcal E}d_Av_{A,j}^k$, there is a constant
$b_k$ such that at $r=\sqrt{2m}$,
$$
 \frac1r\sum_{j\ge1}(j/r)^{k+1}e^{-(j/r)^2/2} M_k(j)
       \longrightarrow b_k\int_0^\infty u^{k+1}e^{-u^2/2}\,du .       \tag{16}
$$
The left side is the $k$th moment divided by $c$.

We first remove the averaging over levels. From any sequence
$L\to\infty$ of real scales, extract a vague subsequential
limit of $L^{-1}\sum_j M_k(j)\delta_{j/L}$ on $(0,\infty)$.
Since $0\le M_k(j)\le\beta^k$, the uniform mesh gives a limit
$g(u)\,du$ with $0\le g\le\beta^k$. For each $t>0$ choose
integers $m$ with $\sqrt{2m}/L\to t$. Multiplying (16) by
$(r/L)^{k+2}$ gives
$$
        \int_0^\infty u^{k+1}e^{-u^2/(2t^2)}(g(u)-b_k)\,du=0 .
$$
The bounded mesh estimates control the small interval at zero
and the Gaussian tail uniformly along this sequence. Put
$w=u^2$ and use $1/(2t^2)=1,2,\ldots$. The finite signed
measure $w^{k/2}e^{-w}(g(\sqrt w)-b_k)\,dw$ annihilates every
polynomial in $e^{-w}$. Push it to $[0,1]$ and use polynomial
density to get $g=b_k$ almost everywhere. Thus for all $0<a<b$,
$$
            L^{-1}\sum_{aL<j\le bL}M_k(j)\longrightarrow (b-a)b_k .
$$
By (13), $M_k(j+1)-M_k(j)\le k\beta^k/(j+1)$. An excess over
$b_k$ by a fixed amount persists at half that size on a short
proportional interval immediately **before** $j$. A deficit
persists immediately **after** $j$. Either along unbounded $j$
contradicts the interval limit with $L=j$. Hence $M_k(j)\to b_k$.

Now remove the averaging over components. The zeroth moment
is constant, so all moments of
$\sum_{A\in\mathcal E}d_A\delta_{v_{A,j}}$ converge. Polynomial
approximation on $[0,\beta]$ gives a weak limit. Each cluster
point of $v_{A,j}$ for one fixed $A$ has limiting mass at least
$d_A>0$, by testing shrinking neighborhoods along a subsequence.
There are only finitely many such points. Two or more would
force infinitely many upward crossings between consecutive
cluster points. By (13) the upward steps tend to zero in size,
giving a further cluster point in the gap. Thus $v_{A,j}$
converges for each $A$.

On each escape $Z_j\to+\infty$, so $Z_j/j$ itself converges.
Hence $\tau_j/j$ has a finite limit at least one and
$\tau_{j+1}-\tau_j=o(j)$. Between these records,
$|D_t-j|\le\tau_{j+1}-\tau_j$, giving convergence of $D_t/t$
at every date. Fixed shifts preserve the limits, so this
holds on the entire component. This proves (2) of the statement.

## 7. The cutoff contribution

Write $S(h)=S_1(h)$ and $H(h)=\sqrt{\pi m}\,A_1(\gamma N+h)$,
so $W_1(h)=S(h)+H(h)$ by (7). We first prove, uniformly for
$h'\ge h=v\sqrt N$, $v\ge1$, and each $D>0$, that
$$
    S(h')-S(h)
       =w_N(\ln 2)(h'-h)+O_D(e^{-\eta v^2}+N^{-D})             \tag{17}
$$
with absolute $\eta>0$. In the fair term of (6) the floor
costs $O(w_N2^{-h})$. For the signed integral a changed
indicator requires $s+\beta+Z_j(y)>h$. At $s\le h/2$ this
forces $l=j+1>h/(2\beta)$ since $Z_j\le\beta j$. At such levels
(8) gives, for $1\le k\le N$,
$$
  \sqrt{\pi m}\,K_k(l)\ll
       \frac lN(N/k)^{3/2}e^{-a l^2/k}
       \ll \frac lN e^{-a l^2/(2N)} .
$$
Indeed $l^2/N$ is bounded below by a positive constant.
Each $y$ has at most one first passage per level. Summing over
these levels, then using the uniformly bounded absolute mass
of $\sigma_s$ at each $s$, gives $O(e^{-a'v^2})$ for some
$a'>0$. Independently (10) bounds the signed sum for the
difference by $O_B((1+s_+)^{-B})$ at every $s\ge-\beta$.
Integrate the geometric mean of the two bounds up to $h/2$,
then the second alone above $h/2$, with $B>2D+3$.
This proves (17).

The unnormalized count is nondecreasing. Integrating on either
side of $h$ gives, for $0<q\le1$,
$$
       \frac{S(h)-S(h-q)}{2^q-1}
          \le H(h)\le\frac{S(h+q)-S(h)}{1-2^{-q}} .
$$
For $v\ge2$ take $q=\min(1,e^{-\eta v^2/8}+N^{-D})$.
Use (17) with power $2D$ and $(h-q)/\sqrt N\ge v/2$.
The errors divided by $q$ are $O_D(e^{-\eta v^2/8}+N^{-D})$.
The main terms equal $w_N+O(w_N q)$ by expansion of the
denominators. Therefore $H(h)=w_N+O_D(e^{-\eta v^2/8}+N^{-D})$.
Subtract (7) at $v\sqrt N$ from (7) at $V\sqrt N$ to obtain
$$
         \mu_m((v,\infty))=a_N(V-v)+
                  O_D(e^{-\alpha v^2}+N^{-D}),\qquad 2\le v\le V ,
$$
where $a_N=\sqrt N w_N\ln 2$ and $\alpha=\eta/8$.

Finally fix $p>0$. On the bounded test $\min(z_+,K)^p$ for
fixed $K\ge2$, the positive part of $\mu_m$ agrees with
$\nu_N$ up to $o(1)$ by Section 5. The measure with density
$a_N$ on $[0,V]$ has mass $o(1)$, so subtracting it preserves
this comparison. For the excess above $K^p$, integrate the
tail differences against $pv^{p-1}\,dv$ from $K$ to infinity.
The error is bounded by a Gaussian tail tending to zero with
$K$ and $O_D(N^{-D}V^p)$, using also the Gaussian bound for
$\nu_N$. Take $D>p/6$, then let $N$ and finally $K$ grow. Thus
$$
       \int z_+^p\,d\mu_m
             =\int z^p\,d\nu_N+\frac{a_N V^{p+1}}{p+1}+o(1).
$$
On every subsequence with weak limit $\mu$ for $\mu_m$, the
first term on the right tends to $\int z_+^p\,d\mu$ by
Sections 5 and 6 and uniform integrability for $\nu_N$.
Equation (5) gives the claimed asymptotic for the second term.
At $p=2$ it tends to $\ln(2)/6$, even if the weak limit is zero.
