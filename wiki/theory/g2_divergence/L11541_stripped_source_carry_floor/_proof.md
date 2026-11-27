---
name: theory/g2_divergence/L11541_stripped_source_carry_floor/_proof
title: Proof of the stripped-source carry floor
desc: Alternating switch credits leave a positive gap in the original normalized completions.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Proof of the stripped-source carry floor

***

Use shifted coordinates $z=x+1$ for the positive shortcut map:
$F_1(z)=3z/2$ and $F_0(z)=(z+1)/2$. Write $g=9/8$.
L4936 pays $M=(Z+4)/2^{k+1}$ at the original input and gives, after the
stated initial words,

$$e_0=h-1,\quad p_0=-4,\quad R_0=3^{e_0},\qquad
Y_0=\frac{3^{e_0}}2(X_0+6).$$

This proof changes coordinates at that cut, never the original source.
Subsequent maximal runs alternate I and J, with lengths $r_i\geq1$.
Put $t_i=\sum_{j<i}r_j$ and $P_i=g^{t_i}$. If the rational native
reference $B_i=R_i-1$ follows word $w_i$ over a run, write its shifted
map as $z\mapsto\lambda_i z+H_i$, where
$\lambda_i=3^{O(w_i)}/8^{r_i}$ and $H_i\geq0$.
The actual source follows this same word by L4937's guarded recurrence.
At the switch,

$$e_{i+1}=e_i+O(w_i)-2r_i,\quad p_{i+1}=-10-p_i,$$
$$R_{i+1}=\lambda_iR_i+H_i+\sigma_i3^{e_{i+1}},\qquad
\sigma_i=(p_{i+1}-p_i)/2=(-1)^{i+1}.$$

For $\overline Q_i=3^{e_i}P_i$ this gives
$\overline Q_{i+1}=\lambda_i\overline Q_i$. Thus, exactly,

$$\theta_i:=\frac{R_i}{\overline Q_i}=1+S_i+W_i,\quad
S_i=\sum_{j<i}\frac{\sigma_j}{P_{j+1}},\quad
W_i=\sum_{j<i}\frac{H_j}{\overline Q_{j+1}}.$$

The terms in $S_i$ alternate starting negatively, and their magnitudes
strictly decrease. Therefore $-8/9\leq S_i\leq0$ and $W_i\geq0$,
so $\theta_i\geq1/9$. Between switches the normalized reference increases
by the nonnegative normalized deposits, so the same bound holds at every
paired letter. An infinite ordinary I/J input has infinitely many switches:
an eventual I-only or J-only tail would force its shifted value to equal
respectively $-4$ or $-6$ by divisibility by every power of eight.

During each run $X-p$ is multiplied by $g^r$. A switch changes it by
$-2\sigma$, giving the exact input identity

$$\frac{X_i-p_i}{P_i}=X_0+4-2S_i
\in[X_0+4,X_0+52/9].$$

Using $Y_i=R_i+(3^{e_i}/2)(X_i-p_i)$ and
$\overline Q_i\leq9R_i$ proves

$$R_i<Y_i\leq\left(1+\frac92(X_0+52/9)\right)R_i
=\frac92(X_0+6)R_i.$$

At an intermediate letter let $P$ be the input gain from the initial cut,
$\overline Q$ the source gain multiplied by $3^{e_0}$, and $p$ the
transported pole. Then $p\in\{-4,-6,-9\}$ and

$$a=\frac{\overline Q}{2P},\quad b=R-ap,\quad Y=aX+b.$$

An I block adds $4/(9g^t)$ and a J block adds $6/(9g^t)$ to the
normalized shifted input. Their sum is at most
$(2/3)/(1-8/9)=6$. Intermediate values obey the same bound by
monotonicity of normalized completion. Hence $X/P\leq X_0+6$, and

$$b>0,\qquad\frac{|b|}{aX}\geq\frac{R}{aX}
\geq\frac{2}{9(X_0+6)}.$$

In particular, any L4937 clearing with $|b|/(aX)<2^{-j}$ requires
$2^j<(9/2)(X_0+6)$. The precision cannot tend to infinity for this
one fixed ordinary input. Larger finite realizers have different $X_0$.
An independent completion check uses the first I block's smaller deposit:
$C_{\rm in}\leq X_0+6-2/9$, whereas the source completion is at least
$Y_0$. Their difference, with the initial slope $3^{e_0}/2$ included,
is at least $3^{e_0}/9>0$.

At run starts,

$$\frac{Y_i}{\overline Q_i}
=\theta_i+\frac{X_0+4-2S_i}{2}.$$

Both the input term and $S_i$ are bounded. The actual source completion
from the cut differs from $Y_i/\overline Q_i$ by the fixed factor
$3^{e_0}$, and from the original completion by a fixed affine change.
Its monotonicity and the cofinality of run starts therefore prove the
finite-completion equivalence in the statement.

The comparison of $Y_i$ and $R_i$ proves the divergence equivalence.
For the equivalence with unboundedness, a bounded infinite subsequence
of $R_i$ bounds an infinite subsequence of ordinary positive integers $Y_i$.
One repeats; determinism then makes the entire source eventually periodic
and bounded. This is exactly where ordinary integrality is essential.
It is not a valid argument for a rational reference or a 2-adic input.

A finite set of boundary states $(e_i,R_i)$ is also impossible on an
infinite continuation of this stripped source. Such a set bounds $e_i$
below and $R_i$ above, whereas $P_i$ tends to infinity and
$R_i\geq3^{e_i}P_i/9$. This does not exclude a finite atlas for a different
original source with a different initial normalized reference.

Finally, finite completion would force divergence even without its
converse: a nondivergent ordinary positive orbit is eventually periodic.
Any such positive cycle contains an even step and has shifted period map
$z\mapsto\lambda z+H$ with $H>0$. Its positive fixed-point identity
forces $\lambda<1$, so its normalized completion diverges. This contradicts
finite completion. No source H2 conclusion follows.

The argument uses the positive shifted deposits and literal ternary I/J
poles. Signed shifted deposits have the opposite sign, and the quinary
map does not have these graph identities; the native control cycles are
therefore not excluded. This is an author-recorded proof, with finite
exact checks described on the claim card.
