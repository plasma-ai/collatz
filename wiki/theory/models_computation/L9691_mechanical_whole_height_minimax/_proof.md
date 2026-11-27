---
name: theory/models_computation/L9691_mechanical_whole_height_minimax/_proof
title: "Proof of L9691"
desc: "A minimum-prefix rotation, strict numerator comparison, and repetition give the all-type minimax theorem."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of L9691

For a positive exponent word $w=(a_0,\ldots,a_{n-1})$, let
$A_j=\sum_{i<j}a_i$ and

$$
N_w=\sum_{j=0}^{n-1}3^{n-1-j}2^{A_j},\qquad D=2^E-3^n.
$$

Composing the branches gives $F_w(x)=(3^nx+N_w)/2^E$.
If $D>0$, every rotated numerator gives a positive cycle label.
Each numerator and D are odd, so the branch exponents are also the
exact native valuations on these rationals of odd denominator.

Extend $A_j$ periodically by $A_{j+n}=A_j+E$. Choose i minimizing
$nA_i-iE$ over $0\leq i<n$. The rotation beginning at i has prefixes
$A'_j=A_{i+j}-A_i$ satisfying

$$
nA'_j-jE\geq0,\qquad A'_j\geq\lceil jE/n\rceil.
$$

The upper mechanical word b has exactly the latter prefixes.
Every coefficient of $2^{A'_j}$ in the numerator is positive, hence
$N_{w^{(i)}}\geq N_b$. Therefore the largest cycle label of w is at
least $N_b/D$.

Conversely, the prefixes of any rotation of b are

$$
\lceil(i+j)E/n\rceil-\lceil iE/n\rceil
\leq\lceil jE/n\rceil.
$$

Thus all its labels are at most $N_b/D$, and its initial label equals
this value. Since $3x+1$ is increasing, its whole maximum is
$(3N_b+D)/D$.

If an arbitrary w has this same maximum, its selected minimum-prefix
rotation must satisfy $N_{w^{(i)}}=N_b$. The coordinatewise inequalities
and positivity of all summands force $A'_j=\lceil jE/n\rceil$ for
$0\leq j<n$. The final letter is fixed by the total E. Thus w is a
rotation of b. This proves both the bound and its equality case.

For every $p\geq1$, the mechanical word of type $(pn,pE)$ is exactly
$b^p$. Iteration of a contractive affine map has the same fixed point;
the corresponding rational cycle just repeats its labels. Its maximum,
and therefore the minimum at the multiplied type, is unchanged.

## Threshold consequence and its scope

The minima of the labels in mechanical cycles are unbounded as their
types approach the critical slope from above. Indeed, every positive
word of type $(n,E)$ has

$$
N_w\geq\sum_{j<n}3^{n-1-j}2^j=3^n-2^n.
$$

Take upper continued-fraction approximations $E/n$ to the irrational
$\log_2 3$, so $n\to\infty$ and $0<E-n\log_2 3<1/n$.
Then

$$
\min_i x_i\geq
\frac{1-(2/3)^n}{2^{E-n\log_2 3}-1}\longrightarrow\infty.
$$

Consequently a proposed real height certificate, valid on every word
once all its labels exceed a fixed constant, cannot cover all types
while strictly lowering height and preserving or multiplying the type.
It would have to lower the mechanical minimum. The required failure
set contains these mechanical words; it need not consist only of them.
An integer-dependent selector can exclude these rational inputs and is
not refuted by this argument.
