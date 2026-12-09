---
name: theory/models_computation/pair_trace/L7831_finite_horizon_escape_count/_proof
desc: "Complete argument and precise limits for L7831."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L7831_finite_horizon_escape_count/_proof

***

## Affine carry and the exact parity sample

Write \(T^t(y)=Z_ty+d_t\), where \(Z_t=3^{o_t}/2^t\).
If the odd steps occur at times \(t_j\), their contributions to the
carry satisfy

\[
0\le d_t\le\sum_{i=1}^{o_t}\frac{3^{i-1}}{2^i}
          =(3/2)^{o_t}-1\le(3/2)^k-1\le N/2.                  \tag{1}
\]

For the last inequality check \(k=2\) directly and use
\((3/4)^k\le1/2\) for \(k\ge3\). Keeping the minus-one term
is necessary for that elementary uniform proof.

The first \(k\) parities of sources \(1,\ldots,2^k\) run
through all binary words once. Induct on \(k\): the two lifts of a
source class modulo \(2^k\) have the same first \(k\) parities,
and their \(k\)-th images differ by the odd integer \(3^{o_k}\),
so their next parities differ. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus uniform sampling of those **actual
integer sources** makes \(Z_t\), \(0\le t\le k\), a
nonnegative martingale with one-step multipliers \(3/2,1/2\), each
of conditional probability \(1/2\).

If \(T^t(y)>N^A\), (1) implies \(Z_t>N^{A-1}/2\).
Stopping the martingale at its first crossing of a level \(\lambda\)
or at \(k\) gives
\(1\ge\lambda\Pr(\max_{t\le k}Z_t\ge\lambda)\).
Multiplying by \(N\) proves the bound \(2N^{2-A}\).
For \(A=2\), the deterministic bound
\(T^t(y)\le3^k+(3/2)^k-1<N^2\), \(k\ge2\), gives zero.
Indeed \(3^k\le(9/16)N^2\) and \((3/2)^k-1\le N/2\).

## Controls and limitation

For the 3x-1 shortcut the same parity bijection and homogeneous clock
hold, while \(d_t\le0\). The threshold becomes \(N^{A-1}\),
giving \(N^{2-A}\); its ordinary cycles remain possible.
For 5x+1 the clock's mean factor is \((5/2+1/2)/2=3/2\), so
this proof does not apply. This failure is not evidence of divergence.
The source interval supplies only \(k\) uniformly distributed bits;
no renewed random sample after that horizon is inferred.

## Verification

Author-recorded elementary proof. The shared exact checker tests every
parity word and the \(A=3/2\) integer crossing counts for
\(k=2,\ldots,14\), both signs, and the deterministic \(A=2\)
bound. These finite tests supplement the all-\(k\) proof.
