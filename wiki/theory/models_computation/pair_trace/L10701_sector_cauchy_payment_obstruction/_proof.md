---
name: theory/models_computation/pair_trace/L10701_sector_cauchy_payment_obstruction/_proof
desc: "Sectorwise Fourier Cauchy budgets grow at a fixed cutoff where the exact cumulative count vanishes."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10701_sector_cauchy_payment_obstruction/_proof

***

This is an author-recorded obstruction to a declared absolute norm.
Let $c_r=c_{n,o}(r)$, $q=3^{o+1}$, $B=\binom no$, and $w=a^ob^{n-o}$.
For the indicator of $1\le r\le R$, subtract the constant means in the
finite Fourier identity of L10697. Parseval and Cauchy--Schwarz give the
error budget

$$
\mathcal C_{n,o}(R)=w
\sqrt{\left(\sum_r c_r^2-\frac{B^2}{q}\right)
                 \left(R-\frac{R^2}{q}\right)}.        \tag{1}
$$

The nonnegative integer multiplicities give $\sum c_r^2\ge B$. Fix a
nonnegative number $e$ of even letters and take $o=n-e$ and physical cutoff
$z=2$, so $R=\lfloor2\cdot3^o/2^n\rfloor$. For all sufficiently large $n$,
$B-B^2/q\ge B/2$, $R-R^2/q\ge R/2$,
$B\asymp_e n^e$, and $R\asymp_e(3/2)^n$. Therefore

$$
\mathcal C_{n,n-e}(R)\ge c_e n^{e/2}(3/2)^{3n/4}\longrightarrow\infty
$$

for an explicit positive constant obtainable from these inequalities.
In contrast the exact full CDF $A_n(2)$ is zero for every $n\ge2$: source 2
already has $\theta_2=8/3$, its center is nondecreasing, and all other
positive sources in $2\pmod3$ are at least 5. Thus every sector's actual
window count is zero. At $n=22,55$ and $e=0,1,2$, the evidence certifies the
lower bound $\mathcal C>10$ by fourth-power rational comparisons, using
$w^4=3^o/2^n$.

Removing any fixed number of highest-odd-count sectors leaves another fixed
$e$ with the same growing budget. This rules out bounded payment by (1), not
the bounded-density conjecture. The exact signed window in L10697 cancels
terms that this norm has separated.
