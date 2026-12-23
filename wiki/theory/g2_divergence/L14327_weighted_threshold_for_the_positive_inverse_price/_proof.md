---
name: theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_proof
desc: |
  Decode one depth at a time and use the last exceedance for
  the joint law. Recover an intermediate state from a short
  parity word. A minimum before that state bounds how many
  starts can merge without losing the initial height coefficient.
tags: []
sources: []
created: 2026-12-23T00:39:50Z
updated: 2026-12-23T00:43:15Z
---

# theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_proof

***

Use the notation of
[[theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_index|L14327]].
We use L14107 for finiteness at $b=0$ and L13719(a) only for (4).
Put $\rho=e^{-\lambda}=2^\alpha/3$. We have
$$
 \alpha\kappa=\ln(3/2),\qquad
 2^{-\alpha}\rho=1/3,\qquad
 2^{1-\alpha}\rho=2/3,\qquad
 q=2^{-\alpha}(1+\rho).
$$
Here $3/2<s<8/5$, by $2^3<3^2$ and $3^5<2^8$.
Thus $1<C=2^{s^2-1}<3$ and $2/3<q<1$, using
$\alpha>3/5$ and $2^3>(3/2)^5$.

## 1. One depth and its sources

From $A_n$ apply $u\mapsto(2^{d_i}u-1)/3$ for $i=1,\ldots,n$
in that order. At each step the first remaining ternary digit
makes the division exact. Indeed the next residue is the sum
defining the representative with the first remaining gap deleted,
modulo one fewer power of three. The result is a positive odd
integer. In the forward direction, the odd returns from the
recovered source $x$ have gaps $d_n,\ldots,d_1$ and end at $A_n$.

Conversely take any positive odd $x$. Write $G$ for the shortcut
duration of its first $n$ odd returns, $f=G-n$ and $a=T^G x$.
Its reversed gap list occurs with source $x$ exactly when
$a<2\cdot3^n$, since the forward formula gives the required
congruence and the gaps are unique. This condition is equivalent
to $x<2^{G+1}$. Indeed $a\ge3^n x/2^G$. In the other direction
propagate the strict upper bound $2^{G+1}$, halving it at each
step and also tripling it at odd inputs. The bound before each
step is even, so an odd input lies at least one below it and
the new bound is still strict.

Write $P_h(y)$ for the product of $1+1/(3u)$ over odd inputs
$u$ in $h$ steps from $y$. Thus for an included source
$a=(3/2)^n2^{-f}xP_G(x)$. The probability of its gap list is
$2^n3^{-G}$, so
$$
 \frac{2^n}{3^G} Z_n^\alpha=x^{-\alpha}\rho^f P_G(x)^{-\alpha},
 \qquad
 \ln Z_n=\kappa n+f\ln2-\ln x-\ln P_G(x).                        \tag{5}
$$
These identities describe one depth at a time. The source can
change when a new gap is appended.

## 2. Uniform estimates on the paths

The first $r$ parities identify a residue modulo $2^r$.
Indeed starts $y$ and $y+2^i$ have the same first $i$ bits
and their states at date $i$ differ by $3^{i-E_i(y)}$, an odd
number. The two lifts of each residue therefore give opposite
next bits. By induction the integers of $[2^r,2^{r+1})$ give
all $r$-bit words once each.

For $r<t$ the contribution of this interval to $F_t$ is at most
$2^{-\alpha r}(1+\rho)^r=q^r$. The same bound holds for $B_n$
at every $r$, since any included source in this interval has
$G\ge r$ and $f=E_G(x)\ge E_r(x)$. In either sum, discarding
starts $\ge2^m$ and paths with more than $m$ even inputs costs
$O(q^m)$ for integers $m\ge1$. For the second part below $2^m$ use
$$
 \rho^m\sum_{y<2^m}y^{-\alpha}\ll (2^{1-\alpha}\rho)^m=(2/3)^m .
$$

For any family of segments with duration $N\to\infty$ and
$E_N(y)=o(N)$, all states through date $N$ are distinct eventually.
A repeat would put the endpoint on a lap of length $p\le N$ with
$j$ odd inputs. The lap must have an odd input. Its positive
affine offset forces $3^j<2^p$, so $(1-\alpha)p<p-j\le E_N(y)$.
The lap equation at the endpoint $u$ gives
$$
 (2^p-3^j)u\le 3^p-2^p
$$
by bounding the offset with that of the all-odd word. The
integer coefficient on the left is at least one. This contradicts
$u\ge2^{(s-1)N-s E_N(y)}$ since $p=o(N)$.

On distinct segments $P_N(y)$ is bounded by an absolute constant.
Here is the count used in
[[theory/g2_divergence/L14075_separation_after_near_rotation_words/_proof|L14075 for the sum of logarithmic corrections]].
For inputs in $[2^r,2^{r+1})$ set aside at most $r$ final dates.
Those with at most $3r/5$ odd inputs in the next $r$ steps have
distinct images below $2\cdot3^{3r/5}$ by propagation of the
upper bound. The rest number at most
$((5/2)/(3/2)^{3/5})^r$ by giving a word with $j$ ones weight
$(3/2)^j$. Both exponential bases are below two since
$3^3<2^5$ and $(5/4)^5<(3/2)^3$. Multiply the counts, including
the final dates, by $2^{-r}$ and sum in $r$. This bounds the
sum of reciprocals, hence $\ln P_N(y)$.

## 3. Changing durations and keeping the weight

By (5), the part of $B_n$ with $x<2^n$ is at most $F_n$, since
$G\ge n$. Thus $B_n\le F_n+O(q^n)$. For the converse put
$m_t=\lceil(\ln t)^3\rceil$ and retain only $y<2^{m_t}$ with
$E_t(y)\le m_t$ in $F_t$. Write $y=2^u x$ with $x$ odd and take
$n=t-m_t-1$. There are at least $n+1$ odd inputs before $t$,
so $n$ complete returns from $x$ have duration $G<t-u$.
In particular $u+f\le E_t(y)$, and $G\ge n>m_t$ for large $t$
ensures inclusion. Section 2 bounds $P_G(x)$ uniformly. Hence
$$
 y^{-\alpha}\rho^{E_t(y)}
 \ll 3^{-u}x^{-\alpha}\rho^f P_G(x)^{-\alpha}.
$$
Summing the geometric factor for each $x$ gives
$$
 F_t\ll B_{t-m_t-1}+q^{m_t}.                                   \tag{6}
$$
The shifted index has multiplicity at most two eventually, since
$(\ln t)^3$ increases by less than one over two steps. The ratio
$w_t/w_{t-m_t-1}$ tends to one since the log of the ratio is
$O_b(m_t\ln t/t)$. Also $\sum_t w_t q^{m_t}<\infty$.
This proves the equivalence of the two series in (1).

In $B_n$ retain $x<2^{m_n}$ and $f\le m_n$. Now $G=n+f$, so
Section 2 and (5) give $\ln Z_n=\kappa n+O(m_n)$ uniformly.
Consequently
$$
 b(\ln\ln(10+Z_n))^2=\ln w_n+O_b(m_n\ln n/n).
$$
On the discarded part $Z_n\le C^n$ bounds both weight factors
by $\exp(O_b((\ln n)^2))$, absorbed in summing against
$O(q^{m_n})$. Thus $\sum_n\mathbb E\Phi_b(Z_n)$ converges exactly
when $\sum_{n\ge1}w_n B_n$ does. The portion with $Z_n\le1$
is always summable since it lies in the discarded part eventually.

## 4. The last exceedance under right extension

For $0<u\le v$ we have
$\Phi_b(v)/v\ll_b\Phi_b(u)/u$. The logarithmic derivative of this
ratio function with respect to $\ln v$ tends to $\alpha-1<0$
at both ends, and the ratio is positive and continuous between.
Take $v$ to be a finite sum and $u$ each summand. Multiplying
by $u$ and adding, then taking increasing limits, gives
$\Phi_b(W)\ll_b\sum_n\Phi_b(Z_n)$.

Conversely use the same infinite gap sequence at all depths.
The first $k-1$ ternary digits of $A_k$ agree with those of
$A_{k-1}$. A change at depth $k$ increases the representative by
at least $2\cdot3^{k-1}$, so $Z_k\le(3/2)(C/3)^k$.
Given the first $k$ gaps, keeping $A_k$ at the next extension
requires $2^{d_{k+1}}x\equiv1\bmod3$ for the source recovered
at depth $k$. This follows by undoing the first $k$ gaps at
the unchanged endpoint. The two parities of the next gap have
probabilities $3/4$ and $1/4$, so the conditional probability of
no change is at most $3/4$.

After a change at $k$, exceeding one before another change
requires more than
$$
 \frac{k\ln(3/C)-\ln(3/2)}{\ln C}
$$
consecutive unchanged steps, since each multiplies $Z$ by $C$.
Conditionally on any history through that change the probability
is $O(e^{-\epsilon k})$ for some $\epsilon>0$. Given the first
$n$ gaps, a change at $n+1$ has probability at least $1/4$.
If it occurs and some $Z_j>1$ for $j>n$, take the last change
$k\in[n+1,j]$ before or at that exceedance. Summing the bounds
over $k>n$ shows that, uniformly for large $n$, the conditional
probability of a change at $n+1$ and $Z_j\le1$ for every $j>n$
is at least $1/8$.

Intersect this event with $Z_n>1$. The intersections are disjoint
over $n$, and $\Phi_b(W)\ge\Phi_b(Z_n)$ on each. Hence the sum
of $\mathbb E[\Phi_b(Z_n)\mathbf1_{\{Z_n>1\}}]$ over all large
$n$ is at most $8\mathbb E\Phi_b(W)$. Together with Section 3
this proves (1).

## 5. Recovering a state from a short block

We prove (3) with a further saving when a lower bound on the
remaining even count is available. Fix $M\ge1$ and put
$L=(\ln t)^2$, $R=\lceil ML\rceil$. By Section 2, the starts in
$F_t$ outside $y<2^R$, $E_t(y)\le R$ cost $O(q^R)$.

Set $a=\lceil(\ln\ln t)^2\rceil$, $J=\lfloor\ln t/a\rfloor$ and
$$
 h_0=R,\qquad l_j=\lceil R+(s-1)h_j\rceil,\qquad
 h_{j+1}=h_j+l_j\quad(0\le j\le J),\qquad H=h_{J+1}.
$$
We have $h_j,l_j=O(Rs^j)$ by the recursion, so $H=t^{o_M(1)}$.
At date $h_j$ the state $v=T^{h_j}y$ satisfies
$$
 v+1\le 2^R(3/2)^{h_j}\le2^{l_j}
$$
since $T(u)+1\le(3/2)(u+1)$. Its next $l_j$ parities thus
identify the integer $v$ itself. Define
$$
 Q_t=\min_{1\le u\le 2^{R+(s-1)H}} E_{t-H}(u),\quad
 D=\sum_{j=0}^J\frac1{j+a},\quad \delta=\frac{\ln s}{D}.
$$
The minimum is over integers. Integral comparison gives
$D=\ln(1+J/a)+O(1/a)\sim\ln\ln t$.

Fix $E=E_t(y)$ for a retained start. At least $Q_t$ of its even
inputs occur from $H$ onwards, by the same bound on $T^H y+1$.
The disjoint blocks $[h_j,h_{j+1})$ therefore use at most
$E-Q_t$ in total. Assign the start to the first block containing
at most $u_j=(E-Q_t)/((j+a)D)$ even inputs. Such a block exists
since $\sum_j u_j=E-Q_t$.

For fixed $E,j$ the number of possible $v$ is at most
$$
                   (R+1)e^{\delta(E-Q_t)}.                      \tag{7}
$$
If $u_j<1$ only the all-odd block occurs. Otherwise
$1\le u_j\le R\le l_j$ for large $t$. Use
$\binom{l_j}{i}\le(e l_j/i)^i$ for $1\le i\le u_j$ and
monotonicity of $u\ln(e l_j/u)$ up to $l_j$. The estimate
$$
 \ln(e l_j/u_j)\le j\ln s+2\ln\ln t+O_M(1)\le(j+a)\ln s
$$
holds uniformly in $j$ for large $t$. Summing over the possible
numbers of even inputs proves (7).

## 6. Accounting for starts that merge

For $h=h_j$ group by $E,j,v,E_h(y)$ and the powers of two $Y,Z$
defined by
$$
 Y\le y<2Y,\qquad Z\le z=\min_{0\le i\le h}T^i y<2Z.
$$
For every $\ell\ge0$ with $3R+\ell\le t$ we have
$$
 T^{3R+\ell}y\ge(3/2)^{3R+\ell}3^{-R}y
              =(9/8)^R(3/2)^\ell y.
$$
Thus $z$ occurs before $3R$. Each group has a common corrected
starting value
$$
 yP_h(y)=2^h v/3^{h-E_h(y)}.
$$
Before $3R$ the logarithmic corrections through $h$ sum to at
most $R/Z$. The later ones sum to at most $1/y$ by the geometric
bound. It follows that the logarithms of the starts lie in
an interval of length $(R+1)/Z$. Since the derivative of $\ln y$
on this interval of starts is at least $1/(2Y)$, the group has
at most $1+2Y(R+1)/Z\le(2R+3)Y/Z$ members.

Put $\mu=\lambda-\delta>0$ for large $t$. Take a largest summand
in the group and a date $i$ at its minimum $z$. Let $d=E_i(y)$.
Only even inputs decrease the state, so $y\le2^d z$ and
$Y/Z<2^{d+1}$. We have $E-d=E_{t-i}(z)\ge E_{t-3R}(z)$.
Using $z$ in the minimum gives
$$
 y^{-\alpha}e^{-\lambda E}
 \le e^{-\delta E}(z/y)^\alpha e^{-\mu d}
                      e^{-g_\mu(t-3R)}.
$$
Since $z/y\le 2Z/Y$, multiplying by the group size costs at most
$$
 (2R+3)(Y/Z)(z/y)^\alpha e^{-\mu d}
 \le 2(2R+3)(2^{1-\alpha}e^{-\mu})^d .
$$
The base tends to $2/3$, so the last power is at most one.
This argument uses the minimum date of just the chosen member.

Apart from $v$ there are at most $(J+1)(R+1)^4$ choices of
indices. For each choice, (7) cancels the factor $e^{-\delta E}$
up to the saving $e^{-\delta Q_t}$. Restoring the discarded
starts gives
$$
 F_t\ll (J+1)(R+1)^6
             e^{-g_{\lambda-\delta}(t-3R)-\delta Q_t}+q^R .    \tag{8}
$$
This also holds when $Q_t>R$ since then no starts were retained.
Dropping the saving gives (3) with $\delta_t=\delta$.

## 7. From the series to the minimum

On the last $\lfloor t/\ln t\rfloor$ indices $j\le t$ the weights
$w_j$ are comparable to $w_t$ for fixed $b$. Each
$y<2^{\lfloor t/2\rfloor}$ contributes at least as much to $F_j$ as to $F_t$,
since $E_j(y)\le E_t(y)$. The other terms in $F_t$ cost
$O(q^{\lfloor t/2\rfloor})$ by Section 2. Convergence in (1)
therefore implies $w_t F_t\,t/\ln t\to0$. Since
$$
                  e^{-g_\lambda(t)}\le F_t+2^{-\alpha t},
$$
this proves the necessary condition after (1).

By [[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|the positive endpoint in L14107]],
$\sum_n B_n<\infty$, so $b=0$ is admissible. For either series
in (1), $\ln w_t=b(\ln t)^2+O_b(\ln t)$. A strict gap below
the corresponding lower limit in (2) bounds its terms eventually
by $\exp(-\epsilon(\ln t)^2)$ for some $\epsilon>0$. A strict
gap above gives unbounded terms on a subsequence. This proves
both series formulas for $b_*$ even for an infinite lower limit.

Write $D_*=\liminf_t g_\lambda(t)/(\ln t)^2$. Since $\ln y\ge0$,
$g_{\lambda-\delta}\ge(1-\delta/\lambda)g_\lambda$. In (3)
$\ln(t-3R)/\ln t\to1$. Taking lower limits gives
$$
 \liminf_t\frac{-\ln F_t}{(\ln t)^2}\ge\min(D_*,-M\ln q).
$$
Let $M$ grow. If $D_*<\infty$, along a subsequence attaining it
the minimizing start has $\ln y=O((\ln t)^2)$, so $y<2^t$ and
$F_t\ge e^{-g_\lambda(t)}$. This proves (2) in all cases.

One can also separate fixed odd starts in the exact test. Write
$\widetilde w_l=\sum_{u\ge0}3^{-u}w_{l+u}$. Substituting $y=2^u x$
with $x$ odd and $l=t-u$ and rearranging nonnegative terms gives
$$
 \sum_{t\ge1}w_t F_t
 =\sum_{x\ge1,\ x\ {\rm odd}}x^{-\alpha}
           \sum_{l>\log_2 x}\widetilde w_l\,\rho^{E_l(x)} .
$$
We have $\widetilde w_l/w_l\to3/2$ by domination since
$w_{l+1}/w_l\to1$ implies $w_{l+u}/w_l\ll_b 2^u$. For each fixed
$x$ the inner sum has threshold
$\lambda\liminf_l E_l(x)/(\ln l)^2$. The full test still sums
those series over all odd $x$.

## 8. A lower bound from uniform covering

We give the varying-start transfer explicitly. The input is the
uniform rounded estimate in
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]].
For $V\ge2$ put $K=\lfloor\log_{3/2}V\rfloor$,
$a_j=\operatorname{round}(V(2/3)^{K-j})$. Covering the dates
$0\le j<K$ with $2a_{j+1}\ne3a_j$ by intervals of diameter
$\Delta$ requires at least
$(c-o(1))(\log_2(K/(1+\Delta)))^2$ intervals uniformly as
$K/(1+\Delta)\to\infty$, with $c>4824224714425/10^{14}$.

Take $N\sim t$ and an integer $y\ge1$ with
$\ln(y+1)\le t^{o(1)}$. To bound $E=E_N(y)$ below we may suppose
$E\le(c+1)(\log_2 t)^2$. Write $r=2/3$ and
$u_i=3^{E_i(y)}(T^i y+1)$. The difference $r u_{i+1}-u_i$
is $3^{E_i(y)}$ at an even input and zero otherwise. Thus
with $V=u_N$ we have
$$
 r^{N-i}V-u_i=\sum_{\substack{i\le j<N\\T^j y\ {\rm even}}}
                                  3^{E_j(y)}r^{j-i}.
$$
At $i=0$ this gives $y+1\le r^N V\le(y+1)3^E$. Hence
$0\le K-N\le h=\lceil\log_{3/2}((y+1)3^E)\rceil$.
If $[i,i+h]$ contains no even input date before $N$, the errors
at $i$ and $i+1$ are at most $r^h(3^E-1)/2<1/2$. The rounded
values at $K-N+i$ and $K-N+i+1$ are then $u_i$ and $u_{i+1}$.
There is no defect there. The $E$ intervals of diameter $h$
extending left from the even dates, translated by $K-N$, and
one interval covering the initial $K-N$ dates suffice.

Since $h\le t^{o(1)}$, the rounded estimate gives
$E\ge(c/(\ln2)^2-o(1))(\ln t)^2$ uniformly for any such bound
on the starting height. This applies to $Q_t$ in (8) with
$N=t-H$. It also applies to minimizers of $g_\lambda(t)$ along
any sequence where $g_\lambda(t)=O((\ln t)^2)$. Thus (2) gives
$b_*\ge\lambda c/(\ln2)^2$, including when $b_*=\infty$.

For the rational comparison in (4), summing
$2\sum_{i=0}^{11}u^{2i+1}/(2i+1)$ at $u=(z-1)/(z+1)$ with
remainder between zero and $2u^{25}/(25(1-u^2))$ for $\ln z$
gives $\ln3>10986122/10^7$ and $\ln2<6931472/10^7$. Hence
$s>158496/10^5$, $\alpha<63094/10^5$ and
$$
 \frac{c(s-\alpha)}{\ln2}>
 \frac{48242}{10^6}\frac{158496-63094}{69315}>
 \frac{6639}{100000}.
$$
