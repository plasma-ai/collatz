---
name: theory/models_computation/L7730_indexed_preimage_transport/_proof
title: "Indexed preimage labels preserve literal divisibility budgets: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Indexed preimage labels preserve literal divisibility budgets: proof

***

This proves [[theory/models_computation/L7730_indexed_preimage_transport/_index|the stated claim]] at author standing.


Write $T_w(n)=(3^Kn+c_w)/2^L=y$. Composition gives $c_w\ge0$.
Let $B=y/2^{v_2(y)}$, a positive odd integer. The initial identity is

\[
3^kn+p=2^bB,
\qquad (k,p,b)=(K,c_w,L+v_2(y)).
\]

If the next letter is even, its remaining-word carry is $p/2$.
Substituting $n'=n/2$ divides the identity by two. If it is odd,
the remaining-word carry is $(p-3^{k-1})/2$; substituting
$n'=(3n+1)/2$ likewise divides the identity by two. The odd rule
requires $k>0$ and $p\ge3^{k-1}$. Both rules require $b>0$,
the actual source parity and the halt guard. The remaining-word
interpretation supplies nonnegativity. The identity forces $p$ to
have the source parity, so every label division is exact. Induction
ends at $k=p=0$ and $b=v_2(y)$. This proves transport for a valid
initial label, not a rule for selecting or renewing it globally.

For a branch $g(A)=(aA+c)/2^L$ with odd $a$, define the preimage
of a target centre $\sigma$ by $\eta=(2^L\sigma-c)/a$. Then

\[
v_2(g(A)-\sigma)=v_2(A-\eta)-L.
\]

In the fixed context $n=4A$, the literal word $U=001111$ gives
$g(A)=(81A+65)/64$, enabled exactly when $A\equiv15\pmod{64}$.
Put

\[
C_r=65(81^r-64^r)/17,\quad \eta_r=-C_r/81^r,\quad \eta_0=0.
\]

These are integral carries and distinct rational centres, and
$g(\eta_r)=\eta_{r-1}$. Choose a positive odd $b$ satisfying

\[
64^r2^s b\equiv C_r\pmod{81^r},\qquad
A=(64^r2^s b-C_r)/81^r>0.
\]

The coefficient is invertible modulo the odd modulus; adding an even
multiple of the modulus ensures positivity while keeping $b$ odd.
The single resulting integer $4A$ follows $U^rE^s$ to $4b$.
Final integrality enforces every native parity: a first wrong parity
would create negative valuation, which all subsequent prescribed steps
strictly decrease. Positivity follows from the native maps. An earlier
one is impossible because the final endpoint exceeds two.

The exact initial top-centre valuation is $v_2(A-\eta_r)=6r+s$.
The native label on $4A$ starts with budget $6r+s+2$ and ends
with budget two, the valuation of $4b$. Each $U$
replaces $\eta_j$ by $\eta_{j-1}$ and spends six. Then the centre
is zero and each $E$ spends one. For $r=1$, the two fixed budgets
$(v_2(A+65/17),v_2(A))=(6,0)$ become $(0,s)$ at $g(A)$.
This is arbitrary recharge for those two observables, but not an
obstruction to a lexicographic reset after a higher coordinate drops.

The labels have finite arithmetic descriptions but unbounded integer
fields and denominators. No finite-state presentation is asserted.
The endpoint $4b>1$ is unabsorbed; renewing its label still needs a
well-founded payment. The literal signed and quinary control cycles
obstruct free renewal, as the shared controls record.
