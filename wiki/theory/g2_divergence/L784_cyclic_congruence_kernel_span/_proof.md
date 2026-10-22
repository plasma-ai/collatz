---
name: theory/g2_divergence/L784_cyclic_congruence_kernel_span/_proof
desc: |
  Proof of L784 by the index of the pivot image, a cyclic quotient
  character, integral lifting of two-variable congruences, and Cramer's
  rule. The free-coordinate projections prove the entire rational span.
tags: []
sources: []
created: 2026-10-20T20:15:55Z
updated: 2026-10-20T20:15:55Z
---

# theory/g2_divergence/L784_cyclic_congruence_kernel_span/_proof

***

Write d=|delta|. The homomorphism

```text
phi: Z^r -> Z/dZ,  phi(z)=vz modulo d
```

vanishes on B Z^r because vB=delta e_l^t. It is surjective:
phi(b_0) is a unit modulo d, so its multiples exhaust the
cyclic target. The quotient Z^r/B Z^r has order hd, by the
integer determinant index formula. Therefore the kernel of
the induced surjection to Z/dZ has order h. Every element
of this finite kernel is annihilated by h. This includes
d=1, when the entire quotient is its kernel. In particular,

```text
vz=0 modulo d  implies  hz belongs to B Z^r.            (1)
```

There is also a direct determinantal content certificate.
Replacing pivot column l by b_0 gives the minor
Delta(B^(-1)b_0)_l=h(vb_0), since v=delta e_l^t B^(-1).
The gcd of this minor and Delta is h. The gcd g of all
maximal minors of A therefore divides h. Since D>=|Delta|,
one has D/g>=|Delta|/h=d. When h=1 the columns generate
Z^r; the general argument does not assert that stronger
conclusion.

For a stipulated pair (x,y) and column j, its congruence
gives

```text
v(xb_0+yA_j)=(vb_0)(x+t_j y)=0 modulo d.
```

By (1), h(xb_0+yA_j)=Bz for an integer z. The pivot
coefficients -h B^(-1)(xb_0+yA_j)=-z are therefore
integers, and multiplication by A gives zero exactly.

Projection of ker_Q A onto its n-r free coordinates is
an isomorphism: the pivot coefficients are uniquely
-B^(-1) times the free-column combination. The two
independent pairs for j, multiplied by h, project onto a basis of the
coordinate plane spanned by e_(j_0),e_j. As j ranges
over the other free columns, these planes span every
free coordinate. The constructed integral vectors
therefore span all of ker_Q A.

By Cramer's rule, each coordinate of B^(-1)A_j is an
r-column minor divided by Delta, so its absolute
value is at most D/(hd). The same bound holds for b_0.
Every pivot coefficient in the lift is thus at most
h(|x|+|y|)D/(hd)<=S D/d, while its free coefficients
are at most hT. This proves the height estimate.

The same argument has a useful general form. Let J be all
free columns and let X be any finite integer family in

```text
K={x in Z^J: sum_(j in J) (vA_j)x_j=0 modulo d}.
```

For x in X, put hx in the free coordinates and
-h B^(-1) sum_j x_j A_j in the pivot coordinates.
Equation (1) proves integrality. If X spans Q^J, these
lifts span the whole rational kernel. With
T=max_(x in X)||x||_infinity and
S=max_(x in X)||x||_1, the same Cramer argument gives
max(hT,S D/d). This is an exact transfer of a full
spanning bound; it asserts no such bound from the
index d of K alone.

For the sign specialization let U be the rational row
operation that retains the first row and replaces each
other row by half its difference from the first. Then
A=UM is integral, U is invertible over Q, and
det U=2^(-(r-1)). Thus the kernels agree, every maximal
minor is divided by 2^(r-1), and

```text
d=|det M_I|/(2^(r-1)h),
D_A=D_M/2^(r-1)<=r^(r/2)/2^(r-1).
```

The last inequality is Hadamard's bound for sign minors.
Substitution proves the asserted specialization.

For checking a sign application directly, an integer row w
with even coordinate sum and

```text
w M_I=2delta e_l^t
```

corresponds to
v=(sum_i w_i/2,w_1,...,w_(r-1)) in the normalized
coordinates. For every sign column m_j,
vA_j=w m_j/2 is integral. Here delta must be
det(M_I)/(2^(r-1)h), with that h retained in the lift.
A unit value at one free
column supplies exactly the theorem's hypothesis.
This is an equality of integral quotient maps, not
an approximation or an unbounded denominator-clearing step.
