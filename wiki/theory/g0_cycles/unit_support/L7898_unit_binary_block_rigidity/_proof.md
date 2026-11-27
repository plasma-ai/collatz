---
name: theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity/_proof
desc: |
  Repeated-block defects force exact equality, with binary alternation and adjacent seed-cut consequences.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity/_proof

***

Use the notation of the statement. By
[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897's convex interval bound]],
every boundary $n$ satisfies $|Dn-qC_u|\le |q|R$ for every block $u$.
If two consecutive copies of $u$ take $n$ to $n''$, then

\[
 X^2(Dn''-qC_u)=Y^2(Dn-qC_u).
\]

Since $X,Y$ are coprime, $X^2\mid Dn-qC_u$ and
$Y^2\mid Dn''-qC_u$. The strict spread condition forces the defect
attached to the larger square to vanish, hence both vanish. The boundary
is the fixed point of $u$. Its next $L$ ordinary exponents are determined
by the integer map, so every block in the periodic list is $u$.

L7897 also gives $0<C_u<XY\le M^2$. Thus $R<M^2$, which proves the
unit-offset case for either sign. A nonconstant cyclic binary list with
no repeated consecutive symbol must alternate. The affine map of $uv$
has a unique fixed point, so longer alternating lists merely repeat its
two-boundary cycle.

## The two conductor factors

The numerator of $uv$ is $YC_u+XC_v$ and its conductor is
$X^2-Y^2$. The odd factors $X-Y$ and $X+Y$ are coprime. Modulo them,
the numerator is respectively $X(C_u+C_v)$ and $X(C_v-C_u)$; $X$ is
invertible modulo both. This proves the two full divisibilities, including
all prime powers. When they hold, the quotient is odd, and the literal
ordinary equations follow from L7897's endpoint argument. Positivity is
part of the equal-budget hypotheses.

## Adjacent single-seed cuts

For a source word $(a_0,\ldots,a_{k-1})$ of sum $A$, moving one inserted
$2$ across $a_i$ changes its numerator by

\[
 2^{E_i}3^{k-i-1}(2^{a_i}-4),\qquad E_i=\sum_{j<i}a_j.
\]

This follows by comparing the middle words $(2,a_i)$ and $(a_i,2)$,
whose numerators are $7$ and $3+2^{a_i}$, and multiplying by the common
prefix and suffix factors. The resulting blocks have
$X'=2^{A+2}$ and $Y'=3^{k+1}$.

An alternating unit normalization would require $X'+Y'$ to divide this
difference. That modulus is coprime to $6$, hence it must divide
$2^{a_i}-4$. The modulus is larger than the absolute value of this
number. If $a_i\ne2$ this is impossible; if $a_i=2$ the two words
coincide. This does not eliminate an integral single-block normalization.

## Boundary of the theorem

At offset $59$, the blocks $(1,2,2)$ and $(2,2,1)$ alternate on
boundaries $361,347$; their spread satisfies $59\cdot14<32^2$.
The same blocks in the pattern $u,u,v$ are ordinary at offset $13085$
on boundaries $74527,72287,70397$, where the bound fails.

Three blocks with numerators $1357,1519,1549$, common $(L,E)=(6,10)$
and the same exponent multiset give a three-boundary cycle at offset
$2617$, although $2617\cdot192<1024^2$. The precise words and all
ordinary equations are retained in the evidence. This refutes an extension
from binary to arbitrary alphabets, not the repeated-block assertion.

**Verification record.** Author proof and exact control tests only. No
external theorem or S-unit completeness premise is consumed.
