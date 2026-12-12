---
name: theory/models_computation/L13780_rational_products_and_injective_orbits
desc: |
  A decreasing rational sequence has limit one exactly for full
  convergence. Its logarithmic limit is both a maximum over injective
  selections and a minimum over functions tending to zero. Supplied
  digits give one meeting test for every prescribed lag.
tags: []
sources: []
id: L13780
statement: |
  On positive odds let Sx be the odd part of 3x+1, c(x)=log(1+1/(3x)),
  V the odds above 1. Let L_n(y) be the maximum sum of c on departures
  along paths of at most n steps ending at y. Put I_j={y in V:y<2*3^j},
  P_n=exp(sum_(y in I_(n-1)) (L_n(y)-L_(n-1)(y))). For n>=2 the
  U_n=P_n/(1-(97/100)^n)^256 are computable rationals decreasing to
  P=lim P_n>=1. Then P=1 iff all positive integers reach 1.
  The value log P is the sum of costs of all cycles other than {1}
  plus the sum over escaping meeting components (arbitrary shifts)
  of the supremum total cost of a forward ray in that component.
  It equals max sum_x w(x)c(x) over Boolean w with w(1)=0 and
  sum_(Sx=y) w(x)<=w(y) for every y, also over real w in [0,1]
  with the same constraints. It also equals min sum_(y in V)
  sup({0} union {c(x)+F(x)-F(y):x in V,Sx=y}) over nonnegative F
  on V tending to zero at infinity. All three extrema are attained.
  For X=2^b, b>=1 integral, p=floor(XP)/X, take any N>=2 with
  2^N>=16 X^2 and U_N<p+1/X. Put B=3^(N-1). For every maximizing
  Boolean support K and every odd x<=X, S^B x lies in K union {1}.
  For odd x,y<=X and every prescribed integer d>=0, there exists j>=0
  with S^(j+d)x=S^j y iff S^(B+d)x=S^B y. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T02:18:14Z
updated: 2026-12-12T02:18:14Z
---

# theory/models_computation/L13780_rational_products_and_injective_orbits

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13780_rational_products_and_injective_orbits/_proof|_proof]]: A bound on changes of the maximum offset controls the sum over
large predecessors. Counting distinct images controls the starts.
The limit counts each cycle and each escaping component once.

***

**One real number measures the maximum total cost of a set of odd
integers above 1 on which the odd map acts injectively and stays
inside the set.** Its exponential has decreasing rational upper bounds.

## Statement

On positive odd integers put $Sx=(3x+1)/2^{v_2(3x+1)}$ and
$c(x)=\log(1+1/(3x))$. Let $L_n(y)$ be the maximum sum of $c$
on departures along paths of at most $n$ steps ending at $y$.
Put $V=\{3,5,7,\ldots\}$ and $I_j=\{y\in V:y<2\cdot3^j\}$. Then
$$
 P_n=\prod_{y\in I_{n-1}}\exp(L_n(y)-L_{n-1}(y)),\qquad
 U_n=\frac{P_n}{(1-(97/100)^n)^{256}}\downarrow P=\lim_n P_n
 \qquad(n\ge2).
$$
These are finite rational calculations. We have $P\ge1$, with
equality exactly when all ordinary positive integers reach 1.

Two vertices are in the same component if their paths meet, allowing
different times. Write $C$ for cycles and $E$ for components without
a cycle. Then
$$
 \log P=\sum_{C\ne\{1\}}\sum_{x\in C}c(x)
       +\sum_E\sup_{x\in E}\sum_{j\ge0}c(S^j x).
$$
Both sums converge. For $0\le w\le1$ on positive odds require
$w(1)=0$ and $\sum_{Sx=y}w(x)\le w(y)$ for every $y$ including 1.
For nonnegative $F$ on $V$ tending to zero at infinity define
$E_F(y)=\sup(\{0\}\cup\{c(x)+F(x)-F(y):x\in V,\ Sx=y\})$.
All three extrema below are attained.
$$
 \log P=\max_{w\ {\rm Boolean}}\sum_x w(x)c(x)
       =\max_{w\ {\rm real}}\sum_x w(x)c(x)
       =\min_F\sum_{y\in V}E_F(y).
$$

Take $X=2^b$ for an integer $b\ge1$. Given the integer part and
$b$ fractional binary places of $P$, put $p=\lfloor XP\rfloor/X$.
Search for $N\ge2$ with $2^N\ge16 X^2$ and $U_N<p+1/X$.
This ends. For $B=3^{N-1}$, every maximizing Boolean support $K$
contains $S^B x$ or that iterate is 1, for every odd $x\le X$.
For all odd $x,y\le X$ and every prescribed integer $d\ge0$,
$$
 (\exists j\ge0:\ S^{j+d}x=S^j y)
 \quad\Longleftrightarrow\quad S^{B+d}x=S^B y .
$$

## Scope

Taking $y=1$ and $d=0$ tests eventual arrival at 1. Taking $x=y$
and $d>0$ tests whether the orbit eventually repeats with period
dividing $d$. The same supplied digits work for every prescribed
lag. The proof gives no method to supply the digits, decide whether
two orbits meet at some unspecified lag or decide whether $P=1$.

## What was on file and what is new

[[theory/g2_divergence/L4200_first_arrival_side_branch/_index|L4200]] partitions a single injective shortcut orbit's meeting class
by first arrivals.
[[theory/g2_divergence/L10299_pair_coherence_lifetime/_index|L10299]] identifies the length of parity agreement of a pair.
Here a product of successive incoming maxima counts all components
at once. The two optimization formulas give a uniform meeting test
from digits of that product's limit.

**The search behind this comparison.** Searches of the theory and
research pages and the ledger covered injective orbits, costs of
escaping paths, prescribed lags, rational products and supplied
bits. The comparison concerns this corpus only.

## Standing

Proved, tier 0, recorded by Plasma AI. The [proof](_proof.md) is
self-contained. The comparisons above supply no premises. Working
proofs of the product and the two optimization formulas were checked
separately. No independent verification record is filed.

## How to verify

Check the normalization in (2) and the distinct choices in (3).
For (6) check the order of the two endpoints on their common ray.
For attainment check decay across different chains as well as along
each chain. Finally check (8) at the first crossing, using the
strict bound $x\le X-1$. No numerical input is required.

## Roadmap

- [x] Rational upper bounds, component formula and attained extrema.
- [x] Uniform decision from supplied digits at every prescribed lag.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether the limit is one.
