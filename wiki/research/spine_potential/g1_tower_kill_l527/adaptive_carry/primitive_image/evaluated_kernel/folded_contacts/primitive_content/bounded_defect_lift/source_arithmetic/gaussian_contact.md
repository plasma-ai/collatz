---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/gaussian_contact
desc: Contact in the Gaussian-base variable preserves one original source, but the tested nonlinear primitive polynomials have negative paid gain.
tags: []
sources: []
created: 2026-10-28T21:50:19Z
updated: 2026-10-28T21:50:19Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/gaussian_contact

Use the exact Thue--Morse coefficients of
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969's complete source formula]].
With its rational parameters $r,c_u,z_u$ held fixed, form

$$
G(Q)=\sum_{n\ge0}r^{E_n}(c_0z_0^n+c_1z_1^n)Q^{\binom n2},
\qquad Y(Q)=G(Q)-G(0).
$$

The constant term includes both $n=0$ and $n=1$.
This contact variable differs from the ordinary generating-function
variable: the nonzero coefficients occupy triangular exponents.
It still uses only the one complete source. No recursive component
is treated as a second integer bank.

For degrees at most $e$ in $Y$ and $m$ in $Q$, impose successive
coefficient cancellations on the monomials $Q^jY^i$. In every case
below the last nonzero kernel is one-dimensional; the next
coefficient leaves a zero kernel. Specialize $Q=q=2^{10}/3^8$ and
substitute

$$
Y=-(27X+35)/C-G(0),\qquad C=16(2/3)^7.
$$

Clear the least denominator of all original coefficients and
divide their full gcd. Write $P(X)$ for that primitive polynomial
and $H=v_2(P(\xi))$, with $\xi$ the complete source after prefix
$1110$. All ten polynomials have degree $e$ and no root modulo
three, hence no integer root.

| $e$ | $m$ | Formal contact order | $H$ | $\log_2\|P\|_1$, approximately |
|---:|---:|---:|---:|---:|
| 1 | 2 | 5 | 215 | 201.202 |
| 1 | 4 | 9 | 295 | 282.365 |
| 1 | 8 | 17 | 413 | 791.120 |
| 1 | 12 | 25 | 569 | 1181.395 |
| 2 | 2 | 8 | 384 | 597.227 |
| 2 | 4 | 14 | 510 | 1064.609 |
| 2 | 8 | 26 | 707 | 2112.863 |
| 3 | 2 | 11 | 491 | 1116.633 |
| 3 | 4 | 19 | 690 | 2068.716 |
| 3 | 6 | 27 | 842 | 3179.182 |

Every nonlinear row has $\|P\|_1>2^H$, checked as an integer
comparison. Thus this change of contact variable supplies valid
finite nonvanishing guards, but does not give positive paid gain
in the tested nonlinear instances. The table is not an upper
bound for other degrees, kernel dimensions or directions.

The [[theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/_index|shared evidence driver]]
reconstructs the entire kernel and original polynomial, checks
the exact first residual, denominator, content and mod-three
guard, and evaluates at two independent ordinary-word source
precisions. Its diagnostics retain all coefficients. The finite
test is separate from the clean-window irrationality theorem.
An improvement would need more primitive content or a different
choice of directions together with a cofinal nonzero-value
estimate; changing the variable alone supplies neither.
