---
name: theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_proof
title: "Selected return leaves alone carry predecessor pressure: argument"
desc: "A finite inverse code, its bounded multiplicity, and a two-height selected-leaf consumer."
created: 2026-10-26T18:10:28Z
updated: 2026-10-26T18:10:28Z
---

# Selected return leaves alone carry predecessor pressure: argument

***

Write \(\theta=41/64\), \(C_0=256^5=2^{40}\), and \(B_0=9330\).
For positive \(x\), its binary mantissa is the unique number in
\([1,2)\) obtained by multiplying \(x\) by an integer power of two.

## A bounded inverse construction

For any fertile integer \(w\), meaning \(3\nmid w\), choose
\(s\in\{3,4,5,6,7,8\}\) such that

\[
u=(2^s w-1)/3
\]

is an odd fertile integer. Such a choice exists: the three exponents
of the correct parity give residues \(1,4,7\) modulo nine for
\(2^s w\); the latter two give fertile children. Choose the least
admissible exponent. Then \(u\ge5\), \(u<256w\), and the explicit
shortcut path from \(u\) to \(w\) has every vertex at most \(256w\).

For each \(r\in[1,2)\), at least one \(j\in\{0,1,2,3,4\}\)
makes the mantissa of \(r/3^j\) lie in \([25/16,31/16]\).
Here is an exact covering certificate; the intervals in the left
column cover \([1,2)\), with the right endpoint 2 omitted.

| Input interval | Choice of j |
|---|---:|
| [1, 2511/2048] | 4 |
| [75/64, 93/64] | 1 |
| [675/512, 837/512] | 3 |
| [25/16, 31/16] | 0 |
| [225/128, 2) | 2 |

Each row follows by multiplying \(r/3^j\) by the appropriate power
of two. Consecutive intervals overlap, so no approximation to
\(\log_2 3\) is needed.

Starting from the odd fertile \(u\), choose such a \(j\) and apply
the same fertile-child construction \(j\) further times. Write the
result as \(v\). If the further exponents are \(s_1,\ldots,s_j\),
and \(S_i=s_1+\cdots+s_i\), then exactly

\[
v=\frac{2^{S_j}}{3^j}(u-e_j),\qquad
e_j=\sum_{i=1}^j\frac{3^{i-1}}{2^{S_i}}<\frac15.
\]

For \(j=0\), take \(v=u\) and \(e_0=0\). Since \(u\ge5\), the
mantissa of \(v\) lies in \([3/2,31/16]\): the lower endpoint follows
from \((25/16)(1-1/25)=3/2\), and the upper endpoint is below 2.
Thus no binary normalization boundary is crossed. All constructed
vertices and their paths to \(w\) are at most \(C_0w\).

There are at most five inverse steps in total. For each fixed exponent
word the output is an affine function of \(w\) with positive slope,
and is therefore injective. There are at most

\[
6+6^2+6^3+6^4+6^5=9330=B_0
\]

possible words. Consequently at most \(B_0\) fertile inputs \(w\)
produce the same odd output \(v\), even though the selected code
depends on the input.

## Transfer of the entire boxed predecessor count

Let \(\mathcal P_b(X)\) be the shortcut predecessors reaching \(b\)
along paths entirely at most \(X\). For \(n\in\mathcal P_b(X)\),
put \(w=n\) if \(3\nmid n\). Otherwise halve until the first odd
value and take its odd step; let \(w\) be that image. This step occurs
before or at the first hit of \(b\), since \(b\equiv2\pmod3\).
Hence \(w\) is fertile, \(w\le X\), and its path to \(b\) stays in
the same box.

For each fixed \(w\), the sterile inputs have the form
\(2^r(2w-1)/3\), and there is at most one additional fertile input,
namely \(n=w\). Thus at most \(2+\lfloor\log_2 X\rfloor\) original
inputs give this \(w\). Applying the inverse construction gives at
least

\[
N\ge\frac{|\mathcal P_b(X)|}
 {B_0(2+\lfloor\log_2 X\rfloor)}
\]

distinct fertile odd integers \(v\), with mantissa in
\([3/2,31/16]\), whose paths to \(b\) stay at most \(C_0X\).
These are distinct integers, not an enumeration of inverse paths.

Now take \(X=(A-1)/C_0\). Every such \(v\) is below \(A\). Its
highest doubling \(m<A\) satisfies

\[
3A/4\le m\le31A/32<A.
\]

At height \(2A\) its top is \(2m\). Exactly one of \(m,2m\) is
\(1\pmod3\). At that height it is a selected leaf of L5405.
Indeed the lower boundary \(3A/4\) is divisible by three for dyadic
\(A\ge4\), so a fertile integer top there is strictly greater than
\(3A/4\), satisfying the exact endpoint \((3A+1)/4\). The same
argument applies at \(2A\). Different \(v\)'s have different odd
parts and therefore give different leaves at either height.

Suppose \(b\) reaches \(4A\), and denote its first exit labels at
\(A,2A,4A\) by \(a_A,a_{2A},a_{4A}\). All the constructed paths
to \(b\) lie below \(A\). It follows that

\[
\eta_A(a_A)+\eta_{2A}(a_{2A})\ge N.
\]

The label \(a_A\) survives to \(a_{2A}\), and \(a_{2A}\) survives
to \(a_{4A}\). Therefore

\[
U(A)+U(2A)\ge\eta_A(a_A)^2+\eta_{2A}(a_{2A})^2\ge N^2/2.
\]

When \(X\ge64b\),
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|the boxed floor]]
gives \(|\mathcal P_b(X)|\ge c(X/b)^\theta\). Substitution is the
claimed lower bound. The first-exit mask is essential: survival through
\(4A\), rather than just through \(A\), justifies both energy terms.

## Conditional completion and peak bound

If an orbit is unbounded, fix one of its post-odd points
\(b\equiv2\pmod3\). The lower bound applies at every sufficiently
large dyadic height and gives a positive constant times
\(A^{41/32}/(\log A)^2\). The assumed upper bound for the adjacent
pair is at most \(D(1+2^{5/4})A^{40/32}\), a contradiction.

For the quantitative consequence, let \(m\) be large and choose a
dyadic \(A\) with \(m^{42}\le A<2m^{42}\). If \(M(m)\ge4A\),
its first post-odd point \(b\) is at most \((3m+1)/2\le2m\), and
it too reaches \(4A\). The box threshold holds for large \(m\).
The lower and upper bounds would give

\[
A^{1/32}\le C_1 m^{41/32}(\log A)^2
\]

with \(C_1\) independent of \(m\). This contradicts
\(A\ge m^{42}\) for large \(m\). Thus \(M(m)<4A<8m^{42}\).
The same argument works with any power strictly greater than 41.

The construction uses literal \(3x+1\) inverse branches and ordinary
integer tops in an archimedean box. For \(5x+1\), every new odd start
in \([A,2A)\) exits \(2A\) immediately, so the analogous returning
source is zero and this injection does not transfer. Bounded cycles
of \(3x-1\) do not contradict a boundedness criterion. No comparison
map's predecessor floor or divergent orbit is assumed.
