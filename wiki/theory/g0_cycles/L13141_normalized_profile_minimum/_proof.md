---
name: theory/g0_cycles/L13141_normalized_profile_minimum/_proof
desc: "Normalized legal heights give a complete finite min-plus test for smaller native cycles of fixed counts. Complete argument and exact finite domain."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# theory/g0_cycles/L13141_normalized_profile_minimum/_proof

***

## Necessity

Let $Y$ be a smaller positive odd target, rotate its minimum to
phase zero, and denote its exponent word by $f$, with the same
length and sum as $e$. Integrate
$H_{i+1}-H_i=f_i-e_i$ around the cycle and subtract its
minimum. Closure holds because $\sum f=\sum e$. Legality gives
$H_i-H_{i+1}\le e_i-1$, so summing from a maximum to a zero
gives $\max H\le A-K=B$.

Set $u_i=2^{H_i}Y_i-X_i$. It is integral and satisfies
$$
(M_gu)_i=2^{e_i}u_{i+1}-gu_i=c(2^{H_i}-1).
$$
The cyclic inverse has strictly positive entries, since $D>0$.
Thus $u\ge0$. If $H_0=0$, then $u_0=Y_0-X_0<0$, impossible;
hence $H_0=r>0$. The inverse formula at phase zero is
$u_0=cC/D=C/G$. It proves $G\mid C$, and
$Y_0<X_0$ is exactly $C<G(2^r-1)X_0$.

## Sufficiency and full integrality

Given the stated height profile, define
$u=M_g^{-1}(c(2^H-1))$. Positivity gives $u\ge0$,
and full-G admission gives $u_0=C/G\in\mathbb Z$.
The inverse expression makes every denominator divide the odd
integer $D$. Propagation from integral $u_0$ along
$2^{e_i}u_{i+1}=gu_i+c(2^{H_i}-1)$ gives only dyadic
denominators. Their intersection with odd denominators is one;
all $u_i$ are therefore integers.

Now $Y_i=(X_i+u_i)/2^{H_i}$ is positive dyadic and satisfies
$2^{f_i}Y_{i+1}=gY_i+c$. Since $g,c$ are odd integers, a
negative two-adic valuation of $Y_i$ would decrease by $f_i$
at each subsequent row, contradicting periodicity. All states
are integral. Since $f_i\ge1$, their rows then make them odd.
The strict cost inequality gives $Y_0<X_0$, and
$\sum f=\sum e$ keeps the counts.

## Exact cost transfer

For each root height $r\in[1,B]$, initialize cost
$w_0(2^r-1)$. A transition to height $h$ at phase $i$
adds $w_i(2^h-1)$, requires
$e_{i-1}+h-h_{\rm previous}\ge1$, updates the residue
modulo $G$, and records whether $h=0$. At a fixed
(last height, zero seen, residue) state, all possible
future height strings and final seam tests are identical.
An equal-state path with larger cost can never improve the
answer; retaining the smaller cost is exact. Backpointers
reconstruct an optimal profile.

At the last phase impose zero seen, residue zero, and
$e_{K-1}+r-H_{K-1}\ge1$. The finite state set proves
termination. A strict target exists exactly when one root
optimum beats its stated threshold, by the two directions
already proved. This is a decision theorem for fixed counts,
not a theorem that some root must pass.

The finite tests compare the transfer with direct enumeration
of all height tuples on $122,113,11222$ and the two
multiplier-five controls. The positive integer minimum
conclusions also have independent direct integer first-return
enumerations as specified in L13144; no such computation
is needed for the general completeness proof.


The [[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence entry point]] reruns the stated finite checks under optimized Python.
