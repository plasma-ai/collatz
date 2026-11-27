---
name: theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_proof
desc: "Exact dyadic matching, intersection-of-denominators integrality, and two affine maximum certificates."
tags: []
sources: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T17:30:58Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_proof

***

For a positive exponent word w of length l and sum A, write

    T_w(x)=(3^l x+C_w)/2^A,
    C_w=sum_(i=0)^(l-1) 3^(l-1-i) 2^(a_0+...+a_(i-1)).

For words u,v of the same length and total, let D=2^A-3^l and
H(x)=(p x+s)/Q. Direct comparison of affine constants proves

    T_v(H(x))=H(T_u(x)) iff Q C_v=p C_u+s D.             (1)

This is an identity in x. In particular it gives the prescribed endpoint
on every source segment satisfying the hypothesis.

For u=(1,1,1,2,3), v=(1,2,1,1,3), the carries are 227 and 287, D=13,
and 4*287=5*227+13. For the second packet, write w=(1,1,1,1,1,1,5,2),
u=ww, D_0=2^13-3^8=1631 and E=2^13+3^8=14753. Then

    C_w=8225, C_u=E C_w, C_v=66816337,
    2^26-3^16=D_0 E,
    8 C_v=E(5 C_w-3 D_0).                              (2)

Equation (2) is exactly (1). The target word contains a single exponent
4, so it cannot be a repetition of a shorter word.

Starting from the integral H(x_0), all formal target intermediates lie
in Z[1/2]. Backward recurrence from the integral H(x_N) puts the same
states in Z[1/3]. Hence they are integers. Backward recurrence
z_i=(2^(b_i) z_(i+1)-1)/3 from an odd endpoint makes each integer state
odd; therefore all b_i are exact valuations. Positivity follows forward
from H(x_0)>0. Since x_N>=5, H(x_N)>1 in both cases. An intermediate
1 would force all later ordinary odd iterates to equal 1, a contradiction.

For the first packet, with x=x_0>=5, the source state at index 3 and
the maximum target state are

    x_3=(27x+19)/8,
    max_j z_j=z_4=(405x+421)/128,
    x_3-z_4=(27x-117)/128 >=9/64.                       (3)

For the second packet they are

    x_6=(729x+665)/64,
    max_j z_j=z_11=(885735x+1298791)/131072,
    x_6-z_11=(607257x+63129)/131072
                 >=1549707/65536.                     (4)

The target maxima in (3)-(4) follow by comparing their finitely many
affine state formulas: the named state has at least every other slope
and dominates every other state at x=5. These exact comparisons are
replayed by the checker. The named source comparator need not be its
actual maximum; it is itself below or equal to that maximum, which
proves the required strict comparison.

On a closed compatible source cover, the integral target endpoints
agree and close. Each target state belongs to a packet whose maximum
is strictly less than that packet's source maximum, which is at most
the full source maximum. The result is a nontrivial ordinary closed
walk; its primitive cycle has the same maximum. Its full cycle equation
gives full conductor divisibility. No extra support statement follows.

## Literal witnesses and the support limitation

The first packet has the ordinary window

    source=(4271,6407,9611,14417,10813,4055),
    target=(5339,8009,6007,9011,13517,5069).

Since the first source exponent is 1, its initial H(x) is also
(x+T(x))/2, an actual adjacent-state average. The target introduces
primes 19,37,281,1931,6007,8009,9011 absent from the complete source
trajectory to 1.

For the doubled packet, x=1050700159 modulo 2^30 gives the exact source
word ww and x_16=15 modulo 16; both H endpoints are odd. The displayed
representative has x_16=673967551, z_0=656687599 and z_16=421229719.
Its source maximum is 11968131509 and target maximum 7100234273.
The target entry is prime and absent from the full source path to 1.
The checker reconstructs all states, valuations and prime factors.

The closed source for w would start at 8225/1631, not an integer.
Clearing that denominator gives a native offset-1631 source and target
with maxima 110635 and 71743. That fixture is not an ordinary cyclic
application of the theorem. The ordinary windows are likewise not
closed cycles. These distinctions leave universal closed coverage open.

The retained M5, M17, multiplier-five F13 and F17, negative ordinary
cycles, and positive 1 do not contain the displayed doubled source
packet. Negative cycles fail the positive-domain hypothesis. Substituting
multiplier 5 into (2) gives residual -301927725186, not zero. No
ordinary-specific universal selector is inferred from the generic algebra.
