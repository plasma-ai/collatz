---
name: theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_proof
desc: |
  Subtract the visits with their phases. On the remaining
  paths use the height at a restart and count the short
  representatives of every observation in a common modulus.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_proof

***

For [[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]]
## Visitors

By `landing_law` (e) the densities sum to one. Each
component contains a site prime to three and hence has
positive density by L14158. Insist that every target be
prime to three, as are all sites after an odd departure.
Choose finitely many components of density sum at least
$1-\epsilon$, with targets on their cycles or so far along
their escaping rays that at least $1-2\epsilon$ of starts
eventually visit a target. This uses `odd_component_law`.
In L14158 use the first visit by $t$. A bounded shift in
the Gaussian center and a scale ratio tending to one cost
$o(1)$ in first norm. Under reciprocal sampling partial
summation on the interval of ratio three averages the
profile over a period. On cycles we can also average for
uniform starts. Group dates modulo the cycle length and
use the geometric sum bound on each nonzero Fourier
frequency, since $\theta$ is irrational.

If the escaping target is $y=T^p u_C$, put $j$ equal to
the visit date minus $p$. Then $T^{t-j-p}y=T^{t-j}u_C$
and
$$
 p+\log_2(y/D_\infty(y))\equiv
 \log_2(u_C/D_\infty(u_C))\pmod\theta .
$$
The measure of products for the visitors to $y$ is a
submeasure of $\sigma_C$, missing only the component
density minus the visit density. Integrating the bounded
kernel and summing gives the second term of $R$ within
$O(\epsilon)+o(1)$ in first norm. The full second
term has mass $f(0)+o(1)$
by averaging the phases and summing the Gaussian.

## A common set of observations

Let $r=\lceil t^{1/3}\rceil$, $k=\lfloor r/4\rfloor$,
$H=t^{2/5}$. Replace every trit above the lowest $k$ by
a uniform digit independent of the rest, and keep the
uniform part prime to three. In $\lambda_M$ this costs
$O(k^{-19})$ in first norm by `eng_digit_lemma` with
exponent 20 summed downwards. For $u$ uniform up to
$2^r M$, $T^r u$ modulo $M$ has the same smoothed law
up to $O((r+1)k^{-19})$. Indeed given the first $r$ bits
with $l$ ones, the endpoint is uniform above the lowest
$\min(l,v_3(M))$ trits. Ignore $l<k$ at exponential
cost, smooth at fixed $l$ by `lem_gap_word` and sum.
The retained trits come from the reversed word continued
with fresh fair bits.

Let $S$ consist of observations with a representative
$1\le y\le M_w 2^{-H/2}$. If $n_w=M_w/2^h\le2^{H/4}$,
at most $2^{h-H/4}$ words in $S$ meet this bound on $n_w$.
Otherwise the number of representatives per word is
at most $n_w2^{-H/2}+1$. The smoothed mass of a class
modulo $M_w$ is at most $3^k/M_w$. Smoothing just once
at a common multiple gives
$$
 \mathcal U(S)\le2^{-H/4}+3^k(2^{-H/2}+2^{-H/4})+o(1).
$$

## Height and complete periods

First sample uniformly up to $D\in[X,3X]$. In the fair
coupling stopped at height $t^{1/4}$ take $s=t-r$,
$v_i=\log_2 D-i+\theta A_i$ for fair counts $A_i$ and
$E=\{\min_{i\le s}v_i>H\}$. On $E$ the restart at $s$
uses a uniform $u$ up to $2^{v_s}$ given the prefix,
before conditioning on coupling success. The error is
$o(1)$. Except on negligible mass the start is at least
$D2^{-t^{1/4}}$. The coupled count bound and the positive
offset keep the height above $H-O(t^{1/4})$ until $s$.
The last $r$ steps lose at most $r$. Thus we have avoided
the fixed targets. Reversing increments shows that
$v_s-\min_{i\le s}v_i$ is tight since the walk has
negative drift. The binomial normal approximation gives
$\Pr(E,v_s>z)=1-f(z)+o(1)$ uniformly in $z\ge0$.
This accounts for all nonvisitors up to $O(\epsilon)+o(1)$.

For $v_s>K(w)+H$, prescribe the $r$ letters and $w$.
The class of $u$ has modulus $2^{r+h}$ and the observation
repeats after $n_w$ lifts. The incomplete period costs
$O(n_w2^{-v_s})=O(2^{-r-h}2^{r-H})$ on this pair.
Sum over the pairs, then use the complete law at the
common modulus. For $v_s<K(w)-H$ the observation is
in $S$ since $T^r u\le2^{r+v_s}$. The remaining strip
costs $o(1)$. Within $H$ of $h$ this follows from the
height law. Higher up the word is uniform within
$O(2^{r-H})$ by complete periods modulo $2^{r+h}$,
so average the height estimate at each word's own cutoff.

## Subtraction

Off $S$ the nonvisitor law is the sum over $w$ of the
restriction $\mathcal U_w$ times $1-f(K(w))$ up to
$O(\epsilon)+o(1)$. The height errors multiply the word
masses. Partial summation gives the same result for
reciprocal sampling. Subtract the nonvisitor model.
The deficit $\sum_w(f(K(w))-f(0))\mathcal U_w$ has
negligible mass on $S$, where the surplus has the same
total mass up to the error. Let $\epsilon$ decrease to
zero. For $|L-\gamma t|=O(\sqrt t)$ strict increase and
uniform continuity of $\Phi$ give the stated criterion.
In the example $f(K)=\Phi((t-2q)_+/\sqrt t)$. The normal
limit gives $1/4+\int_0^\infty\Phi(z)\varphi(z)\,dz=5/8$.
