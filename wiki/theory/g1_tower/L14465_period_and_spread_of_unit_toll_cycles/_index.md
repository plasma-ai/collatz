---
name: theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles
desc: |
  For positive integer cycles with multiplier 3^d and toll
  +1, the logarithmic spread has a lower bound linear in the
  logarithm of the least period, with positive coefficient
  from depth 76. At floor one, at most two drops are
  impossible from depth 212. Arbitrary drop counts remain.
tags: []
sources: []
id: L14465
statement: |
  Let d,h>=1 be integers. Consider positive integer cycles
  2^K_i m_(i+1)=3^d m_i+1 with integer K_i>=h. Let t be the
  least period, X=max m_i, R=X/min m_i, D=d log2(3),
  B=floor(log2 X)+1, n=ceil(B/D), a=133/10, C=360/ln(2).
  Then t<=sum_(r=1)^n binom(B-(h-1)(r-1),r)<(eD)^n,
  counting tops below r as zero. Under L328 put
  J=(D/log2(eD)-a-1)log2 t-a log2 d-log2 C-1.
  Then log2 R>J, and for t>1 also 2 log2 R>J+D.
  The coefficient of log2 t in J is positive for d>=76.
  Uniformly as d grows, ln t>=d ln(3)/a-O(ln d) and
  ln R>=(ln(3))^2 d^2/(a ln(eD))-O(d).
  Under L328 and L10772, for h=1 at most u exponents
  above one are impossible at d>=d0 for (u,d0) equal
  to (2,212),(3,299),(5,483),(10,980),(32,3438).
  [map: positive unit toll with multiplier 3^d]
status: proved
tier: 0
depends_on:
  - L328
  - L10772
created: 2026-12-23T04:42:44Z
updated: 2026-12-23T04:56:43Z
---

# theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_proof|_proof]]: Shorten the last exponent at the binary length of the
starting bank. Count these words by their partial sums
and use the spacing of run starts for five depth bounds.

[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence/_index|evidence/]]: Check five depth certificates with integer powers and
rational arithmetic, including the bounds on logarithms
and the sign of the period coefficient from depth 76.

***

**Counting the exponents needed to recover each starting bank
bounds the least period in terms of the largest bank. This
forces a lower bound on the spread that grows with the period
from depth 76.**

## Statement

Take integers $d,h\ge1$ and positive integer banks and
exponents satisfying, cyclically,
$$
 2^{K_i}m_{i+1}=3^d m_i+1,\qquad K_i\ge h.
$$
Let $t$ be the least period, $X=\max_i m_i$, $R=X/\min_i m_i$,
$D=d\log_2 3$, $B=\lfloor\log_2 X\rfloor+1$ and
$n=\lceil B/D\rceil$. With zero terms for tops below $r$,
$$
 t\le\sum_{r=1}^n\binom{B-(h-1)(r-1)}r<(eD)^n.
$$

Assume L328. Put $\alpha=133/10$, $C=360/\ln2$ and
$$
 J=\left(\frac{D}{\log_2(eD)}-\alpha-1\right)\log_2 t
 -\alpha\log_2 d-\log_2 C-1.
$$
Then $\log_2 R>J$ and, for $t>1$, also $2\log_2 R>J+D$.
The coefficient of $\log_2 t$ in $J$ is positive at all
$d\ge76$. Uniformly in the cycle and floor as $d$ grows,
$$
 \ln t\ge\frac{d\ln3}{\alpha}-O(\ln d),\qquad
 \ln R\ge\frac{(\ln3)^2d^2}{\alpha\ln(eD)}-O(d).
$$

Assume also L10772. At $h=1$ call an exponent above one a
drop. For each column no cycle with at most $u$ drops exists
at any $d\ge d_0$.

| Maximum drops $u$ | 2 | 3 | 5 | 10 | 32 |
| --- | --- | --- | --- | --- | --- |
| First excluded depth $d_0$ in this bound | 212 | 299 | 483 | 980 | 3438 |

## What it says

Shorten the last exponent so the sum of the word equals
the binary length of its starting bank. This word identifies
the bank. Before the last exponent, the accumulated power
of two is at most the starting bank, so $X$ alone bounds
the number of completed exponents. A common
cut at the binary length of the diameter gives the other
bound on $R$. The first bound gives twice the leading
coefficient of the second after substituting the period
estimate. Ordering the distinct banks also limits the
reciprocal sum over just the starts of runs between drops.

## What it does not give

These are necessary conditions. They allow growing periods,
spreads and drop counts. They do not decide
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771 on existence at unbounded depth]].
The numerical cutoffs are sufficient. No optimality or
extension to toll $-1$ is claimed.

## What was on file and what is new

[[theory/g1_tower/L10767_integer_cycle_bank_spread/_index|L10767]]
bounds the minimum bank using the same clock separation.
Its positive toll conclusion gives $\ln R>d^2/(720\ln d)$
at $d\ge2048$. Its prefix count uses a uniform number of
complete exponents. Here the last exponent can be shortened
and the number of exponents can vary. The estimates retain
the dependence on $t$. The
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates|L10772 floor-one certificates]]
give $213,300,485,981,3441$ in these columns. Distinct
run starts give the smaller cutoffs above.
[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_index|L10769]]
already excludes a single drop at every $d\ge2$.

**The search behind "new".** A search on 2026-12-23 of the
ledger, theory and research pages and library cards covered
L10767, L10771, L10772, bank spread, period-coupled spread,
bounded-drop depth, truncated parity vectors, the expression
$3^d m_i+1$ and the denominator $720\ln d$. The comparison
is within the corpus. No literature search was made.

## Standing

Proved at tier 0. The fixed cut, reciprocal estimates and
five cutoffs come from working notes on positive unit tolls.
A GPT-6.2 Astra reader checked those arguments and reported
that the cutoffs need no extra subtraction at a drop.
The reading was separate from this card. Independence from
the writer and card author is not assumed. The card author
derived the fixed cut and reciprocal estimates, added the
cut at each bank's own binary length and derived and checked
the five direct depth certificates. The stronger variable
cut and this writeup have no independent review here.

**Dependency roles.** The tier 1
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives the strict rational approximation bound for
$\log_2 3$ at denominator $dt$. The tier 0
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
supplies the period upper bound only in the five depth tests.
These inputs are used at their recorded standing.

## How to verify

In the [proof](_proof.md) check the modulus after shortening
and the bound on the number of exponents before each cut.
Use the reciprocal sum over run starts only for the depth
inequality. The [exact checks](evidence/_index.md) test the
integer comparisons and logarithm bounds for the period
coefficient and the five infinite tails.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|periodic construction]]
needs integer closure at arbitrarily large depth for each
fixed floor. A construction must allow the spread required
here even when the number of drops grows.
