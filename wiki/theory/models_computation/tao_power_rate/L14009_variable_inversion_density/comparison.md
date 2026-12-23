---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/comparison
title: "The reverse chain and the cost of observing both counts"
desc: |
  Stationary reversal gives product moments and the cost of the
  first count. Two binary likelihood inequalities are inputs.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T20:57:32Z
---

# The reverse chain and the cost of observing both counts

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

This page states the binary comparison input and derives the other
probability estimates used in the [adaptive count](adaptive.md).
All entropies are in bits. Units are relative to three.

## Stationary reversal

Use the columns $w,h$ in the [stationary table](evidence/assets/stationary.txt),
indexed from zero modulo $3^7$. Normalize both by the mean of the first
column on units. The forward probability of a mark is $p_1(x)=h(x)/w(x)$
and $p_0=1-p_1$. Both columns vanish on nonunits, and $h$ depends
only on six trits. For each unit $y$,
$$
 w(y)=w(2y)-h(2y)+3\mathbf1_{y\equiv2\bmod3}h((2y-1)/3).
$$
The skip permutes units and the forward mark triples density on its
image. Thus this identity gives stationarity. In reverse, go to $2y$
or $(2y-1)/3$ with probabilities proportional to the two terms on
the right. For a reverse segment starting at $x$ and ending at $v$
with $k$ marks and product $D$ of the forward mask probabilities,
the probability telescopes to $3^k D w(v)/w(x)$.

## Observing the first count

Run 60 reverse steps to $A$, then $t$ to $U$, with mark counts
$J,K$ respectively. For any stage input $\mu$, let $P_j(x)$ be the probability of $j$
marks in 60 **forward** steps starting at $x$, and put
$H=\sum_j\max_x P_j(x)$. Stationary reversal gives joint reference
density $w(x)P_j(x)$ for $(A,J)$. By data processing and the chain
rule,
$$
 D_w(A\mid J)\le D_w(\mu)+H_2(J)+\mathbb E\log P_J(A)
 \le D_w(\mu)+\log H .
$$
The last inequality compares the distribution of $J$ with
$\max_xP_j(x)/H$. The [small recursion](evidence/util/adaptive.py) gives $\log H<.03$.
It starts with count zero at duration zero and averages the skip and
mark terms, reducing the required count on a mark. The forward
state only uses seven trits. Each operation rounds up on the
$2^{-40}$ grid.

Here $D_w$ is divergence from the stationary law, averaged over
any conditioning variables. Given $J$, the trits of $A$ above the original precision are still
uniform by the affine bijection for each mask. Use the usual binary
comparison conditional on $J$. In the last entropy test for fixed
$J$ take the density of $U$ **given both $J$ and $K$**, evaluated
at $U$, relative to $w$. This is legitimate because the lattice
estimate first fixes a candidate $k$ and the reference endpoint,
then integrates over that endpoint with law $w$. For each $k$ its
density integrates to one, with the constant one used at null counts.
The count weight is unchanged. This modification does not condition
the binary predictors or the reverse estimates on the active count.

Average over $J$ before applying the joint bound on the startup,
shift and density at $A$. The unconditional law at $A$ and the
conditional reverse transitions from it are unchanged.

## The binary comparison input

Use the label and displacement of the [active steps](adaptive.md).
Here $U$ denotes the endpoint called $V$ there. Conditional on $J$
and the label, the actual law chooses the binary word $W$ and runs
the reverse transitions from $A$. The comparison starts at $U$ with
density $w$. It reads in forward order. The following bounds on the
cost of changing the binary law are hypotheses of this proof.

Let $K$ count marks in the $t$ steps. In the comparison experiment
start at $U$ with density $w$, draw $G$ uniformly modulo six, and
generate the word and masks in forward order from the low binary
end. Use $G\bmod2$ in the pair rule below.
On actual paths take $G=K\bmod6$. The first 109 positions in
actual order are singleton positions. At the last 34 positions
in forward order, use the forward mask probabilities conditioned
to finish at count $G$ modulo six, before imposing fair XOR.

More precisely, let $x_e=(3^e x+e)/2$ and
$p_e(x)$ be the original forward probabilities. Put
$$
 F_0(x,j)=\mathbf1_{j=0},\qquad
 F_m(x,j)=\sum_{e=0,1} p_e(x)F_{m-1}(x_e,j-e)
$$
on units modulo $3^7$ with $j$ modulo six. At $m\le34$ remaining
positions, when $c$ marks have already appeared, use
$$
 q_e(x)=\frac{p_e(x)F_{m-1}(x_e,G-c-e)}{F_m(x,G-c)}.
$$
Null states can be assigned the ordinary rule. Every starting
state for the 34 steps has positive probability of each residue,
and every actual path uses positive denominators. For the singleton
with sign $\sigma$ and predictor bias $z$, the joint reference mass
is
$$
 \frac{(1+\sigma z)q_e(x)}{2(1+\sigma z(1-2q_{1-e}(x)))} .
$$
If the mask is forced, give each bit mass $1/2$ with that mask
and zero with the other mask. For $|z|<1$ the formula already
gives these values. Use the same values by continuity when
$|z|=1$, keeping $q_e(x)$ fixed. This includes the last position
of a bridge with a deterministic predictor.
Each XOR class still has mass one half. The product of the $q_e$
on the actual path equals the product of the original probabilities
divided by $F_{34}(x_*,G-c_*)$, evaluated on entry to the segment.
Thus the extra log likelihood from the choice of $G$ and the change
of the baseline mask law is at most
$$
 \log 6+\log\max_{x,j}F_{34}(x,j)
 \le\log 6+\log(6076074264221/2^{45})<\log 6-2.5337 .
$$


For pairs outside the singleton region let $j$ be the two-bit
word and $u,v$ the mask. At a fixed prefix choose a strictly
positive predictor $\widehat P$ on words. Put
$$
 Y=j-(-1)^{G-c-2}u-2v\bmod4 .
$$
Use joint mass proportional to $\widehat P(j)p_u(x)p_v(x_u)$
within each value of $Y$, assigning each such value mass $1/4$.
This is the uniformity used for the shifted integer. At singletons
the sign is $(-1)^{\rm bit}$ and $z$ is the predictor's mean sign.

Here is the precise inequality needed. Let $\mathbb P,\mathbb R$
be the actual and comparison laws including the label, $J$, endpoint,
word, masks and guess. They have the same marginal on label and $J$.
Write $\Delta=t-H(W\mid O,J)$, $S=2^{-t}N_t$ and
$$
 R(y)=.15y+.58(y-.5)_++ .76(y-1)_++1.5(y-1.5)_+.
$$
For $2500\le l\le11748$, $t=\lceil1.585(l-1)\rceil+10$ and
each input law uniform above $l$ trits, assume predictors giving
$$
 \begin{aligned}
 D(\mathbb P\Vert\mathbb R)
 &\le \log(2\cdot3^l/3)-\mathbb E\log w(A)+\log6-2.5337\\
 &\quad +.154\Delta+.000226t+.662807+.098651+\mathbb E B(A),\\
 \mathbb E[B(A)+R(\log(1+S))-.846\log w(A)]&\le 8.11162-.846 .
 \end{aligned}
$$
Here $B(A)$ can depend on the low eight trits. Equivalently it
suffices to assume the sum of these inequalities after eliminating
$\mathbb E B(A)$. In the first line the cylinder term follows
by fixing $O,W$ and reversing the stationary path. For the
remaining terms the intended calculation charges the first 42
positions jointly, positions 43 to 109 by $.662807$, and at most
two unpaired positions by $.098651$. Averaging the two pair offsets
with coefficients $.186,.122$ and cost $.000452$ per pair gives
the displayed slope and linear term. In the second inequality
one averages the combined costs through the 60 reverse transitions
before taking the supremum. The [grid calculation](evidence/util/hinges.cpp) bounds the sum
with $.846\log(2/w(A))$ in place of $-.846\log w(A)$ by
$8505647/2^{20}<8.11162$. The subtraction of $.846$ converts
between the two forms. The factor two in the unit cylinder is
a separate cost. The numerical check assumes the predictor
and interpolation bounds used to construct the grid.

For clarity, to pass to the stage bound apply
$\mathbb E_{\mathbb P}\log g\le D(\mathbb P\Vert\mathbb R)+
\log\mathbb E_{\mathbb R}g$. Take $g$ to be the compatibility
indicator times the conditional output likelihood relative to
$w$, the count weight and the displacement weight $\Phi$. The
reference expectation is at most
$2.27745\sum_jq(j)/(6\cdot3^l)$ by the [lattice bound](adaptive.md).
The term $-\log w(A)$ combines with the $.154$ part of the input
deficit to give $-.846\log w(A)$. Apply the second inequality
after averaging over $J$. This works at any finite output precision.

## Product moments

For $s\ge160$ steps from any unit, let $K_s$ be the mark count
and $D_s$ the product of forward probabilities. The [product
calculation](evidence/util/products.cpp) gives
$$
 \begin{aligned}
 \mathbb E2^{.04K_s}&\le1.08\,2^{.012130s},&
 \mathbb E D_s^{.07}&\le1.09\,2^{-.06092s},\\
 \mathbb E2^{.016K_s}&\le1.03\,2^{.00481840s},&
 \mathbb E2^{-.016K_s}&\le1.016\,2^{-.00474030s}.
 \end{aligned}
$$
Start with ones on 17-trit unit classes. At each step multiply
each reverse transition probability by the one-step factor
inside the expectation. On a mark take the maximum over the three
possible high trits. Divide the sum by the corresponding entry of
$(2165615541,2058690774,2154667934,2140439185)/2^{31}$, bounded
above by the stated exponential base. Round coefficients and
updates upward on the $2^{-31}$ grid. The [coefficients](evidence/util/products.py)
use integer power comparisons for roots. At steps $74,75,88,88$
respectively the vector is at most its predecessor and its maximum
is within the prefactor. Monotonicity gives the bounds thereafter.
