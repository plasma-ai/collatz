---
name: theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth
desc: |
  Reciprocal masses at strict returns of the odd count separate
  extra cycles from escape by starting size. Weak convergence
  detects existence of every orbit's growth rate. The upper cutoff
  adds ln(2)/6 to the positive second moment.
tags: []
sources: []
id: L14362
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. Write log=log_2,
  theta=log 3, gamma=1-theta/2, c=gamma ln 2, D_i=2J_i-i for the
  number J_i of odd departures before i. At N=2m with m a positive
  integer put X=(4/3)^m, V=N^(1/6), U=X 2^(N^(2/3)). Retain
  D_i<0 for 0<i<N and D_N=0. Give each retained x<=U mass
  sqrt(pi m)/x at z=log(x/X)/sqrt N in mu_m. Components A under
  eventual meeting at arbitrary offsets have natural densities d_A.
  Use R of density u exp(-u^2/2) for u>0. As m tends to infinity,
  (1) the restriction to z<=0 converges weakly to
  c sum_A d_A Law(-(n-theta k)R/(2k-n)) over extra cycles with
  least shortcut period n and k odd sites. The mass at z>0 tends
  to c times escape density. Both conclusions hold also on keeping
  any fixed union of components and restricting the limits accordingly.
  The scalar mass for all retained x<=2^N tends to ln(3)/4 plus c
  times the density missing one.
  (2) Weak convergence of mu_m as finite measures is equivalent
  to existence of lim J_t(x)/t for every positive x and to existence
  of lim log(T^t x)/t for every positive x. Then the limit
  equals the cycle terms in (1) plus
  c sum_A d_A Law(theta lambda_A R/(2(gamma+lambda_A))) over
  escaping components of log growth rate lambda_A. The zero
  measure is the limit iff all positive starts reach one.
  (3) Put a_N=sqrt(N pi m) (ln 2) 4^(-m) binom(2m-2,m-1)/m.
  For some absolute alpha>0 and every D>0, uniformly on 2<=v<=V,
  mu_m((v,infinity))=a_N(V-v)+O_D(exp(-alpha v^2)+N^(-D)).
  Along any subsequence with weak limit mu, for each fixed p>0
  the moment of max(z,0)^p is its moment under mu plus
  a_N V^(p+1)/(p+1)+o(1). At p=2 the extra term tends to ln(2)/6.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13856, L13858]
created: 2026-12-23T00:44:29Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_proof|_proof]]: Expand a strict excursion at each odd branch, sum the signed input
classes and transfer moving cutoffs to first-passage levels.
Invert Gaussian averages before separating components. A uniform
estimate for two cutoffs recovers the missing positive moments.

***

**For strict returns to equal odd and even counts, starting size
separates extra cycles from escape. A limit for the size
distribution forces a growth rate on every fixed orbit.**

## Statement

Take the positive shortcut map $T(2u)=u$, $T(2u+1)=3u+2$.
Use $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$ and
$c=\gamma\ln 2=\ln(4/3)/2$. Let $J_i(x)$ count the odd sites
among $x,\ldots,T^{i-1}x$, and $D_i=2J_i-i$. For positive
integers $m$ put
$$
     N=2m,\qquad X=2^{\gamma N}=(4/3)^m,\qquad
     V=N^{1/6},\qquad U=X2^{N^{2/3}} .
$$
Take the finite measure
$$
 \mu_m=\sqrt{\pi m}\sum_{\substack{1\le x\le U\\
               D_i(x)<0\ (0<i<N)\\D_N(x)=0}}
                 \frac1x\,\delta_{\log(x/X)/\sqrt N}.
$$
Write $z$ for the real coordinate. Weak convergence here uses all
bounded continuous tests, including the constant one.

Two starts belong to one component if their forward orbits meet,
allowing different dates. Write $d_A$ for the natural density
of component $A$. Let $\mathcal C$ consist of the components of
cycles other than $(1,2)$ and $\mathcal E$ of the nonrepeating
components. In $A\in\mathcal C$ put
$$
 t_A=-\frac{n_A-\theta k_A}{2k_A-n_A},
$$
where $n_A$ is the least shortcut period and $k_A$ its odd count.
Let $R$ have density $u e^{-u^2/2}$ on $u>0$.

**(1) Two ranges.** As $m\to\infty$,
$$
 \mu_m|_{(-\infty,0]}\ \Longrightarrow\
        c\sum_{A\in\mathcal C}d_A\,{\rm Law}(t_A R),\qquad
 \mu_m((0,\infty))\longrightarrow c\sum_{A\in\mathcal E}d_A .
$$
Both conclusions hold on restricting the starts and sums to any
fixed union of components. Without this restriction, extending
the upper cutoff from $U$ to $2^N$ gives total mass tending to
$$
              \frac{\ln 3}{4}
               +c\sum_{A\in\mathcal C\cup\mathcal E}d_A .
$$

**(2) Inverting the distribution.** The following are equivalent.

* The measures $\mu_m$ converge weakly on $\mathbb R$.
* For every positive integer $x$ the limit of $J_t(x)/t$ exists.
* For every positive integer $x$ the limit of $\log(T^t x)/t$ exists.

When these hold, write $\lambda_A$ for the last limit on an escape.
Then the weak limit is
$$
 c\sum_{A\in\mathcal C}d_A\,{\rm Law}(t_A R)
 +c\sum_{A\in\mathcal E}d_A\,
       {\rm Law}\left(\frac{\theta\lambda_A R}{2(\gamma+\lambda_A)}\right).
$$
The limiting mass at zero is exactly $c$ times the density of
zero-rate escapes. The measures $\mu_m$ tend to zero if and only
if every positive start reaches one.

**(3) The upper cutoff.** Put
$$
 a_N=\sqrt{N\pi m}\,(\ln2)\,4^{-m}\binom{2m-2}{m-1}/m .
$$
There is an absolute $\alpha>0$ such that for every $D>0$,
uniformly for $2\le v\le V$,
$$
        \mu_m((v,\infty))=a_N(V-v)
                        +O_D(e^{-\alpha v^2}+N^{-D}).
$$
For every fixed $p>0$ along any subsequence with weak limit $\mu$,
$$
 \int z_+^p\,d\mu_m
   =\int z_+^p\,d\mu+\frac{a_N V^{p+1}}{p+1}+o(1),
 \qquad z_+=\max(z,0).
$$
The extra term is asymptotic to $(\ln 2)N^{(p-2)/6}/(2(p+1))$.
Thus it vanishes below order two, tends to $\ln(2)/6$ at order
two and diverges above order two.

## What it says

The two mass tests in (1) need no individual growth limits.
The cutoff at $U$ discards a fixed limiting mass from the full
representative interval $[1,2^N]$. Even at $U$ a part of mass
tending to zero still affects the second moment. The inversion
in (2) uses a different measure with a uniform Gaussian tail.

## What it does not give

The tail bound allows fluctuations on bounded positive intervals.
It gives no estimate forcing weak convergence. Existence of the
limit alone allows both extra cycles and escape, including escape
that gives mass at zero.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
allows earlier ties. For example $x=2$ qualifies on its balanced
row at every even length, whereas here it drops out after length
two. Its error for endpoints above two is of the order measured
by the present scaling.
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index|L13800]]
uses a growing barrier at odd returns and separates the outcomes
by terminal size.
[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]]
requires lower bounds on all the prefix counts.
Here a strict upper bound on each interior count gives an average
over first passages. Recovering individual limits requires
inverting both that average and the mixture over components.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for strict returns,
strict first returns, ballot prefixes, positive ballot sums,
Rayleigh mixtures and the cutoff term $\ln(2)/6$. No outside
literature search was made.

## Standing

Proved at tier 0. The statement and argument come from working
notes on strict returns and growth rates. Two Astra readers
separate from the writer and the card's author independently
reconstructed and challenged the transfer, inversion and cutoff
calculation. The [proof](_proof.md) derives all three parts,
including cancellation with a component restriction. The three
estimates below are taken at their recorded standing. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the component masses and their positivity.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
bounds the signed error after grouping by excess, maximum excess
and site. Its proof supplies the same comparison at a shorter
depth for a restricted set of components.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858, proof Section 5]]
bounds the reciprocal sum of distinct sites, hence the product
correction on an escape. All three inputs are at tier 0.

## How to verify

In the proof check the half unit at the odd image, the unit mesh
in the first-passage levels and the summation of signs before
integration. Check the two directions of the increment argument
when removing the averages. In the moment calculation compare
the tails before removing the cutoff. The proof uses no finite
enumeration.

## Roadmap

A proof of convergence in (2) would need control of the positive
part on bounded continuous tests. To prove convergence to one by
(1) it would suffice to show that the lower limit of the mass
through $2^N$ is at most $\ln(3)/4$.
