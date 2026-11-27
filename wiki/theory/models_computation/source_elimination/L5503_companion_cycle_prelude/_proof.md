---
name: theory/models_computation/source_elimination/L5503_companion_cycle_prelude/_proof
desc: "A native companion prefix cancels the growing ternary scale while preserving the original rank comparison."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# theory/models_computation/source_elimination/L5503_companion_cycle_prelude/_proof

***

Use rho(x)=(2/3)^v3(y+1)*(y+1), with y the odd part of positive x.
All clocks, ranks and atoms refer to the original integers n and m.
Put D=51079351815574102148 and C=2^64+D.

## Original interface and the new label

The exact original equation in the statement gives v3(v)=1, by reducing
it modulo 9. Write v=3v', with gcd(v',6)=1. The
[[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_proof|original interface and finite-prefix certificate]]
give source 9u+2 at clock64, rho(n)=R, and no source rank below R
through that interface. They also give

    u=3*2^H*v'-1,
    R=(3*2^(H+64)*v'-C)/3^40 < 2u.

Select the original companion m=u-4=3*2^H*v'-5. It is positive and
odd. Since m+1 is not divisible by three, rho(m)=m+1. The exact
eligibility numerator is

    3^40*(R-rho(m))
      =3*2^H*(2^64-3^40)*v'+4*3^40-C.

It is positive already for H>=1 and v'>=1: the coefficient of 2^H*v'
is positive, and substituting H=1, v'=1 gives a positive integer.
Thus the claimed range has no omitted small-original exception.

## Two native phase prefixes and the merger

For a positive argument whose displayed coefficient contains a factor
of eight, the native blocks satisfy

    OEO(8a-7)=9a-7,
    OOE(8a-5)=9a-5.

Starting from 9u+2=9*2^H*v-7 and m=2^H*v-5 and taking r blocks
therefore gives

    source: Z-7 at clock64+H,
    companion: Z/9-5 at clockH,
    Z=3^(2r+2)*v=3^(2r+3)*v'.

These are positive native paths. On Z=71 modulo128, the source word
E^6 ends at the odd integer (Z-7)/64. The companion Z/9-5 is
integral. Its native word EOEEEO ends at the same integer. Direct
composition gives the affine identity; modulo 128 the companion start
is 74, whose first six letters are EOEEEO. Multiplication of Z by
9^(-1) modulo 128 is legitimate since 9 is odd.

The clocks from the original labels are70+H and H+6. In particular,
the terminal companion Z/9-5 is not itself the selected low-rank label:
the low-rank label is m and includes its H-letter native prelude.

## No source rank payment before the merger

The finite prefix through clock64 is covered by the cited original
certificate. During source block i, 0<=i<r, put

    a_i=9^(i+1)*2^(H-3i)*v.

The two odd values in that block are a_i-7 and 3a_i/4-5, with ranks
2a_i/3-4 and 3a_i/4-4 respectively. The exact ternary valuations are
one and zero, because v3(a_i)>=3. Both ranks are at least6u+2>R.
The internal even value has the rank of the next odd value. All block
endpoints other than the last are the next block's first odd value.

The final endpoint Z-7 has exact binary valuation six. Its odd part is
(Z-7)/64, whose plus-one is (Z+57)/64 and has ternary valuation one.
Consequently it and all its E^6 descendants have rank

    (Z+57)/96 > Z/96.

Since R<2^(H+64)*v'/3^39, the sufficient strict inequality is

    3^(2r+41) > 2^(3r+69).

At r=24 this is 3^89>2^141, whose positive difference is
121728039546242915938501042411197258432931. Increasing r
multiplies the ratio by9/8. Thus the source stays unpaid on the whole
claimed range, including the final even block endpoint and the merger.

## Every parameter has actual positive originals

Write X=X0+3^33*j, with X0=2845774708859980. The original equation
is equivalent to

    3^7*X0+3^40*j=2^(H+9)*v'+295.

Thus v' has a specified unit residue modulo3^40, namely
(3^7*X0-295)*2^(-H-9), and the terminal guard gives
v'=71*3^(-2r-3) modulo128. The two moduli are coprime. Their common
progression is odd and not divisible by three and has infinitely many
positive members for which the displayed j is nonnegative. It supplies
the required positive K and n, exact H, and both native original words.
Each finite guard concerns one of these integers; the argument does not
identify a compatible infinite adic sequence with a fixed original.

## Original mass and controls

Here L is pushforward by the literal shortcut map T on positive integers.
Let h be the source occupation through time70+H minus the companion
occupation through timeH+6, both excluding their common endpoint.
Telescoping gives (I-L)h=delta_n-delta_m and
norm(h)<=76+2H. Multiplying by the unchanged original atom gives the
stated cost. The original atom is4/R^2, since n+1 has binary valuation
two and ternary valuation zero. This reassigns mass; it is not terminal absorption by
itself. Under H(R), the eligible m terminates, so the literal merger
terminates n. No estimate on successive unresolved exits is proved.

The literal original source starts with OO at n=3 modulo4. Under the
native 3x-1 and 5x+1 controls its first image is even, so that entry
guard fails. The negative constants in this proof are algebraic offsets,
not positive control orbits. The evidence preserves all points and
positive mass on the complete prescribed control cycles.
