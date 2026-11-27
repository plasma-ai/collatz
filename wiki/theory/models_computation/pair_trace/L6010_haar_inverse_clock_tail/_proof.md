---
name: theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_proof
desc: "A summable word moment gives almost-sure attainment, and a tilted prefix-free stopping line gives the sharp upper-tail exponent two."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:00:00Z
---

# theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_proof

***

For a chronological binary word \(v\), write

\[
 F_v(y)=\frac{3^P y+C_v}{2^M},\qquad c_v=\frac{3^P}{2^M}.
\]

The affine branches are \(F_0(y)=y/2\) and
\(F_1(y)=(3y+1)/2\). The complete inverse guard at
\(\xi\in\mathbb Z_3\) is \(3^P\mid 2^M\xi-C_v\).
Since two is a ternary unit, this defines one residue cylinder of
Haar measure \(3^{-P}\). It also implies every intermediate ternary
integrality condition, by peeling off the inverse branches.

## Finiteness and attainment

For \(1<\theta<2\), summing over all length-\(M\) words gives

\[
 \mathbb E\sum_{|v|=M}\boldsymbol1_{\{v\text{ admissible}\}}c_v^\theta
 =m(\theta)^M,\qquad
 m(\theta)=2^{-\theta}+(3^\theta/3)2^{-\theta}.
\]

The function \(m\) is strictly convex, with \(m(1)=m(2)=1\).
Consequently \(m(\theta)<1\) between those endpoints. Tonelli's
theorem gives a finite expectation for the sum over all finite words.
That sum is finite almost surely. On this event, only finitely many
admissible words have clock at least any specified positive threshold.
The empty word has clock one; hence the supremum is finite and attained
among the finitely many words with clock at least one.

## The stopping line

Explore formal binary inverse words from the endpoint, stopping each
path when its clock first reaches \(t>1\). The reverse words at these
first crossings are prefix-free in the binary tree. For a stopped word,

\[
 3^{-P}c_v^2=(1/4)^{M-P}(3/4)^P.
\]

The right side is the mass of its binary cylinder for independent
binary letters of probabilities \(1/4,3/4\). These cylinders are
disjoint, so their total mass is at most one. This auxiliary binary
measure does not identify the arithmetic branches with independent
random variables.

If an admissible word has clock at least \(t\), its inverse path has
an admissible first crossing. The union bound for the corresponding
complete ternary cylinders therefore yields

\[
 \mu\{K\geq t\}
 \leq\sum_{v\text{ first crossing}}3^{-P}
 \leq t^{-2}\sum_v3^{-P}c_v^2
 \leq t^{-2}.
\]

Almost-sure attainment justifies the event with a weak inequality;
the exceptional null set is irrelevant. At \(t=1\) the bound is
equality. Layer-cake integration, using \(K\geq1\), gives

\[
 \mathbb E K^p
 =1+\int_1^\infty p t^{p-1}\mu\{K>t\}\,dt
 \leq1+\frac p{2-p}=\frac2{2-p},\qquad 0<p<2.
\]

The tilted binary walk has positive logarithmic drift:
\(3\log3-4\log2>0\). Its first-crossing cylinders in fact have
total tilted mass one. Their clocks are less than \(3t/2\), so the
sum of their *ternary measures* is between \(4/(9t^2)\) and
\(1/t^2\). Their ternary cylinders can overlap. This expected count
does not give a matching lower bound for their union.

## Positive integers and the sign control

At a positive integer endpoint \(x\), the complete guard makes every
inverse state a positive integer with the required parity. Doubling
preserves positivity; an eligible odd inverse \((2x-1)/3\) has
\(x\geq2\) and is a positive odd integer. Thus \(K(x)\) agrees
with the actual inverse clock defined by
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008's positive-source calculus]].
This identification does not turn a Haar bound into a pointwise bound.

For the \(3x-1\) map the same cylinder measures and stopping proof
apply. Nevertheless the positive cycle \(5,7,10\) has clock
\(9/8\), giving an infinite inverse maximum at the integer endpoint
5. This explicitly separates the almost-everywhere statement from an
all-positive-integer conclusion.
