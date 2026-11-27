---
name: theory/g0_cycles/L10315_shifted_gain_record_bounds/_proof
desc: Periodic gain extension gives the exact threshold; record rotation changes each physical row by one of two explicit factors.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10315_shifted_gain_record_bounds/_proof

***

Let $F_i=\sum_{j=0}^{t-1}e_{i+j}$ with cyclic exponents and extended
gains $u_{j+K}=\rho u_j$. Then

$$
u_{i+t}=\frac{3^tu_i}{2^{F_i}},\qquad
\frac{3u_i(H-1)}{2^{F_i+1}3^t}
=\frac{3(H-1)u_{i+t}}{2\,9^t}.
$$

The first ratio is exactly L2626's size-forcing ratio. Thus the row
criterion is equivalent to $u_{i+t}\le C$, where
$C=2\,9^t/[3(H-1)]$. Since $t\ge\log_2H+1$,

$$
C\ge\frac{6H^{2\log_2 3}}{H-1}>6H^{2\log_2 3-1}.
$$

At the first unforced row $a$, L2626 supplies a literal ordinary prefix
of length $a+t$ from $n<H$. Its gain exceeds $C$, proving the assertion.
This remains valid when the outgoing window wraps; dropping the resulting
factor of $\rho$ would change the criterion.

## Comparing records

For any $h>1$ and $t=\lceil\log_2h\rceil+1$, define the exposures
in the statement, including the closing row. Its last local exponent
$e$ satisfies $u_{K-1}=\rho2^e/3$ and $F_{K-1}\ge e+t-1$. Hence

$$
J_r(K-1)\le\frac{\rho(h-1)}{6^t}
<\frac1{2\,3^t}<1.
$$

Thus including the closing row does not change a flat/steep verdict.

Rotate one admissible record to zero, and write $p_j=u_j$ there.
Another phase $s$ is a record exactly when

$$
p_s<\min_{0\le j<s}p_j,\qquad
\rho p_s<\min_{s<j<K}p_j,
$$

with an empty minimum equal to infinity. This follows by expressing its
proper-prefix gains as $p_j/p_s$ for $j>s$ and $\rho p_j/p_s$ for $j<s$.
Consequently $v=p_s$ satisfies $\rho<v<1$ for $s\ne0$.

For a physical row $i$ based at zero, its exposure in the rotation at $s$
is $J_0(i)/v$ if $i\ge s$, and $\rho J_0(i)/v$ if $i<s$.
Periodic extension proves the same formulas even for wrapped windows.
Both multipliers lie strictly between $\rho$ and $1/\rho$. Taking maxima
gives $\rho E_0<E_s<E_0/\rho$. Taking a maximizing and a minimizing
record gives $\min E>\rho\max E$. If there is only one record this last
inequality follows from $0<\rho<1$ and $E>0$.

In particular, a record with $E\ge1/\rho$ implies that all records are
steep. This is a limit on record optimization, not an exclusion of
ordinary integer cycles.

## The literal-unit defect bound

A nontrivial ordinary cycle contains neither 1 nor 3, because both enter
the trivial orbit. Its $K$ distinct sorted positive odd values therefore
satisfy $x_j\ge2j+5$, for $0\le j<K$. Multiplying the literal unit rows gives

$$
\rho=\prod_{j=0}^{K-1}\frac{3x_j}{3x_j+1}
\ge\prod_{j=0}^{K-1}\frac{6j+15}{6j+16}.
$$

Strict Bernoulli and a cross multiplication give

$$
\left(\frac{6j+15}{6j+16}\right)^6
>\frac{6j+10}{6j+16}>\frac{6j+9}{6j+15}.
$$

The last product telescopes to $3/(2K+3)$, proving the bound. The
possible improvement from choosing another record is thus bounded by
$\rho^{-1}<((2K+3)/3)^{1/6}$. This uses the literal offset one as well
as integer rank minorants. At offset seven, the integer cycle $(5,11)$
with word $(1,3)$ has $\rho=9/16$ and violates this bound. Negative
forcing has $\rho>1$; multiplier five changes the product and gains.
No exclusion of those controls is asserted.
