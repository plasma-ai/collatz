---
name: theory/models_computation/annular_gluing/L9329_defect_comparison_constructions/_proof
title: "Integral comparisons for bounded defect bands"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Integral comparisons for bounded defect bands

***

## The clustered saturated basis

Let h=4p-1, delta_i the signed flips, s_a=sum_(j=a mod p)b_j,
J=[p/2,2p-2], and T=[3p,4p-1]. Coefficients outside 0..d are zero.
The convolution equations at k=d+1,...,N-1, with j=k-h, are exactly

```text
delta_h b_j + sum_(i<h)delta_i b_(j+h-i)
            + sum_a v_((j+h-a) mod p)s_a = 0.             (1)
```

Choose all p aggregates s_a and all coefficients outside J union T
freely. Solve (1) backwards over J. Every offset is in [1,p-1],
and the largest referenced index is 3p-3, below T. Set each
b_(3p+a) afterwards to restore s_a. This is a bijection of integer
parameters with the full integer kernel; its unit parameter rows form
a saturated basis, of size p+(d+1-|J|-p)=3p.

For a unit parameter the forcing at every equation has magnitude at
most one. With r=|J|=N-d-1, backwards substitution bounds the total
norm on J by 2^r-1. Restoring the aggregates gives total denominator
norm at most 2^(r+1). With just the last flip, there is no feedback
sum and the bound is 2r+1=3p-1.

There is also a cheaper direct row
B=1-X^(3p), A=V(1+X^p+X^(2p))+E, of true degree 4p-1.
The shifted changes start at degree 6p, outside the window. Its
robustness inequality 1-u^(3p)>2u^(6p-2) holds for all three native
ratios and p>=8: it decreases with u, increases with p, and the
extreme u=2048/2187,p=8 is checked by integer powers. Its exact
price is P^p(P^(3p)+Q^(3p)); L9326's general dividend bound pays it.

## Two separated defects with integral feedback

For flips at p and h, put beta=delta_p delta_h. Keep J,T and the
free parameters above, but write z_a=b_(3p+a). Eliminating J gives

```text
Gz=rhs,   G=I-beta L,
L e_(j-1)=e_(j mod p) for p/2<=j<=p,
L e_i=0 on all other columns.
```

The arrows form one directed chain, so L^(p/2+2)=0. Therefore
G^(-1)=sum_(ell=0)^(p/2+1) beta^ell L^ell is integral, with
column l1 norms at most p/2+2. To find rhs, set z=0, solve J,
and subtract the resulting residue aggregates from s. Solve Gz=rhs,
fill T, then solve J again. Every kernel row determines exactly the
chosen parameters, so this is again an integer bijection and a
saturated basis of 3p rows.

For a unit parameter, ||rhs||_1<=r+1. Hence
||z||_1<=(p/2+2)(r+1) and ||b_J||_1<=r+||z||_1+1. Including
the at most one free coefficient gives

```text
||B||_1 <= (3/2)p^2+(15/2)p+1 <= 4(p+2)^2.
```

For nonvanishing in this same degree window, use B=1-X^(2p).
Its numerator has degree at most 4p-1, and
1-u^(2p)>2u^(6p-2) at the same extreme parameters and hence
throughout the three native families. Thus not all basis dividends
can vanish for a positive source. Basis cardinality alone would not
prove that assertion.

## Arbitrary middle digits

For the stated larger family set B=1-X^(5p). The periodic part
cancels after five periods and X^(5p)E starts at degree 6p>N.
Thus A=V sum_(j=0)^4 X^(jp)+E is the numerator modulo X^N.
Its coefficients are nonnegative: within the changed band they are
the new binary digits, elsewhere those of the period. Its degree is
at most 5p-1, whereas deg B=5p<N. At 0<u<1 the two signs
therefore give a strictly positive dividend for every positive y.
[[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_index|L9326 gives the general exact price]]
T=P(P^(5p)+Q^(5p)), proving both inequalities. All three native
ratios have Q^6>P^5, so these prices grow exponentially with p.
At small p a price may still be below one; it is not an immediate
contradiction for a finite source.

## Limits and controls

[[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_index|L9326 supplies the sign and robustness consumers]].
The hypotheses on defect locations are essential. With period
10011101 and flips 8,31 the old cluster construction has residual 2
at coefficient 36. General feedback can even be singular; the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/construction_limits|retained feedback witness]] gives rank 7
at p=8. These failures concern a basis construction, not absence of
comparisons. The middle-band row bypasses that feedback matrix.
No statement concerns arbitrary future words or replenishes an
original bank. Positive sources and P>Q exclude the native cycle
controls used to test unjustified extensions.
