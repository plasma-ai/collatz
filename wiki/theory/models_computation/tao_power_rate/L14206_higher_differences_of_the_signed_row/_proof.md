---
name: theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_proof
desc: |
  Split the first departure at a finite cutoff. Apply a
  differenced fair walk kernel along each orbit and telescope
  its Gaussian primitive. Use cancellation modulo three on a
  clipped residual to replace starts by tilted minima.
tags: []
sources: []
created: 2026-12-22T23:08:39Z
updated: 2026-12-22T23:11:08Z
---

# theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|L14206]].
The first departure introduces a signed weight on its image.
The weight is only conditionally summable. We use the joint
residue estimate of L13897 twice, to extend the row beyond
one period and to sum errors after replacing each image by
its tilted minimum. L13778 gives the limiting law of that
minimum. All infinite sums over positive integers below are
in increasing order.

## 1. The two cutoff terms

Put $n=2N$ and let $p_m(u)$ be the probability that $m$ fair
independent signs sum to $u$. Use $p_0(u)=[u=0]$ and $p_m=0$
for $m<0$. Define
$$
 q=p_{n-2}(2),\qquad
 W_N^\pm(y)=\sum_{t=2}^{n-1}s_t(y)p_{n-1-t}(Z_t(y)\pm1),
 \qquad W_N=W_N^+ .
$$
Temporarily suppress $N$ on the two weights. Pointwise,
$$
 \sigma_N(x)=q s_2(x)+[x\text{ odd}]W^+(Tx)
             +[x\text{ even}]W^-(Tx)
             -\tfrac12(W^+(x)+W^-(x)).                         \tag{4}
$$
Indeed the chosen child contributes the sum of
$s_t(x)p_{n-t}(Z_t(x))$ from $t=3$ through $n$. Averaging
the two weights at $x$ convolves with one fair sign, giving
the same summands from $t=2$ through $n-1$. At $t=2$ the
summand is $q s_2$ since a nonzero sign requires $Z_2=\pm2$.
For $n=2$ both sides vanish.

Over a period of length $2^a$ the first $a$ parities run
once through all binary words. Adding $2^a$ preserves these
parities and adds $3^{J_a}$ to the endpoint, giving opposite
next parities on the two lifts. This proves the assertion by
induction. In particular $\sigma_N$ is periodic with mean
zero by sign reversal. Each $W^\pm$ has period $2^{n-1}$.
On a period, each summand in $W^\pm$ has mean equal to the
expectation of $s_t$ times the indicator that the total of
$n-1$ fair signs is $\mp1$. Conditional on this total each
sign has mean $\mp1/(n-1)$ by exchangeability. Thus the
period means of $W^\pm$ are
$$
       \mp\frac{n-2}{n-1}p_{n-1}(1)=\mp q
$$
by the binomial formula.

Write
$$
 h(y)=\frac{3[y\equiv2\bmod3]}{2y-1}-\frac1{2y}
     =\frac{3[y\equiv2\bmod3]-1}{2y}+O(y^{-2}).
$$
For $X\ge1$ put $Y=(3X+1)/2$. Sum (4) with weight $1/x$
through $X$. The even child has weight $1/(2y)$ through
$X/2$. The odd child has weight $h(y)+1/(2y)$ through $Y$.
Thus exactly
$$
 \begin{aligned}
 \sum_{x\le X}\frac{\sigma_N(x)}x
   &=q\sum_{x\le X}\frac{s_2(x)}x+\sum_{y\le Y}h(y)W^+(y)\\
   &\quad+\frac12\sum_{X<y\le Y}\frac{W^+(y)}y
          -\frac12\sum_{X/2<y\le X}\frac{W^-(y)}y .
 \end{aligned}
$$
The last line tends to $-q\ln(3/2)/2-q\ln2/2$ by the two
means. The leading numerator of $h$ times $W^+$ has mean zero
over $3\cdot2^{n-1}$ by coprimality. Hence its harmonic series
converges. The sign $s_2$ is positive on $3\bmod4$, negative
on $0\bmod4$ and zero otherwise. We have proved
$$
 \widetilde D_N:=\sum_{x\ge1}\frac{\sigma_N(x)}x
       =\beta q+\sum_{y\ge1} h(y) W_N(y),\qquad
 \beta=\sum_{j\ge0}\left(\frac1{4j+3}-\frac1{4j+4}\right)
                       -\frac{\ln3}{2}.                         \tag{5}
$$

## 2. Cancellation on intervals and the end of the row

We use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1),(2)]]
with step one, modulus three and any fixed inverse power.
On an interval of length $D$ at any time $r\ge(\log_2 D)/40$
the observation is the pair $(T^r y,J_r(y))$. Prescribing
one starting residue changes its law in sum of absolute
differences by $O_A((\log_2 D)^{-A})$. Its joint law with
the residue has the same error from the product with a uniform
residue. The fixed modulus is in the allowed range for large $D$.

For $I$ any subinterval of $[2^l,2^{l+1})$, $r\ge l/40$ and
$|g|\le1$ determined by this pair, it follows that
$$
                 \left|\sum_{y\in I}h(y)g(y)\right|
                       \ll_A (1+l)^{-A}.                         \tag{6}
$$
Indeed the leading numerator of $h$ has mean zero modulo three.
On subintervals of length $D\ge2^{l/2}$ the joint estimate
bounds its sum against $g$ by $O_A(D(1+l)^{-A})$. On shorter
intervals use $O(2^{l/2})$. Partial summation against $1/(2y)$
and summation of the $O(y^{-2})$ remainder give (6).

We next prove for every fixed $A>0$ that
$$
                      D_N-\widetilde D_N=O_A(N^{-A}).             \tag{7}
$$
Let $M=2^n$. It suffices to bound every partial sum of $\sigma_N$
through $L\le M$ by $O_A(Mn^{-A})$. Indeed the full period has
sum zero, so the bound persists beyond $M$ and partial summation
applies to the tail with weight $1/x$. For $L<M n^{-A-1}$ the
length suffices.

For larger $L$, average first on the integers through $L$.
Replace the first $r=\lfloor n/4\rfloor$ steps in succession
by fair choices with a new uniform interval after each choice.
At a node at depth $i<r$ retain the odd count of the chosen
prefix. If the current interval ends at $H$, the two child
intervals end at
$$
                  \lfloor H/2\rfloor,\qquad
                  \lfloor(3H+1)/2\rfloor .
$$
The even conditional law is already uniform. The odd law is
uniform on the class $2\bmod3$ in its interval. From that
child the pair at time $n-i-3$ determines the remaining count
up to the last two departures and their two bits. Thus the
conditional estimate above removes the residue constraint for
the continuation of $\sigma_N$. Indeed all child lengths have
binary logarithm between $n/2$ and $2n$ for large $n$, by
iterating the two endpoint bounds at most $r$ times, and
$n-i-3\ge n-r-2$. Replacing the branch probabilities by
halves costs $O(1/H)$. The uniform errors $O_A(n^{-A-2})$
average over the nodes of each level and then sum over $r$
levels.

At depth $r$ after $j$ odd choices the length is
$L3^j2^{-r}(1+O(n2^{-n/2}))$, by accumulating the relative
rounding errors. For $j\ge r/3$ this covers exponentially
many periods of length $2^{n-r}$, since $L/M\ge n^{-A-1}$.
Replacing the continuation average by its period mean costs
exponentially little. The fair probability of $j<r/3$ is
exponentially small by the binomial tail bound. Averaging
the period means over all fair prefixes gives the full fair
mean zero. This proves the partial sum estimate and (7).
For any fixed difference order the finitely many shifted errors
also satisfy (7) with arbitrary $A$.

## 3. The differenced walk kernel

Before the first visit to one, each odd departure is at least
three. For all finite $t\le\tau(y)$ we have
$$
 1\le T^t y\le y\,2^{-t}(10/3)^{J_t(y)},\qquad
 Z_t(y)\ge\lambda t-(1+\lambda)\log_2 y,\qquad
 \lambda=\frac2{\log_2(10/3)}-1>0 .                              \tag{8}
$$
If $y$ is a head, $T^t y\ge 2^{-t/128}y$, so in (8) we can
use $Z_t(y)\ge\kappa t$ with
$\kappa=(1+\lambda)(127/128)-1>0$. After a hit $s_t=0$ for
$t>\tau$ with $t\ge2$. This includes $t=\tau+1$ on a first
entry from two. The start one alternates from time zero.

For positive real $N$ let
$$
 L_N(u)=\partial_u\Psi_N(u)=\frac{e^{-u^2/(4N)}}{\sqrt{\pi N}} .
$$
At integer $N$, for $1\le t\le N$, $u\equiv t+1\bmod2$ and
fixed integers $k,A\ge0$ we claim
$$
 \left|\Delta^k p_{2N-1-t}(u)-\partial_N^k L_N(u)\right|
 \ll_{k,A}(1+t)N^{-k-3/2}(1+|u|/\sqrt N)^{-A}.                   \tag{9}
$$
Here $\Delta$ advances $N$ by one, hence the walk length by
two. Put $m=2N-1-t$. Parity makes the Fourier integrand
$\pi$-periodic, giving
$$
 \Delta^k p_m(u)
   =\frac1\pi\int_{-\pi/2}^{\pi/2}
           e^{-iu\theta}(\cos\theta)^m(-\sin^2\theta)^k\,d\theta .
$$
Indeed each difference inserts $\cos^2\theta-1$. The
corresponding integral for $\partial_N^k L_N(u)$ is over
$\mathbb R$ with factors $e^{-N\theta^2}(-\theta^2)^k$.

Make the substitution $\theta=v/\sqrt N$ and extract
$N^{-k-1/2}$. On $|v|\le\sqrt N/2$ the two exponents satisfy
$$
 m\ln\cos(v/\sqrt N)+v^2
          =\frac{(1+t)v^2}{2N}+O(v^4/N).
$$
The remainder has the form $(m/N^2)v^4 R(v/\sqrt N)$ with
$R$ smooth on $[-1/2,1/2]$. Its derivatives through order
$A$ are bounded by $N^{-1}$ times a fixed polynomial in
$1+|v|$. The scaled multiplier
$(-N\sin^2(v/\sqrt N))^k$ differs from $(-v^2)^k$ by the
same type of bound, including those derivatives, by Taylor
expansion of $(\sin w/w)^{2k}$. Since $m\ge N-1$, both
exponents are at most $-v^2/4$ for large $N$. Their derivatives
of positive fixed order are polynomially bounded in $1+|v|$
uniformly in $t,N$ on this interval. Interpolate linearly
between the exponents and integrate the derivative in the
interpolation parameter. By the product rule the scaled
kernel difference and its first $A$ derivatives have integral
norms $O_{k,A}((1+t)/N)$ there.

On the rest of the cosine interval each fixed derivative
costs at most a polynomial in $N$ times
$(\cos(1/2))^{m-A}$. The Gaussian tails are also exponentially
small. The cosine power and its first $A$ derivatives vanish
at the outer endpoints for large $N$, so extending by zero
gives the same integral bounds on the line. Using first these
bounds directly and then integrating by parts $A$ times
proves (9). In particular $t=1$, $u=2$ give
$\Delta^k q=O_k(N^{-k-1/2})$.

## 4. A uniform estimate along one path

Write $l=\lfloor\log_2 y\rfloor$. We will use
$$
 \left|\Delta^k\{W_N(y)-\Psi_N(b_y)\}\right|
        \ll_k (1+l)^{k+2}N^{-k-1/2},                              \tag{10}
$$
with the factor $(1+l)^{k+2}$ replaced by one on every head.
No bound on $\tau(y)$ enters the constant.

For a general start, when $1+l$ exceeds a small fixed positive
multiple of $N$, the trivial $O_k(N)$ estimate suffices.
Otherwise take this multiple small enough in (8) that
$Z_t\gg t$ for $N<t\le\tau(y)$. For heads this holds for
all $t\le\tau(y)$ regardless of $l$. In $\Delta^k W_N$ extend
every walk kernel by zero at negative lengths. We may omit
$t>\tau(y)$ since $s_t=0$ there. For $N<t\le\tau(y)$ all
nonzero kernels, including the new terms through $2(N+k)-1$,
have length at most $N+2k$ and argument $\gg t$. Their total
is exponentially small by the fair walk tail. In the Gaussian
comparison we can likewise extend the sum through $\tau(y)$,
or to infinity on a miss, at exponentially small cost.

For $2\le t\le\min(N,\tau(y))$ use (9) with $u=Z_t+1$.
Differentiation of the Gaussian gives
$$
 |\partial_u^j\partial_N^k L_N(u)|
       \ll_{j,k,A} N^{-k-(1+j)/2}(1+|u|/\sqrt N)^{-A}
       \qquad(j=0,1).
$$
Write $w_t=(1+|Z_t|/\sqrt N)^{-A}$. Replacing $Z_t+1$ by
$Z_t$ in $\partial_N^k L_N$ costs $O_{k,A}(N^{-k-1}w_t)$.
Since $Z_t-Z_{t-2}=2s_t$ has absolute value at most two,
integration over this interval gives
$$
 s_t\partial_N^k L_N(Z_t)
  =\tfrac12\partial_N^k\{\Psi_N(Z_t)-\Psi_N(Z_{t-2})\}
     +O_{k,A}(N^{-k-1}w_t).
$$
By (8), beyond $O(1+l)$ initial dates $Z_t\gg t$ through
the hit. Hence for $A>4$ the sums of $w_t$ and $(1+t)w_t$
through the hit are $O(1+l+\sqrt N)$ and $O((1+l)^2+N)$,
respectively. On heads take $l=0$ in these two bounds.
This sums the errors here and in (9) within (10).

Sum the primitive differences over the two parity classes of
dates. For $\tau\ge2$ the two initial arguments are $Z_0=0$
and $|Z_1|=1$. On a hit the two final arguments are $b_y$
and $Z_{\tau-1}$, a distance one apart. The derivative bound
with $j=0$ allows replacing both initial values by the value
at zero and both terminal ones by the value at $b_y$, with
error $O_k(N^{-k-1/2})$. On a miss both terminal arguments
tend to $+\infty$ by (8), giving one for $k=0$ and zero
for $k>0$. The factor $1/2$ thus leaves one copy of
$\partial_N^k\Psi_N(b_y)$. For $\tau\le1$ the weight vanishes
and $|b_y|\le1$, giving the same estimate directly.

For $k\ge1$ the forward difference $\Delta^k\Psi_N(v)$
is the integral of $\partial_N^k\Psi_{N+u_1+\cdots+u_k}(v)$
over $[0,1]^k$. The next derivative is $O_k(N^{-k-1})$
uniformly in $v$, by differentiating the scaled error function.
This permits replacing the derivative by the difference and
proves (10). The integral formula and the bound for $L_N$
also give $|\partial_v\Delta^k\Psi_N(v)|\ll_k N^{-k-1/2}$.

## 5. The source on functions of the head

Let $a(y)$ be the first minimizing date defining $P(y)$.
The minimum exists since $2^{t/128}T^t y\ge2^{t/128}$, and
comparison with time zero gives $a(y)\le128\log_2 y$.
On a hit $a(y)\le\tau(y)$ since every later tilted value
exceeds that at first hit. Write $\mathcal H=\{z\mid P(z)=z\}$.
Restarting at a minimum shows $P(y)\in\mathcal H$. An even
departure strictly decreases the tilted value, so all heads
are odd and $P(2y)=P(y)$.

For $y\in[2^l,2^{l+1})$ take $r=\lfloor l/32\rfloor$.
For some $\eta>0$,
$$
       \#\{2^l\le y<2^{l+1}\mid a(y)<r\}
                            \ll 2^{(1-\eta)l}.                    \tag{11}
$$
Indeed let $d=\lfloor l/2\rfloor$. The first $d$ parities
are fair over the interval. Except on an exponentially small
fraction, $J_d\le11d/20$. Each intermediate state is at
least $2^{l-d}$, so the product of the factors $1+1/(3T^i y)$
over odd departures is $1+o(1)$ uniformly. Consequently
$$
        2^{d/128}T^d y\le(1+o(1))y\,2^{-127d/128}3^{11d/20}
                          <2^{-r}y
$$
for large $l$, since $(127/128-(11/20)\log_2 3)/2>1/32$.
Earlier than $r$ the tilted value exceeds $2^{-r}y$.
This proves (11). In particular
$\sum_{z\in\mathcal H}(1+\log_2 z)^j/z<\infty$ for every
fixed $j\ge0$.

For bounded $g$ on heads set $G(y)=g(P(y))$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]],
$G$ has mean $\bar g=\mathbb E_\rho g$. The signed source
satisfies
$$
 \sum_{y\ge1}h(y)G(y)
    = c\bar g+\sum_{z\in\mathcal H}\frac{g(P(Tz))-g(z)}z .          \tag{12}
$$
The correction includes **all** heads, even multiples of three.
Indeed $G(Tx)=G(x)$ unless $x$ is a head. With
$V(Y)=\sum_{y\le Y}G(y)/y$ and $X=(2Y-1)/3$, the odd
preimages give the left side through $Y$ as the correction
through $X$ plus
$$
       V(X)-\tfrac12 V(X/2)-\tfrac12 V(Y)
       =\tfrac12(V(X)-V(X/2))+\tfrac12(V(X)-V(Y)).
$$
Here the subtraction at $X/2$ uses $G(2x)=G(x)$. By partial
summation over these fixed ratios the last expression tends
to $\bar g(\ln2+\ln(2/3))/2=c\bar g$. The correction converges
absolutely by (11).

## 6. Summing the difference after clipping

On a hit $|b_y-b_{P(y)}|\le a(y)$, by splitting the count
there. On a miss both are infinite. From (10) and the
derivative bound after it, using $P(y)\le y$, we obtain
$$
 |R_N(y)|\ll_k B_{l,N},\qquad
 R_N(y)=\Delta^k\{W_N(y)-W_N(P(y))\},\qquad
 B_{l,N}=(1+l)^{k+2} N^{-k-1/2}.                                 \tag{13}
$$
The same bound holds for $\Delta^k(W_N(z)-W_N(P(Tz)))$
at a head $z$ in this octave. For $z>1$ split at date
$1+a(Tz)\le1+128\log_2(2z)$, at most the first hitting
time. For $z=1$ the difference vanishes. Thus the differenced
correction in (12) with $g=W_N$ costs $O_k(N^{-k-1/2})$
by (11). For each fixed $N$ the function $W_N$ is bounded.

It remains to sum $h(y)R_N(y)$. Absolute summation of $h$
would lose the estimate. Work on one octave with $r$ as
in (11), large enough that $r\ge l/40$. Cut off the early
terms
$$
        E_N(y)=\sum_{t=2}^{r+1}s_t(y)
                      \Delta^k p_{2N-1-t}(Z_t(y)+1).
$$
Use this same cutoff at each index in the difference, with
the convention of zero at negative lengths. We have
$|E_N(y)|\ll_k B_{l,N}$. For $t\le N$, (9) bounds each
differenced kernel by $O_k(N^{-k-1/2})$. If $r+1>N$, the
trivial bound $O_k(1)$ per term also suffices since $l\gg N$.
The early sum has period $2^{r+1}$. Multiplication by
$3[y\equiv2\bmod3]-1$ gives mean zero on a period of length
$3\cdot2^{r+1}$. On any subinterval $I$ of the octave
partial summation therefore gives
$$
           \left|\sum_{y\in I} h(y)E_N(y)\right|
                       \ll_k 2^{r+1-l}B_{l,N}.
$$

In $R_N(y)-E_N(y)$ replace $P(y)$ by $P(T^r y)$. Every
remaining date in the first weight has $t\ge r+2$, so its
last two departures are known from $T^r y$ and its excess
is determined with $J_r(y)$. The modified difference is thus
a function of $(T^r y,J_r(y))$. Clip it to
$[-C_k B_{l,N},C_k B_{l,N}]$, choosing $C_k$ large enough
to bound the original $R_N-E_N$ by (13) and the early
estimate. When $a(y)\ge r$ the head is unchanged and clipping
does nothing. On the exceptional set both the clipped and the
original quantities are bounded by $C_k B_{l,N}$. Since
$|h(y)|\ll2^{-l}$, (11) bounds the cost of the change by
$O_k(2^{-\eta l} B_{l,N})$. Apply (6) to the clipped function
divided by $C_k B_{l,N}$. Altogether
$$
 \left|\sum_{y\in I}h(y)R_N(y)\right|
   \ll_{k,A}\left(2^{r+1-l}+2^{-\eta l}+(1+l)^{-A}\right)B_{l,N}.
$$
This holds also on incomplete octaves. Take $A>k+3$,
use (13) directly on the finitely many small octaves and sum.
Applying (12) to the remaining head term gives
$$
 \Delta^k\left\{\sum_y h(y) W_N(y)-c\,\mathbb E_\rho W_N\right\}
                      =O_k(N^{-k-1/2}).
$$
The difference involved only finitely many convergent series
in their given order. Now use the uniform head bound in (10)
under the probability law, the estimate for $\Delta^k q$
after (9), and (5), (7). This proves (1).

## 7. Limits, increases and moments

By (8), $\kappa\tau(z)\le b_z\le\tau(z)$ on heads with
finite hitting time. Thus $H_N$ decreases weakly to $c$ times
the head mass of misses by bounded convergence. The set of
misses is invariant, so
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
identifies that mass with its natural density $\mu$. If
$x$ misses, take the image of its first odd departure.
This image and all later sites are prime to three. Its head
also misses and has positive mass by L13778 (a). Hence
$\mu>0$. Taking $k=0,1$ in (1) and using $\Delta H_N\le0$
proves (2), including the sum of the positive increments.

For $0\le b\le\infty$,
$$
         \sqrt{\pi N}\,\Psi_N(b)=\int_0^b e^{-u^2/(4N)}\,du
                    \ \uparrow\ b .
$$
Monotone convergence and the bounded error after multiplying
(1) at $k=0$ by $\sqrt N$ prove the first equivalence in (3).
Finite mean excludes misses by (2). By L13778 (a) we have
$\rho_z\gg1/z$ on every head prime to three. Thus finite mean
implies $\tau(z)=o(z)$ through these heads. For $3\nmid x$,
the head $P(x)\le x$ is prime to three and
$\tau(x)=a(x)+\tau(P(x))$. The first term is $O(\log_2 x)$.
The second is $o(x)$ by applying the head bound above a fixed
threshold and bounding the finitely many smaller hitting
times separately. For arbitrary $x$ strip the initial halvings
and take one odd step. In $O(1+\log_2 x)$ steps this gives a
site prime to three of size at most $2x$, proving the same
conclusion for all $x$.

For $0<p<1$ the $k=0$ error in (1) is summable with weight
$N^{p/2-1}$. Since $H_N\ge0$, the same error bounds
$\big||D_N|-H_N\big|$. For $1\le b<\infty$, splitting at
$N=b^2$ and using $\Psi_N(b)\asymp\min(1,b/\sqrt N)$ gives
$$
              \sum_{N\ge1}N^{p/2-1}\Psi_N(b)\asymp_p b^p .
$$
The sum vanishes at zero and is infinite at infinity.
Summing these nonnegative terms under $\rho$ proves the
second equivalence. The error estimate does not give this
weighted summability at $p=1$.

## 8. The scaled limit

First, $|F(y)|\le 1+128\log_2 y$. Thus the series on heads
in $C$ converges absolutely by (11). For the signed series
work again on octave $l$ with $r=\lfloor l/32\rfloor$.
When $a(y)\ge r$ we have
$$
 F(y)=[y\text{ even}]+Z_r(y)+Z_{a(T^r y)}(T^r y).
$$
Both sides are $O(1+l)$ everywhere on the octave since
$T^r y\le2^r y$. In the sum against $h$ the replacement costs
$O((1+l)2^{-\eta l})$ on any part of the octave. The even
indicator costs $O(2^{-l})$ by cancellation over periods of
six. The other two terms depend on $(T^r y,J_r(y))$, so (6)
bounds their cost by $O_A((1+l)^{1-A})$. This proves
convergence of $C$ without any hypothesis on the hitting times.

If the head mean is infinite, (1) and the scaled primitive
in Section 7 imply $\sqrt{\pi N}D_N\to+\infty$. Otherwise
every start hits. For fixed $y$ only finitely many $s_t(y)$
are nonzero. By (9) and the two parity telescopes,
$$
       \sqrt{\pi N}\,W_N(y)\longrightarrow
       \sum_{t\ge2}s_t(y)=b_y+[y\text{ even}]=:V_y .
$$
Indeed the last departure into one is even for $y>1$,
so $Z_{\tau-1}=b_y+1$, and $Z_1=1-2[y\text{ even}]$.
At $y=1,2$ both sides are zero. Since heads are odd and
$a(y)\le\tau(y)$, we have $V_y-V_{P(y)}=F(y)$.
Also $V_y-V_{Ty}=s_2(y)$ by removing the first departure,
including at $y=1$ by direct inspection. Hence
$$
                  V_{P(Tz)}-V_z=-F(Tz)-s_2(z).
$$

In (5) split $W_N(y)$ into $W_N(P(y))$ and the residual
of (13) at $k=0$. For the latter the grouped bound in
Section 6, multiplied by $\sqrt{\pi N}$, has a summable
majorant over octaves independent of $N$. Take the limit on
finitely many octaves first. This gives $\sum_y h(y)F(y)$.
For the first term use (12). Its scaled correction has an
absolutely summable majorant by (11) and (13), so the limit
uses $V_{P(Tz)}-V_z$ on every head. For the expectation in
(12), (10) on heads gives
$\sqrt{\pi N}|W_N(z)|\ll 1+b_z$, integrable by finite mean.
Its scaled expectation therefore tends to $\mathbb E_\rho b$.
Finally $\sqrt{\pi N}q\to1$ by (9), and (7) has vanishing
scaled error. These limits give the stated formula.
