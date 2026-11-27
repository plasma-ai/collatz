---
name: theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction/_proof
desc: "Equal run histograms at states 91 and 155 cancel the nonlinear correction, while their coefficient gain exceeds the available logarithmic clock."
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction/_proof

***

First, boundedness below forces $\alpha\ge0$. Indeed, take
$x=2^L$ for $L\ge2$. Then $x+1=2^L+1$ always has trailing valuation
zero and run multiset $\{1,1\}$. The value of $\Psi$ is fixed while
$\log(x+1)$ tends to infinity.

In the actual orbit of 27 the states at times 11 through 15 are

$$
91\longrightarrow137\longrightarrow206\longrightarrow103
\longrightarrow155.
$$

These states and all preceding states are coefficient-live. At the two
endpoints,

$$
92=(1011100)_2,\qquad156=(10011100)_2,
$$

so both trailing valuations are 2 and both run multisets are
$\{1,3\}$. Therefore

$$
F(155)-F(91)=\alpha\log(39/23)\ge0.
$$

The segment contains three odd inputs and one even input, giving
$s_{15}-s_{11}=\log(27/16)$. Summing the proposed four pointwise
inequalities would give

$$
\log(27/16)\le\theta\log(16/12)
\le\tfrac32\log(4/3).
$$

This is false: $(27/16)^2>(4/3)^3$ is precisely
$3^9>2^{14}$, or $19683>16384$. This proves the statement for every
$\theta\le3/2$, including every admissible coefficient below $40/39$.

The cancellation uses two states of the same ordinary source. It does not
replace that source by a word realizer, and it says nothing about a
correction that retains the intervening zero gap.

This proof is author-recorded and has no external mathematical premise.
