---
name: theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form/_proof
desc: "Author proof of L10633, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form/_proof

***

## Actual recurrence and sign law

Let $x_i$ be the actual cyclic odd phases, and write
$D_0=2^a-3^v$, $E=2^a+3^v$. Positivity gives $D_0>0$.
The aligned gaps satisfy

$$
d_{i+1}=d_i+e_{i+v}-e_i,\qquad
m_{i+1}=\frac{3m_i+b(2^{d_i}-1)}{2^{e_i}},\qquad
m_{i+v}=-2^{-d_i}m_i.
$$

These follow by substituting the two actual adjacent source equations.
A zero gap would imply equality of two odd positive integers after a
power-of-two rescaling. This forces $d_i=0$ and $x_i=x_{i+v}$,
contradicting original primitivity. Thus the signs are always defined.
The half-period antisymmetry gives an odd number of sign changes on
each half traversal. Pairing these changes by the half shift exchanges
their orientation. Therefore the full cycle has an odd number of
negative-to-positive crossings.

For $P_i=\prod_{j=i}^{i+v-1}(1+b/(3x_j))$, multiplication of actual
edge ratios gives

$$
2^{a+d_i}\frac{x_{i+v}}{x_i}=3^vP_i,\qquad
P_iP_{i+v}=\frac{2^{2a}}{3^{2v}}.
$$

Since all quantities except the gaps are positive,
$\operatorname{sign}(m_i)=\operatorname{sign}(P_i-P_{i+v})$.

## Minimal crossing and the two heavy letters

At $m_i<0<m_{i+1}$, the recurrence forces
$d_i>0$ and $3|m_i|<b(2^{d_i}-1)$. For positive $d_i$, $m_i$ is an
odd integer. If $m_i/b$ is dyadic and $b$ is odd, it is an odd integer
as well. Consequently $d_i\ge3$; at $d_i=3$ the only possible
negative normalized gap is$-1$.

Writing the corresponding light phase as $Y$ gives heavy phase
$X=8Y+b$. Then

$$
3X+b=4(6Y+b),\qquad 3(6Y+b)+b=2(9Y+2b).
$$

The factors in parentheses are odd, so the first two heavy exponents
are exactly $(2,1)$, with actual phases $6Y+b$ and $9Y+2b$.

## Both incident return equations

At any positive-height crossing let $m_i=-\mu b$, $d_i=d$ and
$Y=x_{i+v}$, so $x_i=2^dY+\mu b$. Write $e,f$ for the actual
heavy and light half words. Their counts are $(v,a+d)$ and $(v,a-d)$.
Both complete source equations hold:

$$
L_{e,b}(2^dY+\mu b)=Y,\qquad L_{f,b}(Y)=2^dY+\mu b.
$$

Expanding their affine carries and eliminating $Y$ gives

$$
2^dC(f)-C(e)=\mu E,\qquad
D_0Y=b\bigl(C(f)-\mu2^{a-d}\bigr).
$$

If the normalized gap admission holds, then $\mu$ is odd and
$1\le\mu<(2^d-1)/3$. These equations also describe a single-crossing
source, but do not create a literal target. Replacing its defective
half step by a target remains a separate selection problem.

## Exactly where the coprimality guard enters

Suppose $\gcd(b,x_0)=1$. Full source closure gives $b\mid D_0E$, so $b$ is prime to3.
The actual rows then propagate this coprimality around the cycle.
Both factors are odd, prime to3, and relatively prime to each other.
For a prime power $p^r\mid b$, exactly one of $D_0,E$ contains the
whole $p^r$. The half-path equation modulo $p^r$ gives

$$
2^{d_i}x_{i+v}\equiv3^v2^{-a}x_i\pmod{p^r}.
$$

Powers of 2 are units here, including when $d_i<0$. If $p^r\mid D_0$
the right multiplier is1, so this prime power cancels from the normalized
difference and cannot cancel from the normalized sum, which is
$2x_i$ modulo$p$. If $p^r\mid E$ the multiplier is$-1$, and the
roles reverse. As $x_i$ is prime to$p$, there is no hidden cancellation.
Thus all normalized differences are dyadic iff $\gcd(b,E)=1$, and
all normalized sums are dyadic iff $\gcd(b,D_0)=1$. Both conditions
together force$b=1$.

Without $\gcd(b,x_0)=1$, scaling a source and its forcing by a factor
of E can leave normalized gaps unchanged while changing $\gcd(b,E)$.
The guard cannot be omitted. For ordinary$b=1$ it holds automatically.
Negative $d_i$ can produce powers of 2 in normalized denominators;
the assertion is dyadic admission, not unscaled integrality everywhere.

## Scope and controls

The evidence checks the recurrence, crossings, carry equations and
coprime-native admissions on every even-total source in the four exact
native censuses. In particular native 59's height-one crossing is not
difference-integral; native 125's minimal height-three source is.
The proof itself is algebraic and independent of that finite list.
Positivity is essential to the sign and crossing inequalities; ordinary
integrality is essential to the odd normalized crossing restriction.
The formulas do not assert a target on the negative or multiplier-5
controls, nor on a coprime-total source without a half pairing.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
