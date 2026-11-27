---
name: theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_proof
desc: "Positive arc numerators force constant signs outside the two-positive-conductor region; an exact finite check closes the named cell."
tags: []
sources: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T21:48:31Z
---

# theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_proof

***

Fix a phase $k$, put $x=x_k$, $y=x_{k+\tau}$,
$S=S_k(\tau)$, and let $p,q>0$ be the two arc numerators.
The full cycle gives both identities

$$
2^S y=3^\tau x+p,\qquad
2^{A-S}x=3^{K-\tau}y+q.
$$

For $R=x-2^{S-c}y$, these imply

$$
2^c R=(2^c-3^\tau)x-p,\qquad
2^{A-S}R=(3^{K-\tau}-2^{A-c})y+q.
$$

If $2^c\le3^\tau$, the first formula makes every $R$ strictly
negative. If $2^{A-c}\le3^{K-\tau}$, the second makes every
$R$ strictly positive. Thus both strict reverse inequalities are
necessary for both signs. This is a necessary condition only.

For each fixed $1\le\tau<306$ let

$$
c_\tau=\lfloor\log_2(3^\tau)\rfloor+1.
$$

This is exactly the bit length of the integer $3^\tau$; no
numerical logarithm is needed. The finite evidence checks

$$
2^{c_\tau-1}<3^\tau<2^{c_\tau},\qquad
2^{485-c_\tau}<3^{306-\tau}
\quad(1\le\tau<306).
$$

An integer $c<c_\tau$ fails the first necessary inequality.
An integer $c\ge c_\tau$ fails the second, by monotonicity.
This exhausts all integers $c$ for all proper shifts. The evidence
also checks $2^{485}>3^{306}$, as required for a positive cell.

## The rational half-step limit

For $K=2t$, odd $A$, put $h_k=S_k-A/2$. Define
$\epsilon_k(\tau)=\sum_{j<\tau}\log_2(1+1/(3x_{k+j}))$.
Its full-cycle sum is $\Lambda=A-K\log_2 3>0$. Then

$$
\log_2(x_k/x_{k+t})=h_k+\varphi_k,\qquad
\varphi_k=\frac{\epsilon_{k+t}(t)-\epsilon_k(t)}2.
$$

Since the arc corrections are positive, $|\varphi_k|<\Lambda/2$.
In particular $\Lambda\le1$ makes the two rounded half-step
comparisons have constant opposite signs, without any assumption
on the smallest state. The full split criterion above is stronger:
it can exclude every shift, not only the half shift. It does not
exclude the irrational half-step comparison or a multipoint one.
