---
name: theory/g0_cycles/L10345_three_disagreement_pair_selector
desc: |
  Sharp bounds for the least pair core on positive rational cycles
  above one with at most three or four unequal prefix sums between
  some two rotations. The pair test can fail at five.
tags: []
sources: []
id: L10345
statement: |
  For a primitive cyclic word e of K>=2 positive integers put E=sum e_i,
  D=2^E-3^K, P_i(s)=sum_(0<=r<s) e_(i+r) and
  N_i=sum_(0<=s<K) 2^(P_i(s)) 3^(K-1-s). Assume D>0 and all N_i>D.
  Let mu=min_(i<j) #{1<=s<K : P_i(s)!=P_j(s)} and
  R=min_(i<j) core_6(N_i-N_j)/D over all pairs of sites, where
  core_6 removes all factors two and three from the absolute value.
  Using the effective measure of L328, the sharp maximum of R for
  mu<=3 is 7/13, attained only by rotations of (1,1,1,1,4) and
  (1,1,2,1,3). For mu<=4 it is 5043041/5077565, attained only by
  rotations of (1,1,1,1,1,1,4,1,1,1,6,2,1,1,1,1,2).
  The word (1,1,1,1,1,1,4,1,1,5,2,2,1,1,1,1,2) has mu=5
  and R=6411481/5077565>1.
  [map: odd returns with 2^e_i x_(i+1)=3x_i+1]
status: proved
tier: 0
depends_on: [L328]
created: '2026-10-29T22:30:00Z'
updated: 2026-12-22T21:09:56Z
---

# theory/g0_cycles/L10345_three_disagreement_pair_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_proof|_proof]]: In every gap longer than one compare a new pair at a common cut.
The successive gap bounds and L328 reduce both sharp maxima
to an integer enumeration of cyclic words.

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence/_index|evidence/]]: Exhaust the marked sets, displacements and exponent assignments
below the period cutoff. Recompute the two sharp maxima and the
example with five disagreements by direct cyclic sums.

***

**If two rotations have at most four unequal proper prefix sums,
some pair of vertices has a difference with core below one.
The two pairs can be different.**

## Statement

Let $e=(e_0,\ldots,e_{K-1})$ be a cyclic word of positive integers,
$K\ge2$, primitive in the sense that no shorter word repeats to
give it. With indices modulo $K$, put
$$
 E=\sum_i e_i,\qquad D=2^E-3^K,\qquad
 P_i(s)=\sum_{r=0}^{s-1} e_{i+r},\qquad
 N_i=\sum_{s=0}^{K-1}2^{P_i(s)}3^{K-1-s}.
$$
Assume $D>0$ and $N_i>D$ for all $i$. The vertices $x_i=N_i/D$
satisfy $2^{e_i}x_{i+1}=3x_i+1$. For a nonzero integer $a$,
write $c_6(a)$ for $|a|$ with all factors of two and three removed.
Since $D$ is prime to six, the core of $x_i-x_j$ is $c_6(N_i-N_j)/D$.
Minimizing separately over all pairs of distinct sites in one lap gives
$$
 \mu=\min_{i<j}\#\{1\le s<K:P_i(s)\ne P_j(s)\},
 \qquad R=\min_{i<j}\frac{c_6(N_i-N_j)}{D}.
$$
The [proof](_proof.md) gives the following sharp bounds.

| Hypothesis | Maximum of $R$ | All equality cases up to rotation |
| --- | ---: | --- |
| $\mu\le3$ | $7/13$ | $(1,1,1,1,4)$ and $(1,1,2,1,3)$ |
| $\mu\le4$ | $5043041/5077565$ | $(1,1,1,1,1,1,4,1,1,1,6,2,1,1,1,1,2)$ |

**Corollary.** For every primitive positive exponent word e of length K>=2,
let E=sum e_i, D=2^E-3^K>0 and N_i be its cyclic affine numerators.
Suppose all N_i/D>1 and the minimum number of unequal proper prefix sums
between distinct rotations is at most three. Then some i!=j satisfies
0<core_6(N_i-N_j)<D, where core_6 removes all factors two and three.

## What it says

At the maximum for $\mu\le4$, all thirteen pairs with four unequal
cuts have core above one. The four pairs with core below one each
have thirteen unequal cuts. Restricting the test to the pairs
attaining $\mu$ already fails at $\mu=3$ by
[[theory/g0_cycles/L10344_minimum_support_pair_selector/_index|L10344]].

On an integer cycle $D$ divides every numerator, hence also every
pair core $c_6(N_i-N_j)$. Thus a nontrivial positive integer cycle
read at its least odd-return period would require $\mu\ge5$.

## What it does not give

The word $(1,1,1,1,1,1,4,1,1,5,2,2,1,1,1,1,2)$ has $\mu=5$ and
$R=6411481/5077565>1$. It gives a rational cycle and defeats the
pair test. A four-term difference detects this example, though
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185
rules out universal balanced four-term detection]].
The bounds here give no general exclusion of integer cycles or escape.

## Related results

[[theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_index|L10341]]
excludes integer cycles with $\mu\le2$.
[[theory/g0_cycles/L10346_sparse_pair_selector_classes/_index|L10346]]
gives pair certificates with at most three descent letters ($e_i\ge2$)
or with at most three disagreements at a displacement whose gcd with
$K$ exceeds three. Here the displacement is arbitrary, including the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/_index|small-gcd examples with more descents]].
[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
instead bounds the cost of aligning shortcut parity words at large
periods relative to the logarithm of the denominator.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|sample and obstruction checks]]
give a largest $R$ of $139/499$ among 1,500 three-descent and
113 translated three-copy samples. They give $\mu=110$ for the L1057
word and $\mu=6$ for the short pair obstruction of L2183. For the
long rank-prefix example of L2183 they check $\mu\ge4$.

## Standing

Proved at tier 0, author-recorded. The proof derives the gap
inequalities and the reduction to a finite search. The
[integer enumeration](evidence/_index.md) supplies the finite part.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies the strict irrationality measure for $\log_2 3$ at $E/K$,
with its published-source qualification. It is used only to bound
$K$ in the two upper bounds.

## How to verify

Check the translation of the marked indices and the comparison at
the first agreement in each long gap in the [proof](_proof.md). Run the
[full enumeration](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L10345_three_disagreement_pair_selector/evidence/main.py
~~~

## Roadmap

The pair selector holds through four disagreements and fails at five.
Applying the exclusion to all flat integer cycles would require a
separate restriction on their words.
