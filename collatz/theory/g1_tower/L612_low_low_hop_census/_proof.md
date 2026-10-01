---
name: theory/g1_tower/L612_low_low_hop_census/_proof
title: Proof
desc: |
  The five-step fixed-group ESS normalization of L580's endpoint-only
  bridge identity, the whole-orbit census, the exact window-density
  corollaries, and the obstruction to an effective last-exception index.
tags: []
sources: []
created: 2026-07-30T07:20:00Z
updated: 2026-07-30T07:37:07Z
---

# Proof

***

Fix a positive shortcut-\(T\) orbit and use the anchor notation of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]].  A \(W\)-hop
chain has depths \(d_0,\ldots,d_W\), gaps
\(g_0,\ldots,g_{W-1}\), and endpoint mantissas \(m_0,m_W\).  Put
\[
a_i=d_{i+1}+g_i,\qquad
A_i=\sum_{j<i}a_j,\qquad
D_i=\sum_{j=i}^{W-1}d_j.
\]
Thus \(A_0=D_W=0\).
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580(b)]] gives
the expanded endpoint-only identity
\[
m_W2^{A_W}+\sum_{i<W}2^{A_i}3^{D_{i+1}}
-m_03^{D_0}-\sum_{i<W}2^{A_i+g_i}3^{D_{i+1}}=0. \tag{1}
\]
We cite this identity and L580's nondegeneracy/ratio-recovery proof;
they are not re-proved here.

## 1. Normalize by the nonzero endpoint term

Divide (1) by \(m_03^{D_0}\), move the normalized initial term to the
right, and define
\[
\begin{aligned}
x_*&=2^{A_W}3^{-D_0},\\
x_i^+&=2^{A_i}3^{D_{i+1}-D_0},\\
x_i^-&=2^{A_i+g_i}3^{D_{i+1}-D_0}.
\end{aligned}
\]
Then
\[
\frac{m_W}{m_0}x_*+
\frac1{m_0}\sum_{i<W}x_i^+
-\frac1{m_0}\sum_{i<W}x_i^-=1. \tag{2}
\]
This has \(n=2W+1\) nonzero variables.  The endpoint pair occurs only
in the coefficients \((m_W/m_0,1/m_0,-1/m_0)\).

## 2. The group is fixed and has rank \(2W+1\)

Order the \(2W+1\) word parameters as
\[
z=(d_0,\ldots,d_W,g_0,\ldots,g_{W-1})\in\mathbb Z^{2W+1}.
\]
For each \(z\), let \(\Phi_W(z)\) be the tuple
\((x_*,x_0^+,x_0^-,\ldots,x_{W-1}^+,x_{W-1}^-)\) defined above.
Every \(2\)- and \(3\)-exponent is an integer linear form with zero
constant term:
\[
\begin{array}{c|c|c}
 & v_2 & v_3\\ \hline
x_*&
\sum_{j=1}^{W}d_j+\sum_{j=0}^{W-1}g_j&
-\sum_{j=0}^{W-1}d_j\\[2mm]
x_i^+&
\sum_{j=1}^{i}d_j+\sum_{j=0}^{i-1}g_j&
-\sum_{j=0}^{i}d_j\\[2mm]
x_i^-&
\sum_{j=1}^{i}d_j+\sum_{j=0}^{i}g_j&
-\sum_{j=0}^{i}d_j .
\end{array} \tag{3}
\]
Therefore \(\Phi_W\) is a group homomorphism and
\(\Gamma_W:=\operatorname{im}\Phi_W\le(\mathbb Q^\times)^{2W+1}\)
depends only on \(W\), not on \(m_0,m_W\).

The ratios
\[
x_0^+=3^{-d_0},\qquad
\frac{x_i^-}{x_i^+}=2^{g_i},\qquad
\frac{x_{i+1}^+}{x_i^-}=(2/3)^{d_{i+1}},\qquad
\frac{x_*}{x_{W-1}^-}=2^{d_W} \tag{4}
\]
(the second display for \(0\le i\le W-1\), the third for
\(0\le i\le W-2\)) recover every coordinate
of \(z\).  Unique factorization makes the recovery valid on all of
\(\mathbb Z^{2W+1}\), so \(\ker\Phi_W=0\).  Hence
\(\Gamma_W\) has rank exactly \(2W+1\).  Formula (3) is the promised
exponent matrix; the evidence computes its full column rank for
\(1\le W\le4\).

## 3. Nondegeneracy transfers in both directions

The left-hand terms of (2), multiplied by \(m_03^{D_0}\), are exactly
all terms of (1) except \(-m_03^{D_0}\).  Thus a nonempty vanishing
left-hand subsum of (2) pulls back directly to a nonempty proper
vanishing subsum of (1), which L580 excludes.

Conversely, suppose a proper vanishing subsum of (1) contains
\(-m_03^{D_0}\).  Its complement is nonempty because the subsum is
proper; the complement contains only left-hand terms of (2), and it
also vanishes because the full sum (1) is zero.  Thus L580's full
nondegeneracy is equivalent to ESS nondegeneracy of (2), not merely
sufficient for it.  This complement argument is the seam that is lost
if one checks only subsets not containing the normalized-away term.

The sign-site is visible here: the positive Mersenne carry
\(2^{g_i}-1\) split into the \(+x_i^+\) and \(-x_i^-\) terms, while
the terminal \(-1\) contribution pins the right-hand side.

## 4. ESS tuples inject the exponent words

For a fixed ordered endpoint pair \((m_0,m_W)\), the coefficients in
(2) are fixed.  Formula (4) recovers
\[
(d_0,g_0,d_1,\ldots,g_{W-1},d_W)
\]
from the solution tuple alone.  Hence distinct exponent words give
distinct ESS solutions.  This is stronger than the inequality needed
for counting and closes the projective-scaling seam: (2) is an affine
equation with right-hand side \(1\), not a projective count.

## 5. Count words, then count orbit occurrences

Apply [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] to
(2) in the fixed rank-\(2W+1\) group \(\Gamma_W\).  For each ordered
endpoint pair, the number of nondegenerate solution tuples, and hence
the number of exponent words, is at most
\[
B_W=\exp((6(2W+1))^{3(2W+1)}(2W+2)). \tag{5}
\]
There are \(q_M=\lceil M/2\rceil\) positive odd mantissas at most
\(M\), hence \(q_M^2\) ordered endpoint pairs.

A word and \(m_0\) fix the source anchor \(2^{d_0}m_0-1\).
L580's visit-once step consumes
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29(i)]] through
the charter-\(C\) to shortcut-\(T\) subsequence bridge: on a divergent
positive \(T\)-orbit, a fixed source anchor occurs at most once.
Therefore the orbit contains at most \(q_M^2B_W\) forward-ordered
low-low pairs \((k,k+W)\).  Summing (5) over \(1\le W\le K\) proves
part (a), including \(B_1=\exp(4\cdot18^9)\).

## Window and density consequences

Fix a window of \(N\) consecutive anchor indices.  Every pair of indices
\(k<\ell\) inside it with low endpoints and \(\ell-k\le K\) is among the
globally counted forward pairs, so there are at most \(C_M(K)\) of them.

Partition the window into
\(\lceil N/(K+1)\rceil\) consecutive blocks, each of length at most
\(K+1\).  If block \(b\) contains \(\ell_b\) low anchors, every pair
inside that block has distance at most \(K\), and
\[
\ell_b\le {\bf1}_{\ell_b>0}+\binom{\ell_b}{2}.
\]
Summing over blocks gives
\[
\#\{\hbox{low anchors in the window}\}
\le \left\lceil\frac N{K+1}\right\rceil+C_M(K). \tag{6}
\]
For \(K_\epsilon=\lceil2/\epsilon\rceil\),
\[
\frac{\lceil N/(K_\epsilon+1)\rceil+C_M(K_\epsilon)}N
\le \frac1{K_\epsilon+1}+
\frac{C_M(K_\epsilon)+1}{N}<\epsilon
\]
as soon as
\(N\ge\lceil2(C_M(K_\epsilon)+1)/\epsilon\rceil\).
This proves the uniform density display.

If \(\ell_1<\ell_2<\cdots\) are the ordinal indices of the low anchors
in the all-anchor stream, each short consecutive return
\((\ell_j,\ell_{j+1})\) is one of the pairs counted above.  Thus at
most \(C_M(K)\) of the first \(R\) return gaps are at most \(K\).  The
quantile statement follows immediately.  For every fixed \(K\),
\(C_M(K)<\infty\), so eventually \(C_M(K)\le\delta R\); this proves
\(K_{M,\delta}(R)\to\infty\) when there are infinitely many low-bank
anchors (otherwise no asymptotic return-gap sequence is present).

## The return-onset cut

The count does **not** bound the ordinal index of the last short gap.  A sequence
may have arbitrarily many gaps larger than \(K\), followed by its sole
gap of size \(1\).  It obeys an exception budget of one while placing
the exception arbitrarily late.  Thus the count proves the qualitative
limit \(\ell_{j+1}-\ell_j\to\infty\) and the explicit exception distribution,
but no effective pointwise onset.  The evidence carries this family as
a negative control; no location claim is smuggled into (6).

Finally, no H1 input occurs.  The infinite tail is consumed only at the
L29 visit-once step, making this a global count rather than a forbidden
finite-window positional implication. ∎
