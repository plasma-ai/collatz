---
name: theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_proof
desc: |
  Use a constant profile and a final path of at most five steps
  for the lower bound. Bound the full count by the largest
  ternary offset mass and compute its mean by residue classes.
tags: []
sources: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_proof

***

For [[theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_index|L14149]]
use `prescribed_histories_last_path`,
`prescribed_histories_maximum_growth` and `ph_average_count`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
We give the argument for positive roots with first visits
counted from time zero.

## Strict paths

Write $\theta=\log_2 3$, $f(p)=H_2(p)-\theta p$ for binary
entropy $H_2$. Since $f'(p)=\log_2((1-p)/p)-\theta$, its
maximum is $f(1/4)=2-\theta=\log_2(4/3)$. At length $h$ take
$n=\lfloor h/4\rfloor$. For large $h$ the ratio $n/h$ lies in
$[1/5,1/4]\subset(0,p_*)$. The constant profile $a_i=n/h$
sums to $n$. By
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]],
for every odd $z\in U_3$ there are at least
$$
             2^{hf(n/h)-o(h)}=2^{h\log_2(4/3)-o(h)}
$$
distinct starts reaching $z$ in $h$ steps with all earlier
sites strictly above $z$, uniformly in $z$. Here continuity
at $1/4$ suffices.

Given $y\in U_3$, choose $2\le g\le5$ with
$2^gy\equiv4$ or $7\bmod9$. Try $g=2,4$ for $y\equiv1\bmod3$
and $g=3,5$ otherwise. Both candidates give $1\bmod3$ and
multiplication by four cycles $1,4,7$ modulo nine. Hence
$z=(2^gy-1)/3$ is an odd positive integer prime to three.
For $y>1$ we have $z\ge(4y-1)/3>y$. For $y=1$ take $g=4$
so $z=5$.

Use the strict paths at $z$ with $h=H-g$ and append the
$g$ steps $T^iz=2^{g-i}y$ for $1\le i\le g$. All sites
before the last exceed $y$, including those before $z$.
This excludes earlier visits even if $y$ lies on a cycle.
Since $g\le5$, the logarithm of the count is at least
$H\log_2(4/3)-o(H)$ uniformly in $y$. For each $\epsilon>0$
the loss is at most $\epsilon H\log_2(4/3)$ for all
sufficiently large $H$.

## The upper bound at every root

Read an infinite sequence of independent bits with probability
$1/4$ of a one. The successive waiting times $g_i$ for ones,
including each successful bit, are independent with
$\Pr(g_i=r)=(1/4)(3/4)^{r-1}$ for $r\ge1$. Put
$$
 s_i=\sum_{a=1}^i g_a,\qquad
 Y_j=\sum_{i=1}^j3^{i-1}2^{-s_i},\qquad
 \mu_j=\mathcal L(Y_j\bmod3^j).
$$
Powers of two in denominators are inverted modulo $3^j$.
These gaps have exactly the law in `prescribed_histories_maximum_atom`.
The accompanying paper derives the convolution identity of
[Garcia-Labiad's preprint, Proposition 4.1](https://doi.org/10.5281/zenodo.24295035)
in the proof of that lemma. The lemma gives, for fixed $1<p<\infty$,
$$
 3^{j(p-1)}\sum_u\mu_j(u)^p=2^{o(j)}.
$$
Hence $3^j\|\mu_j\|_\infty\le3^{j/p}2^{o(j)}$. Taking the
upper limit of the binary logarithm divided by $j$, then
letting $p$ grow, bounds it by zero. The largest mass is at
least $3^{-j}$, so $3^j\|\mu_j\|_\infty=2^{o(j)}$.

Reverse the first $H$ bits to obtain a candidate parity word.
Each particular word with $j$ ones has probability
$(1/4)^j(3/4)^{H-j}=(3/4)^H3^{-j}$. Its ones are at
positions $H-s_i$ for $1\le i\le j$, indexed from zero.
The affine expression for the endpoint is therefore
$3^j2^{-H}x+Y_j$. At fixed $y$ the word determines at most one
start and requires $Y_j\equiv y\bmod3^j$, as in
`ll_words_progressions` in
`paper/parts/p04_backward_tree/inverse_words.tex`.
Write $P_{H,j}(y)$ for the starts in $P_H(y)$ with exactly
$j$ odd departures. Dropping the restriction that precisely
$j$ ones occur by time $H$ gives
$$
 (3/4)^H3^{-j}\#P_{H,j}(y)\le\mu_j(y\bmod3^j).
$$
At $j=0$ the empty sum gives mass one modulo one. Thus
$$
 (3/4)^H\#P_H(y)\le\sum_{j=0}^H3^j\|\mu_j\|_\infty.
$$
Put $a=\log_2(4/3)$. For any $\epsilon>0$, beyond a fixed
index each summand is at most $2^{\epsilon a j/2}$. The
initial terms have bounded sum, so for large $H$ the entire
sum is at most $2^{\epsilon a H}$ independently of $y$.
This proves $\#P_H(y)\le(4/3)^{(1+\epsilon)H}$.

Take the larger of the two thresholds for this $\epsilon$.
Since $P^\flat_H(y)\subseteq P_H(y)$, both normalized
logarithms lie in $[(1-\epsilon)a,(1+\epsilon)a]$ throughout
$U_3$. At each depth the counts take integer values bounded
by $2^H$ since there is at most one start per word. Both
extrema exist and their normalized logarithms lie in the
same interval. This proves uniform convergence and gives
the rates for the minima and maxima.

## The full mean

At fixed $H$ the all-even word contributes $x=2^Hy$ at every
root. If $3\mid y$ then the only immediate predecessor is $2y$,
again divisible by three, so this is the entire level.

For a word of length $H$ with $j\ge1$ ones,
`ll_words_progressions` in
`paper/parts/p04_backward_tree/inverse_words.tex`
gives one positive start at every positive target in exactly
one class modulo $3^j$. Indeed the word fixes the start modulo
$2^H$ and an increment of $2^H$ raises the image by $3^j$.
The representative in $[0,2^H)$ is positive since $j>0$.
Its image lies below $3^j$ by the induction in that lemma,
so the progression includes the least positive target.
The class is invertible because the last odd step lands at
$2\bmod3$ and subsequent halvings preserve $U_3$.
Its relative frequency among $y\le Y$ in $U_3$ tends to
$1/(2\cdot3^{j-1})$. Summing over the finitely many words
gives the limiting mean
$$
          1+\frac32\sum_{j=1}^H\binom Hj3^{-j}
            =\frac32(4/3)^H-\frac12.
$$
This also holds at $H=0$ by the empty sum.

The mean alone also bounds both minima from above. For each
$H$ the minimum first-visit count is at most the minimum full
count, which is at most this mean.
