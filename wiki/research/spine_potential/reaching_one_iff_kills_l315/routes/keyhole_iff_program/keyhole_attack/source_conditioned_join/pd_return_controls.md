---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_return_controls
desc: |
  Actual high-depth pd roots can require arbitrarily many finite pd-return
  transitions before a smaller ancestor appears. Exact ternary phase traps
  retain a known smaller join. Separate controls reject terminal tests only
  at pd vertices and retention only of smaller return vertices.
tags: []
sources: []
created: 2026-10-21T12:21:11Z
updated: 2026-10-21T12:21:11Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_return_controls

These author-recorded controls by Plasma AI decide proposed forcing and
pruning rules for the [finite pd-return construction](pd_return_controller.md).
They concern actual positive integers with their whole future accounted
for. Every displayed source converges, so none is a natural H1 example.
The [original-source availability theorem](_index.md) remains open.

## A ternary phase trap against every word in its count range

Let `x>1` and `x=1 mod 3^R`, with `R>=1`. Suppose a nonempty binary
word `B`, of length `L` and one-count `P<=R`, has an integral inverse
seed at `x`. Write

```text
y=(2^L x-C_B)/3^P,            a=(2^L-C_B)/3^P.
```

The congruence makes `a` integral as well. The endpoint lemma at the
positive endpoint `1` makes `a` positive. Therefore

```text
2^L=3^P a+C_B >= 3^P.
```

The inequality is strict: equality of a power of two and a power of
three would force `L=P=0`. In particular the inverse slope
`lambda=2^L/3^P` exceeds one, and

```text
y-x=(lambda-1)(x-1)+(a-1)>0.                           (1)
```

This covers arbitrary lengths and arbitrary letter orders through the
stated odd-count horizon. It keeps integrality and the literal positive
carry. It does not apply after that horizon, and does not give a permanent
obstruction for one natural `x`.

## Arbitrary pd depth and arbitrary finite return horizon

Fix `D>=1` and `k>=1`. Set `R=R(D,k)` from (5) of the controller
page. There is a positive natural pd root `x` of depth exactly `D`
with both of the following properties:

- Every nonempty path in the complete inverse tree through `k` pd
  returns, including all its non-pd interior states, stays strictly above `x`.
- A longer actual path from a positive integer `m<x` reaches `x`.

Here is an exact construction, including a known entire future. Put

```text
g=3^(R-1),
P=min{p>=1 : 3^p>2^(p+g)},
r=[-2^(-g)]_(3^P).
```

The elementary valuation `v_3(2^(3^(R-1))+1)=R` gives
`r=1 mod 3^R`. Also `P>g>=R`: if `p<=g`, then
`(3/2)^p<= (3/2)^g<2^g`, contradicting its defining inequality.
In particular the forthcoming smaller join lies beyond (1)'s count range.

Choose an integer `h>=2D` solving

```text
2^h = 3^D 2^(-D)(r+1)-1   modulo 3^(D+P).              (2)
```

The right side is a ternary unit, congruent to minus one modulo three.
Two generates the unit group modulo each power of three: its order is
`2*3^(s-1)` modulo `3^s`, as follows inductively from
`v_3(2^(2*3^j)-1)=j+1`. Thus (2) has an exponent class, with arbitrarily
large representatives. All inverses in (2) are modular inverses at its
displayed modulus, not freely chosen changes to an already fixed source.

Define

```text
q=(2^h+1)/3^D,
x=2^D q-1,
m=2^P(2^g x+1)/3^P-1.                                (3)
```

Equation (2) shows that `q` is an odd positive integer and
`x=r mod 3^P`. The imposed lower bound on `h` makes `x>1`.
Hence `d(x)=D` exactly and `x=1 mod 3^R`. Its actual forward path is

```text
T^D(x)=2^h,        followed by h halvings to 1,
                  followed by the two-cycle.
```

On the initial odd run the future score is `3D-5j`. On the positive
power-of-two segment all depths are zero until reaching 1. The remaining
cycle has depths one and zero, so every later score is at most `3D`.
This proves pd against the whole future, without a guessed lookahead.

The congruence `x=r mod 3^P` makes `m` integral. Its word is
`1^P 0^g`, with endpoint equation

```text
3^P m+(3^P-2^P)=2^(P+g) x.                            (4)
```

The endpoint lemma supplies positivity and every actual branch. The
defining inequality for `P`, and the positive carry, give `m<x`.
This supplies the second property. For the first, (5) of the controller
page bounds the odd count of every tested path by `R`. Equation (1)
therefore applies to every nonempty path in that entire finite tree.
No enumerated depth cutoff replaces this proof.

For `D=k=1`, one choice is `g=1,P=2,h=7`, giving

```text
x=85,       m=75,       word 110.
```

For `D=2,k=1`, take `g=3,P=6,h=2283`; (3) gives an exact
larger control. The retained parameter file also gives compact exact
instances at `(D,k)=(3,1),(4,1),(1,2),(2,2)`. Some exponents are too
large to expand their integers in ordinary memory. Their formulas and
exponents are the exact witnesses; the checker verifies the modular
conditions, slope comparison and finite return trees through arithmetic
residues, and does not claim to print those enormous trajectories.

This defeats any fixed number of pd-return rounds as a local supplier,
even with arbitrary source depth and the premise that a smaller join
exists. It does not defeat an unbounded switching policy or a rule using
the full H1 tail of one fixed source. The construction varies `x` with
`D,k`; none of its terminating words satisfies H1. Its single long
candidate word is a control, not a proposed cofinal supplier for H1.

## A terminal can lie strictly between pd returns

There is an actual join

```text
27 -> 41 -> 62 -> 31,          word 110,
d(27)=2, h(27)=9,             d(31)=5, h(31)=15.
```

Thus 31 is pd, while 27 is not. The latter appears in the interior of
the first-return tree at 31. Its completed pd vertices are all greater
than 31, although an interior terminal has already succeeded.

The stronger failure of testing only pd vertices holds at every inverse
length at this endpoint: among the positive integers below 31, only 27
ever reaches 31, and 27 is non-pd. This is a finite-domain statement,
certified by the exact actual trajectories of `1,...,30` to the
two-cycle. After entry to that cycle none can later reach 31.
The [checker](evidence/_index.md) tests the whole finite domain and its
entire tails, rather than treating non-arrival before a cutoff as proof.

Consequently allowing arbitrarily many growing pd-return transitions
still fails if the terminal test is restricted to their pd vertices.
Interior tests are a necessary part of the complete construction.

## Keeping only smaller completed returns also loses a real source join

A second policy tests every interior state, but after a failed transition
continues only from pd endpoints smaller than its current pd anchor.
It allows all first-return words, not just the depth-one reset family.
This stronger monotone policy still misses

```text
T^31(63)=319=T^33(27),              27<63.
```

The original source prefix stays at or above 63. Its endpoint 319 is
pd of depth six. The words, carries, and full-future pd inventories are
retained in `evidence/assets/pd_returns.json`.

The entire reachable pd-anchor set of this policy is
`{319,251,167,111}`. Complete first-return enumeration gives:

| Pd anchor | Depth | Number of return paths | Smaller pd endpoints | Minimum over every visited non-root state |
| --- | --- | --- | --- | --- |
| 319 | 6 | 17 | 251 | 251 |
| 251 | 2 | 3 | 167 | 167 |
| 167 | 3 | 4 | 111 | 111 |
| 111 | 4 | 1 | none | 222 |

Every transition is finite by the proved length bound (2). The table is
therefore a complete finite invariant: the permitted next anchors stay
in the set, and every interior terminal test fails below 63. This proves
failure at every number of monotone rounds, with no numerical non-hit
claim. The actual inverse path from 319 to 27 instead uses a larger pd
anchor, including 445, before reaching the non-pd terminal 27.

The first source and candidate parity disagreement occurs at index two.
Thus the successful path makes an early seed change and uses a later
actual endpoint. The failure is a pruning failure at that endpoint,
not a claim that this policy fails at every endpoint of 63, and neither
source is asserted to be H1.

## Post-mortems and remaining choice

The local forcing attempt treated a large pd label as enough contraction
capacity. The phase trap shows why that inference fails: all words through
its paid ternary precision also end integrally at the positive anchor 1,
where positivity forces an expanding inverse slope. A larger binary depth
does not pay this ternary cost. Increasing a fixed return horizon cannot
repair the uniform supplier; the construction handles every such horizon.

The next two pruning attempts discarded, respectively, non-pd terminal
states and growing pd return states. The controls isolate both losses.
They support retaining every actual quotient, every interior test and
every growing return, rather than a larger search of either discarded
policy. The source-clock construction on the controller page then proves
eventual detection for every existing finite join.

The attempted final inference from full H1 to terminal access remains
unproved. Escape of the source label, finite return lengths and a growing
search horizon supply no inequality putting another state below the
original seed. The missing estimate must couple later H1 on that same
source with the heights and phases of one actual excursion. These local
controls are not countermodels to that whole-future implication, and the
complete controller is not a new existence proof. All results and finite
checks here retain author standing.
