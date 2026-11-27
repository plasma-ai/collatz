---
name: theory/g0_cycles/L2123_dyadic_strip_target_consumer/_proof
desc: "Exact numerator transport, odd-denominator integrality, strip bounds, source recurrence and a local unit-order lemma."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# theory/g0_cycles/L2123_dyadic_strip_target_consumer/_proof

***

## Target numerator and integrality

For a positive word w of length t define

$$\rho(w)=\sum_{j=0}^{t-1}3^{t-1-j}2^{\sum_{i<j}w_i}.$$

Its unique periodic forcing-d solution starts at
$y_0=d\rho(w)/(2^{\sum w}-3^t)$. Rotating the word gives every other
phase. In the present construction, $\sum v=a$ and the prefix sums of
v are $A_j+q_j-q_0$, so

$$2^{q_0}\rho(v)=\sum_j c_j2^{q_j}.$$

Since D is odd, the divisibility in the statement is equivalent to
$D\mid d\rho(v)$. If y_0 is integral, forward recurrence gives each
y_i a dyadic denominator; its rotated numerator formula gives an odd
denominator dividing D. Thus all y_i are integers. Each rotated
numerator is odd, as are d and D, so every y_i is odd. The exponent
$v_i\ge1$ is consequently the exact valuation of $3y_i+d$.
Conversely an integral target makes its initial numerator divisible by D.
Positivity follows from the positive rotated numerators and D>0.

For $R_i=2^{q_i}y_i$ the literal recurrence becomes

$$2^{\alpha_i}R_{i+1}=3R_i+d2^{q_i}.$$

Subtract it from the S recurrence. The periodic difference has strictly
positive forcing $d(1+2^{H_i}-2^{q_i})$ and denominator D>0 at each
cut. Therefore $S_i-R_i>0$ everywhere. This proves the strict strip
bound, rather than assuming it from the chosen initial value.

## The finite graph and the source two-cycle

Assume S is integral. The sets I_i are finite. For an integral edge of
F_i, write $R=2^q y$ and $F_i(R)=2^{q'}y'$ with y,y' odd positive.
Then $3y+d=2^{\alpha_i+q'-q}y'$. Its left side is even and positive,
so $v_i=\alpha_i+q'-q\ge1$. A fixed point of G supplies a closed q
sequence and an ordinary literal target. Conversely every ordinary
strip target supplies this fixed point. The valuation of R uniquely
determines q, so the correspondence does not conceal a choice of lift.

Now let x_i be an actual primitive ordinary source of length 2t, total
2a. Use its signed height
$h_i=\sum_{j<t}e_{i+j}-a$, with $h_{i+t}=-h_i$, and put

$$R_i=2^{\max(-h_i,0)}x_i,\qquad
T_i=2^{\max(h_i,0)}x_{i+t}.$$

Set alpha_i=e_i+min(h_(i+1),0)-min(h_i,0). Substituting the source
equation and q_i=max(-h_i,0) gives
$2^{\alpha_i}R_{i+1}=3R_i+d2^{q_i}$; the other half gives the same
identity for T with exponent max(h_i,0). These are integral strip
paths for the same F_i and satisfy R_i+T_i=S_i.
They exchange at t: R_t=T_0 and T_t=R_0. If h_0 is nonzero their
valuations differ, so their initial values differ. If h_0=0, equality
would give x_0=x_t, contrary to primitive period 2t. Hence G has a
two-cycle. Positivity and ordinary valuations here are properties of
one source orbit; rational inverse congruences alone do not give these
integer graph vertices.

## Local order at unit forcing

Suppose d=1, R<T are in the domain of F_i, and $\alpha_i\ge H_i$.
Set q=v2(R), r=v2(T). The numerator difference satisfies

$$N=3(T-R)+2^r-2^q\ge4-2^{H_i}>-2^{\alpha_i}.$$

N is a multiple of $2^{\alpha_i}$, since both outputs are integers.
It follows that N>=0 and F_i(R)<=F_i(T). If every phase meets this
hypothesis, the partial return G is nondecreasing on its domain and
cannot exchange two distinct ordered values. This excludes that
restricted source profile.

The argument does not order G when some $\alpha_i<H_i$; complete
returns and even cuts immediately after reset edges can reverse order,
as [[theory/g0_cycles/L2124_ordinary_sum_return_order/_index|L2124]] shows.
The forcing coefficient 1 is essential to the displayed bound. At
forcing 59, a reset edge with alpha=2,H=1 maps 442<443 to 361>347.

## Verification and scope

Author-recorded proof; no independent verification is claimed. These
statements are a conditional consumer and a restricted exclusion, not
an existence theorem for targets. The graph may have a two-cycle and
no fixed point at another odd forcing. At unit forcing an arbitrary
ordinary-S rational source may have an acyclic graph.
