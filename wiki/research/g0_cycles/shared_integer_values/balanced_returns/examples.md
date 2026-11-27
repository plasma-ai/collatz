---
name: research/g0_cycles/shared_integer_values/balanced_returns/examples
desc: >-
  Exact literal returns, additive norm repair, stabilized gcds, prime-power controls and complete finite failure domains.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# research/g0_cycles/shared_integer_values/balanced_returns/examples

***

## Literal changes of the shared source

For the eight-state example the full data are

```text
e=(2,5,1,1,1,1,1,1), epsilon=(2,2,1,2,2,1,2,1),
f=(1,1,8,8,4,2,2,1), u=(13,9,6,12,10,8,12,9),
f-Mu=(4,4,2,4,2,2,2,2), e'=(2,1,2,1,2,1,2,2).
```

Here D=1631=7*233, and both sources have true divisor seven.
Their ranges are [919/233,12889/233] and [1907/233,4201/233].
The neutral norm cores are 661391129 and seven. The legal schedule
is retained as ordered batched column firings in the evidence asset;
its nonnegativity and complete odometer are replayed. The physical
offset-233 version uses odometer 233*u and has target neutral core
7*233^8, divisible by D. The unit strict certificate does not apply
after this clearing.

For the seventeen-state example,

```text
e=(2,2,4,1,2,1,2,2,1,1,1,1,3,1,1,1,1),
epsilon=(2,2,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1),
u=(81,57,41,60,46,70,54,41,63,49,75,57,43,64,48,72,54),
f-Mu=(16,8,4,4,2,2,2,1,1,1,1,1,2,4,2,2,1),
e'=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
```

The ranges [347/5,3397/5] and [187/5,2773/5] show strict maximum
descent. D=5077565=5*71*14303; both true divisors and both cyclic
added-norm gcds are 1015513=71*14303. Their neutral cores instead
increase from 14259563432743669 to 24027790839654853459.
This pair has a complete legal firing schedule too. Keeping physical
forcing five makes both sources integral and preserves D-divisibility
of every neutral norm.

## Additive reduction without literal recovery

For e=(3,2,1,2,2,1,1,1), D=1631 and minimum 12881/1631>3,
work in Z[beta], beta^8=2. In increasing powers of beta take

```text
Psi=(1,2,2,2,2,1,2,2), Norm(Psi)=-1631,
T=(6,5,5,4,4,4,3,3), R=(3,1,1,2,2,1,1,1),
R=Psi-(beta^13-3)*T, Norm(R)=263.
```

This exact closure-coset addition gives 0<263<D. Multiplication by
a nonzero algebraic integer cannot decrease a nonzero norm core,
because norms multiply and their cores are positive integers.
That restricted multiplicative observation therefore does not
obstruct additive closure operations. The identity and both norms
are recomputed, not inferred from a general small-element assertion.

## Anchored stabilized certificates

The same six principal words as in the cyclic-norm evidence give:

| Source | D | Anchored gcd bound | Orbit scope |
| --- | ---: | ---: | --- |
| (1,1,1,4) | 47 | 1 | Complete period 23 |
| 1^4 2^6 | 6487 | 13 | Complete period 166 |
| Unit offset-five seventeen-cycle | 5077565 | 1015513 | Complete period 4 |
| Primitive neutral zero | 1002826869309847855 | 833521 | First 200 states |
| Common ramification | 19205525 | 25 | First 200 states |
| Different-root alias | 2978678759 | 1 | First 200 states |

The four-state and common-ramification rows are calibration examples
outside the minimum-three domain. The seventeen-state complete loop
has smallest individual neutral core 279975918587>D; the joint gcd
repairs that single-norm failure. The common-ramification row has
true gcd five, so the bound 25 does not assert exact identification.
For noncoprime counts the canonical zero class repeats a shorter
block and has neutral norm zero, while the anchor remains nonzero.

The surplus word

```text
(1,2,1,2,1,1,3,1,2,1,1,2,4,1,2,2,1,1,4)
```

has D=7427673125=5^4*307*38711, N=8497258055 and minimum
143/125, outside the supplier's minimum-three domain. Its true
divisor is 59421385=D/125, whereas C_cyc=297106925=D/25.
The five-adic valuations of its nineteen added norms are

```text
(2,4,2,2,6,3,5,6,2,6,2,4,5,4,4,2,2,9,5).
```

The first derivative P'_0(3) is three modulo five, so a simple
phase alone does not remove the surplus. The complete stabilized
orbit has period 100 and anchored gcd 59421385, repairing that
surplus in this exact instance. For physical offset 125 the
complete orbit has period one and anchored gcd D. Its cyclic
added-norm gcd is 5^62*307*38711. The physical derivative identity

```text
2^e_j*(cP_(j+1))'(3)=cP_j(3)+3*(cP_j)'(3)-c*K*3^(K-1)
```

retains c in every term. Thus denominator clearing changes both
the forcing and the valuation scale. No radical-only check is used.

## Complete componentwise selectors and their failure

To search x'=x-u with u integral and nonnegative, enumerate
x'_0=x_0-n for every integer 0<=n<x_0. A literal source has
2-adic unit y'_i, so f'_i=2^v_2(x'_i). This fixes the next quotient
as (3*x'_i+f'_i)/2^epsilon_i. Reject a negative coordinate, an even
denominator, a coordinate outside x_i-Z_{>=0}, or a failed final
return. Positive labels and the original closed-source formula are
checked on every accepted candidate. This is a complete finite
search in the stated componentwise interval, not independent local
forcing choices. Membership alone is not asserted to supply a
legal firing schedule; the two displayed witnesses have one.

The complete scalar seed counts for the first six fixtures are
8,84,555,9,13,1221. Only the different-root alias has a nontrivial
return in these intervals; the other five retain only themselves.
The alias maximum decreases from 3636043802203/2978678759 to
602378348059/2978678759, with true divisor one preserved.

A tested repair allows x'=(x-s)/r, f'=(f-Ms)/r for r=2 or three.
The same scalar recurrence determines s from s_0. Requiring x'<=x
and integral s gives |s_i|<=(r-1)*ceil(max x), a complete finite
window. Since r is invertible modulo D, the repair preserves the
true closure divisor, and a valid literal returned word still
preserves ordinary integrality. The complete numbers of returns
for r=2 and r=3 respectively are:

| Fixture | Divide by two | Divide by three |
| --- | ---: | ---: |
| Four-state | 0 | 1 |
| Ten-state | 0 | 0 |
| Seventeen-state | 0 | 0 |
| Primitive thirty-six-state zero | 0 | 0 |
| Fifteen-state common ramification | 0 | 0 |
| Twenty-two-state alias | 3 | 3 |
| Nineteen-state surplus | 0 | 0 |

These finite failures delimit the specific constructors. The
denominator-five complete height exhaustion in L2498 goes further:
the terminal seventeen-cycle has no smaller cycle of those counts
and denominator at all. The integer-only supplier remains open.
All formulas, exact words and stated finite windows are replayed by
the [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|retained evidence]].
