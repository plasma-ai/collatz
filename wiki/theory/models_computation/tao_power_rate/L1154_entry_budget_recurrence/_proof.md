---
name: theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_proof
title: "Proof of L1154"
desc: "An exact column-consuming relaxation, its sufficient potential, and the exponential reduction to absolute top height 4n."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Proof of L1154

***

Use the definitions in
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154]].
All arguments here are author-recorded, without independent review.

## Entry data and exact identities

At a black entry $(c_i,e_i)$ put $N_i=n-2c_i+2$ and
$r_i=\operatorname{center}_{3^{N_i}}(\xi2^{1-e_i})$.
This is a nonzero integer prime to three. Successive divisions by two
remain ordinary divisions as long as the numerator is even. At its odd
part $\rho_i=r_i/2^{v_2(r_i)}$, the next modular half has absolute value
$(3^{N_i}-|\rho_i|)/2>\epsilon3^{N_i}$. Thus

$$d_i=v_2(r_i),\quad l_i=e_i+d_i,\quad
r_i=2^{d_i}\rho_i,\quad
|\rho_i|2^{d_i}\leq\epsilon3^{N_i}. \tag{1}$$

These are conductors at the entry columns, which strictly decrease.
They are not necessarily the conductors at the original maximal corners.
For $D_i=l_{i+1}-l_i>0$, reduction at the smaller conductor gives

$$\rho_i-2^{D_i}\rho_{i+1}=h_i3^{N_{i+1}},
\qquad h_i\text{ odd and nonzero}. \tag{2}$$

Parity proves the last assertion. For unordered original corners, the
modulus in this identity must instead use the minimum of the two conductors.
In particular, one cannot assign a one-sided conductor decrease to arbitrary
original corners.

## The recurrence

Remove the first $c$ columns after an entry $(c,e)$ and translate its top
$t=e+d$ to row zero. In coordinates $j'=j-c,\ y'=y-t$, the phase at every
retained point is the level-$N'$ phase with

$$\eta=\xi2^{-t}\pmod {3^{N'}}
      =\frac{r/2^d}{2}\pmod {3^{N'}},\qquad N'=N-2c.$$

Every remaining entry has positive translated row and top at most $H-t$.
Conversely, every relaxed tail in that rectangle can be appended to this
first entry. Maximizing proves (B). Each transition reduces $N$ by at least
two, so induction terminates. No holding-increment constraints were imposed;
only containment of actual chains in the relaxation is asserted.

Nonnegativity and (B1), telescoped or used inductively, imply

$$\sum_i d_i\leq\Lambda(n,\xi,4n)+\lambda R
\leq\beta n+\lambda R+C \tag{3}$$

for every such chain with tops at most $4n$.

## The height reduction and conditional mixing

Let $J=\lfloor n/2\rfloor$. The original Pascal variables have
$\mathbb E b_j=4$ and

$$\mathbb E e^{s b_j}
 =\left(\frac{e^s}{2-e^s}\right)^2,\qquad s<\log2.$$

For every fixed $\eta>0$, Chernoff's inequality therefore gives
$\Pr(B_J>(2+\eta)n)\leq C_\eta e^{-c_\eta n}$.
All entry heights are at most $B_J$, while (1) bounds their remaining
depths by $\alpha n$. Taking $\eta=1/10$ gives all tops below
$(21/10+\alpha)n<4n$ outside an exponentially small event.

Choose $\delta>0$ and $\beta'<2$ with $\beta+\lambda\delta<\beta'$.
For large $n$, (3) bounds every actual chain with $R\leq\delta n$ and
tops below $4n$ by $\beta'n$. In
[[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof|L1153's sparse-chain proof]],
this is exactly the deterministic input to the overshoot estimate and the
two predictable supermartingales. They show $W_n\geq c n$ on this event
except with exponentially small probability. The height exception costs
another exponentially small term. The separated-triangle discount controls
$R\geq\delta n$ unchanged. Hence
$\mathbb E e^{-\epsilon^3 W_n}\leq Ce^{-\gamma n}$, proving (H) by the
paired majorant, uniformly in the size twist.

## An elementary sector that already has the budget

If for some fixed $\kappa>0$ every transition satisfies
$|\rho_i|\geq\kappa3^{N_{i+1}}$, then (1) gives

$$\sum_i d_i\log2
\leq N_1\log3+(R-1)\log(\epsilon/\kappa)+\log\epsilon. \tag{4}$$

Indeed the first $R-1$ terms telescope against $N_i-N_{i+1}$, and the
last uses $|\rho_R|\geq1$. Thus this sector has $n\log3+O_\kappa(R)$.
It is below $n\log4$ for sufficiently small $R/n$.

Write (2) as $\rho_i=A_i+B_i$ with
$A_i=2^{D_i}\rho_{i+1}$ and $B_i=h_i3^{N_{i+1}}$.
The hypothesis holds with $\kappa=1$ if the terms have the same sign.
If signs oppose and their larger magnitude is at least $(1+u)$ times
the smaller, it holds with $\kappa=u/(1+u)$.
Repeated cancellation of opposite large terms is the remaining case.
A difference of corner slopes alone does not test that condition.

## Controls and scope

Negating the frequency preserves blackness and every budget above, consistent
with 3x-1. The comparison $\log_2 3<2$ and the later downward size drift fail
in the corresponding 5x+1 density route. Integer residues and actual finite
Pascal words enter here; no assertion constrains one positive orbit.
