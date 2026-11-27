---
name: theory/g1_tower/L12235_coefficient_fiber_cap_recursion/_proof
desc: "Complete author proof and exact scope of L12235."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12235_coefficient_fiber_cap_recursion/_proof

***

## Exact cap descent

Use the definitions of
[[theory/g1_tower/L12234_complete_block_contact_transition/_index|the complete capped contact module]].
For each $Q_j\in\mathbb Z[z]$, the condition $Q_j(2/p)=0$ is equivalent
to divisibility by the primitive polynomial $pz-2$ in $\mathbb Z[z]$.
This follows from division over $\mathbb Q[z]$ and Gauss's lemma; its
leading and constant coefficients are coprime because $p$ is odd.
The quotient has degree at most $b_j-1$.

Multiplication by $pz-2$ preserves the vanishing order of an integral
formal series, since its constant term $-2$ is nonzero and the coefficient
ring has characteristic zero. Therefore

$$
Z_N(b):=\ker(E_b|K_N(b))=(pz-2)K_N(b-1).
$$

This is equality of full integral lattices. It does not replace the
actual-value kernel $\ker(\operatorname{ev}_C E_b)$ by the smaller
zero-polynomial kernel.

## The complete image quotient

Let $r$ extract the coefficients on $[n_0,n_1)$ and put
$R=r(K_{n_0}(b))$, $R^-=r(K_{n_0}(b-1))$.
Let $L$ be the lower shift on $\mathbb Z^{n_1-n_0}$, with zero inserted
at the first coordinate, and $T=pL-2I$. The vanished old head implies
$r((pz-2)A)=Tr(A)$. The residual quotient identity in
[[theory/g1_tower/L12229_complete_residual_image/_index|L12229, complete image membership]]
then yields

$$
I_{n_0}(b)/I_{n_1}(b)\simeq R/TR^-.
$$

Since $T$ is invertible over $\mathbb Q$, the rank loss is
$\operatorname{rank}R-\operatorname{rank}R^-$.
If both ranks equal $r$, the inclusion $R^-\subset R$ gives the same
rational span $V$, and $TR^-\subset R$ implies $T(V)=V$.
The restriction of the nilpotent lower shift to $V$ is nilpotent, so
$|\det(T|_V)|=2^r$. Comparing covolumes gives

$$
[I_{n_0}:I_{n_1}]=[R:TR^-]=2^r[R:R^-].
$$

The last index can have an odd factor. The actual start $x=3$ has
$F=7z^2+O(z^3)$. With $p=3$, degree one, caps $(2,2)$ and
$[n_0,n_1)=[1,3)$, direct complete kernels give

$$
I_1=\langle2,X\rangle,\qquad
I_3=\langle-28-9X,2X\rangle.
$$

Their index is $28$, with cap factor seven. At the same $C=4$, their
value ideals are $2\mathbb Z$ and $8\mathbb Z$. Thus even the value
quotient does not contain all the raw image information. Odd saturation
removes odd primary factors only; this example is stated for the raw
integral image. It refutes an unrestricted pure-binary cap-ratio claim,
not a claim restricted to an unproved H1 class.

## Correct metric direction

Fix a nonzero integer $C$. Give a coefficient in position $(j,h)$ weight
$2^h p^{D-h}|C|^j$, with the **same** $D$ for the upper and lower bands.
If $\beta_h$ are the weighted lower coordinates, multiplication by
$pz-2$ sends them to

$$
2(-\beta_0,\beta_0-\beta_1,\ldots,
                    \beta_{m-2}-\beta_{m-1},\beta_{m-1}).
$$

Its $\ell^1$ norm is at most $4\|\beta\|_1$.
The variation of the zero-padded path is at least
$2\max_h|\beta_h|\ge2\|\beta\|_1/m$, giving the lower bound
$4\|\beta\|_1/m$. The Euclidean singular values are
$4\sin(a\pi/(2(m+1)))$, $1\le a\le m$, by the tridiagonal Gram matrix.
The lower module's natural clearing uses $D-1$ and hence weights smaller
by $p$; this factor must not disappear in a metric comparison.

An inverse-difference estimate is not a forward covering-radius bound.
For $p=3$, cap one, degree zero and no contact rows, the fiber
$3a+2b=1$ has minimum weighted norm

$$
\min_{t\in\mathbb Z}(|3+6t|+|-2-6t|)=5.
$$

Its perpendicular weighted point is $(1/2,1/2)$ and the common-clearing
lower lattice is $3\mathbb Z$, with radius $3/2$.
The proposed forward bound $1+3/2$ is false. A valid repair must price
the actual projected point using the forward difference map. No H1 bound
on that point follows from cap descent.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.
