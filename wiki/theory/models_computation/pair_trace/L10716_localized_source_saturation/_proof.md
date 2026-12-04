---
name: theory/models_computation/pair_trace/L10716_localized_source_saturation/_proof
desc: "Two sharp source forms generate the full congruence lattice over rationals with odd denominator."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/models_computation/pair_trace/L10716_localized_source_saturation/_proof

***

## Congruence lattice and signs

Put $D=2^H$ and $\Delta=A_1B_2-A_2B_1$. Both original forms have
$B_i\equiv-mA_i\pmod{D\mathbb Z_{(2)}}$. The inclusion of their
$\mathbb Z_{(2)}$ span in the displayed lattice is immediate. Conversely,
if $am+b\in D\mathbb Z_{(2)}$, Cramer's coefficients are

$$
\eta_1=\frac{aB_2-bA_2}{\Delta},\qquad
\eta_2=\frac{bA_1-aB_1}{\Delta}.
$$

Both numerators lie in $D\mathbb Z_{(2)}$, while $\Delta/D$ is an odd
unit. Thus $\eta_i\in\mathbb Z_{(2)}$ and the span is exactly the claimed
lattice. Assume the centers $J_1<J_2$. Rewriting the numerators using
$J=(am+b)/a$ gives

$$
\eta_1=\frac{aA_2(J_2-J)}{\Delta},\qquad
\eta_2=\frac{aA_1(J-J_1)}{\Delta}.
$$

Here $\Delta=A_1A_2(J_2-J_1)>0$, proving the sign assertion.
The opposite ordering is identical after exchanging indices.

If an odd integer $a$ lies in the stated interval, $b=D-am\ge0$ and
$\gcd(a,b)=\gcd(a,D)=1$. Its source value is exactly $D$.
If the original pairs come from integer rows obeying homogeneous carry
equations and linear ordered-prefix sign constraints, the mixture keeps
both. Clearing its coefficients by an odd integer $c$ yields an integer
row with source pair $c(a,b)$; its whole source content is exactly $c$.
No even factor is charged or discarded.

## Native endpoint version

Suppose $Q=2^q$, $P$ is odd and $Q^hx=P^hm+B_h$. Two poles
$s_i/t_i$ with odd $t_i>0$ satisfy
$t_ix+s_i\in2^R\mathbb Z$ and
$v_2(t_1s_2-t_2s_1)=R$. Their source pairs are

$$
(A_i,B_i)=(t_iP^h,t_iB_h+Q^hs_i).
$$

They have odd leading coefficients and determinant valuation $qh+R$,
so the preceding theorem applies with $D=Q^h2^R$ and
$J_i=Q^hx/P^h+(Q/P)^h s_i/t_i$. Equivalently the inverse map is
$t=a/P^h$, $s=(am+b)/Q^h-tx$. The source congruence ensures that
this inverse stays in $\mathbb Z_{(2)}$ and keeps the terminal phase.

This is a statement about a two-dimensional projection of certificate
rows. It does not classify all carry kernels, control the real center $Z$,
or give a positive source value below its nonzero divisibility floor.
