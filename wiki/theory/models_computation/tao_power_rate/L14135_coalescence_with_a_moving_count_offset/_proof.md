---
name: theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_proof
desc: |
  Read the comparison from the low bits. Reflect the walk at
  its moves for the lower bound. A short initial run reduces
  the normalized intercept before applying the uniform limit.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
we use `pair_low_digits` in `paper/parts/p02_two_starts/pair_law.tex`
and the integer case of `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
We derive that case from the intermediate estimates there.

## The two counts

We use the residue property of the
[[../library/terras_1976_stopping_time_problem/theorem_1_2|parity coding of Terras]],
proved in `lemma_parity_bijection` in the paper's conventions.
Changing $x$ by $2^m u$ changes $y$ by $3^d2^m u$.
Both parity words through $m$ remain fixed. Indeed the
difference on each path stays even before time $m$ and is
multiplied by $1/2$ or $3/2$ at each step. The increments
at time $m$ are therefore
$$
 3^{J_m(x)}u,\qquad 3^{d+J_m(y)}u .
$$
They agree whenever the adjusted counts agree. When the
counts disagree the pair already fails the test. Thus the
test depends only on $x\bmod 2^m$, as in `pair_low_digits`.
Every allowed interval supplies all residues once, giving
$m$ independent fair bits in order from the lowest.

Number the paths $y,x$ in that order. Their adjusted counts are
$p_1(t)=d+J_t(y)$ and $p_2(t)=J_t(x)$. Write $D_t=p_1(t)-p_2(t)$.
With $A$ the index of the larger count, taking $A=1$ at a tie,
and $X_1=T^ty$, $X_2=T^tx$, set
$$
 B_t=X_A-3^{|D_t|}X_{3-A},\qquad
 \Gamma_t^2=\frac{|B_t|}{1+3^{|D_t|}},\qquad \Gamma_t\ge0 .
$$
These are `def_pair_chain` with exponents $d,0$ and shifts
$I,0$. In particular $D_0=d$, $B_0=I$, and even at a tie the
intercept is integral. Let $\tau$ be the first time $D_t=B_t=0$,
with value infinity if absent. Thereafter the sites stay equal
and the counts have identical increments, so $p_m=\Pr(\tau>m)$.

## Uniform bounds

By `two_paths_common_bits_integer` the failure probability from
an integral intercept with $m\ge1$ fresh bits is at most
$$
 \frac{C}{\sqrt m}
 \left(1+|D_0|+\sqrt{\ln(2+\Gamma_0^2)}\right)
$$
for an absolute $C$. Here $\ln(2+\Gamma_0^2)=h$, giving the
upper bound for either sign of $I$.

For the lower bound use `eng_pair_chain`, proved in the same
section. Given the bits so far, the next parity of the path
with smaller adjusted count is fair, taking path two at a tie.
The other parity differs exactly when $B_t$ is odd. Thus the
decision whether $D$ moves is made before seeing the sign of
the move. We may draw the successive move signs from a simple
symmetric walk, using separate fair bits at holds.

For $d>0$ the gap starts at $d$. For $d=0$ we have $I\ne0$.
Each hold at a tie sends $B$ to $3^e B/2$ for the common
parity $e$, preserving nonvanishing and removing one factor
of two. The first move is at step $1+\nu_2(I)$. If this is
later than $m$, failure is certain. Otherwise the gap after
this move has absolute value one. Orient it positively and
use fresh signs for subsequent moves.

In both cases, starting at $k=\max(1,d)$, avoidance of zero
for $m$ moves suffices. At most $m$ signs can be used by the
deadline, and unused signs can be sampled independently.
For a simple symmetric walk $S$ from zero, the reflection
principle and the central binomial estimates in
`paper/parts/p07_machinery/probability_and_analysis.tex`,
`lem_reflection_zeros` (i), give
$$
 p_m\ge\Pr\left(\min_{0\le r\le m}S_r>-k\right)
     =\Pr(-k<S_m\le k)\gg\min(1,k/\sqrt m).
$$
Since $2k\ge1+d$, this proves the lower bound.

## The moving gap

Suppose $d/\sqrt m\to a<\infty$ and $h=o(m)$. The upper
bound gives the limit for $a=0$. Let $a>0$. With $\mathcal F_t$
the bits read by time $t$, `eng_pair_chain` gives
$$
 \mathbb E(\Gamma_{t+1}\mid\mathcal F_t)
      \le\kappa\Gamma_t+1,\qquad
 \kappa=\frac{1+\sqrt3}{2\sqrt2}<1 .
$$
The fair or zero increments of $D$ have conditional mean zero
and magnitude at most one. Hence $\mathbb E(D_t-d)^2\le t$.
Run for
$$
 s=\left\lceil\frac{\ln(2+\Gamma_0)}{\ln(1/\kappa)}\right\rceil
      =O(1+h)=o(m)
$$
steps. Iterating the drift bound gives
$\mathbb E\Gamma_s\le1+(1-\kappa)^{-1}$. Put $r=m-s$.
Then $D_s/\sqrt r\to a$ in probability by the second moment
bound, and $\Pr(\Gamma_s>r)=O(1/r)$.

Thus with probability tending to one we have
$0<D_s\le(a+1)\sqrt r$ and $\Gamma_s^2\le r^2$.
On these data coalescence has not occurred. The intercept
is integral, and conditionally on $\mathcal F_s$ there are
$r$ fresh bits. For any fixed $C\ge\max(2,a+1)$ these data
meet the hypotheses of `two_paths_common_bits_order`, which
gives uniformly
$$
 \Pr(\tau>m\mid\mathcal F_s)
      =\operatorname{erf}(D_s/\sqrt r)+o(1).
$$
The conditional probabilities are bounded by one. Averaging
and using continuity gives the limit $\operatorname{erf}(a)$.
