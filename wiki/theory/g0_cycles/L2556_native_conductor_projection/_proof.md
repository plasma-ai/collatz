---
name: theory/g0_cycles/L2556_native_conductor_projection/_proof
desc: "Odd lattice divisibility supplies the native numerator, while the exact decoder supplies all return equations."
tags: []
sources: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2556_native_conductor_projection/_proof

***

All of D,Q,L,h are odd and nonzero, except that D may be negative.
The elementary equivalence L divides D*s if and only if h divides s
proves integrality of C. Since D,s,b,Q are odd, the integer C is odd.

Let v be the k exponents obtained by the stated exact return test.
Composition of its steps gives

    2^a*(C/D)=m^k*(C/D)+N_v.

Hence N_v=C. Multiplication of every normalized phase by b gives
the native equation m*z+b=2^e*z_next. Since b is odd, each exponent
keeps its exact valuation. The initial native value is b*C/D=s/Q=y,
and the final value equals the initial one. This establishes every
fine edge and the seam.

The first denominator divides Q. Along a literal edge, a denominator
prime cannot divide m: every phase denominator also divides D, which
is coprime to m. Its uncancelled valuation is therefore preserved by
m*z+b and by division by a power of two. All phases consequently
have the same reduced denominator, dividing Q and then q. This is
full prime-power containment, not just cancellation of a selected prime.

The fixed point of v^d equals that of v. Equivalently,
N_(v^d)=N_v*(2^(da)-m^(dk))/(2^a-m^k). If y is integral, the full
determinant divides b*N_(v^d). Repetition is only used for this
divisibility statement; the actual target primitive period remains at
most k. A comparison to an original source still needs its original
primitive rank and, when necessary, a separate maximum bound.

For the intended ordinary unit-forcing source q=b=1, Q=h=1.
Thus the candidates y are ordinary odd integers before decoding.
That arithmetic fact does not force the k-step decoder to return.
