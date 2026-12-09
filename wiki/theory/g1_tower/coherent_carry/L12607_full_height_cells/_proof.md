---
name: theory/g1_tower/coherent_carry/L12607_full_height_cells/_proof
desc: Derivation of nested source-height precision, exact integer survival, and the denominator price of a changing suffix cell.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/coherent_carry/L12607_full_height_cells/_proof

***

For a binary word of length n, the corresponding affine shortcut map is

$$
x_n=\frac{3^{S_n}x_0+T_n}{2^n}.
$$

There is a unique source residue modulo $2^n$ realizing the word. This
follows inductively: the two lifts of a length-n residue give n-step
values differing by the odd integer $3^{S_n}$, so exactly one has each
next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Equivalently its residue is $-T_n3^{-S_n}\pmod{2^n}$.
The same residue construction is valid for rationals with odd denominator.

Fix the one original ceiling $H\ge1$ throughout. All $T_N$ are
nonnegative. Thus $C_N>2^N$, so $\ell_N\ge1$, and $H<2^{L_N}$.
Direct substitution gives

$$
C_{N+1}=\begin{cases}3C_N,&w_N=1,\\ C_N+2^N,&w_N=0.\end{cases}
$$

Consequently $L_N$ is nondecreasing and tends to infinity, with
$\delta_N=L_{N+1}-L_N$ in $\{1,2\}$ on a one and $\{0,1\}$ on a
zero. Local precision $\ell_N$ can decrease, but total precision cannot.

Write $R=R_N$, $\rho=\rho_N$, $L=L_N$, $S=S_N$, and $T=T_N$.
The N-step value of the least full-prefix source $R$ is a nonnegative
integer realizing the suffix. Hence for an integer $q\ge0$,

$$
\frac{3^S R+T}{2^N}=\rho+2^{L-N}q,
\qquad R=f_N+\frac{2^L}{3^S}q. \tag{1}
$$

If $1\le R\le H$, then

$$
\frac{3^S R+T}{2^N}\le\frac{3^S H+T}{2^N}<2^{L-N},
$$

so $q=0$ and $f_N=R$. Conversely, if $f_N$ is an integer in $[1,H]$,
then $3^S f_N+T=2^N\rho$ shows that it realizes the N-letter prefix.
Its state $\rho$ realizes the suffix, so $f_N\equiv R\pmod{2^L}$.
Both lie in $[0,2^L)$, and therefore $f_N=R$. This proves the stated
equivalence with full source integrality retained.

For the boundary law, extend the suffix to $w[N:L_{N+1}]$. Its least
residue is

$$
\widetilde\rho=\rho_N+2^{\ell_N}v,
\qquad 0\le v<2^\delta.
$$

After its first step, write the exact quotient division as

$$
\frac{3^a\widetilde\rho+a}{2}
=\rho_{N+1}+2^{\ell_{N+1}}k,\qquad a=w_N.
$$

The range of $\widetilde\rho$ gives $k=0$ when $a=0$ and
$k\in\{0,1,2\}$ when $a=1$. Substituting the definitions of $f$ and
$T_{N+1}$ gives

$$
f_{N+1}-f_N=\frac{2^{L_N}}{3^{S_N}}v
-\frac{2^{L_{N+1}}}{3^{S_{N+1}}}k. \tag{2}
$$

In particular a nonzero jump has size at least
$2^{L_N}/3^{S_{N+1}}$, since its remaining factor is the nonzero
integer $3^a v-2^\delta k$.

Suppose both candidates lie in $[1,H]$. Put $J=2^{L_N}/3^{S_N}$.
Then

$$
J\ge H+\frac{T_N}{3^{S_N}}+\frac{2^N}{3^{S_N}}>H.
$$

If $k=0$, equation (2) forces $v=0$. A zero jump on an odd step also
forces $v=k=0$: the equation $3v=2^\delta k$ requires $3\mid k$, and
$0\le k\le2$. Thus a nonzero surviving jump is an odd step with
$k=1$ or $2$. Expressing $f_{N+1}$ with denominator $3^{S_{N+1}}$, its
numerator is congruent to $-2^{L_{N+1}}k$ modulo 3, hence is nonzero
modulo 3. That denominator is therefore reduced, and is strictly larger
than the denominator of $f_N$, which divides $3^{S_N}$.

A fractional real survivor cannot return to an integer. This is a price
of a boundary change, not a statement forcing such a change.
