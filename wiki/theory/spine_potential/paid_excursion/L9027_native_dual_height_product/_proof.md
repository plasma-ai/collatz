---
name: theory/spine_potential/paid_excursion/L9027_native_dual_height_product/_proof
desc: "Author proof of L9027 with its precise domain and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9027_native_dual_height_product/_proof

***

The assumptions concern one actual positive integer orbit. No existence
of an infinite survivor or of an infinite restricted-language source is
asserted. All products below include both coordinates at every place.

## The native floor

At an odd input, Gamma_(u+1)=Gamma_u. At an even input,
Gamma_(u+1)=Gamma_u+1/lambda_u. Taking the nonnegative tail gives

    theta_u=1+lambda_u sum_(v>=u, x_v even) 1/lambda_v >=1.

Its exact branches are (3theta_u-1)/2 at odd inputs and theta_u/2
at even inputs. If d=v2(x_u), the next d actual steps are halvings,
so theta_u=2^d theta_(u+d)>=2^d. The finite valuation and this
halving run use actual positive integers; a prescribed rational branch
sequence does not supply them.

After an odd step the state is a unit modulo3, and both possible
subsequent native steps preserve that property. Direct cancellation
of the powers of2 and3 in the stated product gives

    |a_u-Gamma b_u|=2^u theta_u,
    |b_u|=3^o_u,
    P_u=theta_u/(2^v2(x_u)3^v3(x_u)).

Consequently P_u>=1 after the first odd input. The integer vector
(a_u,b_u) is primitive there. This calculation supplies no product
decaying with height, even if algebraicity of Gamma were added as
another hypothesis. That algebraicity is not established here, and
no Diophantine approximation theorem is invoked.

## The shifted product at the GE boundaries

For a_u^+=2^u(x_u+1), the same cancellation gives

    P_u^+=(theta_u-1)/(2^v2(x_u+1)3^v3(x_u+1)).

There is no general positive lower floor for this shifted expression.
For the particular restricted language, however,
[[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020 supplies the complete native normalization]]:

    x_n=36v_n-5,       128v_(n+1)=243v_n-r_n,
    r_n in {8,9},     v_n=88 or19 modulo128.

The original m pays the first normalization
v_0=(243m+B_first+640)/4608, where B_first is287 or251.
It requires admission of the next block as well as completion of
the first. A single block39->76 does not pay it.

Write rho=243/128. Iterating the recurrence gives

    v_n=xi rho^n+S_n,
    S_n=(1/243) sum_(j>=0) r_(n+j) rho^(-j),
    8/115<=S_n<=9/115.

For a positive native path, v_n>=1 and xi>0. The block coefficients
grow by rho, so comparison with the same original's Gamma limit
gives theta_n=5-36S_n. Hence

    251/115<=theta_n<=287/115.

The normalized native residues imply v2(x_n+1)=2 or3 respectively,
while v3(x_n+1)=0. Dividing the endpoints of the theta_n-1 interval
by8 and4 proves

    17/115<=P_n^+<=43/115.

This is a conditional floor on an unpaid positive infinite language.
It is not a proof that such a language is inhabited or excluded.

## Controls and limits

The positive native 3x-1 cycle5,7,10 has coefficient9/8 per lap,
limiting x/lambda=0, and dual theta=-x. It violates the positive
shadow hypothesis. For multiplier five the corresponding positive
all-odd shadow floor is1/3; finite tests retain the full product at2
and5. Neither observation proves an ordinary five-map survival claim.

For each of the eleven exact finite optima, the test ends at a native
odd state and uses Gamma_H=(x_H+1)/lambda_H with a prescribed
all-odd tail. That tail fails native parity after v2(x_H+1) further
steps. Gamma_H is a finite test parameter, not the limit of a
demonstrated infinite ordinary orbit. The shifted GE tests keep the
actual one positive original through every displayed block.

The obstruction concerns these two products. Different adaptive
arithmetic forms remain outside its scope and would need their full
original evaluation and endpoint costs paid.
