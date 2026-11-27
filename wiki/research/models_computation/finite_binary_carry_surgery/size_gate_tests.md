---
name: research/models_computation/finite_binary_carry_surgery/size_gate_tests
title: "Size gates and the separated parity class"
desc: "A complete native witness refutes the 25s gate; separated parity order has Christoffel exclusion, while width below four and high minimum do not force that class."
tags: []
sources: []
created: "2026-10-27T18:07:22Z"
updated: 2026-10-27T18:11:46Z
---

# Size gates and the separated parity class

***

For a positive integer cycle of $T_s$, write $m,M,p,k$ for its minimum,
maximum, period and odd count, with $s>0$ odd. Call its excess $2k-p$.
Every nonterminal unit cycle has positive excess, because each odd
step is strictly less than a doubling above label one. Choosing a
least-maximum such cycle makes any smaller positive-excess output a
contradiction. The source-to-output supplier is still open.

## A fixed offset-uniform gate fails

[[theory/models_computation/L5222_least_heavy_size_gate/_index|L5222 refutes the minimum-25s gate]]
with the literal offset-$71$ source through $3985$, of type $(27,17)$,
maximum $52174$ and minimum greater than $25s$. Its complete bounded
graph has no smaller positive-excess cycle. The source's normalized
unit conductor is $71$, so it is not a unit countercycle.

The [[theory/models_computation/L5218_isolated_offset_basin/_index|offset-2617 control]]
has the stronger property that the only smaller cycle is the scaled
terminal cycle, and its bounded inverse basin consists of the source
vertices alone. Its minimum is $10339>3s$ but below $7s$. The proposed
supplier under both this uniqueness premise and minimum at least $7s$
is unproved and unrefuted here. Finite searches at bounded native
offsets and heights do not establish an unrestricted assertion.

Literal unit iteration checks every start $1,\ldots,56$ reaches $1$.
Thus a hypothetical nonterminal unit source has $m\ge57$. This fact
does not itself produce any replacement or congruence hit. A failed
fixed threshold does not disprove all larger thresholds, and a bounded
period test does not settle all possible period bounds.

## A nonvacuous width restriction

Every positive cycle contains an even row, since an all-odd positive
orbit strictly increases. The even row and its half are both on the
cycle, so $M/m\ge2$. A logarithmic-width condition
$\log_2(M/m)<1$ is therefore empty.

In a primitive cycle the minimum $m$ is odd and the maximum $M$ is
even. Their respective predecessor labels are $2m$ and $(2M-s)/3$.
These are the smallest even and largest odd labels, respectively.
Hence the strict separation of all odd labels below all even labels
is equivalent to

$$M<3m+s/2.$$

Under this condition every odd image lies above every even image:
the least odd image is $(3m+s)/2$, while the greatest even image is
$M/2$. Both branch maps preserve order within their parity classes.
Sort all $p$ distinct cycle labels. The first $k$ are odd, and the
map on sorted ranks is exactly $j\mapsto j-k\pmod p$.
Primitivity therefore gives $\gcd(p,k)=1$, and coding ranks below $k$
gives a rotation of the mechanical binary word

$$e_t=\lfloor(t+1)k/p\rfloor-\lfloor tk/p\rfloor.$$

This proves balance for the separated parity class, not for arbitrary
bounded-width sources.

## Arithmetic of the balanced class

The arithmetic is the binary form of the existing
[[theory/g0_cycles/L375_c1_kernel/_index|Christoffel coprimality mechanism]]
and [[theory/g0_cycles/L337_necklace_gcd_package/_index|its concatenation package]].
Here is the relevant derivation. For binary words let $N_u$ be the
unit affine numerator and $D_u=2^{|u|}-3^{\#1(u)}$. Concatenation gives

$$N_{uv}=3^{\#1(v)}N_u+2^{|u|}N_v,\qquad
  D_{uv}=3^{\#1(v)}D_u+2^{|u|}D_v.$$

For $X(u,v)=N_uD_v-N_vD_u$, the root pair $(0,1)$ has $X=-1$.
The two Farey word-pair updates multiply $X$ by $2^{|u|}$ and
$3^{\#1(v)}$, respectively. The Farey-parent floor factorization
puts every primitive mechanical word into such a pair. Thus a common
divisor of its $N,D$ divides a signed power of two times a power of
three. For a mixed word, $D$ is odd and coprime to three, forcing
$\gcd(N,D)=1$. The usual cyclic numerator transport preserves this
gcd under rotation, and repetition preserves the rational fixed point.

A positive unit integer fixed point in this class requires $D=1$.
If $2^p-3^k=1$, reduction modulo three makes $p$ even. The coprime
odd factors $2^{p/2}-1$ and $2^{p/2}+1$ have product $3^k$, so they
must be $1,3$. Hence $(p,k)=(2,1)$ and the cycle is $\{1,2\}$.

Consequently a hypothetical nonterminal unit cycle has $M>3m$.
Since $m$ is odd and its maximum is even and congruent to two modulo
three, the integer inequality sharpens to $M\ge3m+5$.
This is a restricted exclusion using existing arithmetic, not a
general seam supplier.

## The first wider class already has interleaved counterexamples

Width below four and a large normalized minimum do not force balance.
A single adjacent swap of a near-critical mechanical word gives the
literal native cycle

    s=5077565, p=27, k=17,
    m=528284879, M=1722977578,
    word=110110110110101101011011010.

It satisfies $m>100s$ and $M<4m$ but is not balanced. The evidence
constructs its complete integer orbit from the word and checks every
transition. No least-heavy or smaller-cycle uniqueness premise is
asserted for this witness.

Primitive coprimality also fails within width four: at $s=233$, the
word $1101101101010$ has type $(13,8)$, minimum $1907$, maximum
$6418$, $D=1631$, $N=13349$ and $\gcd(D,N)=7$. The stronger
offset-$2617$ calibration is itself nonbalanced and has width below
four, so the smaller-cycle uniqueness premise alone does not force
balance either.

The complete check through length sixteen contains $2573$ primitive
positive-excess necklaces with positive $D$. Ten satisfy parity
separation; all have the required balanced word and gcd one. Eighteen
nonbalanced necklaces have width below four. A separate exact check
uses $p=\operatorname{bitlength}(3^k)$ for all $1261$ values with
$p\le2000$, ending at $(1999,1261)$; every mechanical word has its
predicted primitive conductor. These finite checks do not replace the
general balanced argument.

Finally, with $m\ge Xs$ and $\eta=\log_2(1+1/(3X))$, an arc obeys

$$\log_2(n_j/n_i)=k_\ell\log_2 3-\ell+C_{\rm arc},
  \qquad 0\le C_{\rm arc}\le k_\ell\eta.$$

For the cycle $\Delta=p-k\log_2 3=C_{\rm total}>0$.
If $R=\log_2(M/m)$, then an arc in one presentation satisfies

$$|k_\ell-\ell k/p|\le(R+\Delta)/\log_2 3.$$

Indeed the correction difference between the arc and its fraction of
the whole lies between $-\Delta$ and $\Delta$. A fixed floor $X$
allows $\Delta\le k\eta$ to grow with $k$, so this is not a proof
of exact balance. The open input is arithmetic that uses the actual
interleaving and unit integrality; the separated class does not cover it.

All finite claims above are reconstructed by the [common evidence](evidence/main.py)
from embedded words and offsets, with exact integer comparisons.
