---
name: theory/g0_cycles/L902_positive_inverse_green_potential/_proof
desc: |
  A telescoping path weight and summable counting measure construct
  the critical Green function. Geometric loss at successive visits
  proves finiteness without any cycle-exclusion assumption.
tags: []
sources: []
created: 2026-10-21T05:29:39Z
updated: 2026-10-21T05:29:39Z
---

# theory/g0_cycles/L902_positive_inverse_green_potential/_proof

***

Use the definitions in
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]],
and write `U(z)=(3z+1)/2^(v_2(3z+1))` for the actual map on
positive odd integers. A permitted inverse edge `n -> z` has
`3z+1=2^a n`; conversely every `z` has exactly one forward
edge and exponent. Thus length-`m` inverse paths from `n` are
in bijection with the positive odd `z` satisfying `U^m(z)=n`.
This remains true when an orbit repeats. No infinite backward
branch contributes twice at a fixed length and starting integer.

Put `z_i=U^i(z)` and let `a_i=v_2(3z_i+1)`. Since
`b=2^(-sigma)`, each edge has the exact factorization

\[
 3p b^{a_i-1}
   =\Lambda(3/2^{a_i})^\sigma
   =\Lambda\left(\frac{z_{i+1}}{z_i}\right)^\sigma
                q_\sigma(z_i).
\]

Multiplication telescopes, giving

\[
 \frac{f_m(n)}{\Lambda^m n^\sigma}
 =\sum_{z:\ U^m(z)=n} z^{-\sigma}
       \prod_{i=0}^{m-1}q_\sigma(U^i(z)).              \tag{1}
\]

Every factor on the right lies strictly between zero and one.
Consequently it is at most `Z_sigma`. The summability of that
constant follows from `sigma>1`; monotonicity of `x^(-sigma)`
also gives

\[
 Z_\sigma\le1+\frac12\int_1^\infty x^{-\sigma}\,dx
              =1+\frac1{2(\sigma-1)}.                 \tag{2}
\]

To sum (1) over `m`, fix its starting integer `z`. List its
visits to `n` in increasing time. The product for the first visit
is at most one. Between any two successive visits, the product
acquires a factor `q_sigma(n)` from leaving the earlier visit,
and all its other new factors are at most one. Thus the total
contribution of these visits is at most

\[
 1+q_\sigma(n)+q_\sigma(n)^2+\cdots
     =\frac1{1-q_\sigma(n)}.
\]

This argument allows finitely many visits, no visit, or a periodic
orbit; it assumes no cycle theorem. Interchanging the nonnegative
sums now proves

\[
 V(n)\le\frac{n^\sigma Z_\sigma}{1-q_\sigma(n)}<\infty.
\]

The term `m=0` is one. Also `sigma>1` implies
`q_sigma(n)<=3n/(3n+1)`, which gives the simpler stated
polynomial bound.

Another interchange of nonnegative sums is now justified and yields

\[
 (P_pV)(n)=\sum_{m\ge0}\Lambda^{-m}f_{m+1}(n)
           =\Lambda(V(n)-1).                          \tag{3}
\]

The identity is strictly below `Lambda V(n)` at every point.
It is a constructed functional and a proved drift, not a
hypothesis that the cycle count vanishes.

Finally take `n_t=2*3^t-1`. Its first `t` inverse exponents
may all be one, because

\[
 R_1^j(n_t)=2^{j+1}3^{t-j}-1\quad(0\le j\le t)
\]

are all positive odd integers. This single path has weight
`(3p)^t`, so

\[
 V(n_t)\ge\Lambda^{-t}f_t(n_t)
        \ge(3p/\Lambda)^t=(3/2)^{\sigma t}.
\]

Therefore `V` is unbounded. Applying (3) along this sequence
makes `(P_pV)(n_t)/V(n_t)` tend to `Lambda` from below.
Equation (3) bounds all ratios above by `Lambda`, proving the
stated supremum and the impossibility of a smaller uniform factor
for this particular potential.
