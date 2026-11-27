---
name: theory/g0_cycles/L2655_exact_band_admission/_proof
desc: "Full-determinant admission is equivalent to a positive literal integer return at any prescribed finite height."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2655_exact_band_admission/_proof

***

Fix any positive schedule v of length K and sum A,
with D>0, and a nonnegative integer H. Let B be its positive rational
unit-forcing periodic solution. Put S_i(v)=sum_(j<i)v_j and
c_i=3^(K-1-i)2^S_i(v).

The exact integer maps with actual height at most H have a return if and
only if there is h in {0,...,H}^K such that

    e_i=v_i-h_i+h_(i+1)>=1,
    D divides C(h)=sum_i c_i 2^h_i.

Every such return lies in ceil(B_i)<=Z_i<=floor(2^H B_i). This equivalence
does not require coprimality of K and A.

For the reverse implication, solve the rational periodic rows
3Z_i+2^h_i=2^v_i Z_(i+1). Their common denominator divides odd D, and
D Z_0=C(h). Integrality propagates: each next denominator divides both a
power of two and D. Also

    C(h)=2^h_0 rho_e(3).

Since e is positive, rho_e(3) is odd. D is odd, so integrality of Z_0
implies both D|rho_e(3) and nu_2(Z_0)=h_0. Apply the same argument at every
rotation. The rows decode to positive odd integers with exactly the
claimed exponents. Positive inverse weights give the box bounds.

For the forward direction, use the actual valuations of a return. Its
decoded odd row has even left side 3x_i+1, so e_i>=1, and composition gives
the congruence.

For balanced v, this is exactly the band criterion when H=2. It is a closure criterion,
not a source-dependent existence result. Removing e_i>=1 is false: the
two-run example in [[theory/g0_cycles/L2656_two_run_positive_word_obstruction/_index|the invalid two-run example]] passes divisibility and fails this condition.
At changed forcing b the correct congruence is D|b*C(h), equivalently
D/gcd(D,b)|C(h), with the literal rows still checked. This never allows
replacing the ordinary full modulus by a chosen factor.

The positive-letter criterion is about scalar integer closure. It is not
the full Smith-image/coefficient-integrality condition of L2630--L2632;
the latter retains all its separate modes. A direct integer return is a
substitute construction, not a proof of integral transport amplitudes.
