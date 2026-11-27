---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/fixtures
desc: "Complete mixed binary constraints, retained root carries and exact finite distinctions between value, image and coefficient lift."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/fixtures

All data below come from the complete integer contact kernel, followed by
odd saturation with a checked odd-denominator integral lift. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|replay reconstructs every row and coefficient]];
the retained expectations do not replace its calculations.

## Mixed binary conditions on the original head

Write $\eta_r=J^{[r]}(C)/2^{e_r}$. Membership requires each $\eta_r$ to
be integral and all the following congruences. They are the full normalized
jet-lattice conditions, rather than just marginal jet orders.

For $C=11417944065$, order five, caps $(2,1,1,1,1)$:

$$
(e_0,e_1,e_2,e_3,e_4)=(26,1,0,0,0),\qquad\kappa=38,
$$

$$
3845121\eta_0+\eta_1\equiv0\pmod {2^{24}},\qquad
50344925185\eta_0-5119\eta_1+2^{24}\eta_2\equiv0\pmod {2^{38}}.
$$

Equivalently set $k=(3845121\eta_0+\eta_1)/2^{24}$ and impose
$\eta_2-5119k+4174\eta_0\equiv0\pmod {2^{14}}$.
At order eight and caps $(3,2,2,2,2)$:

$$
e=(50,26,0,0,0),\quad\kappa=34,\qquad
\eta_1+3073\eta_0\equiv0\pmod {2^{13}},\quad
\eta_2-350209\eta_0\equiv0\pmod {2^{21}}.
$$

At caps $(3,3,3,3,3)$, $e=(49,18,0,0,0)$ and $\kappa=0$:
there are no further couplings. For the quinary source $C=282625$,
caps five, order fourteen:

$$
e=(42,12,0,0,0),\quad\kappa=2,\qquad
\eta_1+\eta_2-\eta_0\equiv0\pmod4.
$$

For the degree-six growing module at $C=63$, order 62,
$e=(86,0,0,0,1,2,1)$, $\kappa=0$; order 63 changes only $e_0$ to 87.
At order 64 its rank drops, so the complete membership test also requires
the rational hyperplane retained by L12231. Separate exponents cannot
replace that hyperplane.

## Value sections and their costs

The degree-six modules at orders 62 and 63 have elementary root exponents
$(0,0,0,1,2,2)$. Their root lattices have two carry phases. The carried
original polynomials, in increasing degree, are

```text
N=62: [4,56,49,75,246,4,1237474705058972]
N=63: [8,49,36,25,116,140,2474949410117942]
```

Both have gcd one and norm equal to their values $2^{86}$ and $2^{87}$.
The displayed order-62 coefficient lift has evaluation-column absolute
sum of 1047 bits, whereas the original norm has 87 bits. This is one
explicit expensive lift, **not** a lower bound on all coefficient lifts.
At order 63 its odd lift denominator has 451 bits; the full original gcd
removes precisely that odd factor.

For the retained order-eight full-width image, the elementary root
exponents are all 18, and the carry threshold does not hold. Here only
the constant attains a nonnegative exact-value boundary. Indeed
$2^{49}<C^2$ forces such a polynomial to be affine, and
[[theory/g1_tower/L12228_third_reset_price/_index|L12228 supplies the complete affine intersection]]
$2^{18}t(X-680525825)+2^{49}u$.
Its value condition is $5t+u=1$, and nonnegative coefficients force
$t=0$. This special fact does not extend to seed seven or the growing module.

The order-eight narrow and widened-head images instead have value ideal
$2^{50}\mathbb Z$ and minimum $2^{50}1021^2$. Thus a Bezout section of
exact value $2^{50}$ exists, but its sign ratio is at least $1021^2$.
Eliminating the odd factor from the value does not eliminate its price.

## Residual quotients

At the retained transition from order five to eight, the zero-polynomial
residual lattices have Smith invariants
$3\,2^{82}$ with free obstruction rank two for the narrow caps;
$(2^{21},2^{61},2^{66})$ for the widened head; and
$(2^{21},2^{41},2^{44})$ for full width. The respective actual-value
quotient orders are $2^{24},2^{24},2^{23}$. These are different objects.
For seed seven, caps five, orders 12 to 14 give zero-image residual
invariants $(1,4)$ and value quotient order four. The signed source has
an infinite-order value obstruction and a completely captured new image.
The quinary source has zero-image invariants $(2^{27},2^{32})$ and
value quotient order $2^{15}$.

None of these controls is asserted to be a divergent H1 source. They
separate exact membership, primitive conductor and original norm before
the unresolved cofinal estimate is attempted.
