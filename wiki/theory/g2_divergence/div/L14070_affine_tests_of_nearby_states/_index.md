---
name: theory/g2_divergence/div/L14070_affine_tests_of_nearby_states
desc: |
  Bound the part supported on fixed primes of nonzero affine
  combinations of nearby states on finitely many escaping paths.
tags: []
sources: []
id: L14070
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs. Take l fixed positive shortcut escapes on the same
  horizons N of rare gains as in L14034(1), tested separately
  on each path. Let m_i be the largest floor(log x_i) among
  them. Fix d>=1 and epsilon>0. Some delta>0 depending only
  on l,d,epsilon works for each fixed A>0 and finite prime
  set S. Outside o(N) centers i<N, any nonzero integer
  c_0 + sum_{h=1}^d c_h X_h, with X_h states from these
  paths at nonnegative dates within A m_i of i and integer
  |c_h|<=2^(delta m_i) including c_0, has S-part below
  2^(epsilon m_i). Distinct integer values in the neighborhood
  cannot share the next ceil(epsilon m_i) parities.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14034]
created: 2026-12-17T18:26:38Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/div/L14070_affine_tests_of_nearby_states

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_proof|_proof]]: Partition by maximum height and absorb the local changes
of scale into two nested spaces of monomials.

***

## Statement

Write $T(2u)=u$, $T(2u+1)=3u+2$. All logarithms are binary.
Take $\ell$ fixed positive integer orbits $x_{b,i}=T^i x_{b,0}$
tending to infinity, with $1\le b\le\ell$. Write
$$
 m_{b,i}=\lfloor\log x_{b,i}\rfloor,\qquad
 m_i=\max_b m_{b,i}.
$$
On a common sequence of horizons $N\to\infty$ suppose for each $b$
and every fixed $\lambda>0$ that
$$
 \#\{0\le i<N:\ x_{b,i+t}\ge 2^{\lambda m_{b,i}}x_{b,i}
 \text{ for some integer }0\le t\le\min(m_{b,i},N-i)\}=o(N).
 \tag{1}
$$

Fix a positive integer $d$ and $\epsilon>0$. There exists
$\delta=\delta(\ell,d,\epsilon)>0$ with the following property
for every fixed $A>0$ and every fixed finite set $S$ of primes.
Except for $o(N)$ centers $0\le i<N$, choose any $d$ states
$X_h=x_{b_h,t_h}$ with $t_h\ge0$ and $|t_h-i|\le A m_i$,
allowing repetitions. For all integers $c_0,\ldots,c_d$ of
absolute value at most $2^{\delta m_i}$,
$$
 z=c_0+\sum_{h=1}^d c_h X_h
 \quad\Longrightarrow\quad
 z=0\quad\text{or}\quad
 \prod_{p\in S} p^{v_p(z)}<2^{\epsilon m_i}.
 \tag{2}
$$
Only (1) stops at $N$. The exceptional centers can depend on
$A$ and $S$. The bound is simultaneous over the dates, paths
and coefficients at each remaining center.

## Consequences and scope

Apply (2) separately with $d=2$ and $S=\{2\}$, adding its
exceptional centers to the original ones. Subtract the two states.
At each
common parity their difference is multiplied by $1/2$ or $3/2$.
Thus distinct values in the neighborhood cannot have identical
departure words of length $\lceil\epsilon m_i\rceil$. Different
dates on one escape always have distinct values. The same holds
between paths in different components. Exact relations are essential
exceptions, for instance $x_{b,t}-2x_{b,t+1}=0$ at an even departure.

With $S=\{3\}$ an affine congruence modulo
$3^{\lceil\epsilon m_i/\log 3\rceil}$ in (2) forces equality.
An incoming path that changes with the center is outside this result.
There is no assertion for cycles or for horizons with frequent large gains.

## Inputs and comparison

Section 1 of [[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|the proof of L14034]]
gives the sum of logarithmic ranges for one path. Here a common
partition permits several paths and the coefficients can follow
the chosen dates. [[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
gives a sharper one-state binary height profile at all precisions.
We use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier (2005), page 741, at infinity
and the primes in $S\cup\{2,3\}$. This input is imported.

## How to verify

Check the overlap count separately on each path. Count one large
real coordinate per path and basis monomial. Check independence
of the residual forms at two before using the same forms at all
finite places. The spacing is chosen before the block length.

## Roadmap

The estimate applies to fixed primes and a fixed number of
paths. It does not exclude escape.
