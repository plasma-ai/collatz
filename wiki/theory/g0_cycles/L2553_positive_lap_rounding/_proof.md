---
name: theory/g0_cycles/L2553_positive_lap_rounding/_proof
desc: "Independent geometric rounding enters the positive cone; an admitted conductor then supplies a dyadic affine split."
tags: []
sources: []
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# theory/g0_cycles/L2553_positive_lap_rounding/_proof

***

Put rho=2^a/m^k. Since m is odd and a,k are positive, rho is positive
and different from one. Start with any integer representatives
c_j congruent to j-p_j modulo k and define

    U_j=m^c_j*2^H(j-c_j).

Replacing c_j by c_j+k*ell_j multiplies U_j by rho^(-ell_j).
The target word and its labels are unchanged. For any positive U_j
and Z_j, an integer ell_j puts the resulting U_j/Z_j in the interval
[eta^(-1/2),eta^(1/2)]. The endpoints differ by the available
multiplicative step eta. This is an exact geometric-grid statement;
one can implement it using rational squared comparisons, with no
floating logarithms.

Write the adjusted vector as U=Z+Delta. For each j,

    |Delta_j| <= (sqrt(eta)-1)*Z_j.

Indeed 1-1/sqrt(eta)<=sqrt(eta)-1 handles the lower endpoint. Set
b=F^(-1)*U. Since F^(-1)*Z=t, each coordinate satisfies

    b_r >= t_r-(sqrt(eta)-1)*sum_j |F^(-1)_(r,j)|*Z_j
        >= t_r*(1-(sqrt(eta)-1)*kappa) >0.

The last inequality is exactly the strict hypothesis. The selected U
and F are rational, so the b_r are positive rationals even though a
square root was convenient in the proof of their sign.

Extend c with period k and put B_(r+ell*k)=2^(a*ell)*b_r.
At rows 0 through k-1, the full window equals (F*b)_j=U_j by
definition. At every row, reindexing ell shows that the full window
at j+k is 2^a times the one at j. The wrapped term agrees because
S(i+K)=S(i)+A and A=d*a. The target right side has the same scaling,
since H(i+k)=H(i)+a. All K equations, including the seam, follow.
The permutation modulo k extends to one modulo K: each label class
has the d distinct images separated by k.

The target conductor was assumed to divide the source conductor.
Apply [[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|L2544's positive finite-lap split]]
to this positive one-lap family. It adds one atom at t+K, with
0<=t<K, and gives dyadic alpha and gamma while preserving every
window, actual weighted source sum and crossing correction. Its
affine incidence recurrence closes after K steps. No individual
coefficient-locality condition was needed before or after rounding.

If d>1 and the original source is primitive, the repeated target has
primitive period at most k<K, so its first rank coordinate is lower.
For d=1 this proof alone gives no rank comparison. The corrections
can exceed twelve, and an independent same-period rank consumer
needs its own hypotheses.

For comparison, coefficient locality itself can be preserved when it
already holds. Write F^(-1)=R/Q and let Q_D be the part of Q supported
on primes dividing D=2^A-m^K. Choose L with rho^L=1 modulo Q_D
(L=1 if Q_D=1). Restrict the lifts to multiples of kL. Their row
multipliers are one modulo Q_D, preserving R*U=0 modulo Q_D after
clearing powers of two and m. The same rounding proof works if the
stronger inequality max(rho^L,rho^(-L))<(1+1/kappa)^2 holds. This
comparison requires an initially local inverse image; the theorem's
actual-admission version does not.
