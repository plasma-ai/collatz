---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/calibration
desc: Exact finite scopes for additive representatives, matched factors, grouped forcing, and native offset-cycle calibration.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/calibration

All word counts below use positive integer exponents, fixed totals, and
the prefix caps $KS_j\le jE$. For coprime totals this chooses one
representative per rotation class and the count is
$\binom{E-1}{K-1}/K$. Noncoprime counts are capped words, not one
representative per necklace. All norms and rational minima are exact.
The [[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|evidence
entry point]] reconstructs the listed finite scopes; they supply no
uniform theorem beyond the separately proved reductions.

The union of canonical norms, all additive alpha remainders, dual
remainders, and seven unimodular degree choices gives:

| $K,E$ | Capped words | Minimum at least 5 | Canonical core below $D$ | Extra alpha certificates | Union failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8,13 | 99 | 79 | 30 | 0 | 49 |
| 11,18 | 1768 | 256 | 151 | 1 | 104 |
| 13,21 | 9690 | 7753 | 817 | 3 | 6933 |
| 14,23 | 35530 | 335 | 243 | 0 | 92 |

The dual and changed-degree candidates add none in these cells. The
comparison outside the minimum-five domain also gives extra alpha
certificates: respectively 7,16,4 among the 3978,22610,35530 words in
$(11,19),(13,22),(14,23)$, with 519,1694,1777 canonical successes.
For example $(1,1,1,3,1,2,2,2,2,1,3)$ has canonical core 888493,
while remainder $(5,-2,-4,4,0,0,2,-2)$ has core 278605 below
$D=347141$. The $(11,19)$ total violates the necessary mean bound for
a unit cycle with minimum five; this comparison is not evidence about
that narrower domain.

On the precise minimum-five domain, the matched-factor selector has one
norm-divisibility case in $(8,13)$, repaired from 1631 to 233. It has
none among all 312455 words in $(17,27)$, nor among 882205 eligible
words of the 1193010 words in $(18,29)$. The complete $(20,33)$ cell
has 17368680 words and one norm-divisibility case, whose minimum is
below five and whose unrestricted selector fails. The complete
$(22,35)$ cell has 42181080 words and no norm-divisibility case.

Height-one profiles are generated directly by choosing an initial segment
of ones on each nonwrapping $s$-chain, $s=E-K$. The chain containing
zero is empty. This uses the actual successor condition. The complete
profile counts are:

| $K,E$ | Profiles | Eligible divisible norms | Repaired |
| --- | ---: | ---: | ---: |
| 8,13 | 36 | 1 | 1 |
| 14,23 | 1296 | 0 | 0 |
| 20,33 | 46656 | 0 | 0 |
| 21,34 | 69984 | 0 | 0 |
| 22,35 | 104976 | 0 | 0 |
| 26,43 | 1679616 | 0 | 0 |
| 27,44 | 2519424 | 0 | 0 |

The grouped-forcing construction, over complete noncoprime capped cells,
has the following counts. Here $A$ denotes the common odd part when it
exists, and $D_0=2^{E/g}-3^{K/g}$.

| $K,E$ | Primitive capped words | Common odd part | $A=1$ | $\gcd(A,D_0)=1$ |
| --- | ---: | ---: | ---: | ---: |
| 6,10 | 21 | 4 | 0 | 3 |
| 9,15 | 375 | 27 | 4 | 19 |
| 10,16 | 518 | 23 | 0 | 23 |
| 12,20 | 7206 | 169 | 17 | 133 |
| 15,24 | 58033 | 247 | 31 | 237 |

The paired identities and exchange parity are checked on all 27 primitive
common-odd-part words in the $(6,10)$ and $(10,16)$ cells.

Native controls use every rotation of the unit fixed point; $3x-1$
cycles through 5 and 17; $5x+1$ through 13 and 17; $3x+5$ through
19,23,187; and $3x+59$ through 217. No norm removes a factor of three
from a $5x+1$ control. The rational word $1^4 2^6$ has
$D=6487,G=13$, denominator 499, minimum $7789/499$, and full odd norm
17745. The full rank-ten algebra is used. The ordinary 27 transient
retains its nonzero boundary.

A separate actual-orbit calibration takes odd $5\le q\le3001$ prime
to three, and odd seeds at most 30000 prime to $q$, for $3x+q$.
It retains witnessed primitive cycles with at most 128 odd steps and
minimum at least $5q$, then divides their actual values by $q$.
Search caps are 1500 steps and 512 bits; no explored path hits either.
There are 4378 distinct discovered cycles, 230 satisfying the retained
bounds. Their only coprime norm-divisibility case is the repaired
$(8,13)$ example. None of the retained noncoprime cases has a divisible
full-algebra norm. This is a bounded search, not a claim about all
offsets, starting values, cycle lengths, or unit rational cycles.
