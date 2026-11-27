---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window
desc: Fixed-depth windows admit short null vectors and fully paid integral lifts; cofinal output size remains open.
tags: []
sources: []
created: '2026-10-28T00:40:00Z'
updated: '2026-10-28T00:40:00Z'
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window

***

## What the construction supplies

The target is the single tape $d_i=10+i$,
$g_i=\lceil3(11+i)/10\rceil$. It remains open. Hold the root-window
depth $h\ge2$ fixed and let the truncation index $m$ tend to infinity.
The original bank, field, projection, five descent equations and
degree-two input $U$ are those of
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|the rational source construction]].

[[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_index|L3685 proves the complete null-space and lifting interfaces]],
at author standing. Writing $R_j=A_jX_m-C_j$ replaces the long
constant row by a boundary sum of bounded length. Division by

$$\gamma_m=\frac{2^{\lfloor(13m^2+282m)/20\rfloor}}
 {a^{m(m+21)/2}}$$

leaves a seven-row rational matrix of logarithmic height $O_h(m)$.
Its integer kernel has rank 53 and covering radius $2^{O_h(m)}$.
This is a bound inside the real null space, not a statement about the
two output minima. The moving source connection also makes the full
localized output image constant in $m$ at every prime outside $2a$.

At $a=3$, divide the output of the ternary content submodule by
$3^e$, where

$$e=\frac{m(m+21)}2+10-2h(m+11)+h(2h+1).$$

Every resulting nonzero integer output $P$ has an actual integral
source representative with graph norm at most
$3^e2^{O_h(m)}\|P\|_1$. Both the real minimum preimage and its
integer null-space correction are paid. The latter is negligible
because

$$\kappa/3^e=2^{-((\log_2 3)/2-13/20)m^2+O_h(m)}.$$

Use the exact algebraic real parameters in this asymptotic statement,
or upper bounds with relative error $O(2^{-m})$. The convenient fixed
rational upper bounds $821/1000,234/1000$ are valid for finite
certificates but introduce a quadratic error if used asymptotically.

## Full content and the precise open supplier

[[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_index|L3684 pays full odd content and certifies integer nonvanishing]].
For $Q=c_1x-c_0$, either $v_3(c_0)<e\le v_3(c_1)$ or
$|c_1|>\kappa\|u\|_1$ excludes positive integer roots at
$a=3,\eta=1$. The sign control needs twice that real bound.
Always use $v_p(0)=+\infty$. Removing a common power of two changes
value and height equally.

Let $\Lambda_{h,m}=3^{-e}I^B_{h,m}$ be the actual rank-two image.
A sufficient remaining input for individual real-guard certificates is

$$K_{h,m}-\log_2\lambda_2(\Lambda_{h,m})-C_hm\longrightarrow+\infty$$

on one cofinal sequence, for a sufficiently large fixed $C_h$.
This is **open**. For tape exclusion alone, an independent pair already
suffices without the input-norm estimate: an unbounded
$K-\log_2\lambda_2$ margin is enough. Thus the lifting theorem closes
representative cost and does not weaken the existing pair supplier or
establish a new cofinal size estimate.

The canonical $h\to\infty$ rank-55 spanning conditions are separate
sufficient inputs. Full-rank independent input vectors have at least
two independent outputs because the null rank is 53. This gives the
pair implication directly. Independent minimum vectors need not form
an integer basis, so they do not automatically escape an index-three
sublattice. If they lie in it, rounding any outside coset into their
fundamental parallelepiped instead gives an outside vector of norm at
most $(55/2)\lambda_{55}$.

## Corrected cone argument

For a rank-$r$ lattice spanning $V$, a nonzero linear functional
$\ell$ on $V$, and independent vectors satisfying
$|\ell(b_i)|\le\epsilon\|\ell\|_{V^*}\|b_i\|$, expansion along
$\ker\ell$ gives

$$\det L\le |\det(b_1,\ldots,b_r)|
 \le r\epsilon\prod_i\|b_i\|.$$

Each surviving determinant term has one component in the direction
of the dual vector of $\ell$; terms with zero or two such components
vanish. Minkowski's second theorem makes this impossible for vectors
at the successive minima if
$\epsilon<\operatorname{vol}(B_r)/(r2^r)$.

On the graph $E(u)=(2^wu,c_1(u))$, the last-coordinate functional
does not generally have norm one. If $\gamma$ is the norm of $c_1$
on the real source space, its restricted graph norm is

$$\frac{\gamma}{\sqrt{2^{2w}+\gamma^2}}.$$

The counterexample $S=\mathbb Z^{55}$, $c_1(u)=u_1$, $\kappa=1$
satisfies $|c_1(u)|\le\|u\|_1$ for every input and every graph
weight. It refutes use of the ambient norm to infer escape.

For the actual source, the real input with $u_0=A_0^{-1}$ and other
slots zero has full $A=1$ and satisfies descent. Its norm gives
$\gamma\ge D/\|A_0^{-1}\|_2$. At fixed $h$, the constant
coefficient of $H$ dominates the other finitely many terms of $A_0$;
after reduction in $\mathbb Q(t)$ it is a scalar times one of twenty
fixed monomials. A finite-dimensional Neumann estimate therefore
gives $\gamma\ge c_hD\|H(0)\|$ eventually. Its ratio to
$\kappa$ tends to infinity quadratically on the logarithmic scale.
This proves the needed restriction bound for every fixed graph weight
relative to $\kappa$. No norm estimate on the last minimum follows.

For rank 55 one safe choice is $w=\log_2\kappa+170$, once
$\gamma\ge2^{170}\kappa$. The cube bound for the unit-ball volume
reduces the cone comparison to $120\cdot55^{57}<2^{340}$.
Exact inverse checks satisfy this sufficient condition at canonical
$h=6,8$. A sufficient condition is not a necessary threshold for every
geometry construction.

## Exact witnesses and failed field explanation

The complete retained fixed-window witnesses have $h=2$:

| $m$ | proved $K$ | replayed nonzero value | certified margin in bits |
|---:|---:|---:|---:|
| 12 | 265 | 266 | 128 |
| 32 | 1125 | 1126 | 557 |
| 48 | 2187 | 2187 | 1089 |
| 80 | 5310 | 5310 | 2651 |

The margin uses the proved $K$ minus the bit length of the complete
odd-reduced coefficient one-norm. Inputs were selected using the
source output and exact real null quotient; no compatible-bank digits
enter that objective. Replay reconstructs all sixty input coordinates,
all five descent equations, the full denominator and odd content,
the rational real guard and an independent original-bank residue.
The last row excludes positive integer banks $M<2^{2651}$ only.
It is not a cofinal theorem.

The field-level explanation that useful content inputs vanish at the
top source nodes fails in the retained canonical tests. Three rows
each at $h=2,4,6,8$ have unit input values at all six nodes with
$k=m-2,m-1,m$. Their normalized input, $A$, and $C$ reductions each
have rank twelve modulo three across these four orders; same-order
$A$ rows are not monomial multiples. In particular at $h=6$ the
field orders are $v_3(A)=78$, $v_3(C)=-228$, while the three projected
orders $v_3(\pi C)$ are $78,78,80$. The useful gain is scalar
projection cancellation, not full field divisibility.

Inserting both missing top root strings has the exact repair identity

$$H_{h,m}(v)\prod_{s=0,1}\prod_{k=m-l+1}^m(v-r^{-k}/z_s)
   =H_{h+l,m-l}(v).$$

For $m\ge2h+3l+2$ the two source values also agree, since the
removed tail coefficients are killed at those roots. This is a
change of window parameters, not an independent place gain. Asymmetric
roots and projected cancellation are outside this particular failure.

The selected neighboring ternary-guard outputs also have nonzero
Casoratians, but their unexplained quotients have 48--132 bits in the
six tests. This gives no useful all-order formula and does not refute
one. The exact input witnesses and tests are in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the fixed-window evidence]].

## Which repair remains live

The boundary matrix is a fixed Laurent matrix in two parameters on
each of ten phases. However,
[[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|L3686 rules out fixed rational-function recipes for complementary outputs]],
relative to the stated Subspace Theorem premise. The primitive
multiplier denominator grows faster than the actual dyadic value.
This is not a barrier for arbitrary integral reduction or degrees
growing with $m$.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|The growing-degree reverse Padé repair]]
has exact contact, content and nonvanishing tests. Its source-sensitive
cofactor norm is open. The separate quotient-minimum estimate above
is also open; finite negative margins settle neither one.
