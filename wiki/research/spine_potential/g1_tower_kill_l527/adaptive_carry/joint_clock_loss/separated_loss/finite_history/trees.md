---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees
desc: The complete weighted tree objective, exact adaptive controls, and a primewise matching lemma whose simultaneous assembly fails.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-28T22:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees

***

**Standing.** Author-recorded identities and finite tests. The cofinal weighted estimate is open.

For rows with the exact prefix valuations below, [[theory/g1_tower/L3817_source_path_height_account/_index|the active-source-path account]] gives a stronger lower consumer: inactive node functionals are substituted exactly, and all active point heights are paid by their outside cost and the original endpoint ratio. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|packet-tree construction]] therefore retains only a cofinal outside-cost upper bound as its selection input. The full-node identities and simultaneous primewise counterexample on this page keep their stated scope.

All logarithms are base two, and out(n) removes all factors of two and
three from the positive integer n. Every price includes the original
source coefficient.

## Full-history objective, without a fixed-horizon truncation

Use a primitive positive strict row of the separated normal form
X=sum_i x_i. Include its original source leaf and every toll leaf.
At a binary internal node put a+b=s, g=gcd(a,b),

```text
H_v=s/g,
Q_v=(out(a)/out(g))*(out(b)/out(g)).
```

Q_v is a positive INTEGER. If L=sum_i log out(x_i), the exact identities proved below give

```text
V_T=sum_v log Q_v,  J_T=V_T-L,
S_T=sum_v log H_v=log X+J_T+G_T,
G_T=sum_v log out(g_v).
```

Thus at epsilon=1/100 the complete weighted tree objective is

```text
E_T=.01*S_T+J_T,
2^(100*(E_T+L))=product_v H_v*Q_v^100.            (1)
```

There is no factorization oracle, discarded gcd, restart bank, or
replacement original source in (1). Minimizing only J would be a
different optimization. All-subset dynamic programming can minimize
(1) exactly on small rows; interval dynamic programming gives an exact
minimum only among ordered trees. The unrestricted constructive repair
allows rotations of packets of arbitrary size, so its history is not
bounded by a fixed number of original resets.

For ((A,B),C)->(A,(B,C)), the exact height and mismatch ratios are

```text
R_H=(B+C)*gcd(A,B)*gcd(A+B,C)
     /((A+B)*gcd(B,C)*gcd(A,B+C)),
R_Q=out(B+C)/out(A+B)
     *(out(gcd(A,B))*out(gcd(A+B,C))
        /(out(gcd(B,C))*out(gcd(A,B+C))))^2.
```

An improvement is exactly R_H*R_Q^100<1. Each accepted move is
replayed against the complete tree products; the unchanged packets
cancel before the expensive comparison. Rigorous leading-bit integer
enclosures accelerate comparisons, with exact integer-power fallback
for an overlap. They do not rank a tree by floating logarithms.

## Why the full primitive tree identities hold

Write the separated leaves as t_0=3^p_0 C_0 and
t_i=2^b_i 3^p_i C_i for i>=1, with strictly decreasing ternary
phases, b_1=0<b_2<...<b_t<N, and exact prefix valuations
v2(t_0+...+t_i)=b_(i+1), where b_(t+1)=N. The full row is primitive
and its sum X has v2(X)=N and v3(X)=0. These are the hypotheses
of the [[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|separated row/edge representation]].

Every subset has a unique least ternary phase. A subset without t_0
has the binary valuation of its least-indexed leaf. A proper subset
containing t_0 has binary valuation b_J, where J is its first omitted
toll, by subtracting that omitted suffix subset from X. Along the path
from t_0 to the root these valuations never decrease and all binary
excesses above child minima telescope to N. Other nodes have no binary
excess. The ternary minima telescope without excess. Therefore

```text
product_v [g_v/out(g_v)]
 = product_(proper internal v) [s_v/out(s_v)].             (S)
```

Define the full primitive node functional using all three coordinates,
Phi_v=log[(s_v/g_v)/(out(a_v/g_v)out(b_v/g_v)out(s_v/g_v))].
The full row functional is Phi_full=N-L. Multiplying these complete
ratios and using (S) gives Phi_full=sum Phi_v+J_T. Multiplying
s_v/g_v gives S_T=log X+J_T+G_T. Finally, every non-root subtotal
occurs once as a child and all original leaves occur once, so
sum log Q_v=L+sum_(proper internal v)log out(s_v)-2G_T.
This proves J_T=V_T-L with no discarded content.

Each primitive positive triple has no proper zero subsum. Evertse's
fixed three-coordinate consequence, obtained by omitting the endpoint
before applying Theorem 2, bounds Phi_v by epsilon log H_v+C_3(epsilon).
Thus the conditional upper consumer is

```text
Phi_full <= epsilon*S_T+m*C_3(epsilon)+J_T,                (T)
```

where m is the number of internal nodes. A uniform S_T<=cN,
J_T<=o(N), m=o(N) on the same cofinal actual-source prefixes would
contradict their positive margin, by first fixing small epsilon and then
taking the prefix limit. Existence of such trees is open. These identities
are not asserted for arbitrary non-strict or signed rows.

## First tests with one finite original source per word family

For each of the regular and shallow-burst word families, construct its
32-reset realizer ONCE. The cuts at 4,8,16 and 32 resets all use that
same original bank. Every prescribed parity, complete shallow stretch,
endpoint, and coefficient is replayed by the existing chain utility.
The original source heights are respectively about 713.022 and 6781.213
bits. They remain in L; they do not become free when a shorter prefix
is tested. For these fixtures no positive term is lost or absorbed,
and the full row gcd is one.

All-subset exact DP is run through nine original leaves; interval exact
DP through 33 leaves. The best weighted ratios at eight resets, displayed approximately, are:

| Row | N | Exact minimum over ALL trees, E_T/N |
| --- | ---: | ---: |
| regular | 84 | 3.0206495824 |
| shallow burst | 544 | 3.1921227375 |

At 32 resets the exact interval minima, displayed approximately, are:

| Row | N | S_T | J_T | E_T/N |
| --- | ---: | ---: | ---: | ---: |
| regular | 720 | 5761.9255 | 4004.2144 | 5.6414355830 |
| shallow burst | 6784 | 51784.6570 | 36376.3904 | 5.4384193630 |

The second construction starts from the exact interval tree, a greedy
pairing, both chronological caterpillars, and twelve shuffled balanced
trees. It chooses the best exact improving rotation of arbitrary packets,
up to 120 moves per start. This uses every original leaf and can move
nonconsecutive packets. At 8,16 and 32 resets it found no better value
than the quoted exact optima on nine leaves or the exact interval minima
on the larger rows. This does NOT prove that the larger interval minima
are globally optimal.

The source-one 17-edge cycle in the retained lambda=64 asset gives N=1790,
Phi_full=204.5633771 and an interval-tree weighted price 3749.4562607.
Its double repetition has twice each value, with the SAME source one.
The unrestricted construction again found no improvement. Two of the
sixteen starts on the repeated cycle hit the 120-move cap; no global
or all-start local optimality claim follows. Repetition has fixed
edge-count/clock ratio, not the required t=o(N) asymptotic.

These prices do not establish, and do not refute, the desired bound on
cofinal H1 rows. In particular the word controls pay large original
sources: their displayed Phi values generally do not even have the
hypothetical fixed-source positive linear margin. Their role is to test
a construction, not to substitute changing finite realizers for one
infinite positive integer.

## Repair by primewise matching: its missing compatibility is exact

The tree identity expresses V_T as a sum of primewise variations:

```text
V_T=sum_(p outside {2,3}) log p
                *sum_v |v_p(a_v)-v_p(b_v)|.      (2)
```

A tempting repair is to solve these matching problems separately and
assemble the trees. The assembly step is FALSE, even on a small strict
source-one row. There is a useful exact lemma identifying the issue.

**Primewise lemma.** For an odd prime p and ANY finite list of positive
p-units, there is a binary sum tree in which every proper subtotal is
a p-unit. Its p-component of V_T is zero.

Proof by induction on the list length. A singleton needs no operation.
Let S be the total residue. If S=0, separate any one leaf: its complement
has the opposite nonzero residue. If S!=0 and some leaf differs from S,
separate that leaf; its complement is again nonzero. In the remaining
case every leaf has residue S. The number n of leaves satisfies n=1
modulo p. Since n>=2, it is at least p+1. Separate two leaves: their
sum is 2S!=0, and the complement has residue -S!=0. In every case both
children are nonempty p-unit sums. Induct on each child. At every node
both child valuations are zero, so (2)'s p-component is zero, including
at a root whose sum is divisible by p. QED.

For simultaneous matching take the h=2 strict row

```text
256=243+9+4.
```

It is the legal generalized source-one cycle

```text
2^2*7=3^3*1+1,     2^6*1=3^2*7+1.
```

Every leaf is smooth, L=0, and every node's outside gcd is one.
There are only three unordered binary trees. Their exact (product H_v,
product Q_v, product out(g_v)) values are respectively

```text
((243,9),4): (1792,7,1),
((243,4),9): (63232,247,1),
((9,4),243): (3328,13,1).
```

Thus the global minimum is J_T=log 7, S_T=8+log 7 and
E_T=.08+1.01 log 7. Every choice pays an outside prime from {7,13}.
Individually each prime can be avoided by the lemma: avoiding seven
chooses a tree paying thirteen, while avoiding thirteen chooses one
paying seven. Therefore

```text
min_T sum_p V_p(T) > sum_p min_T V_p(T).
```

The obstacle is simultaneous divisibility of the same coherent packet
sums, not existence of a cheap tree for a single outside prime. The
example has fixed support, so its positive price is allowed by any
O(t) error and does not refute CE, L3789 or an H1-specific estimate.
The second edge does not obey the actual unit-stretch shared-clock
coupling; this generalized cycle is not asserted to be an actual orbit.

The evidence helper tree_controls.py checks all three prices as integers and the primewise
construction on 260 lists, including the n=p+1 branch of the induction.
The actual seed-seven reset 28=27+1 is also retained exactly. No zero
form at seed seven is divided out or asserted nonzero.

## Exact remaining supplier and post-mortem

The full-history tree construction is implemented and its first tests
are complete. What is OPEN is a simultaneous arithmetic estimate,
on cofinal original-source H1 rows, strong enough for

```text
epsilon*S_T+J_T+m*C_3(epsilon)<Phi_full.
```

For example, fixed S_T=O(N), J_T<=o(N), m=o(N), followed by the
ordered epsilon limit would suffice. Equivalently the outside mismatch
must fit in the actual leaf allowance, V_T<=L+o(N), while the accumulated
primitive height is controlled. The calculation cannot obtain this by
choosing an independent tree at each prime. Nor does accepting only
locally improving rotations prove such a bound.

This is a failed construction of the supplier, with its exact unresolved
compatibility input, not a prohibition on adaptive trees. Unrestricted
original-column rearrangements with their full charges, or the penalized
unbounded-history arithmetic value, remain outside these finite tests.
The positive-three closing margin is still separate: negative tolls
invalidate the positive subset construction, and multiplier five changes
the closing coefficient. No native control is excluded.

The [portable evidence](evidence/_index.md) reconstructs the fixtures
and checks each original leaf once, every complete primitive gcd, all accepted
rotation ratios, and the three-tree counterexample. The profile obstruction
of [[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|L3793]]
does not apply to this complete-history construction.
