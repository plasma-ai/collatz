---
name: theory/g0_cycles/L2835_forcing_conductor_reduction/_proof
desc: "Coprime forcing splits between the two half conductors and scales the complete half-target set."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2835_forcing_conductor_reduction/_proof

[[theory/g0_cycles/L2835_forcing_conductor_reduction/_index|..]]

***

For a positive word $v$ of length $n$, write
$\rho(v)=\sum_{i=0}^{n-1}3^{n-1-i}2^{\sum_{j<i}v_j}$.
Unrolling the source gives

$$
x(2^{2a}-3^{2t})=d\rho(w).
$$

Since $\gcd(x,d)=1$, this implies $d\mid DM$.
The odd integers $D,M$ have no common divisor: a common divisor would
divide both $2^{a+1}$ and $2\cdot3^t$. Consequently
$d_Dd_M=d$, and $d_M$ is coprime to $D$.
For a half word $v$, the usual unrolled return value is
$d\rho(v)/D$. It is a positive ordinary odd cycle value precisely
when $D\mid d\rho(v)$. The exact itinerary follows by reversing the
affine identity modulo the successive powers of two. All its cyclic
rotations then also give ordinary values. Therefore

$$
D\mid d\rho(v)
\quad\Longleftrightarrow\quad
(D/d_D)\mid\rho(v)
\quad\Longleftrightarrow\quad
D\mid d_D\rho(v).
$$

The two values differ by $d_M$, and the same is true at every rotation.
This proves the same-word bijection, including repeated words.

If $\gcd(d,D)=1$, every half target is $d$ times a unit target.
It is then noncoprime to $d$ when $d>1$, but it can have primitive word
period $t$. If $d=p$ is prime and divides $D$, a target either is coprime
to $p$ or is $p$ times a unit target. Only a coprime shorter target
contradicts leastness among nontrivial cycles coprime to that forcing.
Leastness among all nontrivial cycles is a different, stronger premise.

The changed-forcing cells $(t,a,d)=(3,5,59)$ and $(4,7,11)$ have
$d\mid M$, so their empty half cells agree with the corresponding
empty unit half cells. This explains those exact controls without
proving any unit source-to-target statement.
