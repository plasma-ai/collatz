---
name: theory/g1_tower/L3311_boundary_prescribed_bank/_proof
desc: Sparse polynomials vanishing at the bank point correct the boundary value one dyadic digit at a time, while a positive coefficient margin absorbs every subtraction.
created: 2026-10-27T22:10:23Z
updated: 2026-10-27T22:10:23Z
---

# theory/g1_tower/L3311_boundary_prescribed_bank/_proof

Write xi=2/a. All congruences of rational numbers below have odd
denominators. The boundary correction will alter only the coefficients
at p_m,p_(m+1),... .

## A bank with a positive margin

Put V=p_m+m and S_m=sum_(j<m)2^j xi^p_j. Choose the positive odd
residue M modulo 2^(V+2) satisfying

$$
 -a^dM\equiv S_m+\frac{2^V}{a^{p_m}}\pmod{2^{V+2}}.       \tag{1}
$$

The coefficient a^d is a unit modulo this modulus. For m=0, condition
(1) is precisely -a^d M=1 modulo 4, and any positive odd M in that
class may be used. For m>0 the right side of (1) is odd.

Set T=-a^d M and, for j<=m, put

$$
 T_j=\frac{T-\sum_{i<j}2^i\xi^{p_i}}{2^j\xi^{p_j}}.
$$

These are negative odd integers, and T_m=1 modulo 4. Indeed,
multiplication by a^p_j clears the odd denominator, and (1) supplies
the needed power of two. For j<m the first unremoved term gives the
exact valuation p_j+j; at m the added term in (1) does so. Thus the
recurrence below starts with b_j=1 for every j<m.

For j>=m define q_j=2^(Delta_j+1) and the positive lower margin

$$
 H_m=3,\qquad H_j=2a^{\Delta_{j-1}}+3\quad(j>m).
$$

Let b_j be the unique representative of T_j-q_j modulo 2q_j in
the half-open interval [H_j,H_j+2q_j). Then b_j is positive and odd,
and

$$
 T_{j+1}=a^{\Delta_j}\frac{T_j-b_j}{2^{\Delta_j+1}}
$$

is a negative odd integer. The choices can therefore be continued
indefinitely. The exact telescoping identity is

$$
 T-\sum_{j<k}2^j b_j\xi^{p_j}=2^k\xi^{p_k}T_k.            \tag{2}
$$

Its right side has valuation p_k+k, so the initial series
Phi_0(z)=sum 2^j b_j z^p_j has dyadic value T at xi.
The bound b_j<H_j+2^(Delta_j+2) also makes Phi_0 converge at 1
dyadically. Since q_m is divisible by four, b_m=1 modulo 4.
Consequently its boundary value S=Phi_0(1) satisfies

$$
 S\equiv(2^m-1)+2^m+2^{m+1}=-1\pmod{2^{m+2}}.          \tag{3}
$$

## Correcting the second value

For j>=m use the integral sparse polynomial

$$
 Q_j(z)=2^{j+2}z^{p_j}
             \bigl(2^{\Delta_j}-a^{\Delta_j}z^{\Delta_j}\bigr).
$$

It satisfies Q_j(xi)=0 and

$$
 Q_j(1)=2^{j+2}\bigl(2^{\Delta_j}-a^{\Delta_j}\bigr),
 \qquad v_2(Q_j(1))=j+2.                               \tag{4}
$$

By (3)-(4), there is a unique sequence epsilon_j in {0,1}, j>=m,
such that

$$
 S+\sum_{j\geq m}\epsilon_jQ_j(1)=-1.                  \tag{5}
$$

To construct it, after indices less than j have been chosen, divide
the remaining error by 2^(j+2). Choose epsilon_j to cancel its parity.
The new error is divisible by 2^(j+3). The errors tend to zero
dyadically, proving (5). Each bit depends on only finitely many b_i:
the coefficient at p_i contributes zero modulo 2^(j+3) for i>=j+3.

Put Phi=Phi_0+sum_(j>=m)epsilon_j Q_j. The correction series converges
at both 1 and xi; its terms at xi vanish exactly. Its coefficient at
p_j is 2^j b'_j, where

$$
 \begin{split}
 b'_j&=1 &&(j<m),\\
 b'_m&=b_m+2^{\Delta_m+2}\epsilon_m,\\
 b'_j&=b_j+2^{\Delta_j+2}\epsilon_j
                -2a^{\Delta_{j-1}}\epsilon_{j-1} &&(j>m).
 \end{split}                                                        \tag{6}
$$

All b'_j are odd. The positive margins imply b'_j>=3 for j>=m;
in particular b'_m=1 modulo 4 and b'_m>=5. Thus both values are
preserved without introducing zero or negative coefficients, and the
finite literal prefix remains unchanged. Relabel b'_j as the final
odd parts in the statement.

## Convergence, nonrationality and exact scope

For j>m, (6) gives

$$
 3\leq b'_j<3+2a^{\Delta_{j-1}}+2^{\Delta_j+3}.
$$

The corresponding bound at m omits the middle term. Since
Delta_j tends to infinity, j/p_j tends to zero. Also
Delta_j=o(p_j) and Delta_(j-1)=o(p_j). Hence
log(2^j b'_j)/p_j tends to zero. Infinitely many coefficients are
nonzero integers, so the real radius is exactly 1. In particular
Phi_R(xi)>0; the positive real value is not identified with its
negative dyadic value.

A rational power series over Q has coefficients satisfying an
eventual recurrence of fixed order. An arbitrarily long late zero
block would then force every later coefficient to be zero. The
unbounded support gaps and positive supported coefficients exclude
this possibility.

At the boundary, the first term of the tail beginning at index k has
valuation k and every subsequent term has larger valuation. Equation
(5) therefore gives

$$
 v_2\left(1+\sum_{j<k}2^j b'_j\right)=k.
$$

The quotient by 2^k is a positive odd ordinary integer. It equals
one for k<=m and is greater than one for k>m, because every odd part
is at least one and b'_m>1. This proves both the matching valuations
and the failure of the exact ordinary-integer identity.

Finally xi^d Phi_2(xi)=-2^d M. This retains the same original bank
Y=2^d M at every precision. At a=3 the valuation sequence j would
force g_j=1 in a literal reset source and hence b'_j=1, contrary to
(6). Thus the construction refutes only the sufficiency of the listed
weaker data, including the exact boundary value. It asserts no actual
H1 integer orbit and removes no root of an admissible orbit word.
