---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/native_jet_tests
desc: "Selected native-jet remainders, exact paired successes, failed individual bounds and literal clearing costs."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T09:30:56Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/native_jet_tests

***

[[theory/g0_cycles/L2999_native_jet_norm_interface/_index|The native-jet theorem supplies actual quotient coordinates, valuation, nonvanishing and all determinant charges]].
The constructions below test its missing quantitative selection link.

Held-out ranks were 0,1,2,4,8,16,32,64, one quarter, one half, three
quarters, and all but one, where distinct and in range, with least
positive and centered native residues. Tests include all five stress
sources, 19/5 and the 94-step range witness. Fourier values select
candidates only; exact resultants decide the recorded short-source
claims. Every retained short-source held-out candidate has exact normalized norm
at least one when only its field's native prime is removed. Removing both native
primes is a different test; raw 19/5 has beta norm 9 and two-prime ratio 1/5.
Long-source spectra are only diagnostics.

For the 19/5 beta jet, use lowest-path word (3,1,1). Its actual quotient is
49/5+(38/5)beta+(31/5)beta^2. At cut E=4 the representatives
Q=(1+4v)+(1+2u)beta^2 preserve the held-out minimum label. Division of
Theta-Q by beta^4 gives the exact norm form

    Norm(19/5+(13/5-u)beta+(11/5-v)beta^2).

All 4225 pairs -32<=u,v<=32 have absolute norm at least 11/5, with
equality at u=v=0. This is a finite box result, not a whole-family
obstruction. Coordinate descent changing the native representatives
also gives no individual strict norm on the 94-step and 306-step
tests. The selected coefficients for the subsequent paired tests are retained;
local search is not a complete lattice decision.

The full-basis repair tests precisions 0,E_max,E_max+n,E_max+2n,
at most 600 coordinate moves, and exact nonzero remainders. On 19/5:

    beta^3=2, f=1+2beta+beta^2, gamma=2beta^2-3,
    Q=-3-2beta-beta^2,
    F=f-gamma Q=4beta^2=beta^8,
    N=2^8, v_2(N)=8, N/(D*2^8)=1/5.

Here Q is negative in every coordinate while the positive source
quotient is positive, also giving sign-based nonvanishing. In the
alpha field a returned certificate is

    Q=1+3alpha+alpha^2+2alpha^3+alpha^4,
    F=3alpha^3, N=3^8, N/(D*3^8)=1/5.

The retained full-basis choices give no individual strict norm on the
94-step or any 306-step source. Their exact dyadic bins and paired results
are:

| Source | floor(log2 beta normalized norm) | floor(log2 alpha normalized norm) | Native-free paired gcd | Maximum Q bits, beta/alpha |
| --- | ---: | ---: | ---: | ---: |
| 19/5 | -3 | -3 | 1 | 2/2 |
| 94-step range witness | 11 | 217 | 7 | 0/1 |
| Original 306 | 709 | 1445 | 1 | 34/34 |
| Modified 306 | 675 | 1476 | 1 | 33/35 |
| Third 306 | 696 | 1434 | 1 | 16/19 |

The beta and alpha columns remove only the respective field prime, two and mu.
The paired gcd removes both primes from each norm. In particular the modified
306 beta choice has two-prime bin +672 after its extra factor 3^2 is removed.
Every norm and bin here is exact. Q sizes do not replace Omega or
the determinant degree in the native-jet coefficient charge. The 306-step pairs
have degrees 306,485; the 94-step pair has degrees 94,149. Complete
words and selected coefficients are retained in `evidence/assets/selected_jets.json`. Every displayed gcd
is below D.

Pairing removes only native factors 2,mu from each nonzero N and
takes their gcd G. An ordinary unit source requires D|G independently
of the individual height failure. This is the paired-norm divisibility interface
with repaired numerators, not a uniform bound on moving resultants.
The five corresponding literal q-clearings were replayed: the norms
scale by q^n, native valuations stay fixed, and each cleared paired
gcd is divisible by D. The forcing cost is fully paid.

The long-source tests retain exact words and rank/residue rules from which
the coefficients are reconstructed, but only diagnostic spectra. Their beta cuts are 2805422 and 1986891; alpha
cuts are 2814548 and 1996017. The elementary Hadamard estimate fails
to certify these four choices: with U=p^2 sum F_i^2, N^2<=U^n, but
U^n>D^2 p^(2E). The latter inequality is proved by integer bit bounds
and 3^306<2^485, without a floating logarithm. Full long-source
resultants were not computed. This is failure of the stated upper
bound, not a certified lower bound for the actual long norms.

The portable held-out checks preserve 121 ordinary tests, and the initial
full-basis representatives preserve 68, on the 17 coprime-total members of the 31
controls. Fourteen, including 5/7 and its clearing, lie outside this
field construction; the universal pencil/matched tests cover all 31.
Zero full-basis remainders are explicitly replaced before retention;
all nonzero representatives are checked directly. Every retained
ordinary quotient norm is an integer at least one. Signs, forcing
and the native prime five are preserved.

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]] recomputes the retained selected norms, the long coefficient bounds, the finite cubic box and native controls. Discovery optimizers and floating candidate scores are not proof inputs.

[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/_index|Charged carries and valid-word representatives]]
give further first-tested repairs. Their free divisibility theorem, finite size
failures and conditional coefficient-mass descent retain separate scopes.
