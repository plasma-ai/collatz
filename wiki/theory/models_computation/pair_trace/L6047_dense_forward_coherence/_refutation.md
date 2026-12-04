---
name: theory/models_computation/pair_trace/L6047_dense_forward_coherence/_refutation
desc: "A bounded rational shadow with strictly growing dyadic denominator gives real value minus four and the wrong initial parity."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# theory/models_computation/pair_trace/L6047_dense_forward_coherence/_refutation

Write the shortcut affine map of a word $w$ as
$F_w(x)=(3^O x+C_w)/2^t$. On the formal negative input $-R$, the
blocks $A=110$ and $B=1110$ induce the shadow maps

\[
 f_A(R)=\frac{9R-5}{8},\qquad
 f_B(R)=\frac{27R-19}{16}.
\]

Start $R_0=4$. At each block boundary choose $A$ when $R_j\geq3$
and $B$ when $R_j<3$, then put $R_{j+1}=f_A(R_j)$ or $f_B(R_j)$.
The interval $I=[11/4,4]$ is invariant, since

\[
 f_A([3,4])=[11/4,31/8],\qquad
 f_B([11/4,3))=[221/64,31/8).
\]

Let $t_j,O_j,C_j$ describe the first $j$ blocks. The first shadow
is $31/8$. Thereafter its reduced numerator stays odd and its
denominator is exactly $2^{t_j}$: multiplying an odd numerator by
$9$ or $27$ and subtracting a multiple of an even denominator leaves
an odd numerator, while the new denominator is multiplied by $8$
or $16$. In particular these denominators increase strictly.

The affine identity is

\[
 \frac{C_j}{3^{O_j}}
   =4-\frac{2^{t_j}}{3^{O_j}}R_j.
\]

Each block increases the forward clock by at least $9/8$. The
bounded last term therefore tends to zero. The carry series has
positive summands, so convergence along block boundaries also gives
convergence of the full series. Thus $\Phi_{\mathbb R}=-4$.

The first letter is one. Modulo two only the first summand of
$\Phi_2$ survives, and it is $-1/3\equiv1\pmod2$. Hence $\Phi_2$
is odd and cannot be $-4$.

The block word is aperiodic. If its tail were periodic, the associated
return map would have the form $(3^O R-C)/2^t$ with $3^O>2^t$.
A bounded orbit under an expanding affine return must be its fixed
point, whose reduced denominator divides the odd integer $3^O-2^t$.
At any sufficiently late block boundary this contradicts the exact
denominator $2^{t_j}>1$. An eventually periodic binary word would
also make the block sequence eventually periodic, since each zero
marks a block boundary.

For comparison, the inverse shadow maps

\[
 g_A(R)=\frac{8R+5}{9},\qquad
 g_B(R)=\frac{16R+19}{27}
\]

send $[19/11,5]$ to $[23/11,5]$ and $[19/11,11/3]$ respectively.
Their images cover that interval. Real coding thus has overlap; it
does not enforce the corresponding integer or $2$-adic parity.
The periodic endpoint $R=5$ instead gives the actual negative cycle
$-5\mapsto-7\mapsto-10\mapsto-5$, with word $110$ and
$\Phi_{\mathbb R}=\Phi_2=-5$.

The construction uses formal real branch maps at $-4$, whose first
letter is already incompatible with integer parity. It supplies no
positive integer with the infinite word and no positive divergent
orbit. Its conclusion is confined to the proposed forward bridge.
