---
name: theory/g0_cycles/L9078_complete_divisor_companions/_proof
desc: "All-cell polynomial companions transport the complete cyclic numerator divisor; the coprime Kummer presentation is an equivalent specialization."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9078_complete_divisor_companions/_proof

***

Write $N_i=N(w^{(i)})$. Direct closing gives
\[
2^{e_i}N_{i+1}=3N_i+D.
\]
Since $D$ is odd and prime to three, its entire gcd with $N_i$ is
independent of the rotation. Also $D\ne0$ for positive $A,K$.

## All counts, including repetitions

In the basis $1,z,\ldots,z^{K-1}$ the coefficient of $z^{K-1-i}$
after multiplying $H_w$ by $z-3$ is
$2^{S_i}(2^{e_i}N_{i+1}-3N_i)/D=2^{S_i}$.
At the cyclic seam use $z^K=2^A$. This proves $(z-3)H_w=P_w$.
Substitution $z=3$ identifies
\[
B/(z-3)=\mathbb Z[1/6]/(3^K-2^A)=\mathbb Z/|D|\mathbb Z.
\]
Multiplication by $z-3$ is invertible over the rational algebra because
$3^K\ne2^A$. Thus the displayed $H_w$ is unique. Each $N_i/D$
has reduced denominator prime to six; multiplying by $2^{S_i}$ cannot
remove it. Hence $H_w\in B$ exactly when $D\mid N_i$ for all $i$,
equivalently $D\mid N_0$. This is one complete source, not separate
choices of residues.

If $P_t=UP_w$ over $R_D$, evaluation modulo $|D|$ gives
$N(t)\equiv uN(w)\pmod{|D|}$. Write $N(w)=G n$ and
$|D|=G\delta$, with $\gcd(n,\delta)=1$. Then
\[
\gcd(N(t),D)=G\gcd(un,\delta)=G\gcd(u,\delta).
\]
For a unit $U$, its evaluation is a unit modulo $D$, so this is $G$.
For a nonunit multiplier it is only a divisibility-preserving construction;
the extra factor is explicitly charged.

## Coprime Kummer coordinates

Suppose $Au+Kv=1$ and $\theta^K=2$. The relation $z=\theta^A$
has inverse $\theta=z^u2^v$, since $z$ and $\theta$ are units after
inverting two. This gives the claimed isomorphism. Furthermore
\[
P_w(\theta^A)=\theta^{A(K-1)}\alpha_w.
\]
The same factor converts $H_w$ into the stated sum and converts
$(z-3)H_w=P_w$ into the Kummer identity. In the quotient by
$\theta^A-3$, $\theta=3^u2^v$ and
\[
\alpha_w\longmapsto\sum_i2^{S_i}3^{-i}
=3^{-(K-1)}N(w)\pmod{|D|}.
\]
Thus unit association pays every prime power of the closing divisor.

If computation normalizes $\bar\alpha_w=\theta^{-m_w}\alpha_w$,
$m_w=\min_i(KS_i-Ai)$, a normalized relation
$\bar\alpha_t=U\bar\alpha_w$ gives the raw multiplier
$\theta^{m_t-m_w}U$. Omitting that factor changes the literal identity.

Without coprimality the small field does not retain the full divisor:
for words $22$ and $13$, with $K=2,A=4,D=7$, its normalized
polynomials are $2$ and $3$, yet the numerator gcds are $7$ and $1$.
The all-cell algebra retains all $K$ coordinates and has no such defect.
It may have zero divisors; principal-ideal equality is not asserted to
imply unit association there.

## Role and limit

Rotation gives $P_{w^{(j)}}=2^{-S_j}z^jP_w$. Thus an arbitrary
$U=\sum_j u_jz^j$ supplies exactly a synchronous linear combination
with coefficients $u_j2^{S_j}$. This is a representation of the
[[research/g0_cycles/synchronous_mixing/_index|synchronous mixing system]],
not an additional coverage theorem. No word-shaped output, smaller rank,
or ordinary-source supplier follows from the transport alone.
