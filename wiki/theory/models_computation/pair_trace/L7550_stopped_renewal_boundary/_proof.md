---
name: theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_proof
desc: "Proof of L7550: Exact stopped first-entry renewal and the nonzero source boundary of the harmonic inverse Green function."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7550_stopped_renewal_boundary/_proof

***

## Definitions and the partition

Write \(c_m(y)=3^{O_m(y)}/2^m\), with \(c_0=1\). An endpoint is
*noncyclic* when it is not on a periodic orbit. A source can then hit it
at most once: a second hit would make the endpoint periodic. The actual
path of each positive source is unique.

Fix \(x_j=T^j(n)\), \(0\leq j\leq N\), with noncyclic \(x_N\), and
put \(A_j=c_j(n)\). At the edge \(x_s\to x_{s+1}\), the other
predecessor, when it exists, is \(z_s\), and its edge clock is \(c'_s\).
Explicitly it is \(3x_s+1\), with clock \(1/2\), when \(x_s\) is odd;
it is \((x_s-1)/3\), with clock \(3/2\), when \(x_s=4\pmod6\).
There is no side otherwise.

Every source hitting \(x_N\) is either a backbone point, a proper ancestor
of \(x_0\), or first enters at \(x_{s+1}\) through \(z_s\). These cases
are disjoint. In particular a side predecessor cannot be an earlier or
later backbone point: either possibility would contradict the unique
forward path or create a cycle. The full incoming conductor is enforced
by actual positive predecessors, not replaced by a residue density.

For nonnegative \(a\), multiply along each disjoint path to obtain

\[
\begin{aligned}
G_H^q(x_N)={}&
 \sum_{j=\max(0,N-H)}^N q^{N-j}\frac{A_N}{A_j}a(x_j)\\
&+\mathbf1_{H\geq N}q^N A_N
       \bigl(G_{H-N}^q(x_0)-a(x_0)\bigr)\\
&+\sum_{\substack{s<N\\H\geq N-s}}
 q^{N-s}c'_s\frac{A_N}{A_{s+1}}G_{H-N+s}^q(z_s). \tag{1}
\end{aligned}
\]

Absent sides are omitted. The root term is zero at \(H=N\).
Each side path uses one edge to enter and \(N-s-1\) remaining edges;
this explains both its discount and its remaining horizon. All finite
sums are finite for finite-valued \(a\). Monotone convergence extends
the partition to infinite depth as an equality of nonnegative extended
sums, with the root contribution understood as proper ancestors. It does
not license subtracting two infinite Green functions. A merely distinct
finite prefix of a cycle does not suffice for the infinite partition.

## Summable source weights

For \(a(y)=1/y\), the affine formula for any actual path is
\(x=c_m(y)y+b_m\), with \(b_m\geq0\). Thus \(c_m(y)\leq x/y\).
Since the endpoint is noncyclic, each source occurs at most once. Therefore

\[
G_q(x)\leq x\sum_{y\geq1}y^{-2}=x\zeta(2),\qquad
\sum_{y>R}q^{d(y,x)}\frac{c_{d(y,x)}(y)}y\leq \frac{x}{R}. \tag{2}
\]

The tail bound uses \(\sum_{y>R}y^{-2}\leq1/R\). It requires a
source cutoff, not a hitting-time cutoff.

## The three limits

The finite-prefix reciprocal estimate
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite normalized completion on a divergent orbit]].
Indeed

\[
\frac{x_N}{A_N}=n\prod_{j<N,\ x_j\text{ odd}}
 \left(1+\frac1{3x_j}\right)
\]

is increasing and bounded by \(n\exp(K/3)\), since a divergent orbit
has distinct states and L6000 bounds their reciprocal sum by \(K\).
Every source eventually merging with it also diverges and has finite
completion \(L(y)\geq y\). If it first enters \(x_j\) after \(d\)
steps, the clock to any later \(x_N\) is
\(A_N\Theta(y)\), where
\(\Theta(y)=c_d(y)/A_j=L(n)/L(y)\). Hence
\(0<\Theta(y)\leq L(n)/y\).

The sets of ancestors of \(x_N\) increase to the merger class \(D\).
Consequently, with \(C_D=\sum_D\Theta(y)/y\),

\[
\frac{G_1(x_N)}{A_N}\longrightarrow C_D,
\qquad \frac1n\leq C_D\leq L(n)\zeta(2). \tag{3}
\]

For each fixed captured source its depth is \(N+d-j\). For fixed
\(q<1\) its discounted normalized weight therefore tends to zero.
For \(q_N=e^{-t/N}\) that weight tends to
\(e^{-t}\Theta(y)/y\). In both cases the summable majorant
\(L(n)/y^2\) permits dominated convergence over the original integer
sources. This proves all the claimed limits, including \(t=0\).

## Scope and controls

The surviving \(1/n\) atom is inherited; it is not a new entrance at
every endpoint. The empty-word term \(a(x)\) exists on every deterministic
graph and is distinct from the Collatz affine offset.

For the ray \(D(x)=2x\) starting at 1, the normalized Green sum is
\(\sum_{j=0}^Nq^{N-j}4^{-j}\): its limits are \(4/3\), zero, and
\(4e^{-t}/3\), respectively. For \(U(x)=2x+1\) the states are
\(2^j(n+1)-1\) and the same three-limit argument has a positive summable
boundary. These refute deriving undiscounted vanishing from fixed-discount
decay alone. For the actual shortcut map, an endpoint \(z\) divisible
by 3 has only ancestors \(2^jz\), so
\(G_q(z)=1/[z(1-q/4)]\).

The proof is author-recorded. The shared evidence checks 54 exact finite
renewals and the first-entry labels on the specified 27 prefix; those
finite orbits do not instantiate a divergent backbone.
