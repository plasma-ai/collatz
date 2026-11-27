---
name: theory/g0_cycles/L8640_balanced_antipodal_forcing_bound/_proof
desc: "Exact positive forcing bounds the balanced antipodal error; a paired rational witness refutes unconditional monotonicity."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/g0_cycles/L8640_balanced_antipodal_forcing_bound/_proof

***

## The exact forcing identity

Write $q(x)=\ln(1+1/(3x))>0$ for positive $x$.
Multiplying the native equations around the cycle gives

$$E=\sum_iq(x_i)=A\ln2-K\ln3.$$

Over the next $k$ positions,

$$\ln\frac{x_{i+k}}{x_i}
=k\ln3-(a+f_i)\ln2+E_i.$$

Since $k\ln3-a\ln2=-E/2$, this proves

$$\ell_i=\log_2\frac{2^{f_i}x_{i+k}}{x_i}
=\frac{E_i-E/2}{\ln2}.$$

The inequalities $0<E_i<E$ and $\ln(1+t)\le t$ for $t>0$ give

$$|\ell_i|\le\frac{E}{2\ln2}
\le\frac{\sum_i1/x_i}{6\ln2}.$$

If $x_{i+k}=2^dx_i-M$, $d=-f_i>0$, $M>0$, then
$\ln(1-M/(2^dx_i))=E_i-E/2$. Hence
$M/(2^dx_i)\le1-e^{-E/2}\le E/2$.
No integrality beyond the native cycle equations has entered this bound.

The next half-sum deletes $q(x_i)$ and adds $q(x_{i+k})$, so

$$\ell_{i+1}-\ell_i
=\frac{q(x_{i+k})-q(x_i)}{\ln2}.$$

The function $q$ is strictly decreasing. Thus the increment has the
sign of $x_i-x_{i+k}$; the sign of $f_i$ alone does not decide it.

## Exact paired rational witness

Expand block labels $0000000222$ by $s\mapsto(1^s,2,2)$.
The resulting word has $(K,A)=(26,46)$. For a word $e$, use
$\rho_0=0,A_0=0$ and
$\rho_{j+1}=3\rho_j+2^{A_j}$, $A_{j+1}=A_j+e_j$.
Its rational cycle starts at
$x_0=\rho_K/(2^A-3^K)>0$. Literal iteration gives 26 distinct
points, so the cycle is primitive.

At position 16 the next 13 exponents sum to 22, so $f=-1$.
The two values are

$$X=\frac{7221054118237}{1937910809981},\qquad
Y=\frac{6550881846653}{1937910809981}.$$

Their denominators are odd, and every prescribed step has exact native
2-adic valuation. Since $X>Y$, the increment of $\ell$ is positive
although $d=1>0$. This refutes monotonicity on positive rational
paired cycles. It supplies no ordinary countercycle.

The evidence reconstructs the rational cycle and checks every native
step, distinctness, the two exact values, and the exponential form
of the forcing identity at all 26 cuts using rational arithmetic.
The analytic inequality is the elementary logarithm estimate above.
Positive forcing supplies $q>0$; negative cycles and $3x-1$ do not
inherit that sign. This bound can be used on actual ordinary antipodes,
but contributes no missing conductor or residue selection by itself.
