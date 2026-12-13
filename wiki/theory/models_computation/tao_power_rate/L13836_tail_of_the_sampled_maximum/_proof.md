---
name: theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_proof
desc: |
  Integrate the positive difference on a
  single sampled path. Stop at a multiplier
  before comparing with the common affine stop
  of the inverse witnesses.
tags: []
sources: []
created: 2026-12-13T12:40:08Z
updated: 2026-12-13T13:02:12Z
---

# theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_proof

[[theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_index|..]]

***

Use $g=g_1$, $M=M(Z)$ and $D=M-X$. In this proof
$a$ denotes depth and $T$ in a limiting pair denotes
the sampled fraction $B$ of the statement. The real
series converges by negative log drift. The ternary
one converges since the $i$th term is divisible by
$3^{i-1}$ in the ternary integers. Every suffix is a
unit there by its first term. The inverse recursion
of [[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof|L13833]] gives
$$
 X=a_g+L_gX',\qquad \Delta=M-a_g-L_g M'\ge0,\qquad
 D\ge0,\quad D-L_gD'=\Delta .                                  \tag{1}
$$
Indeed every sampled finite word is admissible since each
ternary tail is a unit. Almost sure finiteness follows below.
Use $Q(g)=3\cdot4^{-g}$ and $\mu=E_Q\ln L=\ln3-(4/3)\ln2$.

## The positive defect

Any measurable observable $F$ of these paths satisfying
$0\le F\le K(M+R(Z))$ for a fixed finite $K$ and $F\ge L_g F'$ a.s.
has
$$
 \lim_{Y\to\infty}Y P(F>Y)=c_F
     =\frac1\mu E_P(F-L_g F')<\infty .                         \tag{2}
$$
Take the difference before the expectation. By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779]] the
density $R$ of $Z$ relative to Haar $m$ is in weak $L^2$.
Layer cake gives $P(Z\in A)\ll\sqrt{m(A)}$. Thus [[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_proof|L13834]]
implies $P(M>Y)\ll 1/Y$. Also $P(R(Z)>Y)\ll 1/Y$
by the same inequality and the weak square bound.
This proves the required finiteness and tail bound
for $F$. In particular $\psi(t)=e^t P(F>e^t)$
is bounded, and at most $e^t$. The function
$$
 r(t)=\psi(t)-E_Q\psi(t-\ln L_g)
     =e^t P(L_gF'\le e^t<F)
$$
is nonnegative by the hypotheses and independence of $g,F'$.
It is integrable since for each $b$
$$
 \int_{-\infty}^b r(t)\,dt
 = E_Q\int_{b-\ln L_g}^b\psi(t)\,dt
 \le \|\psi\|_\infty E_Q|\ln L_g|.
$$
Tonelli identifies the total integral with the numerator of (2).
To see that the limit is pointwise, convolve by a continuous
probability kernel supported on $[-\epsilon,\epsilon]$. By the
last section of L13834, every translated limit at $+\infty$ of
the smoothed function is constant. Indeed the smoothed defect
tends to zero. The sums of the tilted gaps are unimodal
with largest mass tending to zero, so iteration gives
period $\ln2$, then the equation gives period $\ln3$.
Such limits exist along subsequences by boundedness
and uniform continuity. The integrated identity
above for the convolution identifies the constant by bounded
convergence. The tail is decreasing, so sandwich the original
function by the smoothings shifted by $\pm\epsilon$ with factors
$e^{\mp2\epsilon}$, then send $\epsilon$ to zero.

In particular
$$
 \mu c_X=1/3,\qquad \mu c_D=E_P\Delta>0,\qquad
 c_M=c_X+c_D .                                                 \tag{3}
$$
For each unit there is a first gap at most four taking it to
a unit. Indeed the two choices of the right parity in $[1,4]$ give
different residues after multiplying by $2^g$ modulo nine.
Thus $M\ge1/16$ on units. Take $M'$ bounded on a set of positive
probability and independently choose $g$ large. This proves
strict positivity. Ergodicity of the iid shift gives a future
positive $\Delta$ almost surely, so $D>0$ almost surely.

## Which proportion comes from the actual path?

Given $M>Y$, the pair $(M/Y,X/M)$ converges in distribution
to independent $(V,T)$ with $P(V>v)=1/v$ for $v\ge1$ and
$0<T<1$ almost surely. The law $\nu$ of $T$ satisfies
$$
 E_\nu\min(1,T/t)=c_{\min(M,X/t)}/c_M
                  \quad(t>0),\qquad E_\nu T=c_X/c_M .         \tag{4}
$$
For the convergence, the numerator for every rectangular
survival test $M>vY,X>bY$ has a limit after multiplication
by $Y$ by (2) applied to $\min(M/v,X/b)$. These constants
depend continuously on positive $v,b$ by scaling. Thus they
determine a unique limit of the tight joint laws of
$(M/Y,X/Y)$ given $M>Y$, including any mass with second
coordinate zero by the known first marginal. Rescale at
$vY$ to get independence from the radius and then (4).

Here is a useful stopping rule including control at the axes.
Let $W_n=\prod_{i\le n} L_{g_i}$ and $\tau=\inf\{n:W_n\ge Y/B\}$,
for $Y>B$. Under $Q$, $\tau$ is finite by positive drift.
For each stopped word $w$ let $u=Y/W_{|w|}\in(2B/3,B]$.
For any $F$ from (2) with $c_F>0$, the events
$$
 \{\text{prefix }w,\ F^{(|w|)}>u\}
 \subseteq\{F>Y\}
$$
are disjoint, where the superscript shifts by that many gaps.
Their probabilities are
$$
 P(w)P(F>u)=(1+o_B(1))\,Q(w)c_F/Y                             \tag{5}
$$
uniformly in $Y>B$ and $w$, since $Q(w)=W_{|w|}P(w)$.
Consequently the conditional stopped path is within $o_B(1)$
in total variation of $Q$ up to the stop, with all failures
sent to a cemetery. The remaining path given success on $w$
is just the original law given $F>u$.

Apply this to $F=M$. On success, $X/Y\ge X^{(\tau)}/B$ and
$D/Y\ge D^{(\tau)}/B$. For fixed $B$, the probability of either
ratio being below $\eta$ on success, given $M>Y$, is at most
$P(\min(X,D)<B\eta)/P(M>B)$. Let $\eta\downarrow0$, then
$B\to\infty$. Tightness of $M/Y$ proves the assertion on the axes.

## Depth and the sampled proportion

Let $M_a=M_a(Z)$ be the maximum using $a$ gaps. Take $a,Y\to\infty$
with $(\ln Y-\mu a)/((2\ln2/3)\sqrt a)\to s$, allowing either
infinity. Conditionally on $M>Y$ the indicator of $M_a>Y$
converges jointly with the pair above to an independent
Bernoulli variable of mean $\Phi(-s)$.

Here are the details. Use the multiplier stop in (5) with $2B$
in place of $B$. Under $Q$, $Q(\tau\le a-l)\to\Phi(-s)$ for fixed
$B$ and fixed $l\ge0$, by the reversed maximum and central limit
argument of [[theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_proof|L13835]], equation (4). For the lower comparison on successful
words with $\tau\le a-l$ require $M_l^{(\tau)}>Y/W_\tau$.
This gives $M_a>Y$ by concatenation and monotonicity. For large
fixed $B$ the conditional probability lost is arbitrarily small
with a sufficiently large fixed $l$, by the finite grid argument
of L13835 applied to (3) on $[4B/3,2B]$.

For the reverse comparison use the **affine** stop of L13835
at $B$. On $M>Y$, except for conditional Haar mass $o_B(1)$,
all witnesses have one common affine stop $w$ and this word has
$Y/(W_{|w|}u_{\rm aff})\le2$ by L13835, equations (2)–(3), where
$u_{\rm aff}=(Y-A_w)/W_{|w|}\le B$. Indeed with $d=Y/(W_{|w|}u_{\rm aff})$ the bound
$\sum_w Q(w)(d^2-1)=O(1/B)$ there gives
$\sum_{d>2}Q(w)d^2\le(4/3)\sum_w Q(w)(d^2-1)$.
The Haar tail at $u_{\rm aff}\in[B/2,B]$ bounds the excess
probability from these words by $O(1/B)$ after conditioning.
For the combined exceptional set $E$ the square root bound
and (3) give
$$
 P(Z\in E\mid M>Y)\ll\frac{\sqrt{m(E)}}{P(M>Y)}
         \ll\sqrt{m(E)/m(M>Y)}=o_B(1).
$$
Success in (5) for $M$ supplies a finite witness
through the sampled prefix. Continue it with any witnessing
word for the shifted maximum. If it reaches the affine stop
before the multiplier stop then the displayed bound forces
$W_{|w|}\ge Y/(2B)$ there, contrary to first passage.
Hence any witness by $a$ implies $\tau\le a$ outside these
exceptions. This proves the symmetric difference bound
$$
 \lim_{B\to\infty}\limsup_{a,Y}
 P(\{M_a>Y\}\mathbin{\triangle}\{\tau\le a\}\mid M>Y)=0.       \tag{6}
$$
Finally apply (5) with $F=\min(M/v,X/b)$, $v\ge1,b>0$,
and the same multiplier stop. A zero constant contributes
nothing. Otherwise the Gaussian factor is the same and (6)
transfers it to the rectangular tests. This proves the claim.
