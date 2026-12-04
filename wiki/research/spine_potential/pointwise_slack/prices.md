---
name: research/spine_potential/pointwise_slack/prices
desc: |
  Primewise full-tree costs, a scoped all-tree limitation, and exact selective multiscale first tests.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# research/spine_potential/pointwise_slack/prices

***

## Complete price and its prime contributions

Use the [[research/spine_potential/pointwise_slack/trees|subtotal and
full-gcd definitions]], with delta=.01. Let L=log M+sum log C,
S=sum_proper log out(sigma_v), and G=sum_internal log out(g_v).
The [[theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_index|exact
binary prime identity]] gives

```text
I=sum_v log[out(sigma_left)out(sigma_right)/out(g_v)^2]>=0,
R_delta=(delta/2)S-(1+delta/2)L+(1+delta/2)I.
```

At arbitrary arities, R_delta>=(delta/2)S-(1+delta/2)L, with the
correct r_v+delta coefficient at every gcd. Primes absent from the
original leaf cores cannot give a negative complete price. The
source-one/internal-113 control has valuations L_113=0,S_113=3,
G_113=1, hence a positive contribution 1.02 log(113). Keeping
nonpositive nodes exact still gives its useful selective join.
The two price types must remain separate.

The [[theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_index|harmonic
diameter bound]] applies to any tree with maximum arity R and r
selected positions separated by k:

```text
sum_proper diameter >= k[r H_floor(r/R)-R floor(r/R)]/(R-1).
```

On D=K every subtotal has log outside core at least half its clock
diameter. Greedy separation at k=max K gives rk>N/2. Thus
[[theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_index|every
bounded-arity full fixed-slack price is superlinear]] when k=o(N)
and log M=O(N), uniformly over all trees. This includes the negative
gcd credits. It is a limitation on that complete certificate, not
an ordinary-source exclusion or a theorem about selective prices.
No slow-clock hypothesis is inferred merely from K_i tending to infinity.

For an unequal-clock finite prefix one can keep a defect A satisfying
log M+aE_q-B_q>=B_(q-1)/2-A. The lower bound then loses at most
A(n-1). The smallest nonnegative integer defects are 104,7205,3383
on the three long fixtures below. No fixed A is proved for an
infinite general path; these finite defects do not extend the theorem.

## Unrestricted pair joining

Start with all leaves and permit any two current subtotals to join.
Choose the least incremental full price
1.01 log out(u+v)-2.01 log out(gcd(u,v)). At the last join omit
the root's proper-bank charge. Floating scores select a tree;
every selected tree is checked by exact identities. This rule is
not an optimizer over all trees.

| Fixture | Complete price before constants | Selected gain | Price from primes absent at leaves |
| --- | ---: | ---: | ---: |
| Source 1, 256 edges | 87292.24625 | 10.98011 | 85641.26114 |
| Source 7, 120 edges | 37708.57394 | 5.36977 | 37000.40572 |
| Source 11, 80 edges | 54206.71011 | 2.70927 | 53729.32381 |
| Source-one entry through 113 | 23.99484 | .12805 | 23.56567 |
| Suffix from 113 | 13.36243 | 0 | 13.18327 |

To compute the last column without factoring, repeatedly divide a core
by its gcd with M product C until that gcd is one. The product of
remaining proper cores is divisible by the square of the remaining
gcd-core product, checked exactly. Thus creation of these factors
is included, not just their later use.

On the 256-edge path, S is about 86473.76378, G about 107.50443,
L about 8130.43868, and I about 94389.19360 bits. Lambda is about
2638.56132, and Lambda-.01 log X about 2468.73259. This rule
does not give an affordable certificate and misses the engineered
113 record join. Its failure is distinct from the all-tree theorem's
explicit asymptotic scope.

## Selective packets at several clock scales

Keep the current source subtotal and unmerged toll leaves. The
candidate pool contains the first nine remaining leaves, the last,
and the first remaining leaf at each doubled clock distance from
the first missing toll. Try every packet containing that first
missing toll and up to three other pool members. Select the largest
Psi-.01 log H. Keep the toll-only packet subtree exact, including
all its nonpositive terms and all joining gcds.

| Fixture | Packets tested | Selected gain | Complete price of the same tree | Nonconsecutive packets |
| --- | ---: | ---: | ---: | ---: |
| Source 1, 256 edges | 71181 | 16.31062 | 628951.08733 | 0 |
| Source 7, 120 edges | 20841 | 5.36977 | 40737.10770 | 0 |
| Source 11, 80 edges | 15859 | 2.70927 | 108497.38922 | 0 |
| Source-one entry through 113 | 28 | 2.01710 | 20.06613 | 1 |
| Suffix from 113 | 5 | 1.88905 | 9.43372 | 1 |

The largest selected packets in the long fixtures have four, four
and three leaves. Their profitable joins all have outside gcd one.
The rule recovers the 113 example. It supplies neither the needed
linear gain nor a bound on all possible selective trees.

Both rules also run on the inverse polynomial clocks 24,186,348
and the six forward entry/return controls. The full-price rule also
runs on ordinary equal-clock CRT paths at 16,32,64 edges.
The inverse entry floor fails; the
forward return floor fails except at s=2,bump=1. All actual finite
envelope constants are kept. These controls are not joined across
changing sources or constants into an infinite counterpath.

## The exact selective interface

For G_delta(T)=sum_v max(Psi_v-delta log H_v,0), keeping the other
terms exact gives the conditional certificate

```text
Lambda <= [Lambda-G_delta(T)]+sum_selected c(r_v,delta).
```

The missing construction is a bounded-arity rule on all prefixes of
one fixed M,c,phi such that

```text
G_delta(T_n)>=Lambda_n-delta log X-A_h H_D-B_(M,c,phi).
```

The local fixed-arity theorem bounds G_delta by O(n), while the
floor/envelope consumer makes the required right side linear in N.
Backfills contribute only o(n) by
[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_index|the
backfill bound]], so record joins must supply the missing gain.
The full prime ledger does not give this lower bound after selection.
Keeping the bank at each boundary between selected and exact joins
is a possible next construction; it must reproduce the 113 example
and pay the repeated boundaries in the 256-edge witness. The
retained selected trees already provide exact inputs for that test.

This source-sensitive lower bound remains open, and the larger pool
test is not its proof or refutation. Nor does an unspecified
source/profile constant fit from finite numbers decide the issue.
The signed retained-quotient route is a separate open interface.

The fixed-bank minimum-K cycle bound is also unpaid. The
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|cycle
ladder implication]] explains why the complete profile supplier would
prove it. D=K has strictly increasing banks and cannot discharge
that general obligation. A single repeated bounded-clock cycle is
outside the lower profile.

## Finite cycles through the same bank

Three retained edge lists start and end at bank one. For each listed
(D,K), reconstruct m'=ceil(3^D m/2^K) and C=2^K m'-3^D m. Every
bank and toll is positive and prime to six, and every toll satisfies
C^1000<=2^(951K). The envelope constants below are the least
nonnegative integers valid throughout each finite cycle.

| Edges | Minimum D | Minimum K | Sum K | Sum D | Envelope c |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 99 | 183 | 1539 | 971 | 10 |
| 94 | 5 | 235 | 24727 | 15601 | 85 |
| 91 | 4 | 241 | 24727 | 15601 | 85 |

Consequently a bound on the minimum K of all such cycles through
bank one must be at least 183 when 2<=h<=99, at least 235 when
2<=h<=5, and at least 241 when 2<=h<=4. These examples provide no
upper bound and no sequence with unbounded minimum K. Repeating
any one of them keeps K bounded. Both tree rules replay these
unequal-clock controls with their full bank and gcd charges; the
equal-clock all-tree theorem does not apply to them.

The [[theory/g1_tower/pointwise_slack/evidence/_index|shared evidence]]
retains exact tree witnesses and reconstructs all prices. Every
claim here is author-recorded; no optimizer certificate or
independent verification tier is asserted.
