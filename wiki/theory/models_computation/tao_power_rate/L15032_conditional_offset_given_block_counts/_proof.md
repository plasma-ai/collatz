---
name: theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_proof
desc: |
  Compare the number of placements and the number of trits.
  Prediction using past counts controls deterministic blocks.
tags: []
sources: []
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
## The threshold

The first $n$ blocks determine the offset modulo $3^m$ with
$m$ their total count. The supporting union has measure at
most $\prod_{i\le n} R_{r_i}^{-1}$. This tends to zero along
a subsequence when the mean logarithm is positive or when
it vanishes with nonzero variance. Use the strong law and
oscillation of a bounded centered random walk respectively.

Suppose $R_r=1$ almost surely. The case of all zero counts
is an atom. Otherwise $t=3$ and the counts are in $\{0,1\}$.
Indeed the valuation at three of $\binom tr$ is at most
$\lfloor\log_3 t\rfloor$ by the factorial formula. Thus
$t\ge3^r$ and $\binom tr>t$ if $r\ge2$.

The density at depth $m$ is the integer number of prefixes
landing in the observed ball. If there were an absolutely
continuous part, differentiation would give a point where
the prefix number stabilizes at some $k>0$ and the rescaled
conditional measures tend to Haar on each fixed quotient.
Indeed each subball at fixed further depth $d$ has volume
fraction $3^{-d}$, and the local density converges in mean
absolute deviation. The rescaled law is a mixture of $k$
translates with equal weights of the remaining law times
$2^{-nt}$. On the quotient modulo $3^d$ its common factor
has all Fourier coefficients bounded away from zero. Only
the next $d$ ones matter and each contributes $(z+z^2+z^4)/3$
for a root of unity of order dividing $3^d$. The vectors cannot
be equally spaced since $z^3=1$ implies $z=z^4$. Fourier
inversion forces the list of translations to tend to uniformity.
Then $3^d$ divides $k$ for every $d$, an impossibility.

## Moments

If there is a square integrable density, retaining diagonal
terms in the first block gives $Y\ge R_rY'$ with $Y=\|f\|_2^2$
and $Y'$ the same statistic on the tail. Independence gives
$\mathbb E R_r^\alpha\le1$ when the moment is finite. Equality
forces equality in the recursion. With negative log mean a
long repetition of a count giving $R_r<1$ followed by a tail
of bounded $Y'$ would then give $Y<1$ with positive probability.

For sufficiency use the analytic estimate `ph_paired_pressure`
proved in the article. It bounds the moment of order $\alpha$
of the squared norm for a finite prefix with an independent Haar
remainder, uniformly in the number of blocks. Here take exact
labels $D=r$. The required inequalities are
$$
 \mathbb E(t-r\log_2 3)>0,\qquad
 \mathbb E\big[(3^r((1-\epsilon)/N_r+\epsilon))^\beta\big]<1
$$
which follow from
$\mathbb E R_r^\alpha<1$ by Jensen and continuity for some
$\beta>\alpha$ and $\epsilon>0$. This also forces an interior
count of positive probability. The analytic estimate uses
L14301 on fixed length groups for the stationary components
and the Subspace Theorem in the entropy estimate at small
inputs. The prediction lemma allows exact counts in that
estimate even at $r=0,t$. On every fixed quotient the
prefix law converges, since the count tends to infinity.
All quotient squared norms are bounded by the lower limit
of the prefix squared norms. Fatou and martingale convergence
give the result. Negative logarithmic mean gives the strict
power test for some positive exponent by differentiation.

## Fair bits

For a binomial $(t,1/2)$ count $S_t$ the log mean divided by
$t$ equals $\frac12\ln3-\ln2+H(S_t)/t$. The increments of
entropy equal the information between a new fair bit and the
new sum. They decrease by data processing, so the average
does too. Compare $\prod_r N_r^{N_r}$ with $3^{t2^{t-1}}$.
Their bit lengths are $181043,181777$ for $14$ and
$393219,389521$ for $15$. These signs give the stated cutoff.
