---
name: theory/g0_cycles/L9080_marked_source_divisor_transport/_proof
desc: "Source-paid marked seeds have exact whole-numerator and intermediate phase transport at every same-count return."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9080_marked_source_divisor_transport/_proof

***

All source subscripts are cyclic. The rotation identity gives
\[
2^{e_j}X_{j+1}=3X_j+c,
\]
with all $X_j$ positive odd integers. The same actual forcing $c$ is
used for the marked trajectory throughout.

## Closure and the complete divisor

Compose the actual target rows
$2^{f_i}Y_{i+1}=3Y_i+c$. Since the target returns and its total is $A$,
\[
DY_0=cN(f).
\]
Because $D=Gc$, cancellation gives $N(f)=GY_0$. Substituting the
source-paid initial seed proves
\[
N(f)=\sum_j a_jN(w^{(j)})+tD,\qquad
\gcd(N(f),D)=G\gcd(Y_0,c).
\]
This uses the entire actual return. Paying the initial denominators alone
would not imply it. In particular a rational native source is not an
ordinary source; ordinary preservation uses its actual $c=1$.

## Every intermediate phase and the seam

Suppose the chart holds at step $i$. Replacing each $3X_{j+i}$ by
$2^{e_{j+i}}X_{j+i+1}-c$ in $3Y_i+c$ and dividing by $2^{f_i}$ gives
exactly the two recurrences in the statement. Induction proves every chart.
Every source phase traverses the same total $A$, so after $K$ target
steps its coefficient is multiplied by $2^{A-A}=1$.

For completeness, let $F_i=\sum_{r<i}f_r$. Unrolling the scalar
recurrence gives
\[
2^At_K=3^Kt_0+N(f)
 -\sum_{i=0}^{K-1}3^{K-1-i}2^{F_i}\sum_j a_{j,i}.
\]
For a fixed $j$, $2^{F_i}a_{j,i}$ is $a_{j,0}$ times the literal
power of two from the first $i$ source exponents starting at $j$.
The last sum is therefore $\sum_j a_{j,0}N(w^{(j)})$.
Consequently $t_K=t_0$ is equivalent to the full numerator identity.
A formal chart recurrence has not supplied this seam equation.
Integral or dyadic initial coefficients give dyadic intermediate charts.

## Source contrasts and rank

For $\Delta=\sum_j b_j(X_j-c)$ and an integer $q>0$, an integral
positive odd seed $Y_0=c+\Delta/q$ satisfies, if it closes in the cell,
\[
qN(f)=\sum_j b_jN(w^{(j)})+
       \left(q-\sum_j b_j\right)D.
\]
The coefficients may have either sign. If $q=2^h$ and $\Delta\ne0$,
odd integrality is exactly $0\le h<v_2(\Delta)$; positivity is separate.
For $\Delta=0$ the seed is the base point $c$, whose cycle has $A=2K$.

A target gcd gain does not authorize renormalizing its minimum. Compare
actual labels $N(f^{(i)})/G$, at the source forcing $c$, and reduce both
words to primitive roots before computing $(A-K,b,m)$. The theorem alone
allows identical words, rotations, and larger-rank returns.

The literal witnesses in the
[[research/g0_cycles/recursive_denominator_targets/marked_source_targets/seed_repairs|source-marker account]]
are also checked through every variable-height carry of
[[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073's independent transport representation]].
That is additional finite evidence, not a premise needed for the proof above.
