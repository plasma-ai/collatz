---
name: theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_proof
desc: "Exact cyclic reconstruction, unrestricted height parametrization and the ordinary integer target consumer."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T09:25:43Z
---

# theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_proof

***

Let the source word be e, indexed cyclically modulo 2t, with
$2^{e_i}x_{i+1}=3x_i+d$. Define
$$h_i=\sum_{j=0}^{t-1}e_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),\quad H_i=|h_i|,$$
$$P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t},\quad
\alpha_i=e_i+\ell_i-\ell_{i+1}.$$
The normalized word alpha is positive and t-periodic, with total a;
P and Q exchange after t. These are the
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|coupled-coordinate identities]].
In particular
$$2^{\alpha_i}P_{i+1}=3P_i+d2^{\ell_i},\qquad
2^{\alpha_i}Q_{i+1}=3Q_i+d2^{r_i}.$$

For a positive word v of length t, write
$$\rho(v)=\sum_{j=0}^{t-1}3^{t-1-j}2^{\sum_{i<j}v_i}.$$
The unique rational unit cycle with this word has initial value
$\rho(v)/(2^{\sum v_i}-3^t)$.

Given q as in the statement, its differences telescope, so
$\sum v_i=a$. Moreover
$$\sum_{i<j}v_i=A_j+q_j-q_0,\qquad
N(q)=2^{q_0}\rho(v).$$
Conversely, for any positive t-word v of total a, define q by
$q_{i+1}-q_i=v_i-\alpha_i$. The equal totals make q periodic.
Subtracting its minimum makes it nonnegative with minimum zero.
This does not change v and proves the parametrization. No strip
restriction $q_i\le H_i$ is used.

Unrolling the target recurrence gives
$$2^aR_t=3^tR_0+N(q).$$
Since D is positive, there is one periodic solution, with
$R_0=N(q)/D>0$. Every rotated formula has positive numerator
and the same positive denominator, so all its phases are positive.
Putting $y_i=2^{-q_i}R_i$ gives
$$2^{v_i}y_{i+1}=3y_i+1,\qquad y_0=\rho(v)/D.$$

All cyclic y values have odd denominators dividing D. If R_0 is
integral, y_0 also has a power-of-two denominator, hence is integral.
Forward recurrence makes every y_i dyadic; the odd cyclic denominator
then makes every y_i integral. Positivity is already proved, and
$3y_i+1=2^{v_i}y_{i+1}$ with $v_i\ge1$ makes each y_i odd.
Thus the recorded v_i is its exact accelerated valuation.
Conversely ordinary y makes every R integral. Since P_0 is ordinary,
$E_0=R_0-P_0$ is integral exactly when R_0 is, which is exactly
$D\mid N(q)$. This proves all equivalences without interpreting a
rational reconstruction as an ordinary target.

Subtract the source recurrence from the target recurrence:
$$2^{\alpha_i}E_{i+1}=3E_i+2^{q_i}-d2^{\ell_i}.$$
Because $E_t=R_0-Q_0=E_0+U_0$, unrolling proves
$$D E_0=\sum_i c_i(2^{q_i}-d2^{\ell_i})-2^aU_0.$$
This is an exact integer obstruction when the source is ordinary.
It does not assert that some q makes its right side divisible by D.

For a primitive unit source of odd period 2t, any integral target
has primitive odd period p dividing t. Its primitive shortcut
period is the sum of the exponents over that primitive block,
namely $ap/t\le a<2a$. If it visited 1, determinism would make
its odd cycle constantly 1 and every exponent 2, contrary to
$a<2t$. If it shared any odd source value, the two deterministic
cycles would coincide, contradicting their different primitive
odd periods. This proves the rank and disjointness conclusions.

Two useful bounds follow from the same formulas. Since v and alpha
are positive with total a, over any cyclic interval of length L
their sum difference is at most $(a-t+L)-L=a-t$. Consequently
$0\le q_i\le a-t$ after the minimum-zero normalization. At every
rotation,
$$\rho(v)\le 2^{a-t}(3^t-2^t),\qquad
R_i\le \frac{2^{2(a-t)}(3^t-2^t)}{D}.$$
The bound gives a finite target bit width, not target existence.

If additionally $q_i\le H_i$, then the periodic difference S-R,
where S=P+Q, has forcing $d(1+2^{H_i})-2^{q_i}>0$.
Its rotated cyclic formula proves $0<R_i<S_i$. This sufficient
strip bound is not claimed necessary for all targets.
