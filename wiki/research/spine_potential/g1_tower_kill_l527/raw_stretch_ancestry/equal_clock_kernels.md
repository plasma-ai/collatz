---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/equal_clock_kernels
title: A paid dyadic-coefficient interface for equal generalized clocks
desc: Complete denominator clearing extends the short-kernel price to a sparse dyadic series, without supplying cheap modular escape or a lattice comparison.
created: 2026-10-28T20:41:00Z
updated: 2026-10-28T20:41:00Z
---

# A paid dyadic-coefficient interface for equal generalized clocks

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|Complete ancestry sketch]]

Consider the generalized path $2^{K_i}m_{i+1}=3^{K_i}m_i+1$, with
$K_i=i+2+\mathbf1_{\{i\text{ is a positive power of two}\}}$ and
$H_i=\sum_{h<i}K_h$. Define

$$
F_{\rm eq}(z)=\sum_{i\geq0}2^{-K_i}z^{H_{i+1}}.
$$

Its value at $2/3$ is $\sum_i2^{H_i}/3^{H_{i+1}}$. If one ordinary
integer $M=m_0$ supplies every integral endpoint, exact unrolling and
dyadic convergence give $F_{\rm eq}(2/3)=-M$. Generalized equal clocks
are not asserted to be actual raw Collatz words. This interface gives
no generalized-path loss theorem.

## Complete denominator price

The coefficients are dyadic rationals, so the integral-coefficient
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|weighted theorem]]
does not apply verbatim. At a nonzero degree $k=H_{i+1}$,
$v_2(c_k)=\log_2|c_k|=-K_i=-O(\sqrt{k})$.
All denominators through degree $N$ divide $2^{t_N}$, where
$t_N=\max_{H_{i+1}\leq N}K_i=O(\sqrt N)$, taking zero if empty.

Fix $\rho\in(\log_2 3-1,1)$, $m=\lfloor\rho n\rfloor$, and
use $n$ unknowns $q_0,\ldots,q_{n-1}$. Impose $[z^k]\,(QF_{\rm eq})=0$
for $n<k\leq n+m$. Clear each row's full dyadic denominator and then
its entire integer gcd. Entries have size $2^{O(\sqrt n)}$.
Pigeonhole on a box of integer vectors gives a nonzero kernel $Q$ with
$\log_2\|Q\|_\infty=O(\sqrt n+\log n)=o(n)$: there are $n-m$
free counting dimensions and at most $(2nB\|Q\|+1)^m$ row images
when the entry bound is $B$.

Set $P=[QF_{\rm eq}]_{\leq n}$ and $N=n+m+1$. The integer coordinates
are exactly

$$
(a,b)=2^{t_n}3^n(P(2/3),Q(2/3)).
$$

Triangle estimates for the finite head and the complete infinite tail give

$$
\log_2(|a|+|b|)\leq n\log_2 3+\log_2\|Q\|_\infty
 +O(\sqrt n+\log n),\qquad
v_2(a+bM)\geq N+t_n-O(\sqrt N).                     \tag{1}
$$

The tail bound follows since each product term at total degree $k\geq N$
has valuation at least $k-O(\sqrt k)$, uniformly over coefficient
positions. Thus the short-vector linear surplus is
$(1+\rho-\log_2 3)n-o(n)$. The entire gcd of $(a,b)$ is removed
when using (1); odd content improves the surplus but cannot remove an
exact root. A zero pair is not silently declared useful.

## Rank and the remaining modular selection cost

Because $\deg Q\leq n-1$, $3\mid b$. The sufficient condition
$2^{t_n}[z^n]\,(QF_{\rm eq})\not\equiv0\pmod3$ makes $a$ a
ternary unit and excludes every integer root. Pigeonhole does not ensure
this condition at small height.

Some integral vector meets it cofinally. Here is the exact residue proof.
Reduce the dyadic coefficients modulo three. They have infinite support
and gaps tending to infinity, so this reduced series is nonrational.
If the augmented rows $k=n,\ldots,n+m$, with columns $0,\ldots,n-1$,
are dependent, reversing a nontrivial row relation yields a nonzero
polynomial $W$ of degree at most $m$ such that
$WF=R+O(z^{n+m+1})$, with $\deg R\leq m$. Indeed, for relation
coefficients $\lambda_s$, take $W=\sum_{s=0}^m\lambda_sz^{m-s}$;
its coefficients in degrees $m+1$ through $n+m$ vanish by that relation.
Remove a common initial $z^e$ and put $D=m-e$. Numerator and
denominator degrees are at most $D$, with matching order $n+D+1$.
Consecutive deficient orders then have cross-product degree at most
$D_n+D_{n+1}$ and larger vanishing order, exactly as in the
[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_proof|rank proof]].
Eventual deficiency would force rationality, a contradiction.

At a full augmented-rank order the ordinary $m$ rows have rank $m$
modulo three, and the head is independent. After clearing dyadic
denominators their Smith invariant factors are ternary units. Their
integer kernel therefore maps onto the modular kernel: in Smith
coordinates, the first $m$ coordinates must be zero and the remaining
coordinates lift freely. Some integral kernel vector has a nonzero head.
This proves existence, with no bound on the lift's size. Cofinal rank
two over $\mathbb Q$ also follows from L10449 with $\epsilon=1$.

The missing input is a cheap such vector, or another cheap pair outside
the fixed source-root line. There is no asserted containment or
bounded-index comparison between this evaluated image and a two-window
source lattice. Such a comparison would itself require proof and would
still not follow from the coefficient price alone.

## Exact finite calibration and controls

One unchanged 354-bit integer realizes all tested finite generalized
resets. The reconstruction retains every denominator, whole row gcd,
evaluated gcd and complete tail bound. At $\rho=4/5$ it gives:

| $n$ | Kernel nullity | Retained coefficient bits | Leading-unit vectors | Best conservative primitive surplus |
| --- | --- | --- | --- | --- |
| 24 | 5 | 5–6 | 3 | -5 |
| 48 | 10 | 8–9 | 6 | -5 |
| 64 | 13 | 10–11 | 7 | -5 |
| 96 | 20 | 10–11 | 9 | 3 |
| 128 | 26 | 13–14 | 18 | 5 |

These are reconstructed vectors, not a global shortest-vector certificate
or an eventual selection theorem. The finite realizer is not an infinite
source. Native negative toll changes the source form's sign. Replacing
three by five changes the unweighted linear margin to
$1+\rho-\log_2 5<0$. This interface supplies no quinary exclusion.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/_index|retained exact evidence]]
reconstructs the stated finite domains. All assertions here are at author
standing; the full target L527 remains open.
