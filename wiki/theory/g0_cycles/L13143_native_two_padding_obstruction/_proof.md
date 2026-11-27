---
name: theory/g0_cycles/L13143_native_two_padding_obstruction/_proof
desc: "No nonempty all-two insertion at arbitrary positions and lengths is integral on two forcing-14303 sources. Complete argument and exact finite domain."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# theory/g0_cycles/L13143_native_two_padding_obstruction/_proof

***

## All-two insertions

All states of either source exceed $c=14303$. Let
$F_2(z)=(3z+c)/4$. On arguments above $c$, a nonempty
iterate strictly decreases the argument. Insert runs after
the original rows. Substituting the original source into
the new composite rows gives a weak upper solution, strict
at every nonempty run. The new lap multiplier is the old
one times $(3/4)^R<1$. Positive cyclic inversion, or
iterating the monotone contracting lap, makes every
retained target phase strictly smaller than its source
value. Every inserted intermediate value is also less than
$M=\max X$, since $F_2$ moves toward $c<M$.

For an integer completion, a run of $r$ twos starting at
$z$ satisfies
$$
z_{\rm after}=c+3^r(z-c)/4^r,\qquad 4^r\mid z-c.
$$
If $z=c$, the deterministic odd map stays at $c$ and every
exponent is two, incompatible with either retained word.
Otherwise
$0<|z-c|\le\max(M-c-1,c-1)$. The two exact maxima are
43968211 and 38863411. Both are below $4^{13}$ and hence
force $r\le12$. With seventeen insertion positions this
implies $1\le R\le204$ for every putative integer completion.
No bound on proposed lengths was assumed.

The exact finite checks show 14303 is prime,
$14303\mid D=2^{27}-3^{17}=5077565$, and
$\operatorname{ord}_{14303}(4/3)=7151$. The order is
verified by modular powering and the prime-divisor tests;
primality is checked by trial division. Therefore
$$
\gcd(14303,2^{27+2R}-3^{17+R})=1\quad(1\le R\le204).
$$
The cyclic numerator relation $D_{\rm new}Y_i=c\rho_i$
then forces $c\mid Y_i$ at every phase. Division by $c$
produces an ordinary positive odd cycle with an odd state
less than $386593/14303$, or respectively $385057/14303$.
Its minimum is consequently at most 27, or respectively
25. Each positive odd start up to 27 is checked to reach
one by the ordinary map. A periodic orbit containing one
is the base orbit, whose odd presentation has only twos,
contradicting the retained original letters.

## A single same-count insertion with strict contraction

At any source phase let $\rho_W$ be its rotated numerator.
For an inserted word $V$ with the same counts, set
$P=2^{27},Q=3^{17}$ and $N=P+Q=263357891$.
The two-block affine formula gives
$$
X_i-Y_i=\frac{P(\rho_W-\rho_V)}{GN},\qquad G=355.
$$
Strict contraction implies $\rho_W-\rho_V>0$. Since
$\rho_V>0$ and $\rho_W=GX_i$, and both source maxima
are below $N$, this difference is strictly between zero
and $GN$. But $P$ is coprime to the odd integer $GN$;
integral $X_i,Y_i$ would require $GN\mid\rho_W-\rho_V$.
This is impossible. An expanding insertion whose interior
later lowers the minimum is not addressed.

The proof uses the actual native forcing, integer divisibility
of inserted runs and small ordinary trajectories. It uses
neither a logarithmic-form estimate nor a large cycle-period
floor. It is not an ordinary cycle-exclusion theorem.


The [[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence entry point]] reruns the stated finite checks under optimized Python.
