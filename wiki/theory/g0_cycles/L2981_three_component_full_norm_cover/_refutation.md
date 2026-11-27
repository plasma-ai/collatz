---
name: theory/g0_cycles/L2981_three_component_full_norm_cover/_refutation
desc: "Full two-three norm strictness fails for a valid gap-free depth-one profile with only three components."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2981_three_component_full_norm_cover/_refutation

***

Let A=485,K=306 and

    I=[8,23] union [28,51] union [72,178].

Here A-K=179, so every defect lies in [1,A-K-1] and the actual
odd exponents are positive. Exact construction checks coprime
gap-free totals, positive rational closure, primitivity and the
minimum-rooted property. The boundary polynomial is

    P=1-theta^107+theta^127-theta^151+theta^155-theta^171+theta^179,
    theta^306=2.

The complete identity from
[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968's phase algebra]]
is

    P=2 theta^b(theta-1)(theta^A-3)G, b=max I.

Its full norm therefore gives
N_(2,3)(Norm G)=core_(2,3)(Res(X^K-2,P(X)))/D.
No conjugate, dyadic factor or coefficient index is omitted.
The exact resultant has core greater than D; the positive display
log_2(core/D)/K is 0.02262647.... The evidence constructs P from I,
computes the integer resultant and makes the comparison exactly.

A second witness at the same totals is

    I=[2,5] union [7,12] union [18,178],
    P=1-theta^161+theta^166-theta^172+theta^173-theta^177+theta^179.

Its resultant is prime to six and log_2(N/D)/K=0.09212456....
Declared boundary-offset constructions also reproduce full-norm
failures at 1539/971 and 24727/15601. The finite witnesses, rather
than a numerical quadrature or an asymptotic norm estimate, refute
the stated universal inequality.

The original witness has the selected actual pair x_244-x_160 with
valuations (167,9), positive value about 126.5931 and two-three norm
about 3.43803e-53. The retained affine calculation forces those
valuations from actual forward and backward rows and is strict on
the whole ordinary-minimum interval [33,H0]. Literal clearing pays
q and restores the floor. Thus the failure of the full norm does
not extend to selected minors. The uniform gap-free class has the
separate conditional exclusion of
[[theory/g0_cycles/L2979_three_component_profile_exclusion/_index|L2979's actual parity rotation argument]].
