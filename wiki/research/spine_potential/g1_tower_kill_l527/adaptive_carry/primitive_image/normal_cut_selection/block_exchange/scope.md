---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/scope
desc: A fixed-norm ceiling does not prohibit affine exclusion; changing norms, nonconvex gauges and mixed gaps require separate estimates.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/scope

***

[[theory/g1_tower/L3201_guarded_dual_comparison/_index|The guarded dual comparison]]
applies at each fixed norm and horizon. It neither proves convergence
uniformly over changing norms nor prohibits an affine exclusion
argument.

For $M=1$ let

$$h_H(a,b)=2^H|a|+|a+b|/H.$$

Its dual width is $\Gamma_H=H$, its root cost is $2^H$, and its guarded
minimum is $2^H(1+1/H)$: odd slope gives $|a|\ge1$, and a nonzero
frontier value has $|a+b|\ge2^H$, with equality attainable at
$(1,2^H-1)$. Thus $\Gamma_H$ is unbounded while the frontier gain
is $H/(H+1)<1$. A varying-cut equivalence requires an additional
bound on $\Gamma_H h_H(1,-M)/2^H$.

Convexity also matters. Take the minimum of the two norms
$100|a|+|a+b|$ and $|a|+100|a+b|$. This gauge has dual width1 and
root cost1 at $M=1$, but its $H=2$ guarded minimum is104. Its gain
$1/26$ is less than the putative lower bound $4/5$.
The componentwise upper ceilings still hold.

For completeness, the planar root comparison also retains its limited
scope. In coordinates $(a,\phi_M(a,b))$, let $A$ be the norm unit-ball
area and $r=h(1,-M)$. The convex hull of the central root endpoints
and a pair of maximal-height points has area $2\Gamma/r$.
Every parallel section is at most the central section of length $2/r$,
so integration over height $2\Gamma$ gives
$2\Gamma\le Ar\le4\Gamma$.
It follows that $Ar^2/(4\,2^H)\le4\Gamma^2/(2^H A)$.
This constrains an attempted volume/root-length argument; it does not
bound source-aware block matrices or prohibit an affine lower supplier.

## What the carry ceiling establishes

For $Y=M+1$ and $F_j=\sum_{l\le j}c_l(2/3)^l$, convolution gives

$$\phi_M(\pi_n(P))=\sum_{i=0}^n p_i2^i3^{n-i}(Y+F_{n-i}).$$

For $M\ge0$ and nonnegative deposits,
$|\phi_M(z)|\le(M+1+F_n)h_n(z)$. Integrality makes this a nonzero
value ceiling. It does not rule out deriving a lower certificate from
the hypothetical infinite word that would contradict that ceiling.
The source congruence on an unrelated formal word is not the one
for an arbitrarily chosen fixed integer $M$.

For a negative-root certificate with certified gain $2^H/h_n(z)$,
every positive integer realizing the prefix satisfies
$M\ge2^H/h_n(z)-1-F_n$. A cofinal lower bound can therefore be useful;
it is not nullified by also being a lower bound on finite residues.

## Positive calibration with bounded real width

Let $d_0=10$, $d_{i+1}=\lceil8d_i/5\rceil$ and use the word
$\prod_i1^{d_i}0$. Put $S_i=\sum_{j\le i}d_j$.
Its deep-anchor score changes by $3d_{i+1}-5d_i-2<0$, its
clearance is $Q_i=3d_{i+1}-2>0$, and $Q_i\le5d_i$.
The minimum pd depth in the run is $\lceil Q_i/5\rceil$, tending
to infinity. This is formal H1.

The carry series is $f(q)=\sum_i2^i q^{S_i}$.
At $\theta=2/3$ each successive term ratio is
$2\theta^{d_{i+1}}\le2\theta^{16}<1/2$, so
$0<f(\theta)_{\mathbb R}<2\theta^{10}<1$.

At $n=S_i$, $N=S_{i+1}$, the row $P=1$ is in the full carry kernel.
Its original image is

$$a=3^{S_i},\qquad
b=a+\sum_{j\le i}2^{j+S_j}3^{S_i-S_j}.$$

Both coefficients are positive and their gcd is1, since $b$ is
nonzero modulo3. At the formal dyadic source its exact valuation is
$\nu_i=S_{i+1}+i+1$, the strictly least valuation of the omitted tail.
The full coefficient cost is $3^{S_i}$.
Backward geometric growth gives $S_i\le8d_i/3$, hence
$S_{i+1}\ge8S_i/5$. Therefore

$$\nu_i-\log_2(3^{S_i})
\ge(8/5-\log_2 3)S_i+i+1\longrightarrow\infty.$$

The coefficient is positive because $3^5<2^8$.
If one positive integer $M$ realized the word, these positive forms
would be nonzero and their gains would be bounded by $M+2$, a
contradiction. Thus this restricted family is excluded by fully paid
affine forms with bounded real carry width. This is a calibration of
logical scope, not an all-H1 result. Six exact prefixes are retained
in the [evidence](evidence/_index.md).

## Mixed-gap correction

When $\xi=\lim y_t/A_t$ is finite and
$\epsilon_t=A_t\xi-y_t$, an odd step sends $\epsilon$ to
$3\epsilon/2$ and an even step to $(\epsilon-1)/2$.
For a complete gap $y_{\rm next}=A_g y_{\rm exit}+B_g$,

$$\epsilon_{\rm exit}=(B_g+\epsilon_{\rm next})/A_g.$$

Replacing a mixed gap by a pure even gap is false. The gap010 has
$(A_g,B_g)=(3/8,7/8)$. With $\epsilon_{\rm next}<1/2$ its exit
error is less than $11/3$, whereas $2^3-1=7$. The formal word
$1^4\,010\,1^5\,0\,1^6\,0\,1^7\,0\cdots$ has pd anchors0 and7.
At the next anchor its suffix has
$\epsilon_{\rm next}\le(2/3)^5/(1-2(2/3)^6)<1/2$,
so it realizes this mixed-gap control.
The distance-to-integer identity also requires an actual integer $y_t$
and $0\le\epsilon_t\le1/2$; otherwise only a congruence modulo one follows.
A useful arithmetic estimate for the corrected mixed sequence is open.
