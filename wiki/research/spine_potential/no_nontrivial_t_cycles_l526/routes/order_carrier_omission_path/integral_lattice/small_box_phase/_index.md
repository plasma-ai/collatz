---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase
title: "A small integer orbit box and its phase problem"
desc: |
  Every hypothetical integral cycle of odd period K >= 2048 lies in
  an explicit box below the square root of its original conductor,
  on qualified L328. Bounded branch congruences lift to exact unit
  equations. A linear phase certificate is sufficient, but its
  construction from the original edge rows fails.
tags: []
sources: []
created: 2026-10-20T22:15:00Z
updated: 2026-10-20T22:19:47Z
---

# A small integer orbit box and its phase problem

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/evidence/_index|evidence/]]: Exact tail comparisons and bounded lifting checks, the complete
small-word coefficient-lattice box, and reconstruction of the
large-gcd rational word and every coordinate of its phase separator.
The checker uses original conductors and optimized-Python-safe checks.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/linear_phase_boundary|linear_phase_boundary]]: The coefficient annihilator modulo the original gcd contains the
original edge-row lattice with cyclic quotient of order Delta/g.
Integer edge combinations cannot separate a real box containing
the rational fixed orbit. A constructed separator on a large-gcd
control uses precisely its nontrivial denominator.

***

**Standing and target.** This is author-recorded research by Plasma AI
on the exact remaining domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]], namely \(\Omega\setminus(\mathcal E\cup\mathcal F)\).
No new exclusion is added to either union. The construction retains
the whole conductor, every original exponent and every unit carry.
Its proposed linear phase extraction fails in the precise sense proved
in [the boundary argument](linear_phase_boundary.md). L526 remains open.

## The height bound on original integer states

Let \(x_0,\ldots,x_{K-1}\) be a hypothetical nontrivial positive odd
cycle, with \(2^{e_i}x_{i+1}=3x_i+1\), \(e_i\ge1\), cyclic indices,
\(A=\sum e_i\), and \(\Delta=2^A-3^K>0\). Rotate to
\(m=x_0=\min_i x_i\). The product identity gives
\[
 L=A\log2-K\log3
   =\sum_{i<K}\log\left(1+\frac1{3x_i}\right),\qquad
 \frac{\Delta}{2^A}=1-e^{-L}<L<\frac K{3m}.                 \tag{1}
\]
All logarithms here are natural unless their base is displayed.

The width consequence of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
derived in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|one-defect
width lemma]], is
\[
                  \frac{\Delta}{2^A}>\frac1{2^{10}K^{14}}.   \tag{2}
\]
It retains L328's tier-1 derivation and the qualification that Rhin's
primary source proof and computation have not been verified here.
Combining (1)--(2) gives
\[
 m<\frac{2^{10}}3K^{15},\qquad
 H=2^{11}K^{15},\qquad B=H(3/2)^K.                          \tag{3}
\]
Since \(x_{i+1}+1\le(3/2)(x_i+1)\) and \(m+1<H\), every
original integer state satisfies \(1\le x_i<B\). This is a bound
on the unscaled states, not on normalized real coordinates.
The same upper bound holds for the positive rational fixed orbit of
any positive word, after rotation to its minimum: the derivation so
far did not use integrality. Its rational minimum need not be at
least 1. Integrality enters the next comparison through \(g=\Delta\).

For an integral word, \(g=\gcd(\Delta,\rho)=\Delta\), and (2)
also gives \(g>3^K/(2^{10}K^{14})\). Consequently
\[
 \frac{6B^2}{g}<2^{35}K^{44}(3/4)^K<1\qquad(K\ge2048).      \tag{4}
\]
The last inequality has an exact integer proof: at \(K=2048\),
\[
 2^{35}2048^{44}3^{2048}<4^{2048},\qquad
                  3\,2049^{44}<4\,2048^{44}.                 \tag{5}
\]
The second comparison and the decrease of \((1+1/K)^{44}\)
show that the bound \(2^{35}K^{44}(3/4)^K\) decreases thereafter. The
[evidence](evidence/_index.md) checks the two integer comparisons;
the monotonicity argument proves the entire tail.

No bound on the number of defects, runs or induced branches is used.
The rank remains \(K\), and the explicit height cost is
\(\log_2B=K\log_2(3/2)+15\log_2K+11\).

## Recovering exact unit carries from a bounded congruence

Suppose \(B\ge1\), \(g>6B^2\), and \(x,y\) are odd integers
in \([1,B]\). Impose the exponent cutoff \(2^e\le3B+1\),
with \(e\ge1\). Then
\[
 2^ey-3x-1\equiv0\pmod g
       \quad\Longrightarrow\quad 2^ey=3x+1.                 \tag{6}
\]
Indeed the residual lies between \(1-3B\) and
\(3B^2+B-4\), so its absolute value is less than
\(3B^2+B<6B^2<g\). A multiple of \(g\) in that range is zero.
Oddness of \(y\) then makes \(e=v_2(3x+1)\) exact.
The cutoff is automatic for an actual cycle and is essential in a
candidate box. Without it, \(B=x=y=1\), \(g=7\), \(e=5\)
has residual 28. This is a local lifting control, not a cycle word
with original gcd 7.

For a specified positive word define
\[
 E_0=R_0=0,\qquad E_{i+1}=E_i+e_i,\qquad
 R_{i+1}=3R_i+2^{E_i}.
\]
Thus \(R_K=\rho\). At the original
\(g=\gcd(\Delta,\rho)>1\), put
\[
 a_i=3^i2^{-E_i}\pmod g,\qquad
 b_i=R_i2^{-E_i}\pmod g,
 \qquad r_i(m)=[a_i m+b_i]_g.                               \tag{7}
\]
Brackets mean the least residue. All inverses exist since \(g\)
is prime to 6. One has \((a_0,b_0)=(a_K,b_K)=(1,0)\).
Modular closure therefore holds for every \(m\); it is not the
missing exclusion.

For words satisfying \(g>6B^2\) and the cutoff at every edge, set
\[
 \mathcal C_w=\{m\in\mathbb Z:\ 1\le m\le H,\ m\text{ odd},\quad
       r_i(m)\text{ odd and }m\le r_i(m)\le B\ (i<K)\}.       \tag{8}
\]
Every member gives every exact branch equation, including the closing
one, by (6). Conversely, every hypothetical integral survivor with
\(K\ge2048\) yields such a member after rotation. A primitive word
then has no repeated state, by determinism of the exact odd map.
There is no assertion of uniformly bounded rank or of a bounded parser:
(8) has \(K\) scalar conditions and coefficients with at most
\(A\) bits. If \(g\le6B^2\), (4) already prevents an integral
survivor with \(K\ge2048\).

## A sufficient phase certificate, and the failed extraction

Choose integers \(c_i\), \(1\le i<K\), and \(d\), with
\[
                       \sum_{i=1}^{K-1}c_i a_i\equiv d\pmod g.
\]
For a member of (8),
\[
 \sum_{i=1}^{K-1}c_i r_i(m)-dm
       \equiv\sum_{i=1}^{K-1}c_i b_i\pmod g,
\]
and the absolute value on the left is at most
\(B\sum_{i=1}^{K-1}|c_i|+H|d|\). Thus
\[
 \operatorname{dist}\left(\sum_{i=1}^{K-1}c_i b_i,g\mathbb Z\right)
       >B\sum_{i=1}^{K-1}|c_i|+H|d|                         \tag{9}
\]
would prove emptiness. The phase \(b_i\) is indispensable. Sharper
signed intervals can strengthen this sufficient test.

The attempted construction combined contiguous two-prefix identities
and then arbitrary integer combinations of original unit edges.
[The full linear-form calculation](linear_phase_boundary.md) proves
that none of these combinations can satisfy (9) whenever the rational
fixed orbit lies in the real box. It also identifies all extra
coefficient classes: their quotient has order exactly
\(q=\Delta/g\). At \(q=1\) no extra class exists. A successful
separator on a rational control can therefore merely detect its already
nontrivial denominator.

The boundary page constructs just such a small-coefficient separator
on L725's large-gcd rational control. It is a positive check of the
certificate, not progress on the integral complement. The proposed
uniform phase estimate has not been proved; the small height and
lifting lemmas do not supply it. No credible replacement extractor is
asserted here. Reusing the box requires an additional arithmetic
inequality that survives this linear boundary, with all coefficient
and exception costs stated.

Were such an inequality to exclude the whole remaining domain for
\(K\ge2048\), the qualified Hercher all-\(m\) odd-period floor
used in the combined sketch would close \(K<2048\). Its JIS
Corollary 24, Table 1 final all-\(m\) row remains claims-checked,
with source proof and computations unverified here. Without that
input the finite remainder is owed. No larger floor is substituted.
