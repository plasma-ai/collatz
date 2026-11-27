---
name: theory/g1_tower/L12232_integral_actual_root_division/_proof
desc: "Complete author argument, retained finite certificates and exact limitations."
created: 2026-10-29T16:15:00Z
updated: 2026-10-29T16:15:00Z
---

# theory/g1_tower/L12232_integral_actual_root_division/_proof

This proves [[theory/g1_tower/L12232_integral_actual_root_division/_index|L12232]] at author standing.

Writing $F=\sum c_kz^k$, the coefficients of the rational formal quotient
satisfy

$$
2u_0=C+c_0,\qquad 2u_k=pu_{k-1}+c_k,
\qquad
2^{k+1}u_k=p^kC+\sum_{i=0}^k2^ip^{k-i}c_i.
$$

If $F(q)=-C$, its tail is divisible by $2^{k+1}$ in $\mathbb Z_2$,
and the last integer numerator is divisible by $2^{k+1}$ in $\mathbb Z$.
Conversely, integral $u_k$ give these congruences for every $k$, hence
$F(q)=-C$. This is an exact compatibility condition on one fixed $C$.

For the literal source, a complete even block of length $r$ following
$E$ earlier even steps at odd ordinal $k$ contributes
$c_k=2^E(2^r-1)$; an absent block contributes zero. Write $y_k$ for the
odd state after that block and $E_k$ for the resulting total even count.
Telescoping each even and odd step gives

$$
C+\sum_{i\le k}c_iq^i=2^{E_k+k}((p-2)y_k+1)/p^k.
$$

Comparing with the recurrence proves the orbit formula. If $E_k=0$,
the odd state makes $(p-2)y_k+1$ even. For a positive source with $p\ge3$,
$u_kq^k\ge C/2$, so $U(q)$ does not converge as a real series, although
it converges in $\mathbb Z_2$. Differentiating the formal identity and
evaluating binary-convergently gives $U(q)=-F'(q)/p$.

## Division and original norm

Division by the monic $Y+C$ gives integral $A$ and remainder $R(z)$.
Since $R(q)=0$ and $pz-2$ is primitive, Gauss's lemma gives the unique
integral $B=R/(pz-2)$. The cap assertions follow from this division.
Substitution of $F+C=(2-pz)U$ gives

$$
S(z,F)=(2-pz)(UA(z,F)-B).
$$

The nonzero constant term two preserves formal vanishing order, proving
the contact equivalence. For unequal original caps it is necessary to
retain every reconstructed coefficient restriction:

$$
Q_0=CA_0+(pz-2)B,\qquad
Q_j=A_{j-1}+CA_j\ (1\le j<d),\qquad Q_d=A_{d-1}.
$$

At $q$, the second summand disappears, giving $J=(C-X)A_*$.
If $b_j=C^j[X^j]A_*$, with zero padding to $d$ entries, then

$$
\|J\|_C=C\left(|b_0|+\sum_{j=1}^{d-1}|b_j-b_{j-1}|+|b_{d-1}|\right).
$$

The total variation is at most $2\sum|b_j|$ and at least
$2\max|b_j|\ge(2/d)\sum|b_j|$, proving both norm bounds.
The valid binary linear form is instead

$$
p^DB(q)-U(q)A_*(C)\in2^N\mathbb Z_2.
$$

Indeed $B-UA(F)$ has order $N$ and integral coefficients, and
$A(q,F(q))=A(q,-C)$. This does not make $A_*(C)$ itself divisible
by a large power of two.

## Exact lost-conductor control

For seed seven, $C=8$, literal iteration gives

$$
F(z)=\frac{z^3+4z^4+44z^5-48z^6}{1-2z}.
$$

Thus $S=(1-2z)Y-z^3-4z^4-44z^5+48z^6$ vanishes identically on $F$.
At $D=6$, its original polynomial is $243(X-8)$, so $A_*=-243$,
of binary valuation zero despite infinite contact order. The lower cap
five, order fourteen image also admits $X-8$ after odd clearing.
The signed and quinary rational controls respectively give
$U(2/3)=-36$ at $x=-5$ and $U(2/5)=-100/7$ at $x=1$; their roots remain.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|finite evidence entry point]] checks the
stated controls from retained exact inputs using integer and rational arithmetic.
