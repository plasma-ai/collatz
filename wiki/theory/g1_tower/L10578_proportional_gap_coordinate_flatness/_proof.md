---
name: theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_proof
desc: "A fixed integral field multiplier turns mixed scalar descent into coordinate equations and preserves the cofinal flat-output supplier in both directions."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_proof

***

## Projection as a coordinate

Use the direct field sources and five descent equations of
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]].
In $K=\mathbb Q(t)$, $t^{20}=2$, set

```text
c=2+t^17+2t^12+2t^9+2t^5+2t^4,
Delta=Norm(c)=29366288384=2^17*224047.
```

For $y=\sum_{e=0}^{19}y_et^e$, multiplication across exponent $20$
contributes a factor two. Consequently

```text
pi(y)=[cy]_0/2=Trace(cy)/40.
```

The trace formula follows because $\operatorname{Tr}(t^e)=0$ for
$1\le e\le19$ and $\operatorname{Tr}(1)=20$. The resultant
of $t^{20}-2$ and $c$ is $\Delta$. The polynomial
$b=\Delta/c\in\mathbb Z[t]$ modulo $t^{20}-2$ exists by the
integral multiplication-matrix adjugate. The evidence recomputes the
resultant and exact identity $cb=\Delta$.

Let $A=\sum U_\delta P_\delta$ and put $V_\delta=cU_\delta$,
$B=cA=\sum V_\delta P_\delta$. For $e>0$,
$[t^eB]_0/2=B_{20-e}$. Therefore the original equations
$\pi(t^eA)=w_e\pi(A)$ become precisely

```text
2B17=B0, B12=B9=B5=B4=B0, Fgood=B0/2.
```

They are coefficient identities in $\mathbb Q[u]$. At $u=0$,
$P_\delta(0)=1$ makes every $B_e(0)$ integral, and the first
identity makes $F_{\rm good}(0)$ integral.

## Equivalence at the full supplier price

[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|L10576 defines the sufficient FLAT supplier]]:
integer direct inputs, degree $d=o(h^2)$, total coefficient norm
$H$ with $\log_2H=o(h^2)$, and scalar output
$C+u^gT$, where $C\ne0$ is integral and $g\ge\epsilon h^2$.
The coordinate version imposes the displayed equations and the same
conditions on $F_{\rm good}$.

Original inputs give coordinate inputs by $V=cU$. Multiplication in
the power basis satisfies $|xy|_1\le2|x|_1|y|_1$; thus
$H(V)\le22H(U)$. The degree, gap and scalar output are unchanged.
Conversely, coordinate inputs give original integer inputs by $U=bV$.
Then $c\sum U_\delta P_\delta=\Delta B$, so all original
identities hold and $F_0=\Delta F_{\rm good}$. Moreover
$H(U)\le2|b|_1H(V)$. All factors are independent of $h$.
Both constructions preserve nonzero integral constants, degree and gap.
They prove equivalence of these two formal suppliers, including the
subquadratic coefficient price.

This is an equivalence of formal FLAT, not of arbitrary evaluated
value-selection conditions. The original integer bank $M$ is unchanged.
The inverse construction returns actual integer direct inputs before
applying the full multiplier $2a^{E_{\max}}$ from the consumer.
The output factor $\Delta$ is fully paid; it does not rescale $M$.

## Full finite coordinate kernel

At $h=6,a=3,d=14$, L10576 supplies a full primitive integer source
basis of $65$ rows in $1200$ coefficient coordinates. Multiply every
field component by $c$. Its image spans the rational coordinate kernel.
For any integer vector $V$ in that kernel, $bV$ is an integer original
kernel vector and hence $\Delta V=c(bV)$ lies in this image.
Thus the image index can involve only $2$ and $224047$.

The checker saturates at those primes, with respective enlargement
indices $2^{56}$ and $224047^{60}$, each in one division stage.
For an integer row basis $B$, a modular dependence
$B_j=\sum_i\lambda_iB_i\pmod p$ gives an integral row
$(B_j-\sum_i\lambda_iB_i)/p$. Retaining independent pivot rows
and these quotients enlarges the lattice by $p^{n-r}$, where $r$
is the modular rank. Iteration to full rank gives the $p$-saturation.
This process and the restriction on possible primes certify the full
integer coordinate kernel, not a search sublattice.

All five coordinate identities are then checked for every row. At
$u=2$ the polynomial row ranks modulo $2,3,224047,1000000007$ are
respectively $60,54,65,65$. In particular the $65$ rows are linearly
independent over $\mathbb F_{224047}(u)$. Every finite family of
distinct polynomial shifts is consequently linearly independent over
$\mathbb F_{224047}$ in coefficient coordinates. Its integer row
lattice has no $224047$-torsion in its saturation.

This removes the projection-prime defect for all shifts of this fixed
order's basis. It asserts no uniform result in $h$, no analogous
removal at $2$ or $3$, and no height estimate. Those are separate
obligations in the retained research sketch.

## Controls and standing

The chart is independent of $a$ and $\eta$. The evidence checks
all $80$ source columns at $h=6$ for both $a=3$ and $a=5$.
Changing $\eta$ reverses the bank numerator; it does not change the
five denominator-source equations. The $5x+1$ dyadic surplus remains
negative and its correct cyclic bank chart remains intact. Bounded-depth
cycles do not realize the increasing-depth tape. This is an
author-recorded reduction and finite test, not an unconditional
fixed-tape exclusion or an independently reviewed result.
