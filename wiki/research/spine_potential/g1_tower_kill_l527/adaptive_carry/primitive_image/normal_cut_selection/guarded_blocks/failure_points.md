---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/failure_points
desc: "Exact failed implications, their mathematical counterexamples, and the input each repair still needs."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/failure_points

***

These obstructions have the stated scope. None refutes L527, and
none turns a negative sample into a universal height bound.

## Finite information and root guards

A parity prefix determines its kernel, norm, source lattice and unguarded
minima. A root-excluded minimum also names $M$ and need not be invariant
as $M$ varies in the same cylinder. At $M=63728127$, $N=152$, $H=232$,
the unguarded first form is $(1,-M)$. Replacing $M$ by $M+2^{232}$
keeps the coefficient prefix and frontier but makes that form nonzero.
The old exclusion therefore cannot be transferred as a prefix-only guard.
In contrast, $3\mid a,3\nmid b$ excludes every integer root uniformly.
Finite-prefix lower estimates can still exclude one integer if they are
proved cofinally; L3204–L3205 supply an explicit example.

A nonroot single minimum need not compare to an independent-pair minimum.
For $M=1$, $Q=2^H$, put

$$h_H(a,b)=Q^2|a-(a+b)/Q|+|a+b|/Q.$$

On the frontier write $k=(a+b)/Q$. The nonroot primitive odd direction
$(a,k)=(1,1)$ costs one, giving gain $Q$. Any independent direction
has $a-k\ne0$ and costs at least $Q^2$; the root $(1,0)$ attains this
bound. Thus the paired gain is $1/Q$. This is an abstract norm model,
not an asserted carry-norm counterexample. L3206 compares two paired
problems; it does not assert the false single-to-pair comparison.

## Non-telescoping penalties

Take $Q_j=2^{j+1}$, $\rho_j=1$ and
$h_j(a,b)=Q_j|a|+\beta_j|a+b|$, where
$(\beta_0,\beta_1,\beta_2)=(L,1/L,L)$, $L>1$.
The source norms are $g_j(w)=|w_1|+\beta_j|w_2|$ and the two exact
block costs are $1,L^2$. The endpoint anisotropy ratios are all $L$,
but the sum of the two persistence penalties is $2\log_2 L$.
There is no constant telescope from endpoint shape alone.

Always retain the exact slack
$\kappa_{nm}=C_{nm}G_{\rm pair}(m)/G_{\rm pair}(n)\ge1$:

$$\prod C=\frac{G_{\rm pair}(n_0)}{G_{\rm pair}(n_k)}\prod\kappa.$$

L3206 supplies a repair by paying the old norm minimum before selecting
the next endpoint. It still needs a cofinal arithmetic gain estimate.

## Zero runs and density

A depth-$d$ run at odd ordinal $J$ gives
$c_{J+1}=\cdots=c_{J+d-1}=0$. If $c_J\ne0$, then for
$w\le d$, $J-w+1\ge0$,

$$\det(c_{J-w+1+i+j})_{0\le i,j<w}
=(-1)^{w(w-1)/2}c_J^w.$$

Reverse the columns to obtain a triangular matrix. When $c_J$ is a power
of two the real and dyadic determinant magnitudes multiply to one exactly.
A zero run alone therefore does not force a strict product saving.

Nor does positional H1 imply zero-coefficient density at arbitrary cutoffs.
Take $d_0=7$, $d_{i+1}=d_i^3$, and gaps
$0(10)^{b_i}$ with $G_i=1+2b_i=(3d_{i+1}-d_i)/2$.
Deep-anchor scores decrease by $4d_i$, each shallow score lies below the
next deep score, and the minimum pd depth is $\lceil d_i/5\rceil$.
This is formal H1. At the next deep start the zero fraction is

$$\frac{\sum_{h\le i}(d_h-1)}{\sum_{h\le i}d_h+\sum_{h\le i}b_h}
\longrightarrow0.$$

The first fractions are $3/131$ and $87/7566431$. Cofinal estimates at
pd exit endpoints and estimates at every cutoff have different quantifiers.
Additional local null vectors have also been tested after their full original
pullback; such finite failures do not bound all growing kernel directions.

## Bank sizes and the missing height term

At an anchor $y_i=2^{d_i}m_i=Y A_i\Omega_i$, the suggested depth deficit
is just $\log_2(Y\Omega_i/M)-\log_2m_i$. Summing it introduces no new
constraint on the odd banks. Across a complete gap the correct recursion is

$$2^{G_i+d_{i+1}}m_{i+1}=3^{d_i+o_i}m_i+C_i,\qquad
0<C_i\le3^{G_i-1}.$$

Here $o_i$ counts odd letters inside the gap and $C_i$ is the cleared
integer toll. The real affine offset before clearing is a different quantity.

For consecutive pd anchors put $N=e(c_k)-e(c_0)$, $F=\sum_{i=1}^kd_i$,
$a=\log_2(3/2)$ and
$E=(\log_2 3)F-aN-\log_2m_0$. No universal bound $E\le Ak+B$
holds uniformly over all positive integer starts. For every $L\ge3$ choose
positive odd $u$ with $v_2(9^u+7)=L+3$, and start at $M=2^{2u}-1$.
Repeated squaring gives $v_2(9^{2^j}-1)=j+3$; successively changing the
exponent by $2^j$ chooses its next bit, proving the existence of $u$.
The first bank is one, the first depth is $2u$, and exactly three even
letters later the next depth is $L$, because $x_1+1=(9^u+7)/8$.

The initial anchor is pd. Indeed $y_{t+1}\le(3/2)y_t$ implies
$3v_2(y_t)-2t\le6u+(3\log_2(3/2)-2)t$, whose slope is negative
since $27<32$. The future maximum after the first run exists; its first
attainer is the next pd anchor. If its gap is $G_*\ge3$ and depth $d_*$,
then $3d_*-2G_*\ge3L-6$, so
$d_*-aG_*\ge L-3a$. For this one-gap pd chain, that is precisely $E$.
It is unbounded with $L$. The exact choices $(L,u)=(4,7),(8,343),
(12,4695),(16,66135)$ satisfy the required valuations by modular arithmetic.

This does not refute the height-penalized quantity

$$\Sigma_\varepsilon=N-\log_2m_0-\sum\log_2 C_i
-\varepsilon\log_2(2^Nm_k).$$

On the direct first gap it is
$L+3-\log_2 7-\varepsilon\log_2(3^{2u}+7)$; the omitted height term
is decisive. A finite linear envelope for $E$, or for $\Sigma$ on selected
convergent trajectories, gives no term-count-uniform H1 bound. The latter
remains a possible supplier only with its full toll and height terms.

Pure shell counting also needs the bank recursion. For $i\ge1$ take
$d_i=\lceil\log_2(i+1)\rceil+k$, $y_i=2^{d_i}(2i+1)$.
For $2^K\le i<2^{K+1}$ these $2^K$ distinct integers have depth
$K+1+k$ and exactly fill the capacity at that depth in
$[2^{2K+2+k},2^{2K+3+k})$. This quadratic-size model is not a trajectory;
it shows which additional recurrence restriction counting would need.

## Varying-gap periodic factors

Inside a constant-depth plateau with Thue–Morse gaps $g_i=1+b_i$,
the deposit sequence starts $1,6,24,32$. The product of stationary
factors is $(1-2t)(1-4t)=1-6t+8t^2$, but its coefficient at $t^2$
against these deposits is $24-36+8=-4$. Stationary annihilators do not
compose a varying multiplier recurrence.

The exact binary repair does hold. With
$T(z)=\sum(-1)^{b_i}z^i=(1-z)T(z^2)$, paired coefficients give

$$H(t)=\frac{2+5t}{1-8t^2}-(1-t)T(8t^2).$$

Complementing the bits changes the final minus sign to plus. It follows
directly from the pairs $8^r(1+2b_r),8^r(6-2b_r)$. Exact periodic
continuations using this identity recover polynomial cancellation, but the
tested growing continuations still lose to the complete prefix cost.
This is a failure of those specified approximants, not a universal bound.
The credible replacement is a paid growing approximation across changing
depths, or a direct estimate of the complete paired minimum.
