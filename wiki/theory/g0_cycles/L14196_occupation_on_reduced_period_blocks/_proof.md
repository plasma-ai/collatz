---
name: theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof
desc: |
  Count low origins with few high visits twice. The first count
  makes the error on a whole block small. The second places many
  origins on one exponential grid. Equal sums of adjacent pairs
  then contradict the twelfth and twentieth moment bounds.
tags: []
sources: []
created: 2026-12-22T21:33:22Z
updated: 2026-12-22T23:17:52Z
---

# theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof

***

For [[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
use the logarithm estimate (1) and the scalar moments (2) on the
card. The last section derives (2) from a specified decoupling
inequality. Use binary logarithms unless a base is indicated.
Put $\lambda=\log_2 3$ and $e(t)=\exp(2\pi\mathrm i t)$.

## 1. The reduced denominator

Along cycles with least period $P\to\infty$ we have $M\to\infty$,
since a given minimum determines its cycle. Multiplying the
odd steps around a lap gives
$$
 0<\omega-\lambda
 =\frac1P\sum_{i=0}^{P-1}\log\left(1+\frac1{3y_i}\right)
 \le\frac1{3M\ln 2}.
$$
As $\lambda$ is irrational, the reduced denominators $q$ tend to
infinity. Eventually $a\le2q$, so (1) gives
$$
 (2q)^{-4.1263051}\le a\ln 2-q\ln 3\le\frac q{3M},
 \qquad M\ll q^{5.13}.                                      \tag{3}
$$
For a row $(R,w,u)$ take $n,N,\zeta$ from the statement.
Thus $N=O(\log M)=o(q)$. At each step define the error
$$
 \epsilon_j=\log\left(1+\frac1{3y_j}\right)-(\omega-\lambda).
$$
We have $|\epsilon_j|\le1/(3M\ln 2)$ throughout the periodic
continuation and
$\log(y_{j+1}/y_j)=\omega-g(y_j)+\epsilon_j$.

Call a low origin $i$ exceptional if the window from $i$ through
$i+N$ contains fewer than $un$ high sites. Suppose some blocks
have at least $qM^{-\zeta}$ exceptional origins along a sequence
with $P\to\infty$. Rotate each cycle to put the block at
$0\le i<q$. At every exceptional origin choose the first
$r\in[n,N]$ with $y_{i+r}$ low. This interval has $\lceil un\rceil+1$
dates, so $r$ exists.

## 2. Recording all excursions

For $0\le t\le N$ write
$$
 \log(y_{i+t}/M)=z_i+t\omega-H_{it}+\eta_{it},
 \qquad H_{i,t+1}-H_{it}=g(y_{i+t}).
$$
We will use two choices with $H_{it}$ integral, $z_i$ ranging
over an interval of bounded length and $|\eta_{it}|=o(\delta)$
uniformly for some $\delta\to0^+$. First take
$$
 z_i=\log(y_i/M),\qquad H_{it}=G_{i+t}-G_i,\qquad
 \eta_{it}=\sum_{i\le j<i+t}\epsilon_j,\qquad \delta=M^{-1/2}.
$$
Here $0\le z_i\le\log R$ and the error is $O(N/M)$ independently
of the size of $q$.

Within one window suppress $i$ and put
$$
 \begin{aligned}
 m_t&=\lfloor z_i+t\omega+\delta\rfloor,
 &\theta_t&=z_i+t\omega+\delta-m_t,\\
 A_t&=2^{1+H_{it}-m_t},
 &Y_t&=A_t y_{i+t}=M2^{1+\theta_t-\delta+\eta_{it}}.
 \end{aligned}
$$
Then $(2-o(1))M\le Y_t<4M$. A low site gives $1/2<A_t<4$,
so $A_t$ is one or two and $Y_t$ is integral. At a high site
$A_t<2$, hence $A_t\le1$, possibly fractional. Put
$D=\log(R/2)$. Call date $t$ eligible if $\theta_t\le D+2\delta$.
A low site with $A_t=1$ is eligible since then $Y_t\le RM$.

For $0\le t<N$ set $f_t=m_{t+1}-m_t\in\{1,2\}$. The identity
$A_{t+1}/A_t=2^{g(y_{i+t})-f_t}$ gives
$$
 2^{f_t}Y_{t+1}=3Y_t+A_t,\qquad
 2^{m_r-m_0}\ge2^{r\omega-1}\ge3^r/2\ge512M.                 \tag{4}
$$

Record $r$ and the cell of $z_i$ fixing all floors and eligibility
tests through $N$. Each date contributes $O(1)$ cuts on the
allowed interval, so there are $O(N^2)$ choices together, including
the cut points as separate cells. Also record the positions of the
high sites before $r$ and the exact values of $A_t$ there.

A run of $\ell$ high sites costs at most $4^\ell$ choices for
these values. Indeed $b_t=1-\log A_t$ is an integer, at least
one on the run and at most one at the preceding low site, which
exists since the origin is low. Each increase is at most one by
$b_t-b_{t-1}=f_{t-1}-g(y_{i+t-1})$. For recording the run only,
set its preceding value to one. The $\ell$ nonnegative integers
$1+b_{t-1}-b_t$ recover the run and sum to
$\ell+1-b_{\rm last}\le\ell$. There are at most
$\binom{2\ell}{\ell}\le4^\ell$ such lists, regardless of the peak.

Write
$$
 H_2(u)=-u\log u-(1-u)\log(1-u),\qquad
 A=\frac{1+u}{\lambda},\qquad b=\zeta+A(H_2(u)+2u).
$$
The high positions form a subset of $N$ dates of size at most
$uN$. Each such subset has probability at least $2^{-NH_2(u)}$
under independent inclusion with probability $u<1/2$. Since
$N=A\log M+O(1)$, the total number of records is at most
$$
 O(N^2)\,2^{N(H_2(u)+2u)}=M^{b-\zeta+o(1)}.                  \tag{5}
$$

## 3. Counting distinct starting sites

Replace each high factor $A_t$ by two. On eligible dates $t<r$
write the resulting factor minus one as a bit. On all other
dates before $r$ the resulting factor is two. The record and
bits recover the true factors. Two windows with the same data
satisfy, by subtracting (4) at each step,
$$
 2^{m_r-m_0}\Delta Y_r=3^r\Delta Y_0.
$$
Both differences are integers since the two ends are low.
Since $3^r$ is odd, $2^{m_r-m_0}$ divides $\Delta Y_0$, whose
magnitude is less than $4M$. By (4) this forces equal $Y_0$.
Its odd part is $y_i$.

The eligible dates before $r$ number $(D+o(1))r$, uniformly
in $z_i$ and $n\le r\le N$. Indeed the step $\omega$ differs
from $\lambda$ by $O(1/M)$, so phase displacement through $N$
is $o(1)$. For rotation by $\lambda$ take a reduced approximation
$p/\ell$ with $|\lambda-p/\ell|<1/\ell^2$. Such $\ell$ are
arbitrarily large by the pigeonhole principle and irrationality.
Each block of $\ell$ consecutive phases lies within $1/\ell$
pointwise of a translated $\ell$-grid. Thus the error in the
fraction falling in any arc is $O(1/\ell+\ell/r)$, counting a
final partial block. Enlarge and shrink the arc by the phase
displacement, take $r\to\infty$ and then let $\ell\to\infty$.

The $q$ sites in the block are distinct by least period, since
$q\mid P$. By (5) and the bit count,
$$
 qM^{-\zeta}\le M^{b-\zeta+AD+o(1)} .
$$
Put $B_1=AD+b$. The finite bounds in Section 7 give $B_1<1$.
Thus $q=o(M)$, and by (3) we can pass to a subsequence with
$$
 s=\lim\frac{\log q}{\log M},\qquad 1/5.13\le s\le B_1.        \tag{6}
$$

## 4. Comparing origins on one grid

Set $j_i=ia\bmod q$ in $[0,q)$. These ranks form a permutation
because $\gcd(a,q)=1$. Repeat Section 2 with
$$
 \begin{aligned}
 z_i&=\log(y_0/M)+j_i/q,&H_{it}&=G_{i+t}-\lfloor i\omega\rfloor,\\
 \eta_{it}&=\sum_{0\le j<i+t}\epsilon_j,&\delta&=\sqrt{q/M}.
 \end{aligned}
$$
Here $z_i$ ranges over an interval of length one. The error
from the block start, even in windows crossing the block end,
is $O((q+N)/M)=o(\delta)$ by (3) and (6). By (5) some common
record contains $J\ge q M^{-b-o(1)}$ exceptional origins.
On its cell $m_0$ is fixed. For each of these origins
$$
 Y_0=V2^{j_i/q+\eta_{i0}}=V2^{j_i/q}+O(q),
 \qquad V=2^{1-m_0}y_0\asymp M.                              \tag{7}
$$
Indeed $m_0-\log(y_0/M)$ is bounded even if $y_0/M$ is large.

Put $c=2-\lambda$. Each row satisfies $c<D<\lambda-1<2c$.
To have two consecutive eligible dates the first step must wrap
around the circle, since $\omega-1>D+2\delta$ eventually.
Thus $f_t=2$ and the pair starts exactly when
$\theta_t\in[2-\omega,D+2\delta]$. Its second phase
$\theta_t-(2-\omega)$ is below $2-\omega$, excluding a triple.
The uniform arc count in Section 3 gives $(D-c+o(1))r$ pairs
and $(2c-D+o(1))r$ remaining single eligible dates in $[0,r)$.
Cutting a pair at an end changes the counts by at most a constant.

Keep the single bits and replace each pair $(d,e)$ by
$3d+4e\in\{0,3,4,7\}$. Compare two ordered $h$-tuples of
origins in this record, allowing repetitions, for $h=6$ or $10$.
Suppose the sums of their encoded words agree coordinatewise.
The replacement of high factors by two adds the same correction
on each side because the record fixes the high positions and
their factors. At a pair, (4) gives
$$
 2^{f_t+f_{t+1}}Y_{t+2}=9Y_t+3A_t+4A_{t+1}.
$$
Thus the additive terms cancel in the difference of sums at
each pair, at each single and at each ineligible date. Writing
$\Delta Y_t$ for this difference at date $t$ gives
$$
 2^{m_r-m_0}\Delta Y_r=3^r\Delta Y_0,
 \qquad |\Delta Y_0|<4hM<512M.
$$
Again only the two ends need to be integral. It follows that
$\Delta Y_0=0$. By (7) the corresponding signed sum of $2^{j_i/q}$
has absolute value at most $C_h q/M$ for some fixed $C_h>0$.

## 5. Two counts of equal sums

We derive the exact equality case of the argument in
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof|L13713, Lemma 1]].
For a coordinate with alphabet of maximum $L$ choose a probability
polynomial $W(Z)=\sum_x\sigma_x Z^x$ with $\sigma_x=\sigma_{L-x}>0$
on the alphabet. Define
$$
 g_x=[Z^{hL-x}]W(Z)^{2h-1},\qquad E=[Z^{hL}]W(Z)^{2h},\qquad
 p=\frac{(\min_x g_x)^{2h}}{E^{2h-1}} .
$$
For independent draws with replacement from the uniform law on
the $J$ origins, the probability that two $h$-tuples have equal
encoded sums is at least the product of $p$ over the coordinates.

Indeed, for a random encoded word $(X_j)_j$ write
$$
 F(\theta)=\mathbb E\,e\left(\sum_j\theta_j(X_j-L_j/2)\right),
 \qquad \psi_j(t)=\sum_x \sigma_{j,x}e(t(x-L_j/2)).
$$
Each $\psi_j$ is real by symmetry. Over the unit cube,
$$
 \prod_j\min_x g_{j,x}
 \le\int F\prod_j\psi_j^{2h-1}
 \le\left(\int |F|^{2h}\right)^{1/(2h)}
       \prod_j E_j^{(2h-1)/(2h)} .
$$
Expanding the first integral gives the mean of $\prod_j g_{j,x_j}$
at the actual letters. The $2h$ centers at each coordinate sum
to the integer $hL_j$, so integration selects exactly that
coefficient. The second inequality is Hölder's, using symmetry
and $\int_0^1|\psi_j|^{2h}=E_j$. The centers cancel in
$\int|F|^{2h}$, which counts the desired probability. No
independence among the coordinates of a word is needed.

Use equal probabilities for a single bit, giving
$p=\binom{2h}h/4^h$. For a pair use probabilities
$(v,1/2-v,1/2-v,v)$ on $0,3,4,7$ in that order. Here $d_h$
and $\ell_h$ strictly bound $-\log p$ from above for a single
and a pair respectively.

| $h$ | $v$ | $\lfloor10^{16}p\rfloor$ for a pair | $d_h$ | $\ell_h$ |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 0.273878913122 | 522877515808180 | 2.148251 | 4.257384 |
| 10 | 0.316544728232 | 346526932046784 | 2.504739 | 4.850889 |

Set $K_h=(2c-D)d_h+(D-c)\ell_h$. The number of ordered pairs
of tuples with equal encoded sums is at least
$J^{2h}2^{-r(K_h+o(1))}$ by Section 4.

For the upper bound take $T=\min(q^k,M/(2C_hq))$ with $(k,h)$
as in (2). For a real signed grid sum $x$, the weight
$$
 \left(\frac{\sin(\pi T x)}{\pi T x}\right)^2
 =\frac1T\int_{-T}^T (1-|t|/T)e(tx)\,dt
$$
is nonnegative, with value one at zero and at least $4/\pi^2$
for $|x|\le 1/(2T)$. Every counted pair has this last property
by (7). The ranks inject these ordered pairs into the full
grid of $q^{2h}$ ordered pairs, still allowing repetitions.
Averaging the weight over the full grid gives
$$
 \frac1T\int_{-T}^T (1-|t|/T)|\Phi_q(t)|^{2h}\,dt
 \ll_\epsilon q^\epsilon/T
$$
by (2). Consequently
$$
 J^{2h}2^{-r(K_h+o(1))}\ll_\epsilon q^{2h+\epsilon}/T .
$$
Insert $J\ge qM^{-b-o(1)}$ and $r\le A\log M+O(1)$. Divide
logarithms by $\log M$, take the subsequence limit (6) at fixed
$\epsilon$ and then let $\epsilon$ tend to zero. This gives
$$
 \min(ks,1-s)\le B_h,\qquad B_h=AK_h+2hb.                      \tag{8}
$$

## 6. Contradiction and block count

The bounds $B_j<U_j$ of Section 7 satisfy
$$
 U_1+U_6<1,\qquad U_6/3+U_{10}<1,\qquad U_{10}<4/5.13.
$$
By (6) we have $1-s>U_6$, so (8) with $k=3$ gives $3s<U_6$.
Now $1-s>U_{10}$, forcing $4s<U_{10}$ by (8) with $k=4$.
This contradicts $s\ge1/5.13$. Thus the exceptional low origins
number $O(qM^{-\zeta})$ uniformly over all blocks.

Read the block from the left. At a nonexceptional low origin take
$N+1$ sites, or stop if fewer remain. At any other site take just
that site. Every complete long piece has high fraction at least
$un/(N+1)$, as does each high singleton. At most $N$ sites
remain at the end, and exceptional singletons cost $O(qM^{-\zeta})$.
Hence the high fraction is at least
$$
 \frac{un}{N+1}\left(1-O(M^{-\zeta})-\frac Nq\right)
 \longrightarrow\frac{u}{1+u}>w .
$$
The strict margin works for all six rows together.

For the first row take a low origin with at least $\lceil un\rceil$
high sites in its window. Each of the first $\lceil un\rceil$ is
at most $\lceil un\rceil$ steps after the last preceding low site.
A step increases the value by a factor at most $(3+1/M)/2$.
Hence these sites are at most
$$
 RM\left(\frac{3+1/M}{2}\right)^{\lceil un\rceil}
 = M^{1+u(\lambda-1)/\lambda+o(1)}<M^{1+\zeta}
$$
for sufficiently large $P$.

## 7. Finite inequalities

The [[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/_index|rational calculation]]
gives these strict upper bounds for $B_1,B_6,B_{10}$.

| $R$ | $U_1$ | $U_6$ | $U_{10}$ |
| ---: | ---: | ---: | ---: |
| 2.821 | 0.313089 | 0.670747 | 0.776364 |
| 2.800 | 0.306858 | 0.663091 | 0.771537 |
| 2.780 | 0.300883 | 0.655772 | 0.766951 |
| 2.760 | 0.295266 | 0.653091 | 0.770135 |
| 2.720 | 0.283761 | 0.645946 | 0.773703 |
| 2.680 | 0.271091 | 0.627085 | 0.758013 |

For the pair floors in Section 5 use the integer polynomial
$10^{12}W$. The scaling cancels in the quotient for $p$.
Dividing $10^{16}$ by each printed floor bounds $1/p$ from above.
For logarithms remove powers of two and set $t=(x-1)/(x+1)$ on
$1\le x\le2$. The geometric bound on the tail gives
$$
 0\le \ln x-2\sum_{j=0}^{19}\frac{t^{2j+1}}{2j+1}
 \le\frac{2t^{41}}{41(1-t^2)} .
$$
Divide outwards by the bounds for $\ln 2$. Use
$H_2(u)\le u(\log(1/u)+1/\ln 2)$, since
$-(1-u)\ln(1-u)\le u$. This gives the two cost columns of
Section 5 and the bounds above. For instance the first row gives
$1-U_6/3-U_{10}=161/(3\cdot10^6)>0$.

## 8. How the scalar moments follow from decoupling

Here is the deduction of (2) with the scaling of
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof|L13713(a), Step 2]].
Use the [[../library/carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1|Bourgain–Demeter–Guth inequality as stated in Carbery, Li, Pang and Yung, Theorem 6.1, (33)]].
We assume the statement only for the two fixed curves below.

For $k=3,4$ take $2h=k(k+1)$. On $[-1,1]$ the curve
$\Gamma(s)=(s,\ldots,s^{k-1},2^s)$ has bounded derivatives through
order $k+1$ and
$$
 \left|\det(\Gamma'(s),\ldots,\Gamma^{(k)}(s))\right|
 =\left(\prod_{r=1}^{k-1}r!\right)(\ln 2)^k2^s
$$
is bounded below by a positive constant. Thus a fixed curve
constant suffices. Let $Q$ be a power of two with $q\le Q<2q$.
At scale $Q^k$, the required inequality on $\mathbb R^k$ is
$$
 \left\|\sum_s f_s\right\|_{2h}
 \ll_\rho (Q^k)^\rho\left(\sum_s\|f_s\|_{2h}^2\right)^{1/2}
 \qquad(\rho>0)
$$
for Schwartz functions with Fourier supports in the respective
boxes
$$
 \Gamma(s)+\sum_{r=1}^k[-Q^{-r},Q^{-r}]\Gamma^{(r)}(s),
 \qquad s\in Q^{-1}\mathbb Z\cap[-1,1].
$$

Assign each $j/q$, $0\le j<q$, to a nearest grid point $s$,
breaking ties consistently. The spacing exceeds $1/Q$ if
$q<Q$, and if $q=Q$ each point is a center. Thus no box is
assigned twice. In the derivative basis at $s$, the displacement
$\Gamma(j/q)-\Gamma(s)$ has coefficients
$(j/q-s)^r/r!+O(Q^{-k-1})$ by Taylor expansion and the uniformly
bounded inverse basis matrix. Since $|j/q-s|\le 1/(2Q)$, a ball
of radius $c_k Q^{-k}$ about $\Gamma(j/q)$ fits in the box for
some fixed $c_k>0$ and all large $q$.

Choose a Schwartz function $\phi$ with Fourier support in the
ball of radius $c_k$ around zero and $|\phi|\ge1$ on $[-1,1]^k$.
Dilating and rescaling the inverse transform of a smooth bump of
positive integral suffices. Use zero for the unassigned boxes and
$$
 f_s(X)=q^{-1}\phi(X/Q^k)e(X\cdot\Gamma(j/q))
$$
for each assigned box. Each nonzero term has norm
$q^{-1}Q^{k^2/(2h)}\|\phi\|_{2h}$. Take $\rho=\epsilon/(2hk)$
and raise the inequality to the power $2h$. This gives
$$
 \int_{[-q^k,q^k]^k}
 \left|q^{-1}\sum_{j=0}^{q-1}e(X\cdot\Gamma(j/q))\right|^{2h}dX
 \ll_\epsilon q^{-h}Q^{k^2+\epsilon}
 \ll_\epsilon q^{k^2-h+\epsilon}.
$$
The first $k-1$ coordinates have periods $q^r$ for $1\le r<k$,
each dividing $q^k$. Averaging over those periods divides the
bound by $(2q^k)^{k-1}$ and gives
$$
 \begin{aligned}
 \int_{-q^k}^{q^k}\int_{[0,1]^{k-1}} |F(\alpha,t)|^{2h}
 \,d\alpha\,dt &\ll_\epsilon q^{k-h+\epsilon},\\
 F(\alpha,t)&=q^{-1}\sum_{j=0}^{q-1}
 e\left(\sum_{r=1}^{k-1}\alpha_r j^r+t2^{j/q}\right).
 \end{aligned}
$$
At fixed $t$, the power $F^h$ has at most
$\prod_{r=1}^{k-1}(1+hq^r)\ll q^{k(k-1)/2}$ Fourier frequencies
in $\alpha$. Cauchy–Schwarz and Parseval bound
$|\Phi_q(t)|^{2h}=|F(0,t)^h|^2$ by this count times the inner
integral. Since $k(k-1)/2+k=h$, the powers cancel to give (2).
The finitely many small $q$ can be included by increasing the
constant.
