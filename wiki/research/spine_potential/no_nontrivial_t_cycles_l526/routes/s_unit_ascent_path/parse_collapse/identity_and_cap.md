---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/identity_and_cap
desc: |
  Exact two-block telescoping identity with all operands exhibited, the
  positive-conductor corridor cap, and deterministic named-cell checks.
  The cap is conditional on the parse and uses instance-dependent M' and T.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/identity_and_cap

For a positive-integer word \(w=(e_0,\ldots,e_{K-1})\), put
\(E_i=\sum_{j<i}e_j\), \(A=E_K\),

\[
\rho(w)=\sum_{i=0}^{K-1}3^{K-1-i}2^{E_i},
\qquad D(w)=2^A-3^K.
\]

These are the exact odd-step coordinates. An integer cycle must satisfy
\(D(w)\mid\rho(w)\), by
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle equation]]
(tier 1). Only this necessary direction is consumed in the exclusion below.

## The literal operands

Choose two nonempty positive-integer words \(u,v\), and supply a literal
parse \(w=b_0\cdots b_{N-1}\), where each \(b_h\) is \(u\) or \(v\).
Let

\[
k_h=|b_h|,\quad a_h=E(b_h),\quad
Q_h=\sum_{l<h}k_l,\quad P_h=\sum_{l<h}a_l,
\quad F_h=2^{P_h}3^{K-Q_h-k_h}.
\]

Define the six operands and the cell conductor by

\[
\begin{aligned}
W&=D(v)\rho(u)-\rho(v)D(u),\\
S_u&=\sum_{h:b_h=u}2^{P_h}3^{K-Q_h-|u|},\\
M'&=\#\{h:b_h=u\},\qquad
\Delta=D(w),\qquad T=\frac{3^K}{\Delta}\quad(\Delta>0).
\end{aligned}
\]

This defines a reconstruction of the recorded formula. The unspecified
operands of the historical calibration are not uniquely recoverable from its
counts alone.

**Identity.** For every such parse, without a corridor or sign assumption,

\[
D(v)\rho(w)-\rho(v)\Delta=W S_u. \tag{P}
\]

Indeed, splitting the defining carry sum at the block boundaries gives
\(\rho(w)=\sum_h F_h\rho(b_h)\). Also

\[
F_hD(b_h)
=2^{P_{h+1}}3^{K-Q_{h+1}}-2^{P_h}3^{K-Q_h},
\]

so \(\Delta=\sum_h F_hD(b_h)\) by telescoping. Subtracting
\(\rho(v)\) times the latter from \(D(v)\) times the former makes every
\(v\)-block vanish and leaves \(W\) at every \(u\)-block. This proves
(P). It is also an identity over \(\mathbb Z[X,Y]\) when the two bases
are kept as independent formal variables.

## Consecutive standard blocks and the unit

For \(\alpha=\log_2 3\), use the standard words
\(s_0=(1),s_1=(2),s_j=s_{j-1}^{a_j}s_{j-2}\), at the convergents
\((|s_j|,E(s_j))=(q_j,p_j)\). Take \(r\ge2\),
\(u=s_{r-1}\), \(v=s_{r-2}\). The concatenation formula gives

\[
W=(-1)^{r-1}2^{p_{r-1}+p_{r-2}-2}. \tag{W}
\]

For completeness, writing
\(W_j=\rho(s_j)D(s_{j-1})-\rho(s_{j-1})D(s_j)\), cancellation in
the recursion gives \(W_j=-2^{a_jp_{j-1}}W_{j-1}\), with
\(W_1=-2\). Induction and \(p_j=a_jp_{j-1}+p_{j-2}\) give (W).
This is the same identity as
[[theory/g0_cycles/L372_area1_shell/_proof|L372, sections 0--1]],
at its author-recorded standing; the derivation here uses no shell exclusion
or irrationality-measure estimate.

Since \(\Delta\) is odd, \(W\) is a unit modulo \(\Delta\). Thus

\[
\Delta\mid\rho(w)\quad\Longrightarrow\quad\Delta\mid S_u. \tag{D}
\]

The converse follows from (P) if \(\gcd(D(v),\Delta)=1\). That additional
condition is not assumed: with \(r=5\), \(w=u^{12}v^4\), the conductor
is positive and \(\gcd(D(v),\Delta)=13\). The exclusion only needs (D).
If \(M'=0\), then \(S_u=0\) and this cap provides no conclusion.

## Conditional Archimedean cap

Assume \(\Delta>0\), \(M'>0\), and at each \(u\)-block boundary

\[
2^{P_h}<2\,3^{Q_h}. \tag{C}
\]

The full letter corridor \(E_i<i\alpha+1\), \(0\le i<K\), implies
(C). Positivity and termwise estimation give

\[
0<S_u<2M'3^{K-q_{r-1}}.
\]

Consequently

\[
\Delta\,3^{q_{r-1}}>2M'3^K
\quad\Longrightarrow\quad
0<S_u<\Delta
\quad\Longrightarrow\quad
\Delta\nmid\rho(w). \tag{B}
\]

The first condition is the exact integer version of
\(q_{r-1}>\log_3(2M'T)\). Its constants are precisely the instance's
\(M'\) and \(T\). The [uniformity analysis](scope_and_uniformity.md)
proves that they cannot be bounded over this domain. Nondivisibility here
also does not by itself give a sublinear logarithmic gcd bound.

## One fully exhibited positive cell

At \(r=5\), take

\[
\begin{aligned}
v&=(2,1,2,1,2),\\
u&=(2,1,2,1,2,2,1,2,1,2,2,1),\qquad w=uuuv.
\end{aligned}
\]

Then \((K,A)=(41,65)\), and direct letter sums give

\[
\begin{aligned}
\rho(v)&=421,& D(v)&=13,\\
\rho(u)&=2349463,&D(u)&=-7153,\\
W&=33554432,&S_u&=203132346531219,\\
\Delta&=420491770248316829,&M'&=3,\\
T&=\frac{36472996377170786403}{420491770248316829}.
\end{aligned}
\]

Every letter prefix satisfies the corridor, and
\(\Delta3^{12}>6\,3^{41}\), so (B) applies. This word is \(s_5\)
itself; it is an orientation and arithmetic check, not an increment past
the Christoffel class.

## Named four-cell census

The four cells are \((17,27),(29,46),(41,65),(46,73)\). The last is the
sum of the \(s_5\) and \(s_3\) cells. At each cell enumerate every
linear permutation of the specified numbers of \(u,v\) blocks, once per
block-label sequence. Rotations are not identified and no random sampling
is used. The deeper basis is \((s_4,s_3)\); the shallower is
\((s_3,s_2)\). These cells and the deeper populations were specified
before their enumeration. The shallower census is a subsequent diagnostic
on those same cells.

| Cell \((K,A)\) | Depth \(r\) | Counts \((M',N-M')\) | Parses | Full corridor | Cap fires | Direct divisibility hits |
| --- | --- | --- | --- | --- | --- | --- |
| (17,27) | 5 | (1,1) | 2 | 2 | 2 | 0 |
| (17,27) | 4 | (3,1) | 4 | 4 | 4 | 0 |
| (29,46) | 5 | (2,1) | 3 | 3 | 3 | 0 |
| (29,46) | 4 | (5,2) | 21 | 21 | 0 | 0 |
| (41,65) | 5 | (3,1) | 4 | 4 | 4 | 0 |
| (41,65) | 4 | (7,3) | 120 | 120 | 0 | 0 |
| (46,73) | 5 | (3,2) | 10 | 10 | 10 | 0 |
| (46,73) | 4 | (8,3) | 165 | 164 | 0 | 0 |

Every listed parse satisfies the weaker boundary condition (C). The
\((41,65),r=4\) population gives exactly 120/120 controlled misses of the
cap, while direct divisibility still fails on all 120 words. A missed
sufficient condition is not a divisibility hit.

The recorded 119/119 exclusions and 120/120 misses at four unnamed cells
have no specified words, depths, cuts, or sampling rule. This table does
not identify their populations. The 119/119 figure remains unreproduced;
the equality of the new control's count with 120/120 does not establish
that it is the historical sample. Differing counts on these named cells
refute no unspecified earlier instance.

The separate 300-case check takes the first 60 parses with \(\Delta>0\)
and \(M'>0\) at each \(r=2,3,4,5,6\), ordered first by number of blocks
and then lexicographically in \(v<u\). It does not select on the corridor
or the cap. The checker compares direct letter sums to (P), tests every
applicable cap, and includes wrong-sign and shifted-sum negative controls.
