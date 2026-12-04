---
name: theory/g1_tower/L8486_rational_bank_loss_unbounded/_proof
desc: Rational natural-unit cycles with every bank above one have unbounded mean loss at every exponent floor.
tags: []
sources: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:08:38Z
---

# theory/g1_tower/L8486_rational_bank_loss_unbounded/_proof

***

Let $\alpha=d\log_2q$, $k=\lceil\alpha\rceil$ and
$t=2^{k+2}$. Unique factorization makes $\alpha$ irrational. The stated
rounding construction gives
$$
K_i\in\{\lfloor\alpha\rfloor,\lceil\alpha\rceil\},\qquad
\delta=N_t-t\alpha,
$$
with $0<\delta<1$ for the positive sign and $-1<\delta<0$ for the
negative sign. In particular every exponent meets $h$.

Put $W_j=N_j-j\alpha$ for $0\le j<t$ and extend by
$W_{j+t}=W_j+\delta$. On one period, $W_j\in[0,1)$ for the positive
sign and $W_j\in(-1,0]$ for the negative sign.
Composing the recurrence around the forward window from $s$ gives
$$
m_s=\frac{s_0}{2^\delta-1}
 \sum_{i=s}^{s+t-1}2^{-K_i}2^{W_{i+1}-W_s},            \tag{1}
$$
where $s_0\in\{1,-1\}$ is the sign in the edge equation; the index $s$
in this display denotes the starting position. This formula follows by
solving $m_s=2^{-\delta}m_s+s_0\sum_i2^{-K_i}
2^{W_{i+1}-W_{s+t}}$.

The prefactor in (1) is positive and greater than one in both sign cases.
Every cyclic-window difference $W_{i+1}-W_s$ exceeds $-2$, and $K_i\le k$.
Consequently
$$
m_s>t\,2^{-k-2}=1
$$
at every position.

To check the rational local units without assuming integrality, composition
gives $m_0=s_0S/(2^{N_t}-q^{dt})$, where $S$ is the positive sum of
the toll weights. The denominator is prime to $2q$. In every rotated
numerator, the first summand is the unique odd summand and the last is
the unique summand nonzero modulo $q$. Thus its numerator is also prime
to $2q$, before and after reduction. Rotated composition gives the same
property at every bank.

All tolls equal one, so
$$
\mu=\frac{99N_t}{100t}\ge\frac{99}{100}\lfloor d\log_2q\rfloor.
$$
Letting $d$ grow with $h$ fixed proves unboundedness. Clearing a common
denominator multiplies every toll by that denominator and changes the mean;
it is not a free passage to integer cycles.

## The real-constraint collapse is false

For $q=3,s_0=1$, take $D=(1,1)$, $K=(4,4)$ and $C=(1,17)$. The banks
are $(275/247,67/247)$ and satisfy both equations exactly. The partial
clock $W_j=\sum_{i<j}(K_i-D_i\log_23)$ increases strictly. Using period
representatives $1,2$, its maximum selects the bank $275/247>1$, while
the other bank is below one. With representatives $0,1$, rotate the tolls
to $(17,1)$ for the same counterexample. A clock maximizer therefore does
not encode every real lower-bank constraint.

That finite counterexample does not refute an integer supplier. The
unbounded rational construction proves the stronger limitation that even
all real lower constraints and all rational local-unit conditions together
cannot replace integer divisibility. The nine finite examples in the evidence
are nonintegral; no universal nonintegrality assertion is needed here.
