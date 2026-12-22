---
name: theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders
desc: |
  Bound the next nonzero leading Hankel order on one positive
  escape and distinguish valuation from primitive height.
tags: []
sources: []
id: L14094
statement: |
  Let x_i be the shortcut orbit of a positive integer x, J_i
  the number of odd departures before i, b_i=3^(-J_i),
  c_i=(1-(x_i mod 2))b_i and
  h_i=2^i b_i(x_i+1). Put H_m=det(h_(i+j)) for 0<=i,j<m.
  On escape every nonzero H_m, m>=1, has a next nonzero order
  s<=max(m(m+1)/2+1, floor(log_2 x)+2m+2).
  Eventually s<=m(m-1)/2+1. At infinitely many nonzero orders m,
  the primitive form of L1011 satisfies v_2(L_m(x))=nu_m.
  On any positive orbit a nonzero order d>=1 rule on
  b_0,...,b_N forces x_d onto a cycle if N>=d(d+1)/2
  and N>log_2 x+3d. For the first N weighted parity digits or
  their weighted complements the same holds with quadratic
  threshold (d+1)(d+2)/2-1.
  [map: positive shortcut]
status: proved
tier: 0
depends_on: [L1011]
created: 2026-12-18T01:37:59Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_proof|_proof]]: Extend two allowed ratios by the symmetric square of a
linear rule. Bound a rational cycle point using a polynomial
of small degree and remove a geometric factor on long fits.

***

The exponential cutoffs in
[[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_index|L1017]]
can both be replaced by quadratic ones. The start stays fixed.
There is no lower growth rate hypothesis.

## A finite test for a cycle

Let $x_0=x$ be a positive integer and
$x_{i+1}=(3^{p_i}x_i+p_i)/2$, where $p_i=x_i\bmod2$.
Write $J_i=\sum_{j<i}p_j$ and put
$$
 b_i=3^{-J_i},\qquad
 f_i=p_i b_i/3=(b_i-b_{i+1})/2,\qquad
 c_i=(1-p_i)b_i=(3b_{i+1}-b_i)/2.
$$
A rule of order $d$ is a nonzero real list $P_0,\ldots,P_d$
with $\sum_{j=0}^d P_j v_{i+j}=0$ at all windows contained in
the given list of values of $v$. End coefficients may vanish.
Put $D(d)=d(d+1)/2$ and use binary logarithms.

For $d\ge1$ suppose $N>\log x+3d$. Either condition below
forces $x_d$ to lie on a cycle.

* There is a rule of order $d$ on $b_0,\ldots,b_N$ and
  $N\ge D(d)$.
* There is a rule of order $d$ on $f_0,\ldots,f_{N-1}$ or on
  $c_0,\ldots,c_{N-1}$ and $N\ge D(d+1)-1$.

The same test applies at any later starting site, using its own
height. It allows the coefficients to depend on the entire segment.

## Where nonzero determinants must occur

Use the sequence and leading determinants of
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011]],
$$
 h_i=2^i b_i(x_i+1)=x+1+\sum_{j<i}2^j c_j,\qquad
 H_m=\det(h_{i+j})_{0\le i,j<m}.
$$
On an escape, for every $m\ge1$ with $H_m\ne0$ the next
nonzero order $s$ exists and satisfies
$$
 s\le\max\{D(m)+1,\lfloor\log x\rfloor+2m+2\}.                \tag{1}
$$
There is also the bound
$$
 s\le\max\{D(m-1)+1,\lfloor\log(x+1)\rfloor+39m+2\}.           \tag{2}
$$
In particular $s\le D(m-1)+1$ for all sufficiently large such
$m$ on each fixed escape.

At infinitely many nonzero orders the valuation of the
evaluated primitive form in L1011 equals its lower bound
$\nu_m$. At the other extreme, suppose
$s+m-2\ge40m+\log(x+1)$. At orders $m+1$ and $s-1$ the primitive
forms are exactly $\pm(X-x)$. At the strictly intervening orders
even the determinant polynomial in the initial value is identically
zero. Thus small primitive coefficients on skipped orders can
accompany exact vanishing at the seed.

## Roadmap

Neither cutoff supplies the required bound on primitive
coefficient height at nonzero evaluations. The result gives
no upper bound on the order needed for a fit to the actual
orbit and excludes no additional cycle.
