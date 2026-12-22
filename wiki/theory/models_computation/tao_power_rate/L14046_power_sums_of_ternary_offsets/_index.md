---
name: theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets
desc: |
  The ternary offset retains the smaller of the input entropy
  rate and the trit capacity at every order from one to infinity.
  At a fixed odd count two transitions govern the power sums.
tags: []
sources: []
id: L14046
statement: |
  Use binary logs. Take independent positive integer gaps of
  common law pi with an exponential tail, and H_i their partial
  sums. Let mu_k be the law of sum_{i=1}^k 3^(i-1) 2^(-H_i)
  modulo 3^k. At every fixed order 1<=p<=infinity the Renyi
  entropy of mu_k divided by k tends to min(log 3,H_p(pi)),
  using Shannon entropy at one and min-entropy at infinity.
  For n-bit words with j ones, take H_i to be their distances
  from the end, starting at distance one. Let N_u count words
  at residue u modulo 3^j. For fixed real 1<p<infinity the
  log of sum_u N_u^p divided by n is F_p(j/n)+o(1) uniformly
  in j. With h binary entropy, F_p follows p h(x)-(p-1)x log 3
  up to the interior root b of (1-b)^p+3^(p-1)b^p=1, then
  follows the straight line to h at 1-(1-b)^p and agrees with h
  thereafter. The largest N_u over all j,u is (4/3)^(n+o(n)).
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T10:22:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_proof|_proof]]: Compare a law with a mixture of its translates. Condition on lower digits to bound the entropy loss.

***

## Gap distributions

Use binary logarithms. For a discrete law $a$ and $1<p<\infty$, put
$$
 H_p(a)=\frac{\log\sum a^p}{1-p},\qquad
 H_1(a)=-\sum_{a(z)>0}a(z)\log a(z),\qquad
 H_\infty(a)=-\log\max_z a(z).
$$
Take independent positive integer gaps of common law $\pi$ with a finite positive exponential moment. Put
$$
 H_i=g_1+\cdots+g_i,\qquad Y_k=\sum_{i=1}^k3^{i-1}2^{-H_i},
 \qquad \mu_k=\mathcal L(Y_k\bmod 3^k).
$$
For each fixed $1\le p\le\infty$,
$$
 \lim_{k\to\infty}\frac{H_p(\mu_k)}k=\min\{\log3,H_p(\pi)\}.
$$
For geometric gaps this rate at orders above one is [Garcia-Labiad, Theorem 1.5](https://doi.org/10.5281/zenodo.24295035). The argument below allows nongeometric laws. It controls the powers of the conditional shift masses without assuming that all gap words of a fixed total have equal probability. This is a rate statement. For the special law $\pi(g)=2^{-g}$, [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]] gives finer estimates, including a linear asymptotic for the normalized second moment. See also [Garcia-Labiad on collision energy](https://doi.org/10.5281/zenodo.25309161) for this special law.

## Fixed number of odd steps

Read a binary word of length $n$ backwards. Write $1\le H_1<\cdots<H_j\le n$ for the positions of its ones, counting from one at the last bit. Then $Y_j$ is the shortcut affine offset in the endpoint $3^j2^{-n}x+Y_j$. Let $N_{j,u}$ count words with $j$ ones giving residue $u$ modulo $3^j$, with $N_{0,0}=1$.

For each fixed $1<p<\infty$ and $x=j/n$,
$$
 \frac1n\log\sum_u N_{j,u}^p=F_p(x)+o(1)
$$
uniformly over $0\le j\le n$. Write $h$ for binary entropy. Let $b$ be the unique root in $(0,1)$ of $(1-b)^p+3^{p-1}b^p=1$ and put $d=1-(1-b)^p$. The function $F_p$ is $p h(x)-(p-1)x\log3$ on $[0,b]$, is $h(x)$ on $[d,1]$ and interpolates linearly between the two values at $b,d$. For $p=2$ the joins are $1/2,3/4$ and the middle segment is $2-x\log3$.

Uniformly over the same counts,
$$
 \frac1n\log\max_u N_{j,u}=
 \begin{cases}
 h(x)-x\log3 & x\le 1/3,\\
 (1-x)\log(3/2)&x\ge 1/3
 \end{cases}
 +o(1).
$$
In particular the largest multiplicity across all counts is $2^{n\log(4/3)+o(n)}$, and a maximizing count satisfies $j/n\to1/4$. No individual prescribed residue is required to attain the maximum.

## Roadmap

The maximal multiplicity concerns a choice of residue. It need
not be attained at a prescribed residue.
