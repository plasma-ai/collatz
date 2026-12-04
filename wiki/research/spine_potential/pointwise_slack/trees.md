---
name: research/spine_potential/pointwise_slack/trees
desc: |
  Full subtotal/gcd accounting, a negligible backfill budget, and finite
  tests of scale and noninterval packet stopping rules.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T11:39:39Z
---

# research/spine_potential/pointwise_slack/trees

***

Use a prefix with at least one edge of the
[[research/spine_potential/pointwise_slack/_index|path model and positive
leaves]], and write out(z) for z after removing all factors two
and three; sm(z)=z/out(z). Every tree partitions the leaves, with at
least two children at each internal node. Let sigma_v be the subtotal,
g_v the gcd of all child subtotals, r_v their number, and H_v=sigma_v/g_v.

## Complete price identity

Define

```text
Psi_v=log sm(H_v)-sum_children log out(sigma_u/g_v),
J_T=sum_proper_internal log out(sigma_v)
      -sum_internal r_v log out(g_v).
```

Every subset has a unique least ternary exponent, so gcd normalization
leaves no ternary excess at a node. A toll-only subset also has a unique
least binary exponent. Binary excess therefore occurs only on the source
chain, where the first-omitted-toll indices telescope from zero to n.
The total binary excess is N. The outside factors of the leaves are
M,C_0,...,C_(n-1). Summing the definitions and canceling internal terms gives

```text
Lambda=sum_internal Psi_v+J_T,
sum_internal log H_v=log X+sum_proper_internal log out(sigma_v)
                             -sum_internal log out(g_v).        (1)
```

For a fixed arity r, [[../library/evertse_1984_sums_of_s_units/_index|Evertse
(1984), Theorem 2, display (14)]] applied to the positive children after
division by their full gcd gives Psi_v<=delta log H_v+c(r,delta).
One child is odd, all nonempty subsums are positive, and the maximum
coordinate is at most H_v. Thus

```text
Lambda <= delta log X+(1+delta) sum_proper log out(sigma_v)
                   -sum_internal (r_v+delta)log out(g_v)
                   +sum_internal c(r_v,delta).                  (2)
```

This is a conditional author deduction from the published theorem at each
fixed dimension. Its dimension-dependent constants have not been bounded
uniformly. Displayed finite prices omit these constants and are optimistic
diagnostics only. The source and all leaf toll prices are in Lambda; the
proper-subtotal sum includes every internal bank and every packet subtree.

There is a sharper way to use the same local estimate. Put

```text
G_delta(T)=sum_internal max(Psi_v-delta log H_v,0).
```

Keep every nonpositive excess exactly and apply the theorem only to the
positive ones. The resulting bound is
Lambda<=[Lambda-G_delta(T)]+sum_selected c(r_v,delta). Evaluating the
bracket on a known path does not bound it on all paths. A sufficient
tree construction must bound the bracket minus delta log X by the
source-paid allowance in (T).

Two elementary subset bounds explain the size of the positive charges.
For a toll-only subset with smallest and largest toll indices l and u,
its smooth part is 2^B_l 3^(E_n-E_(u+1)). Keeping its last toll term
therefore gives

```text
out(subtotal)>=2^(B_u-B_l) C_u.
```

For a source-containing subset with first omitted toll j and largest
leaf q, its smooth part is 2^B_j 3^(E_n-E_q). Keeping the source term
gives

```text
log out(subtotal)>=a E_q-B_j+log M
                 =beta_q+B_q-B_j,
beta_q=a E_q-B_q+log M.
```

These are positive-summand lower bounds on individual subtotals. Any
charging argument assembling them over a tree still has to retain the
negative full-gcd term in (2). A large subtotal lower bound alone is
not a theorem excluding every bounded-arity certificate.

The [[theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_index|primewise
accounting identity]] controls the full negative gcd sum. Combined
with a geometric lower bound, it proves a
[[theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_index|complete-price
limitation for every bounded-arity tree on the slow equal-clock slice]].
The separate [[research/spine_potential/pointwise_slack/prices|price analysis]]
states the exact scope and tests a selective repair.

For arbitrary toll packets, the stronger
[[theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_index|packet tax]]
keeps every discarded deficit and hole clock. Collapsing a toll-only
subtree changes Lambda by Delta(P)=log out(P)-sum_(i in P)log C_i;
this is nonnegative under the floors and cannot be dropped from an
upper bound. The [[research/spine_potential/pointwise_slack/blocks|source-chain
certificate TC]] retains these taxes and the source-chain gcd credits.
It does not compare the unknown constants at different arities or prove
that all useful trees reduce to one fixed form.

## Backfills and the surviving record price

At a source join let A be the source child, B_1,...,B_(r-1) the other
children, P their sum, d=out(gcd(A,B_1,...)), p=out(P), and b_l=out(B_l).
If s and q are the largest leaf indices in A and P, respectively, the
[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_proof|exact
source-join proof]] gives

```text
Psi=log(P/A)+log(3)(E_q-E_s)-tau,
tau=log(p/d)+sum_l log(b_l/d)>=0.                            (3)
```

The other state coordinate is the first omitted toll. If it does not
advance, there is no binary excess and Psi<=0. A backfill has q=s;
its positive selective gain is at most log(P/A). These ratios telescope
over the source chain, so all backfills together cost at most

```text
log(X/x_0)=log(u_n/M)
 <= sum_(i<n) -log(1-2^(-49K_i/1000))=o(n),
u_j=2^B_j m_j/3^E_j.                                       (4)
```

This removes backfills from a possible linear-gain construction. It leaves
record joins, where q advances, and their full payments tau. In particular,
it proves neither an upper bound on usable record gcds nor a tree-selection
theorem making tau affordable.

## An exact obstruction to chronological replacement

The source-one path

```text
(D,K,C)=(4,3,7),(16,22,442421),(3,2,1),(2,3,5),(2,2,1)
m=(1,11,113,763,859,1933)
```

satisfies all floors and the envelope with c=2. On its suffix from 113,
the leaves are 247131,81,180,32. The nonconsecutive packet 81+32=113
shares divisor 113 with 247131. Their primitive join is 2187+1=2188,
with Psi=2 and H=2188. This is a record join; its gain cannot be charged
to (4).

[[theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_refutation|The
complete exact refutation]] shows that the full path has interval optimum
0.128050761756... bits and a selected noninterval gain 2.017096791528...
bits. Its carry is only 0.122638402740... bits and log M=0. Hence even
charging the original source does not permit replacing the tree by an
interval tree. The useful divisor is a created internal bank. This does
not rule out an additional log-clock allowance or a larger minimum clock.

## Fully charged first tests

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence entry
point]] runs the following explicit rules. All subtotal identities and
gcds are exact. Logs select greedy candidates and display prices; no
global optimum is claimed for these rules.

The scale rule starts with single leaves and reads them in chronological
order. At level l it groups consecutive current units until their total
binary clock reaches 2^l times the average original clock, or their count
reaches an arity cap R. It carries a remaining singleton, and groups
consecutive pairs if a level otherwise makes no progress. Every new unit
is charged by (2), with the full r-child gcd and coefficient r+delta.

| Prefix edges | N | Target margin Lambda-.01 log X | Cap 2 price | Cap 4 price | Cap 8 price |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 1058 | 299.5069 | 5460.6212 | 4770.7092 | 4770.7092 |
| 128 | 4980 | 1215.5206 | 42825.5887 | 37954.9029 | 37188.7524 |
| 256 | 10769 | 2468.7326 | 110385.2762 | 97948.2653 | 98594.7674 |

The packet repair permits nonconsecutive joins. At each source step it
tries every packet consisting of the first missing toll and at most one
later missing toll. A two-leaf packet is charged as its own subtree.
One selector maximizes the new source node's Psi-.01 log H; the other
minimizes the increment of the complete price, including the packet,
the new proper source subtotal, and both gcd credits. Its complete
binary price before constants is

```text
P_0=.01 log X+1.01 sum_proper log out(sigma_v)
                    -2.01 sum_internal log out(g_v).
```

| Fixture | Selector | P_0 | Selective gain | Nonconsecutive packets |
| --- | --- | ---: | ---: | ---: |
| Source 1, 256 edges | surplus | 662311.0006 | 16.3106 | 0 |
| Source 1, 256 edges | price | 734529.2606 | 10.2800 | 0 |
| Source 7, 120 edges | surplus | 42617.5259 | 5.3698 | 0 |
| Source 7, 120 edges | price | 45871.9789 | 3.1368 | 0 |
| Source 11, 80 edges | surplus | 114430.0546 | 2.7093 | 0 |
| Source 11, 80 edges | price | 129322.8728 | 2.7093 | 0 |
| Source-one uncrossing control | either | 20.0661 | 2.0171 | 1 |

The first three fixtures have Lambda approximately 2638.5613, 1358.7453,
947.0557 respectively. Their entire unrestricted backfill budgets are
only 0.0000461405078579, 0.00000328393511953 and
3.19737461960*10^(-29) bits. The checker evaluates these with log1p of
the exact relative increment, avoiding a subtraction of rounded large
logs. Every profitable packet join on these three fixtures has outside
gcd one.

An unrestricted all-subset binary dynamic program on the first 4, 8 and
12 edges tests 65,6305,527345 source/branch partitions respectively.
Its selected gains are 15.1444,16.3106,16.3106 bits; all selected
profitable gcds are one. The program includes every binary tree but
compares scores by floating logs, so these are numerical optimization
results, not a certified global optimum. The chosen trees and their
rational gain products are replayed exactly. This small-prefix test
does not rule out useful nonlocal record choices at other lengths.

The rules find the engineered record divisor but produce no useful
small price on the long fixtures. This is a failure of these rules,
not a lower bound on all possible tree prices. A lower bound on the
positive subtotal sum alone, however large, does not control the
negative gcd credits in (2).

## Polynomial and source-one entry/return controls

For the inverse two-step family take K=24,186,348, z=2^K, and
A=(z^2-z-9)/81. The three edges from source one are
(2,4,16A-9),(2,K,1),(2,K,1), ending at one. All three have a floor
failure at the first, paid entry edge. For the forward family take
s in {2,3,4}, D=1+b*2^(2s-1), b in {1,2}, and s forward edges
(D,2,1) from one. If their final bank is A, append
(2,K,2^K-9A), where K is the bit length of 9A. The path returns to one.
The return violates the floor except when (s,b)=(2,1), whose D=9
control satisfies every finite floor.

Both packet selectors run on all these controls with exact floors and
checked integer envelope constants. Those constants vary between the
finite constructions; they are not one fixed c for an infinite path.
No claim that every polynomial control fails the floor is made.

The arity payment also has an exact minimal test. Scaling the first two
slow-path edges by five gives source 5 and tolls 191785,167425. The
three-child root has outside gcd 5. Its actual price is
-6.442746477...; using a binary coefficient 2+.01 at that ternary node
would give -4.120818382..., off by log2(5). A pair-gcd surrogate is not
an exact large-arity optimum. The evidence checks the true full-gcd
identity, rather than retaining that surrogate.

## Remaining construction

The record-state approach keeps both monotone indices and the actual
bank, with arbitrary holes. Equations (3)-(4) are its proved reduction.
The open step is to organize record cuts so that the surviving residual,
including every branch payment, is bounded by the log-clock allowance in
(T). An arbitrary-rank theorem with a fresh constant per rank is not
such a bound. Neither the local greedy tests nor the chronology
counterexample settles that open construction.
