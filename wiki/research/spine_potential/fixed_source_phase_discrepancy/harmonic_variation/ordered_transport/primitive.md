---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/primitive
desc: "Fourier currents admit exact Abel and hinge primitives, but taking positive parts before full endpoint coalescence loses cancellation."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/primitive

***

For a L7797 fiber retain Q, epsilon=a/3^v>0, its actual multiplicities N(j),
and d=2^(-(t+2)) mod Q. Set

    mu(j)=N(j-d)-N(j),
    P(j)=sum_(l<=j) mu(l).

The current is sum_j mu(j)L((j+epsilon)/Q). Its total mass is zero.
This is the same nonzero Fourier sum as L7797; subtracting complete coarse
cycles has no effect on mu. Finite summation by parts gives exactly

    C=sum_(j=0)^(Q-2) P(j)
        [L((j+epsilon)/Q)-L((j+1+epsilon)/Q)].             (2.1)

Every bracket is positive. An equivalent representation is

    C=Q integral_0^1 z^(epsilon-1)
        [sum_j mu(j)z^j]/(1-z^Q) dz,
    sum_j mu(j)z^j=(1-z)sum_(j=0)^(Q-2)P(j)z^j.        (2.2)

These follow directly from L(x)=sum_(l>=0)(1/(l+x)-1/(l+1)); no Fourier
absolute value is used. For v=0, the all-even suffix still has its two
actual nonzero endpoints. It is not inserted into an artificial L(0).

This supplies a concrete way to retain cancellation before an estimate.
It does not give a sign for P or a bound on its weighted positive part.

## Coalescing exchanges across positions

Let b_0,...,b_(n-1) be a word, h its odd count, and (r,q) its terminal
state. The sum of its signed adjacent-exchange coefficients is

    sum_(i=0)^(n-2)(n-1-i)(b_(i+1)-b_i)=h-n b_0.       (3.1)

Thus the complete current in the commutator formula, before its separate
factor (2+z), is

    sum_(h=1)^(n-1) (1+z)^(h-1) C_(n,h),
    C_(n,h)=sum_r [h E_(n,h)(r)-(n-h)O_(n,h)(r)]L(r/3^(h+1)),

where E and O count all actual words with their first letter even or odd.
Equal terminal endpoints are merged with their integer multiplicities.
For each h the signed measure has mass zero, because
h*binom(n-1,h)=(n-h)*binom(n-1,h-1). Its log q term cancels.
Coefficient extraction keeps exactly
2*binom(h-1,k)+binom(h-1,k-1), not merely binom(h,k).
The first-position term H T_z^(n-1) remains separate at this stage.

For this coalesced measure, taking the positive part of its cumulative
primitive gives a valid upper bound on C_(n,h). Keeping the first-position
term signed, then forming each marked difference and its positive part,
defines the separate-odd-count upper budget F_n^sep>=V_n.

**Failure of a zero-cost reduction.** Exact intervals at n=16 give

    9/20 < F_16^sep < 53/100,       V_16=0.

The loss occurs after complete endpoint cancellation, so it is more
specific than the refuted wordwise square norm. It does not
refute boundedness of F_n^sep; it shows that deleting the remaining negative
areas cannot establish zero variation.

The best first repair retained one more signed primitive. For a zero-mass
measure mu at positive normalized endpoints alpha, put

    P(x)=sum_(alpha<=x)mu(alpha),
    H(x)=sum_alpha mu(alpha)(x-alpha)_+.

The pole part satisfies

    sum mu(alpha)/alpha = H(1)+2 integral_0^1 H(x)/x^3 dx. (3.2)

Retain H(1), and retain the regular contribution -sum mu(alpha)U(alpha),
with its sign; replace only H inside the integral by H_+. This gives
another valid upper budget G_n^sep. At n=16 the exact result is

    37/100 < G_16^sep < 451/1000.

It improves this example but does not remove the unpaid negative areas.
No uniform separate F or G bound is inferred from the small domains.

## Complete finite definition of the separate budgets

These F_n^sep and G_n^sep are distinct from the forcing F_n of L10421.
Let E_(n,h)(r), O_(n,h)(r) count terminal words with first bit even or odd,
and write E_f(h), O_f(h) for their sums against f(r,3^(h+1)).
For k<n set

    b_(n,k)=sum_h [binom(h-1,k)O_f(h)-binom(h,k)E_f(h)],
    a_(h,k)=2binom(h-1,k)+binom(h-1,k-1),
    Z_(n,k)=2binom(n-1,k)2^(n-1-k).

Use binom(a,b)=0 when a<0, b<0 or b>a. Let
mu_h(r)=h E_(n,h)(r)-(n-h)O_(n,h)(r),
P_h(x)=sum_(r/q<=x)mu_h(r) and
H_h(x)=sum_r mu_h(r)(x-r/q)_+, with q=3^(h+1).
Define

    U_h^A=integral_0^1 (P_h(x))_+ K(x) dx,
    U_h^H=H_h(1)+2 integral_0^1 (H_h(x))_+/x^3 dx
                    -sum_r mu_h(r)U(r/q),
    F_n^sep=sum_(k<n) tau_(n,k)
       [(n b_(n,k)+sum_h a_(h,k)U_h^A)/(n Z_(n,k))]_+,
    G_n^sep=sum_(k<n) tau_(n,k)
       [(n b_(n,k)+sum_h a_(h,k)U_h^H)/(n Z_(n,k))]_+.

The coefficient a_(h,k) retains the separate (2+z) commutator factor.
The direct terminal formula for each d_(n,k) is the independent check
of the normalization. The terminal H_h(1) and regular U term retain
their signs. These formulas completely define the finite objects without
relying on diagnostic output.


[[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|The complete common-conductor primitive]] includes all odd counts and boundaries first. [[theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds/_index|The finite inequalities]] compare the two constructions at identical endpoint domains.
