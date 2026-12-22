---
name: theory/g1_tower/L13877_formal_dilations_at_radius_one
desc: |
  The series of even times on an orbit that is not eventually
  periodic has algebraically independent dilations. A coefficient
  argument gives the case of radius one.
tags: []
sources: []
id: L13877
statement: |
  Take strictly increasing nonnegative integers t_j with
  liminf log(1+t_n)/n=0 and limsup t_n/n=infinity.
  Let F(X)=C+sum_(j>=0) a_j X^(t_j), where C and the a_j
  are integers, a_j is nonzero and v_p(a_j)=j+O(1) for
  one fixed prime p. Then F(X^k) for distinct positive k
  are algebraically independent over C(X) (complex scalars).
  On positive integers let T(2x)=x and T(2x+1)=3x+2. Let t_j
  be the even input dates on the orbit from x_0 starting
  with index j=0. Take C=x_0+1 and a_j=3^j. These dilations
  are algebraically independent if and only if the orbit
  is not eventually periodic. In that case fix any finite
  nonempty set I of positive integers and any degree d>=0.
  For sufficiently large integers L every nonzero integer
  polynomial of total degree at most d vanishing on the
  tuple (F((2/3)^(Lk)))_(k in I) has maximum absolute
  coefficient at least c (3/2)^L with c>0 depending only
  on the orbit, I and d.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13534, L13726]
created: 2026-12-15T05:25:31Z
updated: 2026-12-19T22:09:17Z
---

# theory/g1_tower/L13877_formal_dilations_at_radius_one

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13877_formal_dilations_at_radius_one/_proof|_proof]]: Choose a record exponent with controlled growth over the
next few indices. Isolate a coefficient of the largest
dilation modulo a prime power.

***

**On every positive shortcut orbit that is not eventually periodic, the series of even times has algebraically independent dilations.** The case of radius one follows by isolating a coefficient of the largest dilation. Comparing radii alone gives no separation in this case.

## Statement

Let $t_0<t_1<\cdots$ be nonnegative integers. Suppose
$$
 \liminf_{n\to\infty}\frac{\log(1+t_n)}{n}=0,\qquad
 \limsup_{n\to\infty}\frac{t_n}{n}=\infty.                       \tag{1}
$$
For any integer $C$ put
$$
 F(X)=C+\sum_{j\ge0}3^jX^{t_j}.
$$
For every finite set $I$ of distinct positive integers the series $F(X^k)$, $k\in I$, are algebraically independent over $\mathbb Q(X)$. This holds even over $\mathbb C(X)$.

More generally, the formal assertion holds with $3^j$ replaced by any nonzero integers $a_j$ such that for some fixed prime $p$ and nonnegative integer $A$,
$$
                  j-A\le v_p(a_j)\le j+A                        \tag{2}
$$
for all $j$. Here $v_p(a)$ is the exponent of $p$ in $a$. No bound on the ordinary sizes of these integers is needed for formal independence. The original series uses $p=3$ and $A=0$.

## Consequences for the shortcut map

For $T(2x)=x$ and $T(2x+1)=3x+2$, let $x_i=T^i x_0$ with $x_0$ a positive integer. Use $C=x_0+1$, $a_j=3^j$ and enumerate the dates with $x_i$ even as $t_0<t_1<\cdots$. The formal result applies if the lower density of these dates is zero, by the [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|lower bound on the number of even steps]]. Together with [[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|part (a2) for smaller radii]], this proves the assertion for every orbit that is not eventually periodic. A periodic tail gives a rational function.

For each orbit that is not eventually periodic, fix a finite nonempty set $I$ of positive integers and a nonnegative integer $d$. There is a constant $c>0$ depending only on $x_0,I,d$ such that for all sufficiently large integers $L$, every nonzero polynomial of total degree at most $d$ with integer coefficients vanishing at $(F((2/3)^{Lk}))_{k\in I}$ has largest absolute coefficient at least $c(3/2)^L$.

These statements concern formal series and arguments tending to zero. They give no algebraic independence at the fixed argument $2/3$ and exclude no escaping orbit.

## Roadmap

The series conclusions concern an orbit assumed to be aperiodic.
They do not produce such an orbit.
