---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/two_direction_image
desc: One lost formal contact gives two original-source directions; exact integer saturation yields a guarded finite quadratic, without a cofinal guard.
tags: []
sources: []
created: 2026-10-28T21:03:33Z
updated: 2026-10-28T21:03:33Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/two_direction_image

Take the exact complete Thue--Morse source of L3969 and
$T(Z)=\Phi(Z)-f_0$. The nine monomials $Z^jT^i$, $0\le i,j\le2$,
give a rank-eight contact matrix if the first eight coefficients
are cancelled, leaving one direction. Cancelling the first seven
gives rank seven and two directions. The eighth cancellation is
not automatically satisfied. Both specialize at $Z=1$ and are
pulled through $T(1)=-(27X+35)/C-f_0$ before any height is measured.
Their original polynomial image has rank two in the three quadratic
coefficient coordinates.

## Saturation is an arithmetic step

Computing a rational nullspace twice can recover this plane without
recovering all of its integer points. In the exact instance its
returned lattice has index a 1676-bit integer in the saturated plane.
LLL cannot change that index. A lattice claim based on that operation
alone is false.

For a primitive normal $(a,b,c)$, put $g=\gcd(a,b)$ and choose
$au+bv=g$. If $g>0$, a saturated basis is

$$
(b/g,-a/g,0),\qquad (-cu,-cv,g).
$$

Indeed $ax+by+cz=0$ and $\gcd(g,c)=1$ imply $g\mid z$.
Writing $z=gt$ leaves
$a(x+cut)+b(y+cvt)=0$, whose integer solutions are exactly the
span displayed. If $a=b=0$, primitivity gives $c=\pm1$ and the
first two coordinate vectors are a basis. The gcd of maximal minors
is one, also checked exactly in this instance.

## A complete finite image witness

On that saturated plane, impose evaluation divisible by $2^{1199}$
at the one original source, Gauss-reduce the resulting rank-two
lattice, and test coefficients from -3 through 3 in that basis.
Divide every resulting polynomial by its full coefficient gcd.
The retained quadratic has

$$
v_2(P(\xi))=1203,\qquad
\log_2\|P\|_1=772.6552861229112,
$$

so gain divided by degree is $215.1723569385444$. It has no root
modulo three and therefore no integer root. Its exact nonzero
valuation is checked at ordinary-word precisions 8192 and 8449.
The [[theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/_index|shared executable evidence]]
reconstructs the original contact kernel, normal, saturated basis,
full polynomial, norm and root obstruction; no scratch output is
needed. This witness is not asserted to be a globally shortest image.

The cofinal step remains open. For basis polynomials $U,V$, a
rational ratio $U(\xi)/V(\xi)$, when defined, gives an exact-zero
direction in the image. If that ratio is irrational, elementary
two-dimensional approximation supplies cofinal short nonzero
evaluations. This observation identifies the missing arithmetic
input; it does not prove irrationality of the ratio. Finite guarded
directions do not give a cofinal guard, and the original image norm
is not silently identified with the coefficient norm of its lifted
two-variable auxiliary.
