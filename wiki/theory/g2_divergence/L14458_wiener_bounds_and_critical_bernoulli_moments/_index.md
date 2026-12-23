---
name: theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments
desc: |
  For Bernoulli convolutions at ratio 2/3, six biases admit
  pressure upper bounds on explicit moment intervals. Relative
  entropy gives the exact loss in the binary lower bound.
  Three conditional critical cutoffs require separate polynomial
  majorants. No exact fractional threshold follows.
tags: []
sources: []
id: L14458
statement: |
  Put g=ln(3/2), W(t)=(1-4p(1-p)sin^2(pi t))^(s/2) for
  0<p<1, s>0, F=prod_{0<=j<k} W(a_j t), a_j=2^j 3^(k-1-j)
  for integer k>=1. Let P_p(s) be the spectral radius on continuous
  circle functions of h -> (1/3) sum_{3y=2x mod 1} W(y)h(y).
  Write chi_p(s)=limsup_{X->infinity} ln(sum_{v integer, |v|<=X}
  prod_{i>=1} W((2/3)^i v))/ln X and theta_*(p)=inf{s>0: chi_p(s)=0}.
  (a) Under Shmerkin (2019), Theorem 1.11, chi_p(s)<=1+ln P_p(s)/g
  for 0<s<=b for (p,b)=(1/5,53/25),(1/4,8/5),(1/3,26/25),
  (17/50,1),(2/5,3/4),(19/40,9/20), also with p replaced
  by 1-p. At p=1/2 the same holds with P_(19/40) for s<=9/20.
  Also theta_*(1/5)=theta_*(4/5)>53/25.
  (b) For p<1/2 and u=sp/(2(1-p))<1, let pi be any squared
  modulus of a polynomial on the unit circle supported on
  binary subset sums of the a_j, normalized to integral one.
  With pi_*=prod_j (1+2u cos(2 pi a_j t)/(1+u^2)),
  int pi ln(F/pi)=k(s ln(1-p)+ln(1+u^2))-KL(pi || pi_*).
  For all 0<p<1 and s not an even integer, the absolute Fourier
  coefficient sum of F exceeds one.
  (c) Under the same Shmerkin input, each row of the two vector
  tests of proof Section 5 independently implies theta_*(p)<b
  for its pair (1/4,1.680933899), (1/3,1.274949740),
  (1/2,1.045689566). Existence of those vectors is a separate
  hypothesis. [map: shortcut T, ratio 2/3 Fourier model]
status: proved
tier: 0
depends_on:
  - L13720
created: 2026-12-23T04:43:54Z
updated: 2026-12-23T06:31:56Z
---

# theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/_proof|_proof]]: Compare signed superblock coefficients with the transfer operator
and the Wiener norm. Exact integer products verify the bias table.
Relative entropy measures the loss for each binary density.
Separate continuum tests give conditional critical cutoffs.

[[theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence/_index|evidence/]]: Multiply integer polynomials for 397 Wiener intervals.
Enclose three scalar roots by rational series. A separate
calculation tests the continuum hypotheses for the cutoffs.

***

**The pressure bound for the integer Fourier moments holds on
explicit intervals at six biases and their reflections.**

## Statement

For $0<p<1$, $s>0$, set $g=\log(3/2)$ and
$W(t)=(1-4p(1-p)\sin^2(\pi t))^{s/2}$. For integers $k\ge1$
write $a_j=2^j3^{k-1-j}$ for $0\le j<k$ and
$F_{k,s}^{(p)}(t)=\prod_j W(a_jt)$. On continuous functions
of the circle let $P_p(s)$ be the spectral radius of
$T_{p,s}h(x)=\frac13\sum_{3y=2x\bmod 1}W(y)h(y)$. Put
$$
 \chi_p(s)=\limsup_{X\to\infty}
 \frac{\log\left(\sum_{v\in\mathbb Z,\ |v|\le X}
                   \prod_{i\ge1} W((2/3)^i v)\right)}{\log X},
 \qquad \theta_*(p)=\inf\{s>0:\chi_p(s)=0\}.
$$

**(a) Pressure.** Under Shmerkin (2019), Theorem 1.11,
$\chi_p(s)\le1+\log P_p(s)/g$ throughout the intervals below,
including their upper endpoints and the reflected biases $1-p$.

| $p$ | $1/5$ | $1/4$ | $1/3$ | $17/50$ | $2/5$ | $19/40$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0<s\le$ | $53/25$ | $8/5$ | $26/25$ | $1$ | $3/4$ | $9/20$ |

Also $\chi_{1/2}(s)\le1+\log P_{19/40}(s)/g$ for $0<s\le9/20$,
and $\theta_*(1/5)=\theta_*(4/5)>53/25$.

**(b) Two obstructions.** Write $F=F_{k,s}^{(p)}$. For
$p<1/2$ and $u=sp/(2(1-p))<1$ put
$\pi_*(t)=\prod_j(1+2u\cos(2\pi a_jt)/(1+u^2))$.
Let $\pi$ be the squared modulus of any polynomial with
exponents in the binary subset sums of the $a_j$, normalized
to integral one on the circle. With $0\log 0=0$,
$$
 \int\pi\log(F/\pi)
 = k(s\log(1-p)+\log(1+u^2))-
   D_{\rm KL}(\pi\Vert\pi_*),
 \qquad D_{\rm KL}(\pi\Vert\pi_*)=\int\pi\log(\pi/\pi_*).
$$
The maximum occurs exactly at the density $\pi_*$.
Separately, for every $0<p<1$ and every positive $s$ outside
the even integers, $\|F\|_{\mathcal A}=\sum_m|\widehat F(m)|>1$.

**(c) Critical cutoffs.** With the input of (a), each integer
vector passing the tests in [Section 5 of the proof](_proof.md)
implies its corresponding strict bound
$$
 \theta_*(1/4)<1.680933899,\quad
 \theta_*(1/3)<1.274949740,\quad
 \theta_*(1/2)<1.045689566.
$$
The three vector hypotheses are independent of the calculation
in (a).

## What it says

The finite test in (a) covers all real moment orders between
zero and each listed endpoint, with zero excluded. The pressure
bound follows because a second upper bound in a maximum lies
strictly below a known lower bound. Part (b) measures exactly
how much is lost by replacing the product density in that lower
bound with any correlated binary polynomial.

## What it does not give

There is no interpolation in the bias parameter. The balanced
estimate uses the pressure at $19/40$. No equality of the
fractional critical exponent with a pressure root follows.
A positive Wiener term for every fixed block does not exclude
its vanishing after normalization and passage to longer blocks.
The coefficient at zero alone cannot certify any row of (c).

## What was on file and what is new

L13720(c) gives the $1/4$ pressure row and the three upper
cutoffs $1.683993121$, $1.294994024$ and $1.064995086$.
Here five other rows use the same comparison, with an explicit
signed superblock argument. The entropy identity treats arbitrary
binary weights. The finite-block obstruction concerns the
absolute coefficient sum of the mask itself. At bias $1/4$,
L13720(c) bounds integrals of positive-Fourier minorants
for $s\ge331/200$.

**The search behind "new".** The 2026-12-23 corpus search
covered the ledger, theory and research pages and library cards
for L13720, Wiener pressure, Wiener norm, clipped digits and
the proposed cutoffs. The research pages on the linear floor
cite the minorant obstruction. The comparison concerns the
corpus only.

## Standing

Proved at tier 0 with the hypotheses above. The bias partitions,
the obstruction arguments and the candidate majorants come from
working notes on Bernoulli moments by Gemini 4 Neon. A separate
Gemini 4 Neon reader checked the partitions and boundary cases.
A GPT-6.2 Astra reader checked the density identity and reported the
three continuum calculations on the source notes. Both readers
were separate from the card author. No further independence
from the writers is assumed. These readings concern the source
notes only. The card author derived the arguments, recomputed
the partitions by integer polynomial multiplication and checked
the scalar cutoffs. The full continuum replay remains separate
and the vector existence assertions are outside the claim.

**Dependency roles.** The tier 0
[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720(c)]]
supplies the clipped lower bound for (a) and the normalized
majorant inequality for (c).
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin (2019), Theorem 1.11]]
has read status claims checked. It gives the finite-order
dimensions for separated homogeneous laws in (a) at contraction
$(2/3)^{kn}$ and enters both cited inequalities through L13720.
Part (b) needs neither input.

## How to verify

Read the [proof](_proof.md) and run the
[finite checks](evidence/_index.md). The default checks all
397 intervals and the scalar conversions. The additional
continuum calculation regenerates the integer vectors.

## Roadmap

One remaining question is whether the pressure bound extends
to $s=1$ at $p=2/5$, where the clipped lower bound is zero.
