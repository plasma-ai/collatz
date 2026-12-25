---
name: theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_proof
desc: |
  Count adjacent odd steps and rearrange the phase integral.
  At strict records cut the last specified number of ones.
  For moving windows average away the phase.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_proof

***

For [[theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_index|L15066]]
## Transfer

For all three events L15063 gives vanishing error.
On an escaping orbit suppose the number of hits in each
prefix of length $l\le t$ is at least $rl-o(\sqrt t)$
uniformly in $l$. As in L15065, partial summation gives
a phase density bounded by one with mass at least $r$.
Filling the lowest fraction $r$ of the kernel gives
$F(r)$ for each shift. Multiply by $R d_C$. The upper
bounds use the entire mass of all components missing one.

## One residue

Under $\lambda_9$ the two gaps have independent residues
$1,\ldots,6$ of probabilities $(32,16,8,4,2,1)/63$.
The residue is eight just for first gap one modulo six
and second gap odd, or first gap five modulo six and
second gap even. Thus the probability is $22/63$.
The usual cycle never hits. Two consecutive odd steps
give $(9y+5)/4\equiv8\bmod9$. There are at least
$2J_l-l-1$ adjacent pairs in $l$ steps. With the endpoints
shifted by one step at bounded cost, on escaping orbits
we can take $r=2\lambda-1$, giving $F(r)=1/6$. On a
nonstandard cycle the odd sites are at least five since
three reaches one. The multiplier bound gives odd fraction
at least $\log_{16/5}2>7/12$. Thus the frequency of
adjacent odd steps exceeds $1/6$.

## Ternary classes

For the count reverse the words. Use iid bits of bias
$\beta$. At length $n$ the centered walk stays positive
and ends at $s=a-\beta n>0$. For either sign of the
increments, survival above zero for $k$ steps from $u\ge0$
costs $O_\beta((1+u)/\sqrt k)$. Indeed for $u<\sqrt k$
stop on exit from $[0,\sqrt k]$ or at $k$. Final height
plus one is nonnegative with mean $u+1$ and bounded by
$\sqrt k+2$. This bounds upper exit and gives a second
moment at most $(u+1)(\sqrt k+2)$. The stopped variance
is the mean duration times $\beta(1-\beta)$, bounding the
probability of duration $k$ by the same order. Use this
at zero on the first third and from $s$ backwards on the
last third. The independent middle third must meet an
exact sum of probability $O_\beta(1/\sqrt n)$. Multiply
by the reciprocal probability per word,
$2^{aH_2(\beta)/\beta}(1-\beta)^{s/\beta}$. Summing over
$n\ge a$ with $s>0$ gives the bound since the geometric
factor absorbs $1+s$.

For a lower bound on the number of words take
$n=\lceil(a-1)/\beta\rceil-1$. Among length $n$ words with
$a-1$ ones a fraction at least $1/n$ stay on or above
their chord by rotation at the minimum. Its slope exceeds
$\beta$. Append one and reverse. Stirling's bounds give
the matching order. Distinct words need not have been
distinguished after reduction.

Even at $p_*$ the fraction of listed classes is
$O(a^{-3/2})$. Under $\lambda_{3^a}$ keep the lowest
$\lfloor(\log_3 a)/4\rfloor$ trits and smooth the others
as in L15063 at cost $o(1)$. The new maximum mass is
at most $a^{1/4}3^{-a}$. Thus the list has negligible mass.

For $a\ge2$ each listed word ends in two ones since $\beta>1/2$.
The resulting residues are eight modulo nine. Neither
these nor $3,\ldots,a$ meet the usual cycle. The latter
entries eventually contain every site on each fixed other
cycle. On an escaping orbit $J_l\ge\lambda l-O_C(1)$.
Each strict record of $J_l-\beta l$ above its previous
maximum raises it by at most $1-\beta$. Thus by step $l$
there are at least $(\lambda-\beta)l/(1-\beta)-O_C(1)$
records. After the first $a$ ones cut each record at its
$a$th last one inclusive. Every suffix has odd fraction
above $\beta$ and the endpoint modulo $3^a$ is independent
of the input. The initial loss is $O_C(a)$.

## Binary classes

The fair word rarely passes by the binomial variance.
All sites on each fixed nonstandard cycle eventually pass
and none on the usual cycle do. On an escaping orbit the
moving averages $J_h/h$ have partial sums through $l$
terms differing from $J_l$ by at most $2h$. Partial
summation against the normalized Gaussian weights gives
mean at least $\lambda-o(1)$. Multiplication by the
normalized phase factor changes the mean by $o(1)$.
Approximate that continuous factor by a trigonometric
polynomial. Each fixed nonzero frequency costs
$O(1/\sqrt t+1/h)$ by the geometric sum bound and
partial summation since the averages change by at most
$1/h$ per step. Apply
$\mathbf1_A(y)\ge 2J_h(y)/h-1-2u_h$ and sum, first over
finitely many components and then over all.
