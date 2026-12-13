---
name: theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period
desc: |
  The ratios at adjacent inverse depths over one
  period of terminal classes have product tending
  to the meeting product. The remaining positive
  variation of its logarithm is exponentially small.
tags: []
sources: []
id: L13830
statement: |
  For the odd return S let H_k count shortcuts to S^k
  and let a unit be coprime to six. At unit v including
  one let F_k(v) maximize 2^H_k(x) v/(3^k x) over units
  with S^k x=v. Multiply F_(n+1)(v)/F_n(v) over units
  v below 2 times 3^(n+2) to get P_n. Then P_n tends
  to the product in L13827, with all positive changes
  of log P_m for m>=n summing to O(exp(-c n)) for
  some c>0. The maximizing sources in one period at
  any depth have count O(Y^(79/80)) in every interval
  of length Y>=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13827, L13828]
created: 2026-12-13T10:08:12Z
updated: 2026-12-13T10:10:33Z
---

# theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof|_proof]]: Partition the maximizing sources into progressions.
Control the first terms on short intervals by
injectivity at each earlier odd depth. Charge all
increases to sources above the old cutoff.

***

**A single finite rational product at each depth
recovers the product of meeting ratios. Future increases
in its logarithm have an exponentially small total.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers.
Write $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$
on positive odds, $H_k(x)=\sum_{i=0}^{k-1}g(S^ix)$.
Use the maxima in
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828 (1)]]
with one included. Thus a unit is a positive integer
coprime to six. For a unit $v$ and $k\ge0$ put
$$
 F_k(v)=\max_{x\ {\rm unit},\ S^kx=v}
          \frac{2^{H_k(x)}v}{3^kx},\qquad
 R_k(v)=F_{k+1}(v)/F_k(v).
$$
Write $x_k(v)$ for the unique maximizing source,
$Q_k=2\cdot3^{k+1}$, $V_k$ for the units below $Q_k$
and $E_k=\{x_k(v):v\in V_k\}$. Then
$$
 \#(E_k\cap I)\ll Y^{79/80}
       \quad\text{for every interval }I\text{ of length }Y\ge1. \tag{1}
$$
The constant is absolute. Write $P$ for the limit in
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]].
For some $c>0$,
$$
 \begin{split}
 P_n&=\prod_{v\in V_{n+1}}R_n(v)\longrightarrow P,\\
 \sum_{m\ge n}(\ln P_{m+1}-\ln P_m)_+&\ll e^{-cn}.
 \end{split}                                                    \tag{2}
$$
Here $u_+=\max(0,u)$. Every positive integer reaches
one if and only if $\liminf_n P_n=4/3$.

## What it says

Use one representative of each possible terminal
class. The extra ternary digit tests whether the source
is a unit. Large ordinary sources have small total
weight, even though the number of terms triples with
each new odd return.

## What it does not give

The bound in (2) allows large late decreases. It
does not prove that the limit is $4/3$ or give a
rate for the disappearance of any fixed source.

## Comparison

L13828 stabilizes the ratios above each fixed threshold
before lowering it. Here the finite list depends just
on depth. The search covered adjacent inverse maxima,
ternary periods, meeting ratios and permanent maximizers
in the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
L13828 supplies the fixed-source limits and L13827
identifies their product including one.

## How to verify

Check the unit test at the oldest source and the period
of the ordinary starting values. Bound each image count
at fixed odd count before summing over counts. Check the
portion between the old and new cutoffs in (2).

## Roadmap

- [x] Pass to a single cutoff using short intervals.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the limiting product above by $4/3$.
