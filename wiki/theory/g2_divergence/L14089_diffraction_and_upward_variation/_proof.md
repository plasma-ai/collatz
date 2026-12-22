---
name: theory/g2_divergence/L14089_diffraction_and_upward_variation/_proof
desc: |
  Count occupied dates in integer windows.
  Use two sets of prescribed halving counts for the finite examples.
tags: []
sources: []
created: 2026-12-17T23:35:41Z
updated: 2026-12-17T23:35:41Z
---

# theory/g2_divergence/L14089_diffraction_and_upward_variation/_proof

[[theory/g2_divergence/L14089_diffraction_and_upward_variation/_index|..]]

***

Use the [[theory/g2_divergence/L14089_diffraction_and_upward_variation/_index|notation of the statement]].

## Corrected positions

On a fixed escape all odd inputs are distinct and exceed one.
The partial products $Q_j=x_0\prod_{i<j}(1+1/(3x_i))$ increase to a
finite limit $Q$ by the product bound of
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
Since $x_j=3^j2^{-S_j}Q_j$, we have $M\le cN+O(1)$ and
$$
 r_j=S_j-\log Q+\epsilon_j,\qquad
 \epsilon_j=\log(Q/Q_j)\to0.
$$
Put $F_N(s)=N^{-1/2}\sum_{j<N}e(sS_j)$, summing from zero.
Its second norm on $[0,1]$ is one. With $B=1+\sup_j|\epsilon_j|$,
expand the correction in powers of $s$. Orthogonality at the distinct
integer sites gives
$$
 \left\|N^{-1/2}\sum_{j<N}e(s(r_j+\log Q))-F_N(s)\right\|_2
 \le\sum_{k\ge1}\frac{(2\pi)^k B^{k-1}}{k!}
           \left(\frac1N\sum_{j<N}|\epsilon_j|^2\right)^{1/2}
 =o(1).
$$
Here multiplication by $s^k$ does not increase the norm. Cauchy gives
$\|NI_N-|F_N|^2\|_1=o(1)$. At bounded frequencies the original
averages differ up to phase from $F_N/\sqrt N$ by $o(1)$ uniformly,
by summing $O(|s\epsilon_j|)/N$.

## A nonnegative sum

Write $D_h(s)=\sum_{i=0}^{h-1}e(is)$. For $h\ge1$ put
$m=\lfloor ha\rfloor$, $u=\{ha\}$ and
$q_h=ah^2+u(1-u)/a=(2m+1)h-cm(m+1)$.
The uniformly convergent sum $\sum_{h\ge1}2^{-h}|D_h|^2$
has Fourier coefficient $2^{1-|k|}$ at $k$. It equals the
kernel $6/(5-4\cos(2\pi s))$ in the statement by geometric summation.

Put ones at $S_0,\ldots,S_{N-1}$ and zeros elsewhere on the integer
line. For $1-h\le t<M$ count the ones in $[t,t+h)$ by $B_h(t)$.
Summed over these $M+h-1$ starts the count is $hN$.
By Parseval,
$$
 \begin{aligned}
 Q_h(N)&=\int_0^1|D_h|^2|F_N|^2\,ds
                  =\frac1N\sum_t B_h(t)^2,\\
 Q_h(N)-q_h&=\frac1N\sum_t(B_h(t)-m)(B_h(t)-m-1)
                   +m(m+1)\left(c-\frac{M+h-1}{N}\right).
 \end{aligned}
$$
The first term in the difference is nonnegative by integrality.
The negative part of the second is $O(h^2(1+h)/N)$.
Multiplication by $2^{-h}$ and summation give (1). When $E_N\to E_*$
along a subsequence, the first term vanishes in the limit at every
fixed $h$, and $M/N\to c$ by the second term at $h=2$.
Thus all but $o(M)$ windows of any fixed length have counts $m,m+1$.

Fix a positive integer $H$. Split each interval used for $P_M$ into
pieces of length $H$ and a possible shorter remainder. Each cut costs
one, with at most $M/H$ cuts. A positive piece score requires an
exceptional count. At lengths through $H$ all such scores together
cost $o_H(M)$. Letting $H$ grow after taking the limit proves $P_M=o(M)$.
The interval maximum here equals the clipped upper loss by the first
paragraph of [[theory/g2_divergence/L14074_upward_variation_from_individual_states/_proof|the variation proof]].

## Recovering the spectrum

Conversely if $P_M=o(M)$ the full interval gives $N-aM-1=o(M)$
since $M\le cN+O(1)$. At fixed $h$ each window exceeding $m+1$
scores at least $1-u$. Group starts by residue modulo $h$ to see
that only $o(M)$ windows do so. To bound counts below $m$, take
a fixed $H>h$ with $\{Ha\}>u$ arbitrarily close to one by irrationality.
Except at $o(M)$ starts and a bounded number of boundary dates, the
next $H-h$ bits after the window have at most
$\lceil(H-h)a\rceil=\lfloor Ha\rfloor-m+1$ ones.
Hence a deficient window forces at most $\lfloor Ha\rfloor$ ones
in the longer window. The mean at length $H$ tends to $Ha$,
and counts above $\lceil Ha\rceil$ are negligible. The upper limiting
fraction of deficient short windows is at most $1-\{Ha\}$.
This can be made arbitrarily small.

Consequently the fraction of upper counts $m+1$ tends to $u$ by the
mean. This yields $Q_h(N)\to q_h$ at each fixed length.
The measure $\mu$ is a symmetric probability by Parseval, and
$$
 \int |D_h|^2\,d\mu=
   \frac1a\int_0^1\left(\sum_{i=0}^{h-1}f(x+ia)\right)^2dx=q_h .
$$
Indeed $f(x)=\lfloor x\rfloor-\lfloor x-a\rfloor$ on its periodic
extension. The sum telescopes to $m$ or $m+1$ with mean $ha$.
Since the second difference of $|D_h|^2$ in $h$ equals
$2\cos(2\pi hs)$ for $h\ge1$, taking $D_0=0$, all Fourier coefficients
of the symmetric measures $|F_N|^2\,ds$ converge to those of $\mu$.
Approximation by trigonometric polynomials and the initial norm estimate
prove (2). In turn (2) implies $E_N\to E_*$ by continuity of the kernel.

For (3) reproduce $F_N$ by convolution with $D_M$. Outside a fixed
closed arc $U$ about $s$ with $s$ in its interior, $D_M(s_N-t)$
is bounded uniformly for large $N$. Inside use the second norm
$\sqrt M$ to obtain
$$
 \frac{|F_N(s_N)|}{\sqrt N}
 \le\sqrt{\frac MN}\left(\int_U |F_N(t)|^2dt\right)^{1/2}
                     +O_U(N^{-1/2}).
$$
Use the weak upper bound on closed sets, shrink $U$ to $s$, and
transfer the bounded frequency averages. This proves (3).

## Two prescriptions

Use $S_j=\lfloor cj-v(j)\rfloor$ through $j=N$, first with $v=0$
and then with $v(t)=(t+D)^{3/4}-D^{3/4}$ for a fixed $D$ so large
that $v'<c-1$. The gaps are one or two. Prescribe $M+1$ shortcut
bits with ones exactly at those positions. This selects one odd
residue class modulo $2^{M+1}$ since toggling each successive input
bit toggles the corresponding parity and preserves the earlier ones.
At every odd return $j>0$, $3^j2^{-S_j}>1$. The correction is positive,
and each intervening even site is above the next odd one. Thus the
trajectory stays strictly above the start after date zero through $M$.

Take $X=2^{(c+\epsilon)N}$ for fixed $\epsilon>0$.
The prescribed modulus is at most $X^\beta$ for a fixed $\beta<1$
eventually. Apply the fixed proportional interval assertion of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
to the invariant indicator of reaching one in $(X,2X]$.
Its mean is positive by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Thus some such starts reach one for every sufficiently large $N$.
A diagonal choice $\epsilon\downarrow0$ gives the stated heights.

In both cases $r_j=S_j-\log x_0+O(N/X)$ uniformly through $N$
by the product identity and the lower bound on states. Hence the
norm and frequency comparisons hold for these varying starts too.
An interval containing the sites from $S_i$ through $S_j$ has
length at least $S_j-S_i+1$. The score is at most
$a(v(j)-v(i))$ by the floor formula. Summing over disjoint intervals
gives $P_M\le a v(N)=o(M)$. The proof above now gives (2) and
the minimum integral. In the first case the phases at $a$ reduce
to $e(-a\{cj\})$. Equidistribution gives the claimed intensity.

## Vanishing away from the integers

In the second case put $z_j=cj-v(j)$. Uniformly for bounded real
$\lambda$ bounded away from zero and arbitrary real $\xi$,
$$
         \frac1N\sum_{j<N}e(\xi j+\lambda v(j))\longrightarrow0 .
$$
Indeed on $[T,2T]$ the phase increments are monotone with successive
differences comparable in absolute value to $T^{-5/4}$. Their range
has length $O(T^{-1/4})$. Those within $T^{-5/8}$ of an integer
number $O(T^{5/8})$. On each remaining interval sum by parts using
the reciprocal of one minus the exponential of the increment.
Its supremum and total variation are $O(T^{5/8})$, since this
reciprocal has constant real part and monotone imaginary part
between integers. There are boundedly many intervals. Sum dyadically.

Thus $\{z_j\}$ is equidistributed. For frequencies in a compact set
off the integers pass to a subsequence tending to $s$ there.
In $e(s_N z_j)e(-s_N\{z_j\})$ replace the second factor by
$e(-s\{z_j\})$ with uniform error tending to zero. Approximate this
function of the fractional part in first norm by a trigonometric
polynomial. Equidistribution controls the mean absolute error
because the absolute difference is Riemann integrable. Each resulting
frequency $s_N+k$ stays away from zero, so the preceding estimate
applies. This proves uniform vanishing.

## Initial size for the first prescription

In the first case the number of ones through the first $t$ positions
is $\lceil t/c\rceil$ for $t\le M$. Thus every piece has multiplier
at most three, and the affine formula bounds every site through $M$
by $3(x_0+M)$. There are at most $k+1$ different length-$k$ factors,
since varying the starting phase in the ceiling differences gives
only $k+1$ breakpoints with consistent endpoint convention.

If the start reaches one, the sites through $M$ are distinct as
the start exceeds one and the path has not descended. The first
gap is one, excluding the start one. At $k=\lfloor M/3\rfloor$
some pair of equal factors gives distinct inputs congruent modulo
$2^k$, hence $x_0\gg2^{M/3}$. The sites thus lie in $[x_0,4x_0]$
eventually. We may assume $\log x_0\le M$. Apply
[[theory/g2_divergence/div/L13872_threefold_residence/_proof|L13872, second proof (1)]]
at $k=\lfloor uM\rfloor$ with $0<u<1/2$ fixed. It gives
$$
 k+1\ge\min(M-k+1,M-\log x_0)-o(M).
$$
Let $u$ decrease to zero after taking the limit. This gives the
lower bound $\log x_0\ge M-o(M)$ for the first prescription.
The argument does not give a gap above (1) on a fixed escape.
