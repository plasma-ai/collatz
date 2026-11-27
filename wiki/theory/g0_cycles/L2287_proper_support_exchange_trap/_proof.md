---
name: theory/g0_cycles/L2287_proper_support_exchange_trap/_proof
desc: "A rational Collatz circuit with norm above one is strictly minimal against every other triangle sharing any of its vertices."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:35:00Z
---

# theory/g0_cycles/L2287_proper_support_exchange_trap/_proof

***

Read `comparison.L2171` in
`wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json`.
Starting from its positive affine fixed point, reconstruct the K=306,
E=485 primitive odd rational orbit. Set H=max floor(log_2 x_i),
t_i=H-floor(log_2 x_i), l_i=2^t_i and u_i=l_i*x_i.
For each unordered triple, order its indices by increasing u. Divide
(l_j-l_k,l_k-l_i,l_i-l_j) by the gcd of its components; if all are zero,
use (1,-2,1). This defines one canonical value Z for each triple.
The norm of nonzero z is N(z)=|z|*|z|_2*|z|_3.

Let d be the reduced common denominator of the orbit. It is prime to six.
Write u_i=U_i/d. The canonical coefficients are integers, so for any triple
its norm is strip23(sum(c_i*U_i))/d, even if its numerator shares factors
with d. This exact integer formula tests the finite comparisons.

For T={247,250,258}, the increasing-u order is (258,250,247), with heights
(28,27,26) and coefficients (1,-3,2). Put n=strip23(sum(c_i*U_i)). The
entry point checks d<n and 4n<5d. It then enumerates every other triple
T' meeting T exactly once, assigning it to its least index in T' intersect T,
and verifies strip23(sum(c'_i*U_i))>n. This inequality also rules out zeros.
The number of these triples is

\[
 3\binom{305}{2}-3\cdot304=138168.
\]

For clarity, inclusion-exclusion counts all triangles meeting T as
3*binom(305,2)-3*304+1; removal of T subtracts the last one.
The trap norm is approximately 1.205323445597874; the least replacement
norm is approximately 1.6449914990992105. Only exact comparisons are used.

The same replay checks every pair difference, all with norm at least one,
and independently checks the disjoint triangle (270,262,257), whose odd
coefficient vector (-1,21,-20) has norm strictly below 1/3. Thus there are
successful global choices, but no allowed nonincreasing move from T.

A move replacing one or two vertices produces a triangle meeting T, so
every such move strictly raises the norm. No plateau can be entered. An
arbitrary replacement of all three states is outside this obstruction;
two successive unrestricted two-vertex moves can already reach any
triangle, so allowing unconstrained look-ahead restores the original
global selection problem rather than proving it.
