---
name: theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks
desc: |
  Mixing two lower Christoffel words at neighboring Farey slopes
  with the same sign of D gives a reduced denominator at least five.
  No rotation gives an integer return at the word length for either
  sign of the odd step.
tags: []
sources: []
id: L14154
statement: |
  On the integers let T(x)=x/2 for even x and (3x+1)/2 for odd x.
  For a nonempty binary word v indexed from zero let l(v) be its
  length, k(v) its number of ones, D(v)=2^l(v)-3^k(v) and
  N(v)=sum_(i:v_i=1) 2^i 3^(number of ones strictly after i in v).
  Take nonempty binary words a,b such that each v in {a,b} has
  gcd(l(v),k(v))=1 and v_i=floor((i+1)k(v)/l(v))-floor(i k(v)/l(v))
  for 0<=i<l(v). Suppose |l(a)k(b)-k(a)l(b)|=1 and D(a)D(b)>0.
  For every finite concatenation w using both a and b in any order
  and no other blocks, q(w)=|D(w)|/gcd(N(w),D(w)) is an integer
  prime to 6 with q(w)>=max(5,|D(a)|+|D(b)|+1).
  For each of f=T and f(x)=-T(-x)
  there is no integer x with f^(l(w))(x)=x and the parities of
  f^i(x) for 0<=i<l(w) forming a cyclic rotation of w.
  [map: shortcut T on Z and its reflection]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof|_proof]]: A single exchange gives a determinant supported on two and three.
The common divisor of the word coordinates therefore divides both
positive weight sums. Rotation preserves the reduced denominator.

***

**The denominator bound holds in every order of the two blocks.**

## Statement

For a nonempty binary word $v$ write $\ell_v=|v|$, $k_v=|v|_1$ and
$$
 D(v)=2^{\ell_v}-3^{k_v},\qquad
 N(v)=\sum_{i:v_i=1}2^i3^{\#\{j>i:v_j=1\}}.
$$
Take two lower Christoffel words $a,b$. Each $v\in\{a,b\}$ has
$\ell_v\ge1$, $0\le k_v\le\ell_v$, $\gcd(\ell_v,k_v)=1$ and
$$
 v_i=\left\lfloor (i+1)k_v/\ell_v\right\rfloor
       -\left\lfloor i k_v/\ell_v\right\rfloor
       \qquad(0\le i<\ell_v).
$$
Suppose $|\ell_a k_b-k_a\ell_b|=1$ and $D(a)D(b)>0$. For every
$w=B_1\cdots B_r$ with $\{B_j:1\le j\le r\}=\{a,b\}$ the positive
integer $q(w)$ satisfies
$$
 q(w)=\frac{|D(w)|}{\gcd(N(w),D(w))}
 \ge\max\{5,|D(a)|+|D(b)|+1\},\qquad \gcd(q(w),6)=1.
$$
On $\mathbb Z$ take $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for
odd $x$. For either $f=T$ or $f(x)=-T(-x)$ no integer $x$ satisfies
$f^{\ell_w}(x)=x$ with the parities of $f^i(x)$ for $0\le i<\ell_w$
forming a cyclic rotation of $w$. This also excludes a least period
properly dividing $\ell_w$ with those parities.

## What it says

Even when both signed denominators are one, mixing the blocks
prevents an integer return. For $a=0$, $b=01$, the word $001$ has
$N=4$ and $D=5$, attaining the bound.

## What it does not give

The exclusion requires a return. The periodic orbit starting at $2$
begins with the rotation $010$ but $T^3(2)=1$. Only the whole word
may be rotated. The bound makes no assertion for opposite signs of
$D$ or for slopes that are not Farey neighbors.

## What was on file and what is new

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411]]
gives $q\ge2$ for $a^mb^n$ with $m,n\ge1$ and $D(a)D(b)\ge2$.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index|argument with positive block weights]]
already treats arbitrary order, including $D(a)D(b)=1$. Here parity
and coprimality to three sharpen the lower bound.

## Standing

Proved at tier 0. The [proof](_proof.md) derives Theorem H
(`theorem_h_cycles` in `paper/parts/front_matter/introduction.tex`)
from the block identities in
`paper/parts/p05_non_reaching_orbits/cycles.tex`, as in
`thm_christoffel_pairs` (b) for the lower words.

**Dependency roles.** The proof computes the determinant and derives
the integer return condition directly. For the return equation see
[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm and Sontacchi, Proposition 5]],
with all odd positions strictly below the return time, and
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias, Theorem 2.1]]
for the rational point. These are attribution references.

## How to verify

Check the exchanged letters at positions $\ell_b-1,\ell_b$ after
ordering the slopes. Check that the gcd divides both weight sums
before using their positivity. Then check the gcd under a rotation
by one letter, including a rotation inside a block.

## Roadmap

The claim is complete for the stated pairs.
