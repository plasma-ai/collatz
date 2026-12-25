---
name: theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision/_proof
desc: |
  Convolve a signed error with two fair sums. Removing a
  common gap contributes its tilted probability.
tags: []
sources: []
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision/_proof

***

For [[theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision/_index|L15035]]
## The two durations

Let $\Gamma_j(s,t)$ be $3^j$ times the joint mass of the
collision, unequal first gaps and the two totals. Take
$\Gamma_0=0$. The signed arrays
$E_j=\Gamma_j-(P\otimes P)*\Gamma_{j-1}$ have finite summed
absolute moments of every order in $j,s,t$. Indeed the last
trit can be randomized with error smaller than every inverse
power by L14506, keeping the duration and the first gap.
The affine embedding for a fixed first gap multiplies first
norm by its probability. This gives the convolution for
each single word. Multiply, keeping unequal initial gaps.
Below density $j^K$ the cost is at most polynomial times
the original error. Above it the measure is $O(j^{-K})$,
so L15034 gives the result for arbitrarily large $K$.
Above a large multiple of $j$ for the total use the geometric
tails even after multiplying by $3^j$.

The sum of $E_j$ over all indices is $D$ by L13779. For
a fixed longest prefix of length $n-j$ and sum $u$ the
scaled mass is its $Q$ probability times
$\Gamma_j(s-u,t-u)$ for $j>0$. Identical words have scaled
mass one. This gives the linear expansion by summation.

## Normalization

Write $\pi_j=P^{*j}$. In the iterated convolution replace
each translated pair of laws of length $j-i$ by a pair of
length $j$. Unimodality and the largest atom bound give
first norm cost $O((i+s+t)/\sqrt j)$ for translations $(s,t)$
and $i\le j/2$. On the diagonal one more largest atom factor
gives $O((i+s+t)/j)$. Sum with $|E_i|$, using the moment
bounds also above $j/2$. The total errors to depth $n$ are
$O(\sqrt n)$ and $O(\ln(2n))$.

For the diagonal expansion the difference of two fair gaps
has characteristic function $1/(5-4\cos u)$. Fourier inversion
at zero gives $1/\sqrt{8\pi j}+O(j^{-3/2})$ for the return
mass after $j$ steps. The error follows by integrating
$O(ju^4 e^{-cju^2})$ near zero. After convolution, symmetry
in both totals cancels the linear translation term and the
second derivative costs $O(j^{-3/2})$ times the squared
translation. Thus the diagonal mass at $j$ is
$D/\sqrt{8\pi j}+O(j^{-3/2})$. Sum for the expansion,
and divide the two total errors by their respective masses
for the total variation estimates. The same sums through
$\lfloor nx\rfloor$ give the limiting fractions.
