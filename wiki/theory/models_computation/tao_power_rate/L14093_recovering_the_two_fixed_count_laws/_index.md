---
name: theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws
desc: |
  Recover two fixed-count laws by a common randomization of
  the integer endpoint.
tags: []
sources: []
id: L14093
statement: |
  In the critical octave experiment of L14092 let the return
  count n lie with t in an interval of width w=o(sqrt(t)).
  Draw the starting row and n jointly. Allow rows a/2^P mod 3^e
  with |a|<=2^H, H=o(t) and P=o(sqrt(t)). Even with both
  choices hidden, the endpoint alone recovers the two laws of
  L13793 at count t to vanishing error by one randomized rule.
  The observation distance in total variation is
  D(t+e,t)/2+O((1+w+P+sqrt(H))/sqrt(t)+t/L^2+2^(-L/3)).
  This holds with any common report of the choices and duration.
  One deterministic endpoint test attains the same error
  simultaneously for all these mixtures. In particular the
  zero row attains the maximum over all rows up to this error.
  [map: positive odd Syracuse]
status: proved
tier: 0
depends_on: [L13744, L13793, L14092]
created: 2026-12-18T01:24:01Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14093_recovering_the_two_fixed_count_laws/_proof|_proof]]: Align the durations, add a random shift and couple two
shortcut paths with different initial odd counts.

***

**Can hiding the number of odd returns improve the upper
bound on the zero row?** In the window below, any improvement
to the limiting bound would also hold with both clocks given.
This concerns the distributions in a test between two hypotheses.
The construction does not identify the hidden clocks of a sample.

## Experiment

Use the odd return $Sx=\operatorname{oddpart}(3x+1)$ and
the octave of
[[theory/models_computation/tao_power_rate/L14092_integer_endpoints_at_hidden_return_counts/_index|L14092]].
With $c=\log_2 3$ take positive integers $t,e,M$ satisfying
$$
 c(t+e)=2t+s\sqrt{2t}+o(\sqrt t),\qquad
 L=M-ce-2t,\qquad L/\sqrt t\to+\infty
$$
for fixed real $s$ as $t\to\infty$. Fix integers $N\le t\le m$,
$P\ge0$ and $H\ge1$ with
$$
 w=m-N=o(\sqrt t),\qquad P=o(\sqrt t),\qquad H=o(t).
$$
Draw a row $r$ and a count $n$ with any joint law supported on
$$
 N\le n\le m,\qquad r\equiv a2^{-P}\pmod{3^e}
 \quad\text{for some integer }|a|\le 2^H.
$$
In both experiments draw these choices first, with the same law.

* In the first, sample $x$ uniformly among odd integers in
  $[2^M,2^{M+1})$ in the designated row $r$.
* In the second, sample uniformly among all odd integers in the
  octave, independently of the choices.

Observe $S^n x$. A countable report may also be drawn by any
common kernel given $r,n$ and the total number of halvings $h$.
This includes silence and full disclosure.

## Recovery

For independent gaps with $\Pr(g_i=j)=2^{-j}$ at $j\ge1$ put
$$
 H_i=\sum_{j=1}^i g_j,\qquad Z_i=\sum_{j=1}^i3^{j-1}2^{-H_j}.
$$
Let $\mu_i$ be the law of $(H_i,Z_i\bmod 3^{i+e})$ and
$\nu_i$ the same law after replacing the top $e$ trits by
independent uniform digits. Let
$$
 E=\frac{1+w+P+\sqrt H}{\sqrt t}+\frac{t}{L^2}+2^{-L/3}.
$$
One randomization of the endpoint alone, independent of the
joint law and report, sends the two observation laws to within
$O(E)$ in total variation of $\mu_t,\nu_t$ respectively.
Conversely, given the joint law and report kernel, a common
randomization of the two target laws reproduces the observations
to within $O(E)$. Consequently their total variation distance is
$$
                    \delta=\tfrac12 D(t+e,t)+O(E),              \tag{1}
$$
where $D$ is the full first norm of
[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]].
One deterministic event depending only on the endpoint attains
a difference of probabilities at least $\delta-O(E)$ for every
allowed mixture and report. All errors are uniform in those choices.

## Roadmap

Revealing both choices and the duration gives the upper bound
in (1) for arbitrary rows. Thus for any prescribed count law
in the window the zero row attains the maximum to within $O(E)$.
The zero-row limit is $\Phi(s)$ exactly when this is the limit
of $D(t+e,t)/2$. Here $\Phi$ is the standard normal distribution
function. L13793 (2) gives the lower limit inequality.
The matching upper bound remains open even when the mean and
minimum over rows in L14092 reach that limit.

The restriction on the mixture matters. With a uniform hidden
row among **all** $3^e$ classes, count $t$ and no report,
the distance is $O(3^e2^{-M})$ already at input by counting
the odd integers in each class. This tends to zero while
$\Phi(s)>0$. There is no conclusion about a fixed positive input.
