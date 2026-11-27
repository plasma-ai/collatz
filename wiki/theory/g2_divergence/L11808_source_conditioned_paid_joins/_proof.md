---
name: theory/g2_divergence/L11808_source_conditioned_paid_joins/_proof
title: Proof of the source-conditioned joining classes
desc: Full affine identities, nested odd divisibility, positivity and original price prove each
  supplied literal join.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: '2026-10-29T07:10:42Z'
---

# Proof of the source-conditioned joining classes

***


For a binary word $w$ of length $L$ and odd count $A$, put
$$
c(w)=\sum_{i:w_i=1}2^i3^{\#\{k>i:w_k=1\}}.
$$
Its formal affine iterate is $(3^A m+c(w))/2^L$. If an integer endpoint $x$
and integer $m$ satisfy $3^A m+c(w)=2^Lx$, then $m$ has literal word $w$.
Indeed reduction modulo two forces its first parity bit; taking that actual
step and cancelling the first affine factor gives the same assertion for the
remaining word. Induction also proves every intermediate value is integral.
For positive endpoints, every integral inverse step in this map is positive.

For an actual source word $u$, eliminate its endpoint from
$2^t x=3^O n+c(u)$. The three resulting formulas are those in the statement.
The source binary congruence is exactly its literal word cylinder, and the
stated ternary congruence is exactly the final odd-divisibility condition.
Hence the preceding induction supplies the entire output word. The evidence
also replays each intermediate integer for the displayed ordinary witness.

In case (i), $c(u)=989$, $t=8$ and $O=6$. The pivot $y=16n+17$ has
word $101010011100$, six odd steps and carry 3431, since
$$
729y+3431=4096x_8.
$$
Seven initial odd inverses give
$$
m=\frac{2^7(y+1)}{3^7}-1=\frac{2048n+117}{2187}.
$$
Their complete condition is $n\equiv819\pmod{2187}$. Positivity is immediate,
and strict payment is $117<139n$, true for every positive $n$.

In case (ii), the initial word $111010$ has carry 73 and four odd steps.
Thus $81m+73=64n$ proves the earlier join $T^6(m)=n$. Its condition is
$n\equiv10\pmod{81}$. Appending the source word gives the stated time-7
join. The least positive combined source lift is 91; positivity follows
there and hence on every lift, while $64/81<1$ and the offset is negative.

In case (iii), $x_7=(243n+287)/128$ and the whole-cylinder pivot
$y=2n+1$ has word $11100110$, giving $T^8(y)=x_7$. The complete mixed
output has 28 odd steps and 43 clocks, so its original slope is
$2^{36}/3^{23}<1$. Eliminating the endpoint gives the displayed numerator
and denominator $3^{23}=94143178827$.

The nested source residues for the extra odd steps are zero through $j=7$,
then 4374 modulo $3^8$, 10935 modulo $3^9$, 10935 modulo $3^{10}$,
69984 modulo $3^{11}$, and 247131 modulo $3^j$ for $12\le j\le23$.
These are restrictions on one unchanged original. The final congruence
implies them all; the evidence checks each separately. The least positive
combined source lift is 247131. The numerator is positive there and
increases with $n$. Its negative offset and slope below one give $m<n$
on every positive lift.

All three literal replays and their full affine coefficients are checked from
`evidence/assets/joins.json`. An actual join transfers the entire future,
including divergence and H2 when present; the finite construction supplies
neither property for the displayed examples. Selecting a favorable source
class is distinct from proving that an unknown minimum lies in one.
