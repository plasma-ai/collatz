---
name: theory/models_computation/L7956_native_gap_duality/_proof
desc: |
  Proof of L7956, with its hypotheses, controls and exact limitations.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:26:47Z
---

# theory/models_computation/L7956_native_gap_duality/_proof

***

## Exact two-input dynamics

Both native maps are strictly increasing on their domains. At $A_c$
two inputs have the same required residue modulo three. Their difference
is divisible by three and changes to $2d/3$.

At $B_c$, native inputs have residues one or two. When $d\equiv0$
the residues coincide and the new difference is $4d/3$. When
$d\equiv1$ the lower residue must be one and the upper two, giving
$(4d-1)/3$. When $d\equiv2$ the residues are two and one, giving
$(4d+1)/3$. Subtracting either the two floor formulas or the two
ceiling formulas gives these same cases. They are exactly
$\lfloor(4d+1)/3\rfloor$.

For $a=5$ the analogous length-three map has native pairs
$(2,3)\mapsto(3,4)$ and $(3,4)\mapsto(4,6)$. Their input gaps
are both one and their output gaps are one and two. Thus this particular
single-variable difference reduction does not transfer to five.
The minus-three map shares it, with its cycles preserved.

## Sufficiency and the number of translated pairs

Necessity follows from the difference calculation. For sufficiency,
reveal the original lower input one ternary digit at a time. At an
$A$ step exactly one incoming lower residue is allowed. At a $B$
step there are two if the current gap is divisible by three, and
exactly one otherwise. The previous affine numerator is a power of
two, a unit modulo three. Varying the next unrevealed ternary digit
therefore permutes all three incoming residues. Every allowed choice
lifts, and different choices give different classes.

If all gap guards pass, the number of original lower-input classes
modulo $3^q$ is consequently $2^{b_0}$. If a guard fails there are
none. Lifting a permitted class by sufficiently large multiples of
$3^q$ gives arbitrarily large positive pairs. These are native pairs,
not two independently selected small endpoints. The same count at
$d=0$ gives the native single-input classes.

The two initial odd inverse steps send the original endpoint $y$ to
$z=(4y-5c)/9$. The allowed original endpoints occupy one residue
modulo nine; the induced block entrances occupy one residue modulo
four. For an endpoint shift $h$, a pair is impossible unless $9\mid h$.
If it is divisible by nine, the entrance gap is $4h/9$.

To check the cyclic count, lift the lower endpoint to an integer
representative and use its upper partner $y+h$, even when this crosses
a modulus boundary. Native membership is periodic. The mapping from
endpoint classes in the fixed residue modulo nine to entrance classes
modulo $3^q$ is bijective: multiplication by four is a unit modulo
$3^q$. The extra fixed residue modulo four introduces no loss, by
coprimality. The translated-pair count therefore gives the claimed
cyclic correlation. At $h=0$ it recovers $|S_u|=2^{\#B}$.

## Conditional logarithmic depth

Assume the stated uniform gap-survival bound with constant $C$. Take
one literal path in the family of
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]]
at multiplier three, endpoint $y$, and $q$ blocks. Put
$k=\lfloor C\log_2 y\rfloor+1$.

A critical mechanical driver has at most $k+1$ distinct length-$k$
factors: the phase interval is partitioned by its $k$ discontinuities.
If $q>2k$, its $q-k+1$ length-$k$ windows include two with the same
driver. Their entering values are two distinct actual integers on this
one literal path, both strictly below $y$. Their positive difference
$d$ satisfies $d+1\le y$ and survives that common driver for $k$
blocks. The assumed bound gives $k\le C\log_2(d+1)\le C\log_2 y$,
a contradiction. Thus $q\le2k$, and the full path length satisfies

$$
m=2+\lfloor q\log_2 3\rfloor
\le2+2\log_2 3\,(C\log_2 y+1).
$$

Uniformity in every starting phase is essential because the repeated
windows need not start at the original phase. The conclusion is
conditional: the survival hypothesis is open. There is no reduction
here of arbitrary wide paths to mechanical factors, or a FAST theorem.
