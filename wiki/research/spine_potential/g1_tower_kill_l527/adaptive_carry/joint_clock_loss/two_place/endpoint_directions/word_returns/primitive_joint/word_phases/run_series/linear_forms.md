---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/linear_forms
desc: "Shifted tails give a rank-one approximation module; actual-word partitions give genuine common-source forms, whose tested primitive prices still fail."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/linear_forms

***

Use the run coefficients c_l and partial sums S_t from [run refinement](run_refinement.md).
Choose integer beta_k with sum_k beta_k c_(k+L)=0 for L=m+1,...,m+n.
Then the exact Q_2 identity is

    B Psi-A=rho,
    B=sum beta_k, A=sum beta_k S_(k+m),
    rho=sum_(L>m+n)sum_k beta_k c_(k+L).

Let the odd power of three D clear A and let g=gcd(DA,DB). With H the
maximum absolute primitive coefficient, a nonzero rho gives

    2^[v2(rho)-v2(g)] <= H(X+2) <= 2H(X+1).

The finite tail certificate sums a known remainder segment and proves
that its valuation is strictly smaller than the minimum valuation of
every omitted term. Since l+sigma_l strictly increases even for zero
runs, the next omitted index bounds all later terms. Several unchanged
partial valuations by themselves do not certify a nonzero infinite tail.
The full denominator, gcd and starting integer enter the bound.

## The shifted-tail premise is false for this construction

For F_s(z)=sum_(l>=0)c_(s+l)z^l,

    z^s F_s(z)=F_0(z)-sum_(l<s)c_l z^l.

Thus all shifted tails belong to one rank-one module over rational
functions modulo polynomials. Once the numerator truncation contains
the finite prefix times the denominator, a common approximant transports
back to one scalar convolution. Aligned windows impose the same rows;
separated windows give a union of scalar rows, not another independent
value. At z=1 the tail values are rational affine functions of Psi.

The retained test takes n=4,6,8,10,12, m=floor(3n/5), and separations
0,1,3 on four exact schedules. It evaluates both the original truncation
and the second window's start, giving 120 rows. This tests the proposed
repair beyond its structural reduction; it does not rule out unrelated
multiple-function approximation.

## A genuine partition repair

Partition the original coefficient indices into increasing sequences I_s(t),
0<=s<p, and put a_s(t)=c_(I_s(t)). To combine the partial sums into
the same original Psi, impose

    sum_(k=0..n) beta_(s,k)=B for every s.

Cancel pn combined tail coefficients using these p(n+1) variables and
the p-1 common-sum equations. The resulting form is

    B Psi-A=rho,
    A=sum_(s,k) beta_(s,k)sum_(t<=k+m)a_s(t),
    rho=sum_(L>m+pn)sum_(s,k)beta_(s,k)a_s(k+L).

The source constraint is imposed before clearing denominators and the
full gcd. The strict tail bound uses each class's actual next original
index, not a fictitious common clock. Parity and run-increment classes
were both tested, for 135 retained rows. These are genuine type-I forms,
yet the displayed candidates' primitive heights overwhelm their
certified valuations on the irregular inputs. For example parity
partition n=8 gives margins about -2123 and -2197 on the two retained
nonnegative random-increment schedules, and about -568 on the square-root
schedule. These are finite construction failures, not impossibility
theorems for all partitions or all larger approximants.

For a periodic-increment word with r_(l+p)=r_l+D, the step-p coefficient
ratio advances by q=(2/3)^(pD). The retained decimated construction uses
this full exponent, including p=2,D=3 for slope 3/2, and tests 80 rows.
Its finite failure does not leave the two-phase family open: the
[published two-point theorem](two_phase.md) covers that family directly.

The [[theory/g1_tower/L12060_finite_ladder_source_height/_index|finite ladder lemma]]
provides an explicit successful form whose tail is certified by a finite
piece. Its missing input for H1 is occurrence and starting-height control,
not the existence of the regular approximant itself.
