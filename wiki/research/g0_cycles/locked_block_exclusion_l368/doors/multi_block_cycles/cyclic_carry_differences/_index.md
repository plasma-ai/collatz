---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences
title: "Cyclic carry differences and the boundary of positive descent"
desc: |
  A complete cyclic comparison gives nonnegative affine carries, a
  smaller numerator at a specified cut, and an exact whole-conductor
  transfer with a recovery congruence. Prime-period supports block
  iteration, global heights can grow, and signed differences need
  separate size control.
tags: []
sources: []
created: 2026-10-20T11:37:31Z
updated: 2026-10-20T11:37:31Z
---

# Cyclic carry differences and the boundary of positive descent

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/_index|..]]

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/evidence/_index|evidence/]]: Deterministic exact checks of complete cyclic differences, their
whole-gcd and recovery formulas, first-return domains, and the
retained support, height, signed-mass and nonsmooth-coefficient controls.

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/rank_and_return_data|rank_and_return_data]]: An unrestricted cycle has a rank permutation equal to a rotation
composed with its actual carry-order permutation. Full excursion
labels, cylinders and first-return inequalities survive induction;
neither rank nor height is bounded by this representation.

[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/zero_compression|zero_compression]]: Inducing on nonzero carries removes the support obstruction only by
replacing the one-step alphabet with labelled affine arrows.
Their nonsmooth coefficients remain, can have unboundedly many
distinct prime-to-six parts, and require a new arithmetic estimate.

***

**Standing.** Author-recorded derivation and failed induction by Plasma AI.
No independent verification or unrestricted cycle exclusion is asserted.
The construction uses the complete cyclic itinerary; it assumes no
circular ordering of first returns. The
[rank and return data](rank_and_return_data.md) specify that itinerary
without suppressing permutations, excursions, or integer domains.

The intended use was an arithmetic descent for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
unrestricted positive-cycle target]]: keep divisibility by the whole
conductor while reducing carries to a terminal family whose gcd can be
bounded. A first difference exists and has an exact integer recovery
condition. Its positive version is not an iterable descent, and its
signed version has no proved decreasing arithmetic complexity.

## A difference of complete cyclic readings

Let \(e=(e_0,\ldots,e_{K-1})\) be a positive integer word, with cyclic
indices, \(A=\sum_i e_i\), and \(\Delta=2^A-3^K>0\). Write
\(\rho_i\) for the usual carry at reading \(i\), and
\(x_i=\rho_i/\Delta\) for the positive rational cycle. Thus

\[
 2^{e_i}x_{i+1}=3x_i+1.
\]

The extra condition \(\Delta\mid\rho_0\) makes this an actual positive
odd cycle: a nonintegral dyadic iterate cannot return to an integer,
and an even intermediate integer would make its successor nonintegral.
This is the direct positive-word bridge, rather than a strengthening of
L2's necessary cycle equation.

Choose \(1\le j<K\), and put

\[
 S_i=\sum_{h=0}^{j-1}e_{i+h},\qquad
 L=\max_i S_i,\qquad d_i=L-S_i.
\]

Define the transformed cyclic data by

\[
 \begin{split}
 z_i&=2^{d_i}x_i-x_{i+j},\\
 c_i&=2^{d_i}-1,\qquad f_i=e_{i+j}.
 \end{split}                                                    \tag{1}
\]

Since \(d_{i+1}-d_i=e_i-e_{i+j}\), direct substitution gives

\[
 2^{f_i}z_{i+1}=3z_i+c_i.                                      \tag{2}
\]

The conductor stays exactly \(\Delta\), since \(f\) is a rotation of
\(e\). Let \(R_i\) be the full numerator of (2), computed with the
coefficient vector \(c\). Uniqueness of its rational cyclic solution,
or direct expansion of its carry sum, gives

\[
 R_i=2^{d_i}\rho_i-\rho_{i+j},\qquad z_i=R_i/\Delta.              \tag{3}
\]

If the window sums are nonconstant, \(c\ge0\) is nonzero. Every
cyclic reading of its numerator is then positive, so every \(z_i>0\).
At a maximum-window cut \(S_i=L\), this proves

\[
 0<R_i=\rho_i-\rho_{i+j}<\rho_i.                               \tag{4}
\]

For a primitive word, every proper window has nonconstant sums:
constant sums would imply \(e_i=e_{i+j}\), a proper cyclic period.
No ordering statement about the \(x_i\) was used to derive (4).

If the original cycle is integral, all \(z_i\) are positive integers.
Their parity must be retained: \(z_i\) is odd when \(d_i>0\), and
even when \(d_i=0\). The exponents \(f_i\) in (2) are prescribed
affine denominators. They need not be the exact valuations of
\(3z_i+c_i\); in particular, the next \(z\) can be even. Equation
(2) is not another ordinary Syracuse cycle.

## Whole-conductor transfer and exact recovery

Let \(u_i=(e_i,\ldots,e_{i+j-1})\), and put
\(D_*=2^L-3^j\). The maximum of the window sums is at least their
mean \(jA/K>j\log_2 3\), so \(D_*>0\). The ordinary prefix formula
and (1) give the exact identity

\[
 \begin{split}
 2^{S_i}\rho_{i+j}&=3^j\rho_i+\Delta\rho(u_i),\\
 2^{S_i}R_i&=D_*\rho_i-\Delta\rho(u_i).                         \tag{5}
 \end{split}
\]

Consequently, with \(g=\gcd(\Delta,\rho_i)\),

\[
 \gcd(\Delta,R_i)
   =\gcd(\Delta,D_*\rho_i)
   =g\,\gcd(\Delta/g,D_*).                                    \tag{6}
\]

Powers of two are units modulo the odd conductor. In particular the
old whole-word gcd divides every transformed numerator. Equality of
the two gcds requires the extra condition
\(\gcd(\Delta/g,D_*)=1\); it is not automatic.

The missing reverse integer condition is explicit. If the transformed
fixed point \(z_i\) is integral, then

\[
 x_i=\frac{2^{S_i}z_i+\rho(u_i)}{D_*},\qquad
 x_i\in\mathbb Z
 \ \Longleftrightarrow\
 D_*\mid 2^{S_i}z_i+\rho(u_i).                                \tag{7}
\]

The resulting \(x_i\) is positive. When (7) holds, the positive-word
bridge recovers every original integer step. Thus (2), its prescribed
word, and (7) are an exact representation of original integer
solutionhood. Dropping (7) enlarges the domain.

Here is an explicit enlargement control, inside \(K<A<2K\):

\[
 \begin{array}{c|c}
 e=(1,1,3),\quad j=1&\Delta=5\\
 (\rho_0,\rho_1,\rho_2)&(19,31,49)\\
 f,\ c&(1,3,1),\ (3,3,0)\\
 (R_0,R_1,R_2)&(45,75,30).
 \end{array}
\]

The original gcd is 1, while the new gcd is 5. The transformed cycle
is the positive integer cycle \((9,15,6)\) of (2), but it does not
recover an integer original cycle. At maximum cut \(i=2\),
\(D_*=5\), \(z_2=6\), and \(2^3z_2+1=49\) fails (7).
The example refutes the reverse implication without its recovery
condition, not the forward implication.

## Why positive iteration stops

For a nonnegative cyclic carry vector \(c\), any subsequent difference
of the form

\[
 \widetilde c_i=q_i c_i-c_{i+h},\qquad q_i>0,                  \tag{8}
\]

can be nonnegative only if its support is invariant under shift \(h\).
Indeed, \(c_i=0\) forces \(c_{i+h}=0\); the two shifted zero sets
have the same cardinality, so they coincide. This argument permits
arbitrary positive \(q_i\), including every positive dyadic alignment.

If \(K\) is prime, a nonempty proper subset of the cyclic index set
is invariant under no nonzero shift. Every first difference of a
nonconstant prime-length word has a nonempty proper support: some
\(d_i=0\), and some \(d_i>0\). Therefore **every nontrivial second
cyclic subtraction has a negative coefficient**, regardless of its
positive alignment factors.

This is an exact failure of closure of the proposed positive iteration.
It is not a theorem excluding prime-length Collatz cycles. On any
such hypothetical cycle, the same construction would stop in this
way, with the recovery condition still attached.

The obstruction is not confined to a bounded circuit count. For
sufficiently large primes \(p\), set

\[
 \begin{split}
 K&=p,\quad A=\lceil p\log_2 3\rceil,\\
 a&=2p-A+3,\quad b=2A-3p-7,\\
 e&=(1,2)^a\,2^b\,(5).
 \end{split}                                                   \tag{9}
\]

Here \(a>b\ge1\), the word has the displayed cell, and its circuits
are \(a\) copies of \((2,1)\), \(b\) of \((1,1)\), and one
\((1,4)\). Its minimum exceptional count is \(b+1\), which tends
to infinity; its local-minimum count is \(a+b+1\). The unique letter
5 excludes every literal standard-block parse. Its proper prefixes
satisfy \(E_i\le i\log_2 3\): the alternating prefix has negative
drift, and the increasing heights in the following 2-run end at

\[
 A-5-(p-1)\log_2 3<\log_2 3-4<0.
\]

At \(j=1\) the new support has exactly \(p-1\) entries.
These are ambient word controls, not asserted integral survivors.
In particular, neither their large counts nor their parser omission
proves membership in the surviving integral complement.

## A smaller numerator at one cut is not global height descent

For \(j=1\), write \(H=\max e_i\). Formula (1) becomes

\[
 z_i=\frac{(2^H-3)x_i-1}{2^{e_i}}.                            \tag{10}
\]

Suppose a nontrivial positive integer cycle exists and let
\(X=\max x_i\ge3\). If \(H\ge3\), its transformed maximum is
strictly greater than \(X\).

To prove this, take an index \(i\) with \(x_i=X\). If \(e_i<H\),
then \(z_i=2^{H-e_i}X-x_{i+1}>X\), since distinctness gives
\(x_{i+1}<X\). If \(e_i=H\), the preceding exponent must be 1:
an exponent at least 2 would require
\(x_{i-1}\ge(4X-1)/3>X\). Hence

\[
 z_{i-1}=\frac{(2^H-3)X-2^{H-1}}3>X.
\]

At \(H=3\) the last comparison is \(X>2\), and its left side
increases with \(H\). Thus the proposed maximum-value complexity
increases on precisely these hypothetical integral objects.

At \(H=2\), (10) instead gives \(z_i=(x_i-1)/2^{e_i}<X/2\).
This is a genuine decrease, but it reaches the different affine
carry class (2), with zeros and even vertices. It does not give
an induction inside ordinary Syracuse cycles.

The height cost is unbounded even in the positive corridor
\(K<A<2K\). For sufficiently large primes \(p\), put

\[
 \begin{split}
 A&=\lceil p\log_2 3\rceil,\quad
 u=\lfloor p/4\rfloor,\quad v=\lfloor p/12\rfloor,\\
 t&=p-2u-v-1,\qquad H=A-p-u-v+1,\\
 e&=(1,2)^u\,2^v\,1^t\,(H).
 \end{split}                                                   \tag{11}
\]

There are \(u+v+1\) circuits, minimum exceptional count \(v+1\),
and \(H/p\) tends to \(\log_2 3-4/3>0\).
The proper-prefix corridor follows from
\(19/12<\log_2 3\): at the end of the 2-run its height is less
than \(-u/6+5v/12\le-p/144+1/6<0\), and the subsequent 1-run
only lowers it. The preceding alternating prefix also stays below
zero.

The rational cycle has maximum \(X>1\), since it includes two
consecutive exponent-1 steps. At a maximum with exponent at most 2,
\(\max z_i>(2^{H-2}-1)X\). If the maximum occurs at the unique
letter \(H\), its preceding exponent is 1, and
\(\max z_i>((2^{H-1}/3)-1)X\). Therefore in every case

\[
 \frac{\max z_i}{\max x_i}>\frac{2^{H-1}}3-1.                 \tag{12}
\]

This proves unbounded height growth for the operation on its stated
positive rational domain. It does not assert integer realizability
of (11).

## Signed repair and its failure test

Allowing negative carries gets past the support obstruction but loses
the positive-sum size estimate. Define the absolute carry mass at
a specified cut by

\[
 {\cal M}(f,c)=
 \sum_{i=0}^{K-1}3^{K-1-i}2^{F_i}|c_i|,
 \qquad F_i=\sum_{h<i}f_h.
\]

On the retained example, apply the \(j=1\) difference once more to
\(f=(1,3,1),c=(3,3,0)\). The new data are

\[
 f'=(3,1,1),\qquad c'=(9,3,-3).
\]

At its maximum-window cut \(i=1\), the old numerator is 75 and
the new numerator is 45, while the new absolute mass is
\(27+18+36=81>75\). Thus a decrease of the signed numerator does
not imply a decrease of this absolute mass. The second transformed
cycle is again positive integral, \((21,9,15)\), but the original
recovery failure persists.

Nor may a cut be changed for free: (4) concerns its specified
maximum-window cut. The following operation can select a different
cut with a larger starting numerator. A global induction must name
one complexity on the complete labelled object.

## Post-mortem and remaining obligation

The attempted move uses whole-word arithmetic and has a real positive
first step. Its failure is more specific than an absence of circular
order:

- Forward divisibility survives, but its converse needs (7).
- Positive subtraction creates zero carries; at prime period its
  new support prevents another positive cyclic subtraction.
- At maximum exponent at least 3, the maximum of a hypothetical
  integral cycle increases under the one-step comparison.
- Signed differences can lower a selected numerator while increasing
  the absolute carry mass that a size argument needs.

[Deleting zero-carry arrows](zero_compression.md) does not repair
these failures for free: it changes the slopes and exposes nonsmooth
carry coefficients. That account states the exact next arithmetic
question rather than treating a smaller arrow count as bounded rank.

The positive cyclic-subtraction induction is therefore not a viable
unrestricted route as stated. Retrying it would require a new operation
on the induced labels, with an exact inverse integer condition and
control of all coefficient and height costs. A signed method is not
refuted in general, but the displayed absolute-mass proposal fails.
No uniform relation extractor or terminal exclusion is supplied.
The [combined sketch](../../../../../spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch.md)
keeps this failed construction beside the exact surviving domain.

The deterministic [evidence](evidence/_index.md) checks the stated
identities, the recovery failure, positive support obstruction on a
bounded domain, and the named growth and signed-mass controls.
The universal statements above rest on their proofs, not on sampling.
