---
name: theory/g1_tower/L3843_thin_comparison_separation/_proof
desc: Proof, finite scope and open application of L3843.
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/g1_tower/L3843_thin_comparison_separation/_proof

***

All logarithms are base two. For q=3 (or q=5 where explicitly
stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
the full zero relation has no nonempty proper zero subsum.

The conditional upper-bound consequences use the fixed-dimensional
arithmetic premise consumed by [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
at that premise's existing standing: for every fixed nondegenerate
coordinate dimension and epsilon>0, Phi<=epsilon log H+C_dimension(epsilon).
Constants are fixed before the asymptotic limit. This page does not prove
a dimension-uniform version or independently audit that premise.

The example comparison class uses [[theory/g1_tower/L3838_joint_common_phase_price/_index|L3838 for its intrinsic-height upper premise]].

## One bounded-dimensional comparison with O(m) loss is too strong

The following counterclass concerns abstract strict rows, not actual H1.
For C=2^a-3^b>0, the primitive row

    2^(an)=3^(bn)+sum_(k=0..n-1) C 2^(ak)3^(b(n-1-k))

has source coefficient one, N=an, m=n, log H=N, and

    Phi=n f(a,b),  f(a,b)=log[2^a/(2^a-3^b)].            (G)

Its prefix intermediates have outside part one, so J=0 and S=N.
Applying the held three-coordinate premise to 2^a=3^b+C gives
f(a,b)/a -> 0 uniformly as a->infinity. Hence MSV+ holds on every thin
sequence in this geometric class.

But f(a,b) is unbounded. Irrationality of log2 3 follows from unique prime
factorization. Pigeonhole approximation gives multiples close to an
integer. If the small error is on the wrong side, multiply that small
positive error by its reciprocal's integer part to obtain a fractional
part just below one. Thus 0<a-b log2 3 can tend to zero, and

    f=-log(1-2^(-(a-b log2 3))) -> infinity.

**Proved counterclass:** for each fixed comparison class with its stated
fixed-dimensional upper bound, there is a thin sequence of (G) on which no
comparison in that class with log height <=kappa N
preserves Phi within A m+B, for any fixed finite kappa,A,B, although MSV+
holds on the sequence. L3838's joint class is one such class.

For L3838, the height quantity here is log T+log H_c, exactly as in its
upper premise; for a fixed S-unit dimension it is the primitive log height.

To prove this, choose a_j->infinity with f_j>2j. Put

    epsilon_j=(f_j-j)/(2j a_j)>0,

and choose n_j so large that

    C(epsilon_j)+j < (f_j-j)n_j/2.

For any fixed kappa,A,B, eventually j>=kappa,A,B. Every such comparison
satisfies

    Phi_comparison <= epsilon_j j a_j n_j+C(epsilon_j)
                    < (f_j-j)n_j-j
                    <= Phi_original-A m_j-B.

Thus preservation fails, while m_j/N_j=1/a_j->0. The ineffective constants
give an existence proof, not a computable cutoff. For each specified fixed
comparison class its fixed-dimensional constant is used; no uniformity
over unbounded output dimension is asserted.

The many-node tree (TU) handles this same family: J=0, S=N, and
m C(epsilon)=o(N) for each fixed epsilon. A single-comparison O(m) LOSS
hypothesis is therefore stronger than its desired upper conclusion even
on a class where that conclusion is proved. The fixed-cycle requirement
A>=2 was not a universal calibration for all strict rows.

Exact finite gains per term are 2, 4.29956, 4.72429, 6.45512, 9.93482 at
(a,b)=(2,1),(8,5),(27,17),(65,41),(485,306). The q=5 case (7,3) gives
5.41504. These are not asserted to be actual complete Collatz toll words.
They block a dynamics-free extrapolation of O(m) LOSS, not its H1-only form.
An explicitly proved larger sublinear price remains acceptable.
The counterclass has Phi/N tending to zero. It also does not refute an
O(m) comparison restricted to rows with Phi>=delta N for one fixed
delta>0. That restricted domain is sufficient for the H1 contradiction.
