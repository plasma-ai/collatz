---
name: theory/g0_cycles/L2130_signed_cyclic_carry_identity/_proof
desc: "Subtracting the literal target from the maximum path gives the complete signed forcing error and its exact cyclic divisibility test."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2130_signed_cyclic_carry_identity/_proof

***

Write the source word as e. At each phase set

$$h_i=\sum_{j<t}e_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),\quad H_i=|h_i|,$$

$$\alpha_i=e_i-\ell_{i+1}+\ell_i,\qquad
P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t}.$$

The positive word alpha has total a. The source recurrences are

$$2^{\alpha_i}P_{i+1}=3P_i+d2^{\ell_i},\qquad
2^{\alpha_i}Q_{i+1}=3Q_i+d2^{r_i}.$$

The coordinates exchange after t, so S and B are t-periodic.
Ordinary source integrality makes P,Q,B ordinary integers. If P_i
is the maximum, then

$$C_i=2^{\alpha_i}(B_{i+1}-P_{i+1})\ge0.$$

The analogous formula holds when Q_i is larger. Thus C vanishes
unless the larger coordinate changes, when it equals
$2^{\alpha_i}|U_{i+1}|$. At a tie the forcing terms agree: a tie
at positive H is excluded by parity, and at H=0 they are both d.
This proves the stated maximum recurrence without discarding any
crossing error.

For admissible q the literal target satisfies

$$2^{\alpha_i}R_{i+1}=3R_i+d2^{q_i},\qquad R_t=R_0.$$

Subtracting this equation from the maximum recurrence gives

$$2^{\alpha_i}k_{i+1}=3k_i+E_i.$$

Unroll over t phases. Periodicity and the definition of c give

$$Dk_0=\sum_i c_iE_i=DB_0-dN(q).$$

The same formula holds at every rotated cut. In particular, signed
local errors must be combined with their full cyclic weights; the
sign of an individual error does not determine the sign of a carry.

The unique periodic target is positive since its word is positive
and D>0. The periodic difference S-R has strictly positive forcing
$d(1+2^{H_i}-2^{q_i})$ at every phase. Its unrolled formula has
positive numerator and denominator D. Therefore $0<R_i<S_i$ at
every cut, which is exactly $B_i-S_i<k_i<B_i$.

Because B_0 is ordinary, the cyclic identity gives

$$k_0\in\mathbb Z\quad\Longleftrightarrow\quad D\mid dN(q).$$

The strip consumer identifies the latter condition with ordinary
target integrality. Explicitly, a periodic literal target has odd
denominator dividing D. If R_0 is integral, $y_0=R_0/2^{q_0}$
also has a power-of-two denominator, hence is integral. Forward
recurrence gives a dyadic denominator at every phase, while the
cyclic formula still gives an odd denominator; their intersection
is the ordinary integers. Positive v then forces each y_i to be
odd. Every R_i and k_i is consequently ordinary. The converse
follows directly from k=B-R.

If carries are chosen independently, rather than obtained from an
admissible target, the condition $\nu_2(B_i-k_i)=q_i$ must also be
checked. The recurrence, positivity and an arbitrary choice of
integers k do not by themselves supply a literal target. No division
or closing condition has been used as an existence argument.
