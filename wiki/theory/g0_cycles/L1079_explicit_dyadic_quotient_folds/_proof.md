---
name: theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_proof
desc: "Two explicit changing-height witnesses admit literal shorter cycles through dyadic quotients, with complete positive carry tables and twisted boundary closure. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_proof

***

The exact starting-value identities are

$$
2\cdot258589=121471+61\cdot6487,
$$

$$
8\cdot2666596434811=853870071403+473\cdot43295774645.
$$

The source and target values divide the first identity by 6487 and
the second by 43295774645. The retained finite certificate computes
every rotation directly from its word, checks the primitive periods,
and verifies each literal target equation.

There is a coefficientwise carry description, not only equality of
starting values. If $Z_i=(x_i+b_i)/2^{s_i}$, source exponent $e_i$
and target exponent $v_i$ obey

$$
b_{i+1}=\frac{3b_i+2^{s_i}-1}{2^{e_i}},\qquad
s_{i+1}=s_i+v_i-e_i.
$$

Starting at the stated cuts, the complete states including the endpoint are

```text
w_10:
(1,61),(0,46),(1,69),(0,26),(1,39),(1,59),
(3,89),(3,137),(3,209),(3,317),(4,479).

w_23:
(3,473),(3,713),(3,1073),(3,1613),(4,2423),(3,1821),
(4,2735),(3,2055),(3,1543),(3,1159),(4,871),(3,657),
(4,989),(6,1491),(7,567),(6,457),(6,717),(8,1107),
(6,447),(5,351),(4,271),(3,207),(2,157),(2,237).
```

All $s_i$ are nonnegative integers and all $b_i$ positive integers.
For $R=x_{\rm start}-2^hx_{{\rm start}+t}$, the final boundary is
$s_t=s_0-h$ and $2^hb_t=b_0+R$. The two $(h,R)$ pairs are
$(-3,-9/8)$ and $(1,1)$. Substitution of this same original
inverse-lift relation gives $Z_t=Z_0$. In the first example the
integral normalized difference is $U=-9$, not the raw $R=-9/8$.

The correction also has a closed formal sum-coordinate representation.
With $S_i=2^{\max(-h_i,0)}x_i+2^{\max(h_i,0)}x_{i+t}$,
$Q_i=1+2^{|h_i|}$ and normalized exponent $\alpha_i$, write
$Z_i=(2^{d_i}S_i-c_i)/81$. Its coefficients obey

$$
d_{i+1}=d_i+\alpha_i-v_i,\qquad
c_{i+1}=\frac{3c_i+2^{d_i}Q_i-81}{2^{v_i}}.
$$

At the same source cuts choose $(d_0,c_0)=(0,-902)$ and
$(0,-882)$ respectively, and rotate the displayed target words four
places backwards. The evidence checks both formal coefficient
equations and their half-period return. Following four target steps
gives $(S+967)/32$ and $(S+947)/16$ at the original source cut;
using the original differences $U=-9$ and $U=1$ yields the
stated single-coordinate quotients. All coefficients have denominators
supported at 2 and 3.

For an integral source the first quotient numerator is even. The
second source has three consecutive exponent-one steps at its cut,
so $x_5\equiv-1\pmod8$ and $473\equiv1\pmod8$.
Alternatively each quotient denominator is dyadic while its literal
target denominator divides the odd target conductor; their
intersection proves integrality. Every target rotation is odd by
its literal cycle numerator. A positive source gives each displayed
quotient strictly greater than one, excluding a nontrivial lift of
the fixed point. This conditional inference uses one fully integral
source, not merely the rational word identities.

These finite words repair the named reconstruction tests, not an
arbitrary-word supplier. Their fractional slopes and translations
are outside the bounded class
[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/_index|refuted
by L1067]]. No increasing coefficient search can replace the
missing uniform choice of target and carry boundary.
