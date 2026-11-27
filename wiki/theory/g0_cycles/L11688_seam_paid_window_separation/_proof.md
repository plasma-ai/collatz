---
name: theory/g0_cycles/L11688_seam_paid_window_separation/_proof
desc: "Equal two-sided windows force integer spacing; cyclic factor bounds pay the endpoint seam."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11688_seam_paid_window_separation/_proof

***

Subtract the equations along q equal future clocks. Their endpoints are
odd integers, so their difference is even. Since m is odd, transporting
back gives 2^(f+1) dividing x_i-x_j. Along p equal past clocks the same
subtraction gives m^p dividing the difference. The divisors are coprime.
Equality of the phases would force identical future integer states and a
proper period, contrary to primitivity. Integrality therefore gives

    2^(f+1)m^p <= |x_i-x_j|.

A normalized native cycle with denominator d instead has spacing divided
by d. Denominator clearing cannot be used to assert forcing one.

For positive 3x+1, multiplication of the literal rows gives

    Lambda=sum log(1+1/(3x_i)) < K/(3 min x).

The [[theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_index|positive height argument]] bounds every ratio by 2^Delta exp(Lambda). Thus

    max x < 2^Delta exp(Lambda) K/(3 Lambda)=2^Omega K/(3 Lambda).

Write delta_i=i theta-P_i. The periodic continuation satisfies
delta_(i+K)=delta_i-epsilon, epsilon=Lambda/log 2. A cyclic factor of
length at most K meets at most two adjacent copies of the phase list.
Its height range, including both endpoints, is therefore at most
Delta+epsilon=Omega. In particular its exponent sum f is at least
L theta-Omega. If two length-L factors agree, their initial phases differ
by a nonzero multiple of 2^(f+1). But the definition of L gives

    2^(f+1) >= 2^(L theta-Omega+1)
             >= 2^Omega K/(3 Lambda) > max x,

which is impossible. This is a sufficient factor test, not a description
of the reach of every two-sided or actual-value separation test.

The seam cannot generally be omitted before admission. For the rational
word (1,3), Delta=theta-1, whereas the full two-letter prefix range is
3-theta>Delta. This is a counterexample to the abstract seam-free bound,
not an ordinary cycle counterexample.

## Prescribed mechanical word

The [[theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_index|literal paired defect construction]] has (K,A)=(31202,49454). Its phases 3 and 18 share 28 future clocks
with sum 45. Exact counting gives only 193 distinct length-28 factors.
For h_i=K P_i-Ai, the retained checker proves

    range(h)*3^K+4KD < 9K*3^K,
    2^46*3D > K*2^(A+9).

Indeed epsilon=log2(1+D/3^K)<2D/3^K and
Delta<=range(h)/K+epsilon, so Omega<9. Also
Lambda=log(1+D/3^K)>D/2^A. Hence the ordinary maximum would be less
than K*2^(A+9)/(3D)<2^46, whereas the equal window forces a nonzero
integer difference divisible by 2^46. The original full divisor, wrapper
and altered clocks are used. No external logarithmic estimate is needed.

This application excludes one literal word. A count of defects without
their clock sizes and order does not establish the factor bound for an
arbitrary source. The sign and multiplier controls retain the spacing
inequality; the positive forcing-one height bound is not applied to them.
