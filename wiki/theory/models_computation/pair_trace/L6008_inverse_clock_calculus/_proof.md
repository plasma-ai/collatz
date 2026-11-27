---
name: theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_proof
desc: "Attainment, maximizing prefixes, and the exact recurrence for inverse clocks of positive integer shortcut orbits."
tags: []
sources: []
created: 2026-10-26T10:34:14Z
updated: 2026-10-26T10:34:14Z
---

# theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_proof

***

Use \(T(x)=x/2\) at even integers and \(T(x)=(3x+1)/2\) at odd integers.
A chronological parity word of length \(M\), odd count \(P\), and affine
carry \(C\geq0\) gives

\[
 T^M(y)=\frac{3^P y+C}{2^M}.
\]

The empty word has \(M=P=C=0\). Define

\[
 \kappa(x)=\sup\{3^P/2^M:y\in\mathbb Z_{>0},\ T^M(y)=x\}.
\]

## Attainment

The empty word gives \(\kappa(x)\geq1\). For every eligible source and
clock \(c=3^P/2^M\), positivity of the carry gives

\[
 cy\leq x,\qquad c\leq x/y\leq x.
\]

Only sources \(1\leq y\leq x\) can have \(c\geq1\). For each such source
that hits \(x\), the first visit has its largest clock. Indeed, a later
visit repeats a positive cycle at \(x\). The cycle's affine equation is
\(x=ax+b\), where \(b>0\): an all-even nonempty word cannot fix a
positive integer, so the cycle contains an odd input. Consequently
\(a=1-b/x<1\), and repeating it reduces the clock.

The finitely many first-hit clocks from \(1,\ldots,x\), together with the
empty clock, therefore attain the supremum. This reasoning does not decide
which of those finitely many sources ever hit \(x\). In particular, it
does not assume a solution of the hitting problem.

## Maximizing prefixes

Suppose a word from \(y\) to \(x\) attains \(\kappa(x)\). If one prefix
has multiplier \(a<1\) and ends at \(u\), its remaining suffix is an actual
positive integer path from \(u\) to \(x\), with clock \(\kappa(x)/a\).
This is larger than \(\kappa(x)\), a contradiction. Thus every prefix
has multiplier at least one.

This step uses the intermediate value \(u\) as a new positive integer
source. It is not a statement about a word without a positive realizer.

## Exact branching

The positive predecessors of \(x\) are \(2x\), of clock \(1/2\), and,
only when \(x\equiv2\pmod3\), the odd integer \((2x-1)/3\), of clock
\(3/2\). Splitting a nonempty inverse word at its final edge proves

\[
 \kappa(x)=
 \max\left(1,\frac{\kappa(2x)}2,
       \frac32\kappa\!\left(\frac{2x-1}3\right)\right),
\]

with the last term omitted when its integer condition fails.

Let \(x_s=T^s(n)\), let \(O_s\) count odd inputs before time \(s\), and
put \(A_s=3^{O_s}/2^s\). At \(x_{s+1}\), one predecessor is \(x_s\).
If \(x_s\) is odd, the other predecessor is
\(z_s=3x_s+1\), with final clock \(1/2\).
If \(x_s\equiv4\pmod6\), the other predecessor is
\(z_s=(x_s-1)/3\), with final clock \(3/2\).
There is no other predecessor in the remaining even case. Dividing the
branching identity by \(A_{s+1}\) gives

\[
 M_{s+1}=\max(M_s,1/A_{s+1},\beta_s),\qquad
 M_s=\kappa(x_s)/A_s,
\]

\[
 \beta_s=
 \begin{cases}
 \kappa(3x_s+1)/(3A_s),&x_s\text{ odd},\\
 3\kappa((x_s-1)/3)/A_s,&x_s\equiv4\pmod6,\\
 0,&\text{otherwise}.
 \end{cases}
\]

## Boundary conditions and controls

The recurrence and \(1\leq K(x)\leq x\) do not uniquely characterize
\(\kappa\). The function \(K(x)=x\) satisfies both, because its even
branch equals \(x\) and its odd branch equals \(x-1/2\). However
\(\kappa(3)=1\): all positive ancestors of a multiple of three are obtained
by successive doublings. Iterating the branching formula from the empty
clock \(1\) gives the finite-depth maxima, whose supremum is \(\kappa\),
the least nonnegative solution containing the empty clock. No boundary
condition at infinity has been inferred.

The positive carry is essential for attainment. For the \(3x-1\) shortcut
map, the positive cycle \(5,7,10\) has multiplier \(9/8>1\), so its
repetitions give unbounded inverse clocks at \(5\). For the \(5x+1\)
map the positive-carry calculus remains valid with multiplier five.
The additional rare-prefix estimate used by L6009 fails for that map;
the present recurrence alone proves no convergence statement.
