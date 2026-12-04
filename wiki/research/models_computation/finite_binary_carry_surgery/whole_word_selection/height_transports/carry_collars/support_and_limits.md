---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/support_and_limits
title: "Signed support, additive repair, and selection limits"
desc: "Exact normalization and multiplicative support restrictions are separated from additive carries, finite intertwiner tests and unproved counting or geometry inferences."
created: 2026-10-28T09:37:00Z
updated: 2026-10-28T09:37:00Z
---

# Signed support, additive repair, and selection limits

## Normalized signed equivalence does not supply a target

Use the algebra and vectors of
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]],
with (K-mI)U=sC. If C is invertible and an integral decoded power
vector C' is supplied, there is a unique rational multiplier
P=C'C^(-1), and

    PU=s(K-mI)^(-1)C'=U'.

Clear its rational matrix denominators as P=F/q. Native phase ratios
imply U' integral because C' is integral; conversely U' integral gives
dyadic phase ratios, and their affine-cycle denominators also divide
the odd full divisor. Hence the ratios are integers and have their
decoded native parities. Thus q divides every component of FU exactly
when the supplied word is native. The inequalities

    0<(FU)_j<q C'_j N

then express every strict odd cap. This is a characterization of a
supplied target, not its existence. It also needs the invertibility
hypothesis: [[theory/models_computation/L9591_height_multiplication_support/_index|L9591]]
gives a primitive native source with singular multiplication.

Integral normalization matters. For the 5x+1 cycle through 13, in
the canonical basis (1,x^2,x), x^3=2, one has
C=(1,4,2), U=(83,52,66). The smaller cycle through 17 has
C_target=(1,1,2), U_target=(43,27,34). With C'=C_target/2,
F=1+x^2 and q=10,

    FC=qC',  FU=(215,135,170).

The ratios are the native odd labels (43,27,17), but q does not
divide the first two components of FU. Multiplying C',U' by two
repairs the criterion. L9586 already requires the integral
normalization; this witness does not contradict it.

## Additive carries escape multiplicative support

For an integer vector eta, set

    V=(U-s eta)/2,  C'=(C-(K-mI)eta)/2.

Then (K-mI)V=sC'. The correction can have torsion components where
C vanishes, unlike multiplication by C. An exact structural example
uses the offset-13 cycle through 319, repeated three times, and the
supplied primitive cycle through 131. Both displayed types are
(24,15). The source height is y-invariant and the target is not.
At common source scale 32,

    eta=(32U_source-2U_target)/13
       =(1086,822,624,944,712,1080,816,616,936,708,1076,814,618,942,714)

is integral and satisfies the additive identity. Least period grows
from 8 to 24, but the complete maximum grows from 842 to 2786.
This escapes the support obstruction; it is explicitly not a descent.

At unit offset every supplied same-slope native target can be aligned
with source laps and represented by such an additive correction after
adequate dyadic scaling. The unrestricted carry graph therefore
encodes the native same-slope orbit problem. The useful new obligation
is a source-selected restriction that forces a capped return, not
this graph representation itself.

## Global intertwiners have a different scope

If a parity code F satisfies F sigma=sigma^r F, conjugation by the
parity map gives H T=T^r H. It sends cycles to cycles only with the
required ordinary-integer preservation. Exact finite tests give:

| class | rules tested | integer input domain | survivors |
| --- | ---: | --- | --- |
| r=1, window 4 | 65536 | -60 through 60 | two constants, four projections |
| r=2, window 3 | 65536 | -3 through 3 | 211 pairs |
| r=2, window 3 | those 211 pairs | -60 through 60 | four constant pairs |

The surviving shifts and constants are indeed globally integral; the
finite test does not classify arbitrary windows. The complement code
has H(1)=2,H(2)=1 but H(3)=-4/9. Even a code that works on the
terminal cycle can fail ordinary integrality elsewhere.

[[theory/models_computation/L9592_polynomial_intertwiner_rigidity/_index|L9592]]
proves all-degree rigidity in the global rational-polynomial class:
the only nonconstant H is the identity with r=1. The first quadratic
test already fails: for H(n)=n^2, H(T(1))=4 but T^2(H(1))=1.
Neither result classifies a map chosen using the entire source word.

## Conjugate geometry and counting do not force absence

For a positive rational 3x+s cycle with s>0 and odd positions t_j,
put E_j=2^t_j 3^(-j)n_j/s. The source recurrence gives

    E_(j+1)-E_j=2^t_j 3^(-j-1).

In coprime type, each conjugate of the height polynomial therefore
has the form 3 sum_j (E_(j+1)-E_j) z^j with
|z|=3*2^(-p/k)<1. It is bounded by 3(E_k-E_0). The positive
height-weighted mean of the odd labels is s/(2^(p/k)-3). These
identities also hold for rational source cycles; they use no ordinary
integrality. A box of volume below a lattice covolume can still contain
a nonzero lattice point. Moreover Z[xi,1/2] is not a lattice. An
integral normalization restores a lattice but supplies no missing
nonexistence inference by itself.

A residue model may suggest the expected count

    binom(p-1,k-1)/(k(2^p-3^k)).

This is not an exact rotation count for repeated words, nor a theorem
that source-dependent residues are independent. Away from the
lower-bound cancellation, its fixed-slope base-two exponent is

    f(alpha)=alpha log2(alpha)-(alpha-1)log2(alpha-1)-alpha.

For log2(3)<alpha<log2(10/3),
f'(alpha)=log2(alpha/(2(alpha-1)))>0 since alpha<2.
Thus the lower endpoint does not give the largest exponential rate.
Even a correctly computed negative rate cannot exclude an exceptional
ordinary cycle without a proved source-specific input. These are
scope limitations, not a barrier to every arithmetic selector.
