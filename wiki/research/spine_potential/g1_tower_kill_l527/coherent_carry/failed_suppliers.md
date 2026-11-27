---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/failed_suppliers
desc: Exact failures and paid repairs of local floors, moving poles, and harmonic carry potentials, with their remaining integrality gap.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/failed_suppliers

***

The [complete-word sketch](_index.md) seeks an H1-forced lower
arithmetic excess. These tests remove specific unsupported suppliers;
they do not exclude every piecewise rational potential or every use of
growing quotient memory.

## Local quotient floors

For a length-$\ell$ suffix at time N, with least residue $\rho$, an
actual positive integer source has

$$
x_N=\rho+2^\ell q,\quad q\in\mathbb Z_{\ge0},\qquad
F_N(\ell)=\frac{2^N\rho-T_N}{3^{S_N}}
=M-\frac{2^\ell q}{\mu_N}\le M. \tag{1}
$$

The floor need not be either vacuous or exactly M. Source 27 at
$N=11,\ell=4$ has $x_N=91,\rho=11,q=5$ and
$F=13307/6561$, strictly between 1 and 27.
[[theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation/_index|L12609 gives the stronger failure of charging all positive floor changes]]:
even one-, two-, and three-block memories overdraw the original source
budget after its lift digits have already stabilized.

Paying all downward changes repairs the ledger. In particular the
running record $G_j=\max(1,F_{N_i}(\ell_i):i\le j)$ satisfies
$1\le G_j\le M$ and its logarithmic record charges telescope. But
this paid potential does not have the necessary H1 drift.

Here are five formal infinite words that test fixed m-block memory.
They are formal words, not asserted integer orbits:

| Word blocks | Indices | First-zero envelope in the tail |
|---|---|---|
| $1^i0^{v_2(3^i-1)}$ | $i\ge1$ | $3(i+1)-2v_2(3^i-1)$ |
| $1^i0^{g_i}$, $g_i=1$ for odd i and 2 for even i | $i\ge1$ | $3(i+1)-2g_i$ |
| $1^{15i+3}0(110)^{7i}$ | $i\ge0$ | $3i+52$ after the deep run |
| $1^{4i}0(10)^{2i}$ | $i\ge1$ | $4i+10$ after the deep run |
| $1^i0(10)^{\lfloor i/2\rfloor}$ | $i\ge1$ | $3i+1-4\lfloor i/2\rfloor$ after the deep run |

The third and fourth words are the patterns studied in L3448 and
L3506; only the displayed constructions and the following direct
calculation are used here. Deep-run head scores eventually decrease,
and the next deep head dominates the intervening shallow heads.
The displayed envelopes tend to infinity and increase along the
shallow interval. Equation (2) of the sketch therefore proves H1,
including all pd positions rather than only run heads.

For each family, depths and windows between a fixed number m of pd
heads have length $O(i)$, but $\log_2\mu_N\ge c i^2-O(i+\log i)$
for some $c>0$. For the last three families, the odd-count/length
pairs of a block are respectively

$$
(29i+3,36i+4),\quad (6i,8i+1),\quad
(i+\lfloor i/2\rfloor,i+1+2\lfloor i/2\rfloor).
$$

Their positive leading margins follow from
$3^{29}>2^{36}$, $3^6>2^8$ and $3^3>2^4$. The unit-reset gaps
are 1 for odd i and $2+v_2(i)$ for even i, so have size $O(\log i)$;
the alternating gaps are bounded. These estimates hold at every
clock, since a single block changes logarithmic multiplier by only
$O(i+\log i)$. They also make the sum of odd carry increments
$1/(3\mu_N)$ converge to a positive $\tau_\infty$.

For the fixed-m window, $0\le\rho<2^\ell$ now gives

$$
-\tau_N\le F_N(\ell)<\frac{2^\ell}{\mu_N}-\tau_N
\longrightarrow-\tau_\infty<0.
$$

The record therefore makes only finitely many increases. This defeats
that particular H1 supplier. It leaves potentials retaining additional
prefix arithmetic or genuinely increasing quotient memory open.

## Moving block fixed points

For each complete bank block let $p_j=3^{D_j},q_j=2^{K_j}$ and
$h_j=A_j/(p_j-q_j)$. The denominator is nonzero. Define
$Z_j=(b_j+h_j)/\mu_{N_j}$. Direct substitution in the full bank
identity gives

$$
Z_{j+1}-Z_j=2^{N_j+1}e_j
+\frac{h_{j+1}-h_j}{\mu_{N_{j+1}}}. \tag{2}
$$

After paying the changing pole, the sum of these increments is
exactly $r_n-r_0$. Equivalently
$Z_j-\tau_{N_j}-h_j/\mu_{N_j}=r_j$. On an expanding block,
$h_j>0$, so its positive terminal value cannot be discarded.
These identities expose the charge; they do not force a positive
remainder when the source digits are zero. A discrete quotient
inequality stronger than this identity remains unknown.

## Real floors without integer cells

Real feasibility alone cannot close a decreasing-multiplier branch.
The following explicit construction has H1, $\mu_N\to0$, and
$x_N+1\ge2^{d_N}$ for a single positive real source, while its
prescribed word is not that source's integer parity word.

Start with $x_0=15$, $y_0=x_0+1=16$, level $d=4$ and $\mu_0=1$.
At a run head maintain $2^d\le y<2^{d+1}$. Apply $1^d$ and put
$z=(3/2)^d y-1$. Choose the next level $e\in\{d,d+1\}$ and the
unique integer $g\ge1$ such that

$$
2^g(2^e-1)\le z<2^{g+1}(2^e-1).
$$

Apply $0^g$. Then $y'=z/2^g+1$ lies in $[2^e,2^{e+1})$, and
$\mu'=\mu3^d/2^{d+g}$. Stay at level d until the run-head
multiplier is at most $2^{-2d}$, then move to $d+1$ once.
Every plateau is finite. Indeed

$$
\frac{\mu'/y'}{\mu/y}
=\frac{(3/2)^dy}{(3/2)^dy+2^g-1}
\le\frac{1}{1+2^{-d-3}},
$$

because $2^g>(z)/(2(2^d-1))$ on a constant-d plateau and
$2^g-1\ge2^{g-1}$. This gives a strict contraction depending only on
d, while y stays in its fixed level interval. The stated weaker
constant suffices. The selected g differs from $d\log_2(3/2)+d-e$
by a bounded amount. Consequently all-clock multipliers tend to
zero after the threshold at each level, despite the intervening odd
expansion. Deep-run head scores decrease, and the first-zero
envelopes $3e-2g$ tend to infinity, proving H1.

Throughout each run, the prescribed remaining depth is at most the
real lower bound on y. Thus its archimedean source-floor supremum is
exactly 15, attained at the initial head. But the first block is
111100 and leaves $x=20$; the next prescribed letter is 1 although
20 is even. This is an exact counterexample only to a real-floor
argument. For an actual divergent integer orbit, the reciprocal
bound in the sketch already excludes $\mu_N\to0$.

## Harmonic payment, terminal credit, and ranking slack

The full-gap method is already the carry mechanism of
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195, used here with its complete intervening words]].
In x coordinates a packet consists of the maximal non-pd interval
before a pd run head q and the pd odd prefix of its run. Write
$x_q=2^du-1$ with positive odd integer u and set $a_0=15/16$.
The preceding gap has length at most $3d/2$. From
$y_{k+1}\le(3/2)y_k$ and $x_k\ge y_k/2$,
the sum of $1/(3x_k)$ over its odd letters is at most
$2(\sqrt{27/32})^d/u$. The pd odd prefix contributes at most
$2/(2^du)$. Since $\sqrt{27/32}<15/16$, the full packet costs
at most $4a_0^d/u$.

At head j put $z_j=a_0^{d_j}/u_j$ and retain terminal credit
$t_j=2z_j$. The complete transition estimate is

$$
\Delta\log(M+\tau_{N_j})+\Delta t_j\le4z_{j+1}.
$$

It pays the old head's pending pd prefix by $t_j$ and the next gap
by $2z_{j+1}$. Including the initial prefix gives

$$
\log\frac{M+\tau_{N_j}}M+t_j\le A_j\le W_j,
\quad A_j=4\sum_{k\le j}\frac{a_0^{d_k}}{u_k},
\quad W_j=4\sum_{d\ge1}a_0^d H_{n_d(j)}. \tag{3}
$$

Here $n_d(j)$ counts heads of depth d and $H_n=\sum_{i=1}^n1/i$.
On a nonrepeating integer orbit, units at any fixed depth are distinct
positive integers, so their reciprocal sum is at most the harmonic
sum. The nonnegative ranking slack $W_j-A_j$ is essential: units
at depth one along the source-seven orbit arrive as $7,3,1$.
The third reciprocal is 1, exceeding the new harmonic increment
$1/3$, even though $1/7+1/3+1\le H_3$. The harmonic inequality is
global over the prefix, not a valid per-packet replacement without
slack.

Under H1 each fixed depth occurs finitely often. Splitting at a fixed
depth cutoff and then letting that cutoff grow gives
$W_j/\log(j+2)\to0$, recovering the subpolynomial mechanism. It
does not give a finite total W. For the formal word

$$
\prod_{d\ge2}(1^d0)^{m_d},\qquad m_d=2^{2^d},
$$

all run heads are pd, their scores decrease, and the first-zero
envelope is $3d'-2$, where $d'=d$ or $d+1$. Thus H1 holds. The
multiplier grows exponentially in clock time, so $\tau$ is bounded,
but

$$
a_0^d H_{m_d}\ge(15/8)^d\log2,
$$

and W diverges. This symbolic example prevents replacing H1's finite
occupation of each depth by a finite harmonic price.

## Exact remaining problem

Finite stopping-depth payments also need a genuine source-height
argument. If $\sigma_V(M)$ is the first pd time of depth at most V,
then $\sigma_5(2553)=19>\operatorname{bitlength}(2553)+5=17$ and
$\sigma_1(5673)=47>(5/2)\operatorname{bitlength}(5673)$.
The checker uses each witness's full future. These examples refute
those proposed coefficients, not every bound
$\sigma_V(M)\le C_V\operatorname{bitlength}(M)+D_V$.
A uniform bound at one fixed V would itself imply L527 by applying
it at late orbit positions; it is not supplied by the envelope.

The real-floor example, the rational completions of
[[theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_index|L12608]],
and the formal expanding families each omit a different part of
integer-source coherence. None is a divergent positive integer H1
orbit. They show where the tested arguments need that coherence.
The surviving question is whether exact quotient eligibility, rather
than upper carry bounds alone, forces an unbounded lower payment in
the expanding bounded-carry regime. The relay cell in the main sketch
is a concrete first restriction; its eventual avoidance and the
unsaturated case remain open.
