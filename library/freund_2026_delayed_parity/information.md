---
name: freund_2026_delayed_parity/information
title: "Agreement after prescribed delays and entropy at one date"
desc: |
  Agreement after prescribed delays measures the
  cycle masses. The late entropy measures escape.
tags: []
sources: []
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# Agreement after prescribed delays and entropy at one date

[[freund_2026_delayed_parity/_index|Source digest]]

***

## Two observables

Use the shortcut map on an independent sample of integers
uniform through $X$. Write $v=\log_2 X$, $\theta=\log_2 3$,
$\gamma=1-\theta/2$, $\sigma=\theta/(2\gamma)$ and
$$
 \alpha_n=\Phi\left(\frac{n-v/\gamma}{\sigma\sqrt{v/\gamma}}\right),
 \qquad D_r=\sum_{C\ \mathrm{cyclic}} d_C^r\ell_C^{1-r}.
$$
Here $\Phi$ is the standard normal distribution function.
The component $C$ has density $d_C$ and period $\ell_C$.

In [MEET, (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/MEET.md) Freund gives the law of the first
agreement of $r\ge2$ independent orbits for fixed integer $r$.
Prescribe nonnegative integer delays $h_i$, possibly varying
with $X$. The probability of agreement by time $t$ is
$$
               D_r\prod_i\alpha_{t+h_i}+o(1)
$$
uniformly in $t\ge0$ and the delays. For eventual agreement
the answer is $D_r+o(1)$. For free choices after sampling,
it is $\sum_C d_C^r+o(1)$ with all components included.

Let $Y_n$ be the site at date $n$, $P_n$ its law and
$\delta_e$ the total density of escaping components.
For a fair binomial count $A_n$ out of $n$, set
$V_n=v-n+\theta A_n$. In [LATE, (1)–(3)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/LATE.md)
Freund gives, for every fixed $c>0$, uniformly for $n\ge cv$,
$$
 H(Y_n)=\mathbb E(V_n)_++
 \tfrac12(1-\alpha_n+\alpha_n\delta_e)\log_2 v+o(\log v).
$$
Entropy is in bits. For fixed real $r>1$ the sum of the
$r$th powers of the masses is $D_r\alpha_n^r+o(1)$.

## Reading status

**Claims checked.** Both draft statements use the indicated
shortcut dates. In LATE the normal scale uses $\sqrt n$
in place of $\sqrt{v/\gamma}$. Inside any fixed multiple
of the central width the ratio tends to one. Outside, the
two normal tails can be made uniformly small by increasing
the multiple. Partial summation gives the same densities
for the logarithmic weights used there.

The article proves the formulas from the local first visit
law, a restart with fair bits and an estimate on the information
in the site and count. It extends the entropy estimate to all
dates with $\log_2(1+\min(n,v))$ in place of $\log_2 v$.
It also bounds the information in the count given the site
simultaneously along a sampled orbit. This last estimate uses
the mass under the full population at each fixed date.
The draft formulas alone do not give it.
