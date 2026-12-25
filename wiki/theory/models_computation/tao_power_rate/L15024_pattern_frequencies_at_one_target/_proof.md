---
name: theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_proof
desc: |
  Average block costs over offsets. For the lower bound
  permute the blocks of large information content in a
  prefix, then prescribe any one order in the suffix.
tags: []
sources: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_proof

***

For [[theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_index|L15024]]
write $j(v)$ for the number of ones in $v$. Put
$$
 R_b(\mu)=b^{-1}\sum_{|v|=b,\ \mu[v]>0}
       \mu[v](-\log_2\mu[v]-\theta j(v))_+ .
$$
By L15023 and its proof $R_b\to R$. At each component the
mean of $-\log_2\mu[v]$ is at least that component's block
entropy by nonnegative relative entropy. Taking positive parts
after averaging on each component gives $R_b\ge R$. Thus $R$
is an infimum of continuous functions and is upper semicontinuous.

**One residue.** A word with $j$ ones maps a start $x$ to
$(3^jx+A)/2^H$, where
$A=\sum_{i:w_i=1}2^i3^{\#\text{ later ones}}$, starting at zero.
At fixed target $y$ integrality singles out $y=2^{-H}A\bmod3^j$.
Inverting from the end, each odd inverse step consumes exactly
one trit of this congruence and each even step is a doubling.
Thus every positive representative works. For $j>0$ the class
is prime to three. In forward order a suffix of length $L$
prescribes a single input residue modulo $2^L$ since changing
the start by $2^i$ fixes $i$ parities and flips the next.

**Upper bound.** Use positive probabilities $a_v$ on the
$b$-words and costs $c(v)=-\log_2\min(1,3^{j(v)}a_v)$.
Among $b$ splittings into full blocks and two short ends,
one has total full-block cost at most
$H\sum_v\widehat\mu[v]c(v)/b$ where $\widehat\mu$ is the
empirical law. Each nonwrapping position is used once and
cyclic costs are nonnegative. Fix the splitting, ends and
count of ones in each full block. In reverse order encode
each bit $a$ by $EO^a$. Weights $2^{-c(v)}$ at count $j$ sum
to at most $3^j$. Use weight one on each fixed end. By L14301
the sum of product weights at one target is at most
$2^{o_b(H)}$ since the total encoded length lies in $[H,2H]$.
There are at most $b2^{2b}(b+1)^{H/b}$ choices of fixed data.
The upper rate is at most
$(\log_2(b+1)+\sum_v\mu[v]c(v))/b$.
Let $a_v\to\mu[v]$, then $b\to\infty$.

**Lower bound.** Reserve an initial one for $j_H>0$. For fixed
large $b$ set
$$
 N=\left\lfloor b^{-1}\min\{(j_H-1)/p,(H-j_H)/(1-p)\}
    \right\rfloor,\qquad n_v=\lfloor N\mu[v]\rfloor
$$
omitting undefined terms. By stationarity these blocks fit
the budgets of zeros and ones, with $o_b(H)$ filler at the end.
At any interior position the block distribution gives the
desired pattern frequencies in the limit. A length-$m$ window
crosses a cut or touches filler at most a fraction
$m/b+o_b(1)$ of the time, so $b>2m^2$ suffices for large $H$.

Use the blocks with $0<\mu[v]\le3^{-j(v)}$ in a prefix after
the initial one. Let $\lambda$ be their total mass and $k$ the
number of ones in the prefix including the first. Denote by
$N_+$ and $N_-$ the two multinomial counts for the prefix and
the remaining blocks. Fix the suffix. Every prefix determines
an invertible class for the intermediate site $z$ modulo $3^k$.
Two lifts modulo $3^{k+1}$ give starts prime to three, since
adding $3^k$ changes the start by a power of two. Thus some
lift supports at least $N_+3^{-k}$ prefixes. Combine it with
the binary residue for the suffix and an extra bit one by the
Chinese remainder theorem. Take $z$ arbitrarily large so that
the final odd target lies on no cycle of period at most $H$.
Only finitely many return words are possible and each has at
most one fixed point. All selected paths now make first visits.

Stirling gives rates $R_b(\mu)+\lambda\log_2\lambda/b$ for
$N_+3^{-k}$ and $(H_\mu(X^b)-H_2(\lambda))/b$ for $N_+N_-$.
Here $0\log_2 0=0$. Take $b\to\infty$ to get the lower rate.
For $j_H=0$ on a subsequence the limiting law is all zeros,
and the halving path suffices there. With no count restriction
one can choose $j_H\ge1$.

**Power sums.** Hold any suffix fixed. Its affine slope has
ternary valuation $j_H-k$, so each class of $z$ modulo $3^k$
gives one target class. By convexity and then merging across
suffixes, the sum is at least $N_-N_+^q3^{-(q-1)k}$.
For the reverse bound use $(\max C_u)^{q-1}\sum C_u$.
To bound the last sum take the uniform law on all counted
words. Write $\rho$ for their mean empirical law. On each grid
apply entropy subadditivity, average over grids, include missing
cyclic windows and use concavity to get
$\log_2\sum C_u\le H H_\rho(X^b)/b+2b$. Since $\rho\in U_m$,
letting $H$, then $m$, then $b$ grow gives the desired rate.
