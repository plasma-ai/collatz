---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/finite_cycles
desc: Finite unit-toll graph maxima have rational upper certificates; constant-multiplier catalogues retain found cycles only.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/finite_cycles

***

## Exactly bounded bank graphs

For $(q,s)\in\{(3,1),(3,-1),(5,1)\}$, let the vertices be positive
integers $m\le M$ prime to $2q$. For each $h\le D\le60$, set
$$
K=v_2(q^Dm+s),\qquad n=(q^Dm+s)/2^K.
$$
Retain the directed edge $m\to n$ of weight $K$ exactly when $K\ge h$
and $n\le M$. Thus every toll-one generalized cycle confined to this
bank/exponent box is represented, whatever its period. These finite
boxes do not bound any larger bank or exponent domain.

The table gives the exact maximum of $N/t$; multiply by $99/100$ for
the corresponding mean loss. “No cycle” means the entire finite graph is
acyclic, not that the unrestricted system has no cycles.

| $(q,s)$ | $h$ | $M=10^3$ | $M=10^4$ | $M=10^5$ |
| --- | --- | --- | --- | --- |
| $(3,1)$ | 1 | 27/5 | 107/19 | 149/25 |
| $(3,1)$ | 2 | 27/5 | 27/5 | 27/5 |
| $(3,1)$ | 3 | no cycle | no cycle | no cycle |
| $(3,1)$ | 4 | no cycle | no cycle | no cycle |
| $(3,-1)$ | 1 | 19/4 | 28/5 | 28/5 |
| $(3,-1)$ | 2 | 19/5 | 84/19 | 84/17 |
| $(3,-1)$ | 3 | no cycle | no cycle | no cycle |
| $(3,-1)$ | 4 | no cycle | no cycle | no cycle |
| $(5,1)$ | 1 | 72/17 | 9/2 | 24/5 |
| $(5,1)$ | 2 | no cycle | no cycle | no cycle |
| $(5,1)$ | 3 | no cycle | no cycle | no cycle |
| $(5,1)$ | 4 | no cycle | no cycle | no cycle |

The evidence reconstructs every graph. Iterative removal of zero-outdegree
vertices removes no vertex of a cycle. In a nonempty remainder, rational
gains $\eta(v)$ and biases $x(v)$ satisfy, for every remaining edge
$v\to u$ of weight $K$,
$$
\eta(v)\ge\eta(u),\qquad
\eta(v)=\eta(u)\ \Longrightarrow\ K-\eta(v)+x(u)\le x(v).
$$
Along any cycle all gains must agree. Summing the second inequalities
bounds its mean by that gain, hence by $\max_v\eta(v)$. The retained
complete witness attains this upper bound exactly. There are 15 nonempty
boxes and 21 acyclic ones. The policy routine fails if it cannot produce
a certificate; a finite iteration cap is not accepted as optimality.
The certificate inequalities, rather than a convergence assertion alone,
are checked on every live edge.

## Constant-depth cycle catalogues

The unit-toll input contains eight complete cycles across the three
natural systems at constant depths $1\le d\le8$. Its discovery window
used minimum bank at most $3\cdot10^6$, maximum bank at most $2^{200}$,
and a 100000-step cutoff. The constant-toll native input contains 556
cycles with $1\le d\le14$, $1\le C\le255$ prime to six, minimum at
most 2000, maximum at most $2^{100}$, and a 4000-step cutoff.
Any absence claim from those searches would require the corresponding
period cap as well as the bank bounds.

The retained checker replays these **found witnesses only**; it does not
rerun the discovery censuses and makes no catalogue completeness or
absence claim. It reconstructs each constant-toll cycle from its minimum,
depth, toll and period, verifies the full return and units, and checks
that no earlier return occurs. Of these saved cycles, 391 have period
greater than one, with largest period 89; each of their mean losses is
strictly negative by an integer power comparison. The fixed point
$2^8=3^5+13$ has loss $7.92-\log_2 13$.

The native finite graph maximum grows between the three $h=1$ bank
boxes. The $h=2$ values are equal, and the $h=3,4$ boxes are empty.
Neither trend supplies an asymptotic statement. In particular the
[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|included multiplier-cycle problem]]
is not decided by these data.

## Order-free first tests

Ten retained decompositions of $2^N-q^D$ into distinct smooth summands
use $q=3,5$ and $N=50,100,200,400,800$. The checker verifies their
exact sums and prime supports. Their finite ratios are not the proof of
unboundedness: [[theory/g1_tower/L8490_order_free_smooth_sum_loss/_index|L8490]]
gives that proof, even with $D=1$. The examples do not have a verified
ordered generalized-cycle representation.
