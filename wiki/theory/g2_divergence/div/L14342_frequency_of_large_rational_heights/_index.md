---
name: theory/g2_divergence/div/L14342_frequency_of_large_rational_heights
desc: |
  On every escape the dates requiring large rational height at
  the local binary precision have lower density at least 3/8.
  A finite estimate gives at least 1/3 of the dates on any cycle
  staying at or above 2^71.
tags: []
sources: []
id: L14342
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. Put x_i=T^i x,
  m_i=floor(log_2 x_i) and let H_i minimize max(c,abs(d)) over
  integers c,d with c positive odd and 2^m_i dividing c x_i-d.
  Let E_N count the dates 0<=i<N with H_i>2^(m_i/4).
  For (B,R)=(800,8) or (71,9), if m_i>=B throughout 0<=i<N,
  then 3N<=R E_N+3(m_0+floor(m_0/4)+4).
  If x_i tends to infinity there is a constant C_x such that
  3N<=8E_N+C_x for every integer N>=0. If T^P x=x for P>=1
  and x_i>=2^71 for 0<=i<P then P<=3E_P.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:44:45Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14342_frequency_of_large_rational_heights

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_proof|_proof]]: Compare the first disagreement dates for two rational
representatives. A nonzero determinant bounds the change
by a multiple of the number of intervening dates.

***

**On every escape the lower density of dates requiring height
above the fourth root of the binary modulus is at least $3/8$.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For a fixed
start $x$ put $x_i=T^i x$ and $m_i=\lfloor\log_2 x_i\rfloor$. Let
$$
 H_i=\min\{\max(c,|d|)\mid c,d\in\mathbb Z,\ c>0,\ c\text{ odd},
                              \ 2^{m_i}\mid c x_i-d\}.
$$
Allow a zero numerator and a zero residual. The minimum exists by
taking $(c,d)=(1,x_i)$. For integers $N\ge0$ put
$$
 E_N=\#\{0\le i<N\mid H_i>2^{m_i/4}\},\qquad
 A(x)=3(m_0+\lfloor m_0/4\rfloor+4).
$$
Equality at the height threshold contributes nothing to $E_N$.

For $(B,R)=(800,8)$ or $(71,9)$,
$$
 \min_{0\le i<N}m_i\ge B
 \quad\Longrightarrow\quad 3N\le R E_N+A(x)                 \tag{1}
$$
with the hypothesis vacuous for $N=0$. Repeats are allowed.

If $x_i\to\infty$, there is a constant $C_x$ such that
$3N\le8E_N+C_x$ for every $N$. If $P\ge1$, $T^P x=x$ and
$x_i\ge2^{71}$ for $0\le i<P$, then $P\le3E_P$. The period
need not be least.

## What it says

The rational $d/c$ follows the next $m_i$ shortcut parities exactly
when it satisfies the congruence. The estimate counts starting dates
of these overlapping words, allowing the rational to change at every
date. No growth rate or limiting parity frequency is required.

## What it does not give

Applying the period estimate to every extra cycle needs a separate
verification below $2^{71}$. Large heights alone do not imply escape.
For $x=3\cdot2^{m-1}$, $m\ge2$, the states through date $m-2$ have
$H_i=2^{m_i-1}>2^{m_i/4}$. Indeed $m_i=m-i$ and multiplication by
an odd integer preserves the residue $2^{m_i-1}$ modulo $2^{m_i}$.
These starts reach three and then one.

## What was on file and what is new

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (c)]]
computes the common prefix length for two rational followers.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
counts distinct parity factors. With rare large gains and the
finite-place rational Subspace Theorem,
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
gives the full height profile near almost every center and
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
controls affine combinations of several states. Here (1) uses
one precision per date and applies also on intervals with frequent
large gains.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for rational heights,
signed rational representatives, rare gains, parity prefixes and
variants of $2^{m_i/4}$. This comparison is internal to the corpus.
No literature search or priority assessment was made.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on rational heights along one orbit. Separate Astra
readers independent of the original writer and the card author
checked the gap estimate, the threshold convention and the passage
to escapes and cycles. The card author derived the complete finite
bound and both consequences. These readings confer no higher
tier.

**Dependency roles.** The proof is elementary and self-contained.
The cited results are comparisons.

## How to verify

In the [[theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_proof|proof of (1)]]
check the exact valuation when the determinant vanishes and both
gap thresholds when it does not. Count only the intervening dates
in each gap. Check the initial allowance before repeating a period.

## Roadmap

An obstruction to escape would follow from sufficiently frequent
small representatives on the same path. The estimate does not
supply them.
