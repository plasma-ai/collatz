---
name: theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers
desc: |
  Sample the information of an endpoint throughout the path.
  Three nearby powers at the central date separate escape
  from an arbitrary collection of cycles.
tags: []
sources: []
id: L14084
statement: |
  Positive shortcut T. Sample X proportionally to 1/x on
  (2^b,3*2^b] for integer b. Write p_y(t)=Pr(T^t X=y),
  S_t(q)=sum_y p_y(t)^q, g=1-(log_2 3)/2, N=floor(b/g),
  R=(log_2 3)sqrt(N)/(2g), d=1/sqrt(R ln R), a=d ln R.
  Then (4 S_N(1+2d)-S_N(1+d)-3 S_N(1+3d))/a tends to
  the natural escape density. The sampled negative log mass
  tracks the log running minimum with logarithmic error in
  mean simultaneously through O(b) steps. The central profile
  on scale R is a positive part of a single shifted Gaussian.
  At any dates t>=5b the sampled information divided by log R
  approaches the escape indicator in every fixed finite
  positive moment of the absolute difference. At N with
  u=1/sqrt(ln R), (S_N(1+u)-S_N(1+2u))/u tends to half
  the sum over cyclic components of density times the log
  of twice the period divided by density, possibly infinite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13814, L13817, L13822]
created: 2026-12-17T22:23:46Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_proof|_proof]]: Compare information with a running minimum, restart at an
intermediate height and retain the first correction to the
Gaussian clock.

***

**Three powers of the same endpoint probabilities recover
escape density. They require no site labels or return tests.**

## Sample

Use $T(2x)=x$, $T(2x+1)=3x+2$. For positive integers $b$
tending to infinity, draw $X$ with probabilities proportional
to $1/x$ on $2^b<x\le3\cdot2^b$. Put
$$
 \theta=\log_2 3,\quad g=1-\theta/2,\quad N=\lfloor b/g\rfloor,
 \quad R=\theta\sqrt N/(2g),\quad z=(t-N)/R .
$$
At integer $t\ge0$ let $p_y(t)=\Pr(T^tX=y)$ and
$S_t(q)=\sum_y p_y(t)^q$ for $q>0$. Use the full probabilities
after merging all paths at an endpoint. Let $\xi$ be the
natural density of inputs escaping to infinity. Write
$\phi,\Phi$ for the standard normal density and distribution
function.

## The correction at the central date

Set $d=(R\ln R)^{-1/2}$ and $a=d\ln R$. Then
$$
 \frac{4S_N(1+2d)-S_N(1+d)-3S_N(1+3d)}a
                  \longrightarrow \xi .                       \tag{1}
$$
A nonpositive lower limit on the left would exclude escape.
This leaves additional cycles open. No such bound is proved.

More generally for any $\delta>0$ tending to zero with
$R\delta\to\infty$, uniformly over $t\ge0$,
$$
 \begin{split}
 S_t(1+\delta)={}&\Phi(z)\big[1-\xi(1-R^{-\delta})\big]
       +\frac{\phi(z)}{R\delta g\ln2}\\
 &+o\left(\min(1,\delta\ln R)+\frac1{R\delta}\right).          \tag{2}
 \end{split}
$$
The error is relative to the sum of the two scales. It may
exceed the smaller term. For $\delta=cd$ with fixed $c>0$ the correction
to $\Phi(z)$ is
$a[\phi(z)/(cg\ln2)-c\xi\Phi(z)]+o(a)$.
For $\delta\ln R\to\infty$ the leading term alone gives
$(1-\xi)\Phi(z)+o(1)$.

## Information along a path

Let $L_t=-\log_2 p_{T^tX}(t)$ and
$H_t=\lfloor\min_{0\le i\le t}\log_2 T^iX\rfloor$.
For every fixed $C>0$ and $v\ge0$,
$$
 \Pr\{\max_{t\le Cb}|L_t-H_t|>v\}\ll_C b^4 2^{-v}.             \tag{3}
$$
Let $M$ be the first minimum date of $2^{i/128}T^iX$.
The pair $(T^M X,(M-N)/R)$ converges in distribution to
the limiting tilted site and an independent standard normal
$Z$. Uniformly on compact intervals of real $u$, with
$t=\lfloor N+uR\rfloor$,
$$
 L_t/R=g((M-N)/R-u)_++o_{\Pr}(1).
$$
The error tends to zero in probability in supremum norm.
If $\epsilon R\to\lambda$ real, then at these dates
$$
 S_t(1-\epsilon)\longrightarrow
                   \mathbb E\,2^{\lambda g(Z-u)_+}.             \tag{4}
$$

For any fixed $r>0$, uniformly over integer $t\ge5b$,
$$
 \mathbb E\left|L_t/\log_2 R-
           \mathbf1_{\{X\ {\rm escapes}\}}\right|^r=o(1).
$$
If $\epsilon\ln R\to v$ real, at these late dates
$$
 S_t(1-\epsilon)=1-\xi+\xi e^v+o(1).                          \tag{5}
$$
Both signs are allowed in (4) and (5).

## Cycle entropy at the same date

Take $u>0$ tending to zero with $R^{-u}=o(u)$, for
example $u=1/\sqrt{\ln R}$. Put $S_i=S_N(1+iu)$ for
$i=1,2$ and $B_b=(S_1-S_2)/u$. Let $D_0=1-\xi$ and let
$C$ run over cyclic components
with natural density $d_C$ and shortcut period $\ell_C$.
Then, allowing an infinite entropy sum,
$$
 S_1\to D_0/2,\qquad
 B_b\to H=\frac12\sum_C d_C\ln\frac{2\ell_C}{d_C}.             \tag{12}
$$
Thus $H-(D_0/2)\ln(4/D_0)$ vanishes exactly when there
are no extra cycles, even with escape. In one expression,
$$
 \lim_b(B_b+1-2S_1)=H+\xi
 \ge\ln 2+(1-\ln 2)\xi+
       \tfrac12\ln(3/2)\sum_{C\ {\rm extra}}d_C .
$$
The limit is $\ln 2$ precisely under full convergence.
There is no estimate here forcing equality.

## Comparison

The earlier one-date entropy estimates of Plasma AI give
the positive-part mean and the late logarithmic coefficient
for an octave, including estimates on arbitrary events.
Another one-date estimate there has exponential tails for
the error relative to the log of the least start ever
reaching the displayed site, plus a period correction.
Here (3) follows one sample across dates and uses its own
minimum. The earlier late Gaussian calculations also retain
the log period for fixed cyclic heads. Formula (12) uses
endpoint powers at $N$ without a bound on delays or periods.
The finer estimate
(2) uses a shrinking range of times just before arrival.
The powers are raw sums throughout. Normalizing them by
a power of $R$ would change the correction in (1).

## Roadmap

The powers distinguish the two types of failure. The stated
comparisons allow both types.
