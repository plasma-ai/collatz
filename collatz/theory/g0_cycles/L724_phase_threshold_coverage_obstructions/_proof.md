---
name: theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_proof
desc: |
  Author proof of L724, with explicit definitions and premise scope.
tags: []
sources: []
created: 2026-09-13T08:08:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_proof

***

Put q=2/3, D_0=0, D_j=delta_1+...+delta_j and
E_j=h_0+...+h_(j-1). For nu>=1 define

```text
alpha_nu=sum_(j=0)^(nu-1)2^D_j(2^delta_(j+1)-1)q^E_(j+1).
```

The phase space is the odd units of Z_2. For such an x with 3x+1
nonzero, put a=v_2(3x+1) and T_odd(x)=(3x+1)/2^a. Then a is a
finite positive integer and T_odd(x) is again an odd unit. Iterate
this map only while it is defined.

For r>=0 and x=-1 mod 2^(r+1), put
g=v_2(x+1)-(r+1) when finite and h_0=1+g. The first r valuation
letters are then ones. In the remaining odd-map word, non-one letters
define crossings, delta_i is that letter minus 1, and h_i>=1 for
i>=1 is the gap to the next crossing in odd blocks.
A finite crossing profile is used only when all iterates and valuation
letters needed for its nu crossings are defined. If g is not finite,
or a required crossing does not exist, there is no such finite profile
and hence no finite certificate at that depth.

Haar measure below is normalized on the full phase cylinder
{x in Z_2 : x=-1 mod 2^(r+1)}. Exact rational arithmetic is used
only for the rational witness in (a). The following arguments use
only these definitions and the Haar measure of nested residue classes.
No independence law or other result is assumed.

## A phase that never passes the alpha test

Take `r=5` and the 2-adic unit

    x = -8531/8019 = -1 - 2^9/(11*3^6).

Its denominator is odd, and `v_2(x+1)=9`, so `g=3`. Eight odd-map
letters equal to one bring it to `-29/11`; a letter two brings it to
`-19/11`. From there the exact cycle of rational 2-adic units is

    -19/11 --1--> -23/11 --1--> -29/11 --2--> -19/11.

Thus the infinite word is `1^8 2 (1 1 2)^infinity`, every crossing jump
is one, and every later crossing gap is three. For every finite nu,

    alpha_nu = q^4 sum_(i=0)^(nu-1) (2 q^3)^i
             < q^4/(1-2 q^3) = 16/33 < 1.

This is a counterexample to universal alpha-test termination on 2-adic
phases. It is a rational 2-adic phase, not a positive integer cycle, and
its singleton has Haar measure zero. It is compatible with an almost-everywhere alpha termination law.

## Even almost-everywhere alpha growth does not remove H

Fix `d=K-r>=1`. The sufficient threshold is

    H_nu: (3/2)^d >= (2^D_nu-1)3^E_nu.

The cylinder `g>=d-1`, equivalently `x==-1 mod 2^K` inside the phase
class `x==-1 mod 2^(r+1)`, has normalized Haar mass `2^(-(d-1))>0`.
The point x=-1 has x+1=0, so g is not finite there; removing that one
point changes no measure. Any other point without a finite crossing
profile also cannot supply the required finite certificate.
Every crossing profile there satisfies `E_nu>=1+g>=d` and `D_nu>=1`,
so

    (2^D_nu-1)3^E_nu >= 3^d > (3/2)^d.

Hence H fails at every depth on this positive-measure cylinder. Even the
union of all thresholded certificate events misses it. A conclusion about
`sigma_infinity=0` cannot be restated as almost-everywhere eventual firing
of the conditional certificate at this fixed K and r.

More generally `E_nu>=nu`; for `nu>=d` the threshold fails for every
profile. Therefore `tau_nu=Pr[alpha_nu<=1 or not H_nu]` equals one
there. It is the failure probability of a particular depth's sufficient
test, not the monotone residual after trying every preceding depth.

This obstruction is also not a finite-band survivor. For every integer K>75, the first positive integer in the late-crossing residue class is
`2^K-1>2^75`. Its occupancy in the examined positive bands below `2^75`
is zero. Such finite facts, and uniform H on the other occupied cylinders,
must be proved from their exact domains. Neither positive nor zero Haar
mass supplies the required finite occupancy.
