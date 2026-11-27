---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/positive_continuations
desc: "Complete source transients, native chart guards and source-zero pole controls."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/positive_continuations

***

The [[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_index|full-source continuation theorem]] applies to
\(q y_{j+1}=p y_j+c e_j\), with positive integer states, bounded nonnegative
digits, and all original banks retained. The three binary charts have
\(c=p-q\) and the following exact dictionaries.

| Ratio | Chart coordinate | Additional source coset | Words for 0, 1 |
| --- | --- | --- | --- |
| \(9/8\) | \(y=(x+5)/2\) | none | 110, 101 |
| \(243/128\) | \(y=(115x+251)/36\) | \(y\equiv106\pmod{115}\) | 1110110, 1101110 |
| \(2187/2048\) | \(y=139(x+17)/128\) | \(y\equiv0\pmod{139}\) | 11110111000, 11110110100 |

Every intermediate parity and final endpoint is required. For an earlier
unchanged original with \(2^t x=3^s n_0+B_t\), keep
\[
 \Delta2^t y=(p-q)3^s n_0+(p-q)B_t+c_0\,2^t,
\]
where \((\Delta,c_0)=(2,5),(36,251),(128,2363)\).
A later chart state is not a fresh original.

For the delayed family \(X^LH/Q\), with
\(H=1-X+2X^2-X^3\), \(Q=1-X+X^2-X^3\),
\(L=\lfloor3N/4\rfloor\) and \(J=N+L+1\), the complete source floor is
\[
 y_0\geq\max\left(q^L,
 \left\lceil\frac{q^J-q^L(p^3-p^2q+2pq^2-q^3)}
 {p^{L+1}(p^2+q^2)}\right\rceil\right).
\]
The table gives approximate base-two logarithms of necessary floors,
not minimum surviving sources.

| Ratio | N=24: zero transient / full floor | N=48: zero transient / full floor |
| --- | ---: | ---: |
| \(9/8\) | 54 / 61.591516 | 108 / 130.532866 |
| \(243/128\) | 126 / 134.225654 | 252 / 285.579029 |
| \(2187/2048\) | 198 / 239.102142 | 396 / 501.396866 |

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact inputs]] reconstruct positive ordinary
realizers in every native coset, replay every physical parity and verify
the complete original conductor. The actual finite sources change with
\(N\) and are larger than these floors. The family cannot be reused at
unbounded \(N\) on a fixed source. No structural theorem forces every
high-skew word to have this paid continuation.

The [[theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss/_index|source-zero pole constraint]] is the next test of a
proposed inverse theorem. For \(M>N\), a cheap approximating pair can have
zero source value with \(A(q/p)\ne0\). On the fixed ceiling sources
\(y_0=1\), \(y_{j+1}=\lceil p y_j/q\rceil\), the exact tests at
\(N=48,M=85\) give:

| Ratio | Degree of A | Coefficient one-norm | Source value |
| --- | ---: | ---: | ---: |
| \(9/8\) | 48 | 61 | 0 |
| \(243/128\) | 48 | 346 | 0 |
| \(2187/2048\) | 47 | 48 | 0 |

All are below the complete conductor price with
\(K=(q-1)/(p-q)\), not the binary value \(K=1\). The \(243/128\) row
has a root strictly inside the unit disk by the exact inequality in
L11593; its rational factorization has one irreducible degree-48 factor.
At \(9/8\) the displayed sufficient test certifies only radius 32, and
the radii through 32 give no certificate at \(2187/2048\). Failure of
that sufficient test is not a root-location conclusion.

Combining two coprime source-zero denominators by Bezout yields denominator
1 but preserves the zero source value. Its numerator must have degree at
least \(M\). Here all three retained numerators have degree 95, against
precision 85. Clearing all Bezout coefficients and the resulting numerator
requires denominators of 170, 396 and 208 bits; their entire integers and
primitive contents are retained. No extra prime has been removed from the
bill. The operation cannot supply the missing useful direction.

For the period budget, the actual affine controls have zero period defect
\((p-Q)x+cB\):
\[
 (p,Q,c,x,B)=(9,8,-1,5,5),\ (2187,2048,-1,17,2363),\
 (25,32,1,1,7),\ (125,128,1,13,39).
\]
The positive \(p>q,c>0\) hypotheses do not apply to these defects. The
source-conditioned inverse theorem remains unknown; no full-digit ceiling
counterexample is being labeled a restricted binary Collatz orbit.
