---
name: theory/spine_potential/paid_excursion/L11380_bounded_carry_many_run_excursions/_proof
title: "Argument for L11380"
desc: "Fully admitted primitive words refute every contraction-weighted local run charge while retaining a periodic source payment."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Argument for L11380

***

Take P=9^r, Q=2^(1+3r+e), and B_0=11*9^r-10*8^r. Define y_r
as the residue -B_0(3P)^(-1) modulo Q in {1,...,Q-1}. The inverse
exists, and B_0 is odd, so this is a positive odd source. The affine
map of V_r is

    Q z_r=3P y_r+B_0.                               (1)

For an odd multiplier, its complete congruence modulo 2^L is the
unique admission congruence of a length-L parity word: induct on the
first letter and divide its guarded numerator by two. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus (1)
retains every parity guard, including the final zero tail.

Every nonempty coefficient prefix of (110)^r exceeds one. During its final
zero tail, the final step is the first coefficient below one.
Every proper coefficient prefix of E_r is therefore at least one,
whereas c_r<1. Since c_r>2/3, V_r is primitive with coefficient
(3/2)c_r>1. It has just one new-low excursion after its first letter,
and that leading letter merges with E_r's first odd run.

In shifted height Y=x+1 one 110 block maps Y to (9/8)Y+1/2.
Its r repetitions contribute normalized carry 4(1-(8/9)^r).
The terminal even tail contributes 1/c_r-(8/9)^r. Hence

    g(E_r)=4+1/c_r-5(8/9)^r<11/2.                   (2)

The number log2(9/8) is irrational by unique factorization.
Density of its integer multiples modulo one supplies arbitrarily
large r with c_r>2/3 and a subsequence with delta_r->0.
On that subsequence the carry tends to five and R(E_r)=r diverges.
Thus a local carry floor growing with the number of runs is false.

Since Q<4*9^r and w_r+1<=3Q/2<6*9^r, a purported uniform inequality

    r<=A log(w_r+1) delta_r^p+B

would give

    1<=A delta_r^p[log 9+(log 6)/r]+B/r,

which tends to zero for fixed p>0. It suffices to consider A,B>=0:
increasing a negative constant to zero could only strengthen the
proposed universal upper bound. This proves failure for all finite
uniform constants, not just a numerical calibration.

Full admission of the repeated 110 blocks also gives

    w_r+5=8^r A_r,   2^e z_r+5=9^r A_r,
    3y_r+11=2*8^r A_r

for one positive integer A_r. For r>=3,
y_r>8^r/2, and positive carry with c(V_r)>1 gives z_r>y_r.
Taking binary logarithms proves the final source-paid run bound.
The family therefore refutes the local contraction charge while
leaving the general primitive run bound unrefuted.

All sources here are finite, varying ordinary originals. No limiting
infinite orbit is asserted. Native minus reverses the signed carry;
native five changes both the shift and coefficient ceiling. The
evidence retains those controls explicitly.
