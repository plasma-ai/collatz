---
name: theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation/_refutation
desc: Exact one-, two-, and three-block countercells with stabilized original source 27.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation/_refutation

***

For a positive integer orbit write $d_N=v_2(x_N+1)$ and
$E_N=\max_{t\ge0}(3d_{N+t}-2t)$. A time is pd when $E_N=3d_N$;
ties are included. A pd run head is the first letter of an odd run
that is pd. Source $M=27$ reaches 1, so its whole future envelope is
computed exactly backwards from the $1,2$ cycle, where the values of
E are 3 and 1 respectively. No truncated-future flags are needed.

For any complete suffix of length $\ell$ at time N, the exact quotient
$q\ge0$ satisfies

$$
x_N=\rho+2^\ell q,\qquad
F_N=\frac{2^N\rho-T_N}{3^{S_N}}
=M-\frac{2^\ell q}{\mu_N},\qquad \mu_N=\frac{3^{S_N}}{2^N}.
$$

In particular $F_N\le M$, but summing its positive changes can reuse
the same source budget. With one-block memory the consecutive rows are:

| $N$ | $\ell$ | $R=\max(1,F)$ |
|---|---|---|
| 9 | 3 | 1 |
| 11 | 4 | $13307/6561$ |
| 14 | 5 | 1 |
| 18 | 6 | $9492289/1594323$ |
| 23 | 4 | 1 |
| 26 | 8 | 27 |

The positive-change product, starting at 1, is

$$
\frac{126313889723}{387420489}>27.
$$

The same exact reconstruction for two-block memory first exceeds 27
at bank 50, with product $5979447221143249/205891132094649$. For
three-block memory it does so at bank 50, with product
$4052555153018976267/5979447221143249$. The checker reconstructs
these from the integer orbit and full future pd flags; it does not
assume a list of checkpoint depths.

Every bank is after $\operatorname{bitlength}(27)=5$, and the original
least residue modulo $2^{N+1}$ is already 27. Thus no new source lift
can finance the excess. The counterexample is to the unconditional
payment, not to a statement restricted to divergent H1 orbits.
