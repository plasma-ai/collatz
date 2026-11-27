---
name: theory/g2_divergence/L9340_future_floor_clock/_proof
desc: "Dyadic tail summation controls shifted completion errors; an effective two-logarithm bound then constrains changing labels."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# theory/g2_divergence/L9340_future_floor_clock/_proof

***

A divergent ordinary positive orbit has no repeated value. Its future
minimum exists and tends to infinity. Put $J=\lfloor\log_2R\rfloor$.
Each value in the dyadic block $[2^h,2^{h+1})$ contributes at most
$2^{-h}$ to the reciprocal sum. The assumed census therefore gives

$$
\sum_{j\ge t}\frac1{x_j}
\le U(J):=2\sum_{h\ge J}(h+1)
\left(2^{-h/20}+3\,2^{-h/200}\right). \tag{1}
$$

Let $v=2^{-1/200}<399/400$. The exact check
$2\,399^{200}>400^{200}$ proves that comparison. Since
$2^{-h/20}\le v^h$ and

$$
\sum_{h\ge J}(h+1)v^h
=v^J\left(\frac{J+1}{1-v}+\frac{v}{(1-v)^2}\right)
\le400(J+401)v^J,
$$

we have $U(J)\le3200(J+401)v^J$. Now
$v^J\le2R^{-1/200}$ and $J\le\log_2R$, proving the stated constant.
Only $R\ge2^{29}$ is asserted. There is no omitted small-height block
in this tail calculation.

## Completion labels

Write $X_t=x_t+1$, $H_x(t)=X_t/P_x(t)$, and similarly for $y$.
At an odd step $H_x$ is unchanged. At an even step,

$$
\frac{H_x(t+1)}{H_x(t)}=1+\frac1{X_t}.
$$

The reciprocal sum is finite by (1) on a sufficiently late tail, with
the earlier finitely many terms added. Thus $H_x$ is positive and
nondecreasing with a finite positive limit $K_n$. Moreover

$$
0\le\log\frac{K_n}{H_x(t)}
\le\sum_{j\ge t}\frac1{x_j+1}
\le\sum_{j\ge t}\frac1{x_j}. \tag{2}
$$

At a hit let $\beta_i=b_i+1-a_i$. The exact identity is

$$
\frac{H_y(s_i)}{H_x(t_i)}
=\sigma_i\left(1+\frac{\beta_i}{a_iX_{t_i}}\right). \tag{3}
$$

The finite palette bounds $|\beta_i|/a_i$. For sufficiently large
$F_i$, the logarithm of the final factor is $O_{\mathcal P}(1/F_i)$.
Equations (1)--(3) give

$$
\left|\log\sigma_i-\log\frac{K_m}{K_n}\right|
\le C_{\mathcal P}(1+\log F_i)F_i^{-1/200}. \tag{4}
$$

The limits and both original sources are fixed throughout. The estimate
does not establish divergence or finite completion for an arbitrary paid
candidate $m$ that has not met these hypotheses.

## The two-clock cost

Put $r_i=t_{i+1}-t_i$ and $k_i=s_{i+1}-s_i$. If slope ratios are
2,3-units, then

$$
\frac{\sigma_{i+1}}{\sigma_i}=2^{A_i}3^{B_i},\qquad
|A_i|+|B_i|\le C_{\mathcal P}+2(r_i+k_i).
$$

For a changing label this ratio is not one. If $B_i=0$, its logarithm
has absolute value at least $\log2$. Otherwise
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives

$$
|A_i\log2+B_i\log3|
>\frac1{720|B_i|^{133/10}}
\ge c_{\mathcal P}(1+r_i+k_i)^{-133/10}. \tag{5}
$$

Since $F_i$ is nondecreasing and tends to infinity,
$(1+\log F_i)F_i^{-1/200}$ is eventually nonincreasing.
Applying (4) at consecutive hits and using (5) proves

$$
1+r_i+k_i\ge
c'_{\mathcal P}\frac{F_i^{1/2660}}{(1+\log F_i)^{10/133}}.
$$

No such two-logarithm bound is asserted for slope ratios containing
other primes. No lower bound on $F_i$ in terms of either clock or the
present state has been assumed silently. The whole actual orbit census
is where ordinary realization enters; it cannot be assigned to a
formal parity tape or varying sequence of finite lifts.
