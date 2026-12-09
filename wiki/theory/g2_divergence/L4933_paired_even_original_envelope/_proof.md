---
name: theory/g2_divergence/L4933_paired_even_original_envelope/_proof
title: "Proof of L4933"
desc: "Actual even-step alignment retains both affine coordinates and every deposit; a finite future displacement charge forces a lower gain bound, and a cofinal bounded charge transfers divergence and complete depth."
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Proof of L4933

***

## Actual clocks and affine coordinates

Let $X_t=T^t n+1$, $Y_s=T^s m+1$ for two fixed positive ordinary originals.
Every positive integer orbit has infinitely many native even steps:
an infinite odd run would require an integer $z>0$ divisible by every
power of two. Use $t_0=s_0=0$; for $j\ge1$ these are the clocks immediately
after the $j$th even step. Set

$$
d_j=t_{j+1}-t_j-1,\quad d'_j=s_{j+1}-s_j-1,\quad
 e_j=s_j-t_j,\quad \delta_j=e_{j+1}-e_j=d'_j-d_j.
$$

Zero depths are allowed. Define the original gains
$P_t=3^{O_t}/2^t$, $Q_s=3^{O'_s}/2^s$. At these cuts $O_{t_j}=t_j-j$,
$O'_{s_j}=s_j-j$, whence

$$
\frac{Q_{s_j}}{P_{t_j}}=(3/2)^{e_j}. \tag{1}
$$

Fix an original affine representation $Y_0=a_0X_0+b_0$, $a_0>0$.
For example $a_0=Y_0/X_0,b_0=0$ always works. Retain its actual transport,
not a newly selected source. Each return has map
$z\mapsto3^dz/2^{d+1}+1/2$, giving

$$
a_{j+1}=a_j(3/2)^{\delta_j},\qquad
b_{j+1}=\frac{3^{d'_j}}{2^{d'_j+1}}b_j+\frac{1-a_{j+1}}2. \tag{2}
$$

Both coordinates and all count defects are retained. In particular
$a_j=a_0Q_{s_j}/P_{t_j}$, so the relative carry obeys
$Y_{s_j}/Q_{s_j}=a_0(X_{t_j}/P_{t_j})(1+\rho_j)$ with
$\rho_j=b_j/(a_jX_{t_j})$. A later change of representation must retain
its full multiplicative factor; (2) does not erase it.

## Exact complete-depth identity

Within an odd run, $3d-2$ times the elapsed clock decreases by five at
each step. Consequently each future maximum is at the current cut or a
later return cut. Substitution in the full future supremum gives

$$
D(T^{s_i}m)=\max\left(0,\sup_{j\ge i}\left[
3d_j-2(t_j-t_i)+3\delta_j-2(e_j-e_i)\right]\right). \tag{3}
$$

Define $E_i=\sup_{j\ge i}[3\delta_j-2(e_j-e_i)]$. Then

$$
D(T^{s_i}m)\le D(T^{t_i}n)+\max(0,E_i). \tag{4}
$$

This is an entire-future identity, with no fixed horizon. Input H2 gives
cofinal bounded-$D$ even cuts: from any bounded-$D$ cut, the next even
step is within its bounded current depth, and shifting forward by $h$
increases $D$ by at most $2h$.

## Finite future charge forces the lower displacement bound

Suppose the input depths $d_j$ have an infinite bounded subsequence and
$E_i<\infty$. Set $a=e_i-E_i/2$. The definition of $E_i$ gives

$$
3e_{j+1}-5e_j\le E_i-2e_i=-2a,\qquad
e_{j+1}-a\le\tfrac53(e_j-a). \tag{5}
$$

If $e_l<a$ at any $l\ge i$, iteration sends $e_j-a$ exponentially to
$-\infty$. Also $\delta_j\le2(e_j-a)/3$, whereas
$\delta_j=d'_j-d_j\ge-d_j$. Thus $d_j\to\infty$, contradicting the
bounded subsequence. Therefore

$$
e_j\ge e_i-E_i/2\quad(j\ge i),\qquad E_i\ge0. \tag{6}
$$

No ordinary integrality is used in (5)--(6); it is a statement about the
two sequences of nonnegative run lengths.

Normalize gains from the paired cuts $i$ to $j$ as
$P_{ij}=P_{t_j}/P_{t_i}$ and $Q_{ij}=Q_{s_j}/Q_{s_i}$.
Each native even step adds exactly $1/(2P_{il})$ or $1/(2Q_{il})$ to
the corresponding normalized completion. By (1) and (6),

$$
\frac{Y_{s_j}}{Q_{ij}}
 \le Y_{s_i}+(3/2)^{E_i/2}
       \left(\frac{X_{t_j}}{P_{ij}}-X_{t_i}\right). \tag{7}
$$

The right side retains every source deposit and is bounded when the
input diverges, by
[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|L4931's bounded original completion]].
That theorem also gives $P_t\to\infty$ for the ordinary divergent input.
One finite $E_i$ gives $Q_{s_j}\ge cP_{t_j}\to\infty$.
Positivity gives $Y_{s_j}\ge Y_0Q_{s_j}$, so the source has an unbounded
subsequence. A positive integer orbit with an unbounded subsequence cannot
repeat and hence diverges. If $E_i$ and input $D(T^{t_i}n)$ are bounded
along cofinal indices, (4) gives H2 of the same source. If that source
was originally cheaper than a global $J_9$ minimum in divergent H2,
this would contradict minimality. Acquiring it and bounding $E_i$ are
unproved arithmetic premises, not consequences of (1)--(7).

## A repair allowing negative displacement

Bounded $E$ is stronger than necessary at the level of formal tapes.
Input $(1^{82}0)^\infty$ and source $(1^{81}0)^\infty$ have
$e_j=-j$, $\delta_j=-1$, and $E_i=\infty$. Nevertheless their complete
return depths are 246 and 243. Their periodic rational origins are
negative, so they supply no ordinary positive source.

For actual originals the exact entire completion is

$$
C_m=Y_0+\frac12\sum_{j\ge1}\frac{(2/3)^{e_j}}{P_{t_j}}
    =Y_0+\frac12\sum_{j\ge1}\frac1{Q_{s_j}}. \tag{8}
$$

The distinct-integer counting estimate in
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's compression proof]]
is $\#\{t:x_t\le2^k\}\le4\,2^{\beta k}$, $\beta=39/40$,
for each finite nonrepeating ordinary positive ternary segment. Summing
dyadic shells, for $\alpha>\beta$ and $M\ge1$,

$$
\sum_{x_t\ge M}x_t^{-\alpha}
 \le \frac{4\,2^\alpha}{1-2^{\beta-\alpha}} M^{\beta-\alpha}. \tag{9}
$$

Indeed start the shell sum at $k=\lfloor\log_2M\rfloor$. The shell
$[2^k,2^{k+1})$ contributes at most $4\,2^\beta 2^{(\beta-\alpha)k}$;
rounding $k$ down costs at most $2^{\alpha-\beta}$.
Monotone finite-prefix limits give (9) on a divergent orbit.
By L4931, $X_t/P_t$ is bounded there, so $\sum_tP_t^{-\alpha}<\infty$.
Thus an actual eventually valid bound

$$
Q_{s_j}\ge cP_{t_j}^{\alpha},\qquad c>0,\quad39/40<\alpha<1 \tag{10}
$$

bounds (8) quantitatively. For divergence alone, any $\alpha>0$ in (10)
suffices by positivity and $P_t\to\infty$; $39/40$ belongs only to this
direct summation estimate. The formal 82/81 example satisfies exactly
$Q_j^{80}/P_j^{79}=(9/8)^j$, testing a negative displacement outside (6).
It does not supply (10) for a paid ordinary source. Full $D$ still needs
(3), including the negative input future score that (4) discards.

## Integrality, controls and remaining implication

The combinatorial identities also hold on formal tapes. The passage to
divergence and (9) uses distinct positive ordinary integer states and
positive ternary completion deposits. Native $3x-1$ in the natural
coordinate $z=x-1$ has negative even deposits, and its positive cycles
can have homogeneous gain greater than one. The ternary compression
estimate uses a threshold between $1/2$ and $\log_3 2$; the analogous
interval for native five is empty. No signed or quinary cycle is excluded
by this result. Exact native cycles and changed-map residuals are retained.

The unrestricted supplier of a cheaper original with convergence of (8)
and cofinal bounded (3) remains target-equivalent. The stronger finite-$E$
supply criterion is sufficient; no necessity or independently confirmed weaker
keystone is claimed. A finite list of successful cycle completions is
not a supplier at a hypothetical divergent minimum.
