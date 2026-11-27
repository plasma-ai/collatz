---
name: theory/g2_divergence/L4798_irreducible_paid_zero/_proof
desc: "Complete author proof of L4798, with its exact scope and integrality requirements."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# theory/g2_divergence/L4798_irreducible_paid_zero/_proof

[[theory/g2_divergence/L4798_irreducible_paid_zero/_index|L4798]]

***

Take the following coefficient lists in increasing powers of $X$:

```text
A = [157,-111,93,-59,-250,-276,-313,138,-221,-9,262,-93,199,-53,253,-163,-78]
B = [-287,208,55,177,226,345,229,-479,30,-161,-261,-136,-326,182,-102,381,-76]
C = [130,-97,-121,-105,67,-12,-58,131,34,170,54,-22,-3,-77,-38,-140,83]
```

The source is the single ordinary integer $y_0=1$. Its recurrence uniquely
specifies every digit, so the contact test uses no freely selected word.
Direct integer convolution gives zero in degrees $0,\ldots,47$ and a
nonzero coefficient in degree 48. The retained evidence recomputes these
49 digits from the ordinary recurrence and checks every coefficient.

The gcd of $A,B,C$ over $\mathbb Q[X]$ is one. The discriminant
$D=B^2-4AC$ has $D(1)=-8359$, so it cannot be a square in $\mathbb Q(X)$:
a rational square that is a polynomial is a polynomial square, whose
finite real values are nonnegative. Thus the quadratic is irreducible
over $\mathbb Q(X)$ and, by primitivity, over $\mathbb Q[X,Y]$.

All evaluated coefficients, before any content division, are

$$
3^{16}P(2/3,Y)=-87395457+17683541Y+15605120Y^2
=(Y+3)(15605120Y-29131819).
$$

At the original value $Y=-3$, the result is zero. The absolute evaluated
price is $280892160$, and the larger full coefficient price in the
statement is $1110131887869$; both are strictly below
$2^{48}=281474976710656$. No coefficient or source power has been omitted.

There is also an exact identity over $\mathbb Z[X,Y]$:

$$
P=(Y+3)U+(3X-2)V,\qquad
U=CY+(B-3C),\qquad V=(A-3B+9C)/(3X-2)\in\mathbb Z[X].
$$

The retained check performs the division over the integers and reconstructs
all coefficients. The coordinate l1 norms are $\|U\|_1=8213$ and
$\|V\|_1=9069$. This is a point-evaluation ideal decomposition, not a
factorization of $P$. In particular $Y+3$ is not a formal factor.
Dividing it away after specialization does not preserve any forced
$2^{48}$: the remaining value is $-75947179$, an odd integer.

The evidence retains this witness and a second one, and checks them
independently of the lattice search that found them. This refutes only
the proposed implication from formal irreducibility and price to nonzero
value. It does not refute the sparse ordinary-source exclusion or L528.
