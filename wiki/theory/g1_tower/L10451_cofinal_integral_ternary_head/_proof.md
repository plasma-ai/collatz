---
name: theory/g1_tower/L10451_cofinal_integral_ternary_head/_proof
title: Cofinal Hankel orders and an exact integral lift
desc: A formal continued-fraction argument supplies normal orders; an adjugate lift retains all integral divisors.
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Cofinal Hankel orders and an exact integral lift

This proves [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451's existence statement]]
at author standing. No height estimate is inferred from the construction.

## A field lemma with its proof

For a field $K$ and a nonrational Laurent series
$L(t)=\sum_{j\geq0}a_jt^{-j-1}$, the leading Hankel matrices
$H_N=(a_{i+j})_{0\leq i,j<N}$ are nonsingular at unbounded orders $N$.

Here is the formal continued-fraction argument, including the approximation
fact it uses. Starting with $L_0=L$, take the polynomial part $a^{*}_j$
of $L_j$ and put $L_{j+1}=(L_j-a^{*}_j)^{-1}$. These operations cannot
terminate for a nonrational $L$. Since $L$ is proper, $a^{*}_0=0$;
for $j\geq1$, $\deg a^{*}_j=\deg L_j\geq1$.
Define convergents by

$$
p_{-2}=0,\quad p_{-1}=1,\quad
q_{-2}=1,\quad q_{-1}=0,\qquad
p_j=a^{*}_jp_{j-1}+p_{j-2},\quad
q_j=a^{*}_jq_{j-1}+q_{j-2}.
$$

Their successive determinants are $\pm1$. In particular each pair is
coprime, and $N_j=\deg q_j$ strictly increases for $j\geq1$.
Substitution of the successive complete quotients gives

$$
L=\frac{p_{j-1}L_j+p_{j-2}}{q_{j-1}L_j+q_{j-2}},\qquad
\deg(q_{j-1}L-p_{j-1})=-N_j.                 \tag{1}
$$

The second equality follows because its numerator is the determinant
$\pm1$ and the denominator has degree
$N_{j-1}+\deg a^{*}_j=N_j$. No cancellation of its leading term is
possible: the other summand has smaller degree.

If $H_{N_j}$ were singular, there would be a nonzero polynomial $R$
of degree less than $N_j$ such that the coefficients of $t^{-1}$
through $t^{-N_j}$ in $RL$ vanish. With $S$ the polynomial part of
$RL$, this says $\deg(RL-S)\leq-N_j-1$.
Now

$$
Rp_{j-1}-Sq_{j-1}
=q_{j-1}(RL-S)-R(q_{j-1}L-p_{j-1})
$$

is a polynomial of negative degree, hence zero. Coprimality implies
$(R,S)=T(q_{j-1},p_{j-1})$ for a nonzero polynomial $T$.
Equation (1) then gives $\deg(RL-S)=\deg T-N_j\geq-N_j$,
a contradiction. This proves the lemma over any field.

## The head and cancellation rows

Write $f=F/3^\sigma$, which has integer coefficients. Apply the lemma over
$\mathbb F_3$ to $a_j=f_{h+j}$ modulo three. Deleting finitely many
coefficients preserves nonrationality. For each supplied $N$ set
$n=N+h-1$. The square convolution matrix

$$
(f_{k-j})_{n\leq k\leq n+N-1,\ 0\leq j<N}
$$

becomes $H_N$ on reversing its columns. At all sufficiently large such
orders, $m\leq N-1$ because $\rho<1$ and $h$ is fixed. Its first
$m+1$ rows, indexed $k=n,\ldots,n+m$, are independent modulo three.
Multiplying column $j$ by $w_j$ preserves that fact. The first row is
the head functional; the remaining $m$ rows are the cancellation matrix
$D_0$. They have full row rank and their modular kernel is not killed
by the head.

## Integral lifting, without discarding torsion

Choose $m$ pivot columns of $D_0$ forming a square matrix $D$ with
$g=\det D$ not divisible by three. For each nonpivot column $v$,
form a vector whose corresponding free coordinate is $g$, whose other
free coordinates are zero, and whose pivot coordinates are
$-\operatorname{adj}(D)v$. It is an exact integer kernel vector.
Their reductions span the modular kernel, since $g$ is invertible
modulo three. At least one has nonzero head modulo three.

Using its coordinates as $r_j$ gives the asserted polynomial $Q$,
degree at most $N-1=n-h$, and
$v_3(P_n)=\sigma$. All $P_j$ are divisible by $3^\sigma$.
In

$$
A=\sum_{j=0}^n P_j2^j3^{n-j},
$$

the last term has ternary valuation exactly $\sigma$ and all others
have larger valuation. Thus $v_3(A)=\sigma$. Every term of
$B=\sum_{j=0}^{n-h}Q_j2^j3^{n-j}$ is divisible by $3^h$.
This includes $B=0$. Consequently $A+CB\ne0$ for every integer $C$.

The adjugate construction only bounds the logarithmic coefficient height
by $m\log_2 M+O(m\log m)$ when $M\geq1$ bounds the matrix entries.
For quadratic unit support $\log M=O(\sqrt n)$, that upper estimate
is too large for the source application. It is not a lower bound on the
best lift.
