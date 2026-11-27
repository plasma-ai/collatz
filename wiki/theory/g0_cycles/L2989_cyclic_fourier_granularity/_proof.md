---
name: theory/g0_cycles/L2989_cyclic_fourier_granularity/_proof
desc: "Coprime binary totals give a rotation-count granularity that can make a Fourier bound above one decisive."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2989_cyclic_fourier_granularity/_proof

***

## Rotation preserves the zero residue

For a binary word \(\varepsilon_0,\ldots,\varepsilon_{A-1}\) of weight
\(K\), let \(j_1<\cdots<j_K\) be its odd-row positions, numbered from
zero. Its affine numerator is

\[
S_w=c\sum_{r=1}^K\mu^{K-r}2^{j_r},\qquad
D_0=2^A-\mu^K.
\]

The unique rational fixed root is \(S_w/D_0\). Starting one shortcut
phase later gives the exact numerator identity

\[
2S_{\operatorname{rot}w}
=\mu^{\varepsilon_0}S_w+c\varepsilon_0D_0.
\]

Both two and \(\mu\) are units modulo \(D=|D_0|\). Therefore
\(S_w\equiv0\pmod D\) is invariant under rotation. Such a root is
integral at every phase: rotation preserves the zero residue. When
\(c\) is odd, integrality of each row also gives its prescribed shortcut
parity. For general \(c\), the claim concerns the stated affine words
without a parity interpretation. No positivity assumption is needed.

If a binary word had least period \(d<A\), its repetition factor
\(A/d>1\) would divide both \(A\) and \(K\). Coprimality excludes
this. Every rotation orbit has exactly \(A\) elements, so \(A\mid Z\).

## Fourier inequalities

Fourier inversion and orthogonality give

\[
Z=\frac1D\sum_{t=0}^{D-1}F(t),\qquad
\frac1D\sum_t|F(t)|^2=\sum_r n_r^2=E.
\]

The triangle inequality and Cauchy--Schwarz imply

\[
Z\le\frac1D\sum_t|F(t)|\le\sqrt E.
\]

Also \(|F(t)|\le\sum_rn_r=N\), so
\(|F(t)|^2\le N|F(t)|\). Summing proves

\[
\frac1D\sum_t|F(t)|\ge E/N\ge1,
\]

where \(E\ge\sum_rn_r=N\) uses integer counts. The lower bound one
does not defeat an upper bound strictly below \(A\). If \(E<A^2\),
the nonnegative multiple \(Z\) of \(A\) is smaller than \(A\), hence
zero.

## Exact tests and scope

For multiplier three and unit forcing, the triples
\((A,K;N,E,Z)=(3,1;3,3,0),(5,2;10,12,0),(7,2;21,21,0)\)
all satisfy the strict criterion. For native \(3x-1\), totals \((3,2)\)
give \(E=9,Z=3\); equality does not exclude the cycle. Native \(5x+1\)
at totals \((7,3)\) gives \(E=421,Z=14\), also outside the criterion.

For \((A,K)=(27,17)\), already
\(E\ge N=8436285>27^2\). Thus this Cauchy--Schwarz repair fails there
without any need to enumerate the words. A sharper Fourier estimate
below \(A\), or a signed estimate, remains open; no impossibility
theorem for all absolute-value estimates follows from the lower bound.
