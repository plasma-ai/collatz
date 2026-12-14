---
name: theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair
desc: |
  Represent all residues by binary words of odd
  length, using all ones for zero. Use two
  permutations and charge words beginning in 11.
  Divergence of the scaled minimum tests for full
  convergence or for absence of escape, according
  to one constant coefficient. Both divergence
  questions remain open.
tags: []
sources: []
id: L13871
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers.
  Escape means eventually leaving every finite set.
  For each odd integer p>=3 put Q=2^p-1. Represent
  all residues modulo Q by X={1,...,Q}, using Q for
  zero. The maps D_0(x)=x/2 and D_1(x)=(3x+1)/2
  with modular division are permutations of X.
  Put R(x)=2x modulo Q in X and B={x in X with
  x>=3*2^(p-2)}. Fix a=5/3 or 3/2. Use nonnegative
  real weights w on X with max w=1. At every x
  bound w(x) above by the sum of w(D_0(x))/2 and
  a w(D_1(x)), or use their maximum throughout.
  Let m_p(a) be the minimum of
  max_(x in X,0<=i<p) 2^(-i) w(x) [R^i(x) in B],
  with integer i and brackets for indicators.
  Alternatively impose w(R(x))>=w(x)/2 at every x
  and minimize max_(x in B) w(x). For each of the
  four choices, as p tends to infinity through odd
  integers, Q m_p(5/3) tends to infinity iff every
  positive integer reaches one, and Q m_p(3/2)
  tends to infinity iff no positive integer escapes.
  In each case if Q m_p(a) fails to tend to infinity
  then Q m_p(a) is bounded over all odd p>=3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair/_proof|_proof]]: Project reciprocal weights from ordinary orbits.
In the converse direction, two choices of the odd
branch give three binary expansions without adjacent
ones. Apply this at two scales to recover a fixed
ordinary integer of positive limiting weight.

***

**Two permutations and the leading bits $11$ give
a test for full convergence. Changing one coefficient
gives a test for absence of escape.**

## Statement

On positive integers take $T(2n)=n$, $T(2n+1)=3n+2$.
A start misses one if its orbit never visits one,
counting time zero. It escapes if its orbit eventually
leaves every finite set.

For an odd integer $p\ge3$ put $Q=2^p-1$. Use
$X=\{1,\ldots,Q\}$ for all residue classes modulo $Q$,
including the all-ones word $Q$ for zero. Define
$$
 R(x)=2x,\qquad D_0(x)=x/2,\qquad D_1(x)=(3x+1)/2
                      \pmod Q
$$
with modular division and outputs in $X$. Both $D_0$
and $D_1$ are permutations. The map $R$ rotates the
$p$ bits one place to the left. Let
$$
 B=\{x\in X:x\ge3\cdot2^{p-2}\}
$$
be the words beginning in $11$, counting leading zeros
in the word length.

Fix $a=5/3$ or $3/2$. Take $w:X\to[0,1]$ with
$\max_X w=1$. Choose one of the following inequalities
and impose it at every $x\in X$.
$$
 \begin{aligned}
 w(x)&\le\tfrac12w(D_0(x))+a w(D_1(x)),\\
 w(x)&\le\max\{\tfrac12w(D_0(x)),a w(D_1(x))\}.
 \end{aligned}                                                \tag{1}
$$
Independently choose one of two costs. The first uses
the rotations directly, with brackets for indicators.
$$
 H'(w)=\max_{x\in X,\ 0\le i<p}
                2^{-i}w(x)[R^i(x)\in B].                     \tag{2}
$$
The index $i$ is integral. A word contributes zero if
no rotation begins in $11$. Otherwise its first such
rotation gives its largest contribution. The second
cost imposes an extra inequality and uses only the
leading pair at each site.
$$
 w(R(x))\ge\tfrac12w(x)\quad(x\in X),\qquad
 H(w)=\max_{x\in B}w(x).                                     \tag{3}
$$

For each of the four choices let $m_p(a)$ be the
minimum cost. As $p\to\infty$ through odd integers,
$$
 \begin{aligned}
 Qm_p(5/3)\to\infty
    &\iff\text{every positive integer reaches one},\\
 Qm_p(3/2)\to\infty
    &\iff\text{no positive integer escapes}.
 \end{aligned}                                                \tag{4}
$$
In either line, if divergence to infinity fails,
the scaled minima are bounded over all odd $p\ge3$.

## What it says

Even with the sum in (1) and only the cost (2),
a bounded subsequence of scaled costs gives a
single ordinary positive integer of the indicated
kind. At $5/3$ it misses one. At $3/2$ it escapes.
No consistency of the weights across moduli is needed.

## What it does not give

Both divergence questions in (4) remain open.
The result gives no value for a bounded limit
and makes no assertion that the four minima agree
at a fixed modulus.

## Comparison

[[theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_index|L13866 (2)]]
uses two intervals for a subset count to recover
the densities of misses and of escapes. Here both
tests use the same set $B$ and detect existence.
The proof of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, Section 1]]
bounds the reciprocal sum on a finite segment of
distinct states. The escape witness uses the same
count by binary length, given here for one infinite
orbit without repeats.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on the two permutations gave the tests and
the argument at two scales. The proof here derives
both directions, including reciprocal summability
and the passage from modular to ordinary successors.
It uses no other claim. A separate reader (Sol)
checked both scales, the binary endpoints and the
four variants. No independent verification record
is filed.

## How to verify

Check that the product for escape is positive and
gives the exact multiplier $3/2$. Track the same
word through each rotation in (2), including the
word for zero. Check the two binary expansions at
dyadic points and the size of the affine error at
the second scale. Verify that the other modular
successor of a fixed integer loses all its weight.

## Roadmap

- [x] Prove (4) for both inequalities and both costs.
- [ ] Independent adversarial verification for tier 1.
- [ ] Decide divergence in (4) for the sum and the rotation cost.
