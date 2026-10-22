---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/scope_and_uniformity
desc: |
  Quantified limits of the literal standard-block parser: unbounded count,
  normalized sum and cell factor at a fixed basis, omitted words at every
  fixed m, and an area-6 counterexample to small-shell containment.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-10-20T01:20:58Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/scope_and_uniformity

Use the [literal parse definitions](identity_and_cap.md). The following
arguments are author-recorded and concern that parser and its cap. They do
not establish a lower bound for all possible S-unit representations of a
carry, or an obstruction to every decomposition using additional arithmetic.

## Unbounded factors within a fixed basis and corridor

Fix \(u=s_4\), \(v=s_3\), so their cells are \((12,19)\) and
\((5,8)\). Set

\[
\eta=12\alpha-19>0,\quad \xi=8-5\alpha>0,\quad
d=\eta+\xi=7\alpha-11.
\]

The exact inequalities \(2^{19}<3^{12}\) and \(3^5<2^8\) imply
\(19/12<\alpha<8/5\), hence \(0<d<1/5\). Beginning at \(h_0=0\),
choose successive blocks by

\[
\begin{cases}
b_n=u,\ h_{n+1}=h_n-\eta,&h_n\ge\eta,\\
b_n=v,\ h_{n+1}=h_n+\xi,&h_n<\eta.
\end{cases} \tag{G}
\]

Both branches keep \(0\le h_n<d\). In fact
\(h_n=n\xi\pmod d\) in that interval. The number \(\xi/d\) is
irrational: a rational value would express \(\alpha\) rationally, while
\(\log_2 3\) is irrational by unique prime factorization. Thus
\(0<h_n<d\) for every \(n>0\). For the first \(N\) blocks, write
\(w_N\), \((K_N,A_N)\), and \(M_N\) for its cell and number of
\(u\)-blocks. Then \(h_N=A_N-K_N\alpha\), so \(\Delta_N>0\).

The construction satisfies the full letter corridor, not only the block
boundary condition. For either displayed block, every local prefix of
length \(i\) satisfies

\[
E_i-i\alpha\le E_i-\frac{19i}{12}\le\frac7{12}.
\]

The last bound is a direct check on the twelve letters of \(u\) and the
five of \(v\). Adding the preceding block height gives
\(E_i-i\alpha<1/5+7/12=47/60<1\) at every letter prefix of \(w_N\).

Counting the two block increments gives

\[
h_N=(N-M_N)\xi-M_N\eta=N\xi-M_Nd,
\qquad M_N=\frac{N\xi-h_N}{d}\longrightarrow\infty.
\]

Moreover each \(u\)-summand has its block height in \([0,d)\). Therefore

\[
\frac{S_u(w_N)}{3^{K_N-12}}
=\sum_{h:b_h=u}2^{P_h-Q_h\alpha}\ge M_N\longrightarrow\infty. \tag{U}
\]

Consequently no constant \(C\), even one allowed to depend on this fixed
basis, bounds \(S_u(w)/3^{K-12}\) for every positive-conductor parse in
the full corridor. This disproves replacing the factor \(2M'\) in the
same size estimate by a cell-independent constant. It also disproves a
uniform bound on the number of summands in the literal \(S_u\). It does
not prohibit additive carry merging into another representation.

Finally the irrational rotation \(h_n/d=\{n\xi/d\}\) returns arbitrarily
close to 0 from above. This elementary rotation fact follows from the
pigeonhole approximation to an irrational multiple of 1 and its successive
translates; equivalently, the closure of its integer multiples is an infinite
closed subgroup of the circle, hence the whole circle. Positive multiples
have the same closure, since a subsequence tends to the identity. Thus along
a subsequence \(h_N\to0^+\), and

\[
T_N=\frac{3^{K_N}}{2^{A_N}-3^{K_N}}
=\frac1{2^{h_N}-1}\longrightarrow\infty. \tag{T}
\]

Equations (U) and (T) hold on one fixed basis with full corridor and positive
conductor. No hypothesis about unbounded continued-fraction digits is used.
For finite arithmetic checks, (G) chooses \(u\) exactly when
\(2^{A_n+19}>3^{K_n+12}\). The checker constructs 300 prefixes and
checks \(3^{K_n}<2^{A_n}\) and \(2^{A_n+11}<3^{K_n+7}\), the exact
form of \(0<h_n<d\). Its prefixes at \(N=10,100,300\) have respectively
\((K,A,M')=(99,157,7),(1053,1669,79),(3166,5018,238)\).

The obstruction persists on primitive words at convergent cells, after the
Christoffel and metric area-at-most-2 classes are removed. To see this, take
an odd convergent \((K,A)=(q_j,p_j)\) with \(j\) sufficiently large, and
put

\[
M=8K-5A,\quad B=12A-19K,\quad N=M+B=7A-11K.
\]

Both counts are positive, \(M/K\to\xi\), and \(B/K\to\eta\).
Writing \(\theta_j=A-K\alpha\), the equality
\(N\xi-Md=\theta_j\in(0,d)\) shows that the first \(N\) blocks of
(G) have exactly this cell and these counts. Every word at this cell is
primitive because \(\gcd(K,A)=1\). Also \(\theta_j\to0^+\), so (T)
holds along these convergent cells themselves.

There are at least \(B-1\) disjoint occurrences of the block pair \(vu\)
in this prefix. Indeed \(\xi>\eta\), as \(3^{17}<2^{27}\) gives
\(\alpha<27/17\), so each \(v\) is followed immediately by a \(u\)
unless it is the last block. For these particular fixed blocks, \(uv\)
and \(vu\) have the same first 15 letters, and end in \((1,2)\) and
\((2,1)\), respectively. Independently swapping any selection of these
disjoint \(vu\) pairs to \(uv\) therefore lowers exactly one distinct
letter height by 1 per selected pair. All other letter heights stay fixed.
The full upper corridor persists, the words stay positive, and the
\(2^{B-1}\) choices give distinct words at the same primitive cell.

At a changed block boundary the height drops by \(d\); all other block
boundary heights remain in \([0,d)\). Hence every variant still satisfies
\(S_u/3^{K-12}\ge2^{-d}M\), which tends to infinity uniformly over
these variants. The conductor and \(T\) are unchanged.

There are at most \(2K^4\) words at that cell with minimum necklace height
area at most 2 from its balanced word. For each of the at most \(K^2\)
choices of the two cuts, the integer height-difference vector of length
\(K-1\) has \(\ell^1\) norm at most 2. There are exactly
\(1+4(K-1)+4\binom{K-1}{2}=2K^2-2K+1\) such vectors, each determining
at most one word. Since \(B/K\to\eta>0\), eventually
\(2^{B-1}>2K^4\). Thus some variants are outside all these small shells.
This proves unboundedness on the primitive residual class as well, without
assuming that a finite sample supplies the infinite conclusion.

## Global coverage fails even with arbitrary depth

Every standard word has letters in \(\{1,2\}\), by its defining
concatenation recursion. Hence every literal parse at every depth, and every
rotation of such a parse, has

\[
m(w):=\#\{i:e_i\ge2\}=A-K. \tag{A}
\]

At any cell with \(K\ge2m\) and \(L:=A-K\ge m+3\), consider

\[
w_{K,A,m}=(1,2)^{m-1}\,1^{K-2m+1}\,(L-m+2). \tag{O}
\]

It has exactly \(K\) positive letters, sum \(A\), and exactly \(m\)
letters at least 2. Its unique last letter is at least 5, so it is primitive
and no rotation admits a standard-block parse at any depth. Every proper
prefix is a prefix of \((1,2)^{m-1}1^{K-2m+1}\); since
\(3<2\alpha\) and \(1<\alpha\), all its heights obey
\(E_i-i\alpha\le0\). Thus it satisfies the full corridor used by the
cap. If \(\Delta>0\), it is in the positive-conductor cycle-shaped
domain as well.

For every fixed \(m\ge1\), infinitely many odd convergent cells
\((K,A)=(q_j,p_j)\) meet these inequalities: \(q_j\to\infty\),
\(p_j-q_j\to\infty\), and odd convergents have \(\Delta>0\).
The construction therefore gives a cofinal omitted family for every fixed
\(m\), including any \(m\ge92\). It is an obstruction on cycle-shaped
words, not a claim that these words realize integer cycles. Any restriction
to words satisfying integer solutionhood would need its own structural proof.

Nor does a fixed lower bound on the rational cycle elements remove this
family. Its positive rational realization starts at
\(x_0=\rho(w)/\Delta\ge T/3\). For every proper prefix the affine
iteration gives
\(x_i=2^{-E_i}(3^i x_0+\rho(e_0,\ldots,e_{i-1}))\ge x_0\),
using its nonpositive prefix height (and the empty-prefix convention at
\(i=0\)). At the odd convergent cells \(T\to\infty\). Thus the
minimum rational element eventually exceeds any prescribed finite floor;
integrality remains the missing property.

For \(m\ge2\), this particular omitted family is nevertheless already
covered by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral circuit exclusion]]:
in its circuit convention,

\[
w_{K,A,m}=C^{m-1}C',\qquad
C=(2,1),\qquad C'=(K-2m+2,L-m+1).
\]

The hypotheses give positive parameters, \(C'\ne C\), and at least one
copy of \(C\). After rotation this is its \(r=1\) family, so that
author-recorded, source-qualified result excludes its integer realizations.
Thus (O) witnesses failure of the literal parser on unrestricted
cycle-shaped words, not a surviving integer-cycle complement after that
exclusion. The \(m=1\) case has no repeated circuit and is outside that
particular formulation.

By
[[theory/g0_cycles/L372_area1_shell/_proof|L372's Theorem M]],
at its author-recorded standing, the metric height area from any balanced
necklace is at least \(L-m>2\). So these words are outside the area-1 and
area-2 families. They also have a letter above 2, which cannot occur in a
positive integer cycle confined to one dyadic block: for two points
\(x,y\in[2^j,2^{j+1})\), \(j\ge1\), the relation
\(2^e=(3x+1)/y<6+2^{-j}<8\) gives \(e\le2\). The block \(j=0\)
contains only the odd integer 1. This matches the coding boundary of
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368's single-block exclusion]].

Thus enlarging the depth of this literal parser cannot complete its global
coverage. It would first need a transformation of words with larger letters,
or a proof disposing of them by different arithmetic.

## Top-band containment is not small-shell containment

The cap also reaches words outside the low-area shells. At
\((K,A)=(306,485)\), set \(u=s_5\), \(v=s_4\), \(w=u^6v^5\).
The defining digits are \(a_2,\ldots,a_7=(1,2,2,3,1,5)\), so this
description fixes the literal 306-letter word without a private input.
Exact evaluation gives

\[
\Delta>0,\qquad E_i<i\alpha+1\ (0\le i<K),\qquad
\Delta3^{41}>12\,3^{306}.
\]

The cap therefore excludes it. However, its minimum prefix-height area over
rotations of both \(w\) and \(s_7\) is exactly 6. One minimizing
comparison uses \(w\) at its displayed cut and \(s_7\) rotated left
by 183. The checker verifies the minimum over all relative shifts and all
common cuts. For a fixed relative shift, let \(H_0,\ldots,H_{K-1}\)
be the cyclic prefix-height differences. Changing the common cut to \(c\)
changes the area to \(\sum_i|H_i-H_c|\), minimized at a median of these
integer heights. This reduces the complete double-rotation enumeration to
\(K\) median computations. Definition-first checks at length 5 test that
reduction before it is used at length 306.

The same checker evaluates the carries of all 306 rotations and finds
\(\max_i\rho(r_iw)>2\min_i\rho(r_iw)\). The positive rational cycle
\(\rho(r_iw)/\Delta\) therefore cannot fit in any single dyadic block.
Its letters are positive, so it cannot belong to a single-seam shell with
magnitude at least 2, all of whose standard-word moves have a nonpositive
letter. Its area excludes the unit-seam and two-unit-seam classes as well.
These are membership comparisons; the candidate exclusions L576 and L587
are not used as proved premises.

It still has \(m=A-K=179\), exactly as (A) requires. Theorem M says that
small shells lie in a top \(m\)-band. Neither Theorem M nor (A) says that
the top band lies inside those shells. This witness refutes that converse
for the reconstructed cap's own excluded class.

This exclusion is separate from the circuit result through seventeen
defects. The word has no adjacent 1s, including across the cyclic seam,
so its circuits are exactly \((2,1)\) and \((1,1)\). There are
\(2K-A=127\) of the first and \((A-K)-127=52\) of the second.
Consequently its smallest possible exceptional-circuit count is 52.
The fixed-count height bound still applies to a hypothetical integral
realization, but its seventeen-defect exclusion does not cover this word.
