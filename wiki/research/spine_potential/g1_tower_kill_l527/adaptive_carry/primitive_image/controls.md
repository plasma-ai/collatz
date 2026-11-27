---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/controls
desc: Actual cycle and seed-seven root checks, formal H1 test families, and a sparse positive integer non-word control for the weighted supplier.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/controls

***

## Roots, signs and multipliers

The admissible seed-seven zero of
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451's affine certificate]]
is exactly $\Delta(s)=9(s-7)/4096=9(m-1)/512$ with
$m=(s+1)/8$. Its four reset windows have
$(d,g)=(3,1),(1,2),(1,3),(1,1)$. They do not meet the common
one-zero macro hypothesis of the positivity argument. Saturation,
rank and a change of bank do not remove this root.

The actual cycles used in the global-kernel test are
$(a,\eta,x,w)=(3,1,1,10),(3,-1,5,110),(5,1,1,11000)$.
Their transformed seeds $y=(a-2)x+\eta$ are $2,4,4$.
At $n=20,N=38$, every certificate in the full kernels evaluates to
zero; the kernel dimensions are 20,19,19. There is no finite nonzero
valuation bit. The evidence checks the cycle transitions as well as
the complete kernel evaluations.

The one-zero positivity lemma requires positive deposits and
$\mu\ge2$. Cycle 10 has $\mu=3/4$; cycle 110 has
$\mu=9/8$ and negative deposits; cycle 11000 has three zeros and
total multiplier $25/32$. None satisfies its hypotheses. The lemma
can also hold for some one-zero words at multiplier five, but supplies
neither a height nor an occurrence theorem there.

For $3x-1$ the weighted recurrence is $2W_j=3W_{j-1}-c_j$;
the positive-carry domination fails. At multiplier five the norm is
$\sum_i|p_i|2^i5^{n-i}$ and $y=3x+1\equiv1\pmod3$.
Recomputing its residue and weighted reduction at $n=200$ gives
selected best exact margins in $(-62,-61),(-53,-52),(6,7),
(-26,-25),(-25,-24)$ on the five families below. The positive
burst margin is still below $\log_2(201)$. These finite comparisons
are not a universal five-map bound.

## Formal word families

The gap-one binary-digit ramp has $d_0=4$ and
$d_{i+1}-d_i=1+\operatorname{parity}(\operatorname{popcount}(i))$.
The arithmetic ramp has $d_i=4+i$. The prescribed shallow bursts are

$$
1^{d_i}0(10)^{b_i},\quad d_i=16+i,\quad
b_i=\left\lfloor\frac{3(d_i+1)-\lceil\sqrt{d_i}\rceil-2}{4}\right\rfloor.
$$

Their clearance $3(d_i+1)-2-4b_i$ lies between
$\lceil\sqrt{d_i}\rceil$ and that quantity plus three. The
gap-one density profile uses blocks
$1^{4s}0(10)^{3s-\lceil\sqrt s\rceil}$ for $s\ge1$.

Irregular bursts use $d_i=16+i$ and
$Q_i=\lceil\sqrt{d_i}\rceil+8$. After each deep zero, append
depth-one or depth-two blocks while the gap count remains at most
$G_i=\lfloor(3(d_i+1)-Q_i)/2\rfloor$. Start the used gap at one.
The deterministic selector starts at 1729, updates
$z\leftarrow1103515245z+12345\bmod2^{31}$, and chooses
$\ell=1+(\lfloor z/2^{16}\rfloor\bmod2)$. Stop the shallow
block when its next $\ell+1$ would exceed $G_i$; the selector state
continues into the next block. Clearance lies in $[Q_i,Q_i+5]$.

In the burst profiles the next deep anchor dominates every intervening
shallow anchor; successive deep anchor scores decrease. Only deep
runs contain late pd times, and their minimum pd depth tends to
infinity with clearance. These are formal H1 words with unbounded
shallow bursts, not positive integer realizations. The deterministic
definitions are reproduced in the evidence helper.

## Sparse positive integer non-word

Positivity and lacunary coefficients alone cannot give the supplier.
Put $u_0=1$, $p_j=j(j+1)/2$, and define

$$
c_{p_j}=2^{j+1}\left(\left\lfloor\frac{3u_{p_j-1}}{2^{j+1}}\right\rfloor+1\right)-3u_{p_j-1},
\qquad c_k=0\quad(k\notin\{p_j\}),
$$

with $u_k=(3u_{k-1}+c_k)/2$. At $p_j$ the state is divisible
by $2^j$, paying for the $j$ zero-carry steps before the next
injection. All states are positive integers and
$0<c_{p_j}\le2^{j+1}$. The real series
$f(2/3)=\sum c_k(2/3)^k$ converges. The recurrence gives
$2+f(2/3)=0$ in $\mathbb Q_2$ by multiplying the integral state
identity by $2^{k+1}/3^k$ and taking the dyadic limit.

For every nonzero certificate at seed $Y=2$, the positive recurrence
and the convergent real sum give the universal bound

$$
2^\nu\le\bigl(2+f(2/3)_{\mathbb R}\bigr)D_n(P).
$$

Thus unbounded weighted margin is impossible on this model, regardless
of lattice reduction. It is not an actual word: its coefficients have
$c_1=1,c_3=7$, so $1+\sum_{k\le3}c_k=9$ is not a power of two.
The actual-word rule $1+\sum_{k\le j}c_k=2^{E_j}$ must enter a
successful bound quantitatively. Long coefficient gaps, positive
integer states and a nonzero parity functional by themselves are
insufficient.
