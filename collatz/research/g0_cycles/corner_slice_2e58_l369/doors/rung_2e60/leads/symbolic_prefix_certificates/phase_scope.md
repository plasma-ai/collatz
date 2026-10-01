---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/phase_scope
title: Alpha decay, the threshold event, and finite coverage
desc: |
  An elementary exponential upper bound on Haar alpha-test survival, a
  persistent 2-adic phase, and a positive-measure cylinder where the
  thresholded certificate never fires. Exact finite coverage remains separate.
tags: []
sources: []
created: 2026-09-13T04:50:00Z
updated: 2026-09-13T04:50:00Z
---

# Alpha decay, the threshold event, and finite coverage

***

The alpha test, the thresholded crossing certificate, and a complete finite
integer partition have different conclusions. This author-recorded argument
keeps their implication directions explicit. It uses
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620's tier-0 geometric phase law and conditional certificate with its threshold event]].
It does not adopt unverified dynamic-programming values or assert an exact
asymptotic decay rate. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|parent finite-prefix argument supplies unconditional coverage only after its complete partition checks]].

Write `q=2/3`, `h_0=1+g`,
`D_(nu-1)=delta_1+...+delta_(nu-1)` and
`E_nu=h_0+...+h_(nu-1)`. Under L620(C), these h and delta variables
are independent with `Pr[h=k]=Pr[delta=k]=2^-k` for `k>=1`.

## A rigorous upper bound for the alpha survival probability

The last term in alpha gives

    alpha_nu >= 2^D_(nu-1) q^E_nu.

On the event `alpha_nu<=1`, the inverse square root of the right side
is at least one. Markov's inequality and independence therefore give,
for every `nu>=1`,

    sigma_nu = Pr[alpha_nu<=1]
      <= E[2^(-D_(nu-1)/2) (3/2)^(E_nu/2)]
       = A^(nu-1) B^nu
       = B rho^(nu-1),

where the two geometric series are

    A = E[2^(-delta/2)] = 1/(2 sqrt(2)-1),
    B = E[(3/2)^(h/2)] = sqrt(3)/(2 sqrt(2)-sqrt(3)),
    rho = A B.

Both moments are finite. Moreover `rho<1` is equivalent to
`sqrt(6)+sqrt(2)<4`; squaring reduces this to `sqrt(3)<2`.
An entirely rational bound follows from

    1547^2 < 2*1094^2,    3*129^2 < 2*158^2:
    A < 547/1000,         B < 79/50,
    sigma_nu <= min(1, (79/50) (43213/50000)^(nu-1)).

Consequently `sigma_nu` tends to zero exponentially, conditional on the
phase law. Since alpha increases, continuity of probability on decreasing
events proves that alpha eventually exceeds one for Haar-almost every
phase. This is an upper bound on survival. It supplies neither a matching
lower bound nor the exact asymptotic exponent; it does not establish the
recorded heuristic value `0.2113` as that exponent.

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
its singleton has Haar measure zero. It is consistent with the preceding
almost-everywhere bound.

## Even almost-everywhere alpha growth does not remove H

Fix `d=K-r>=1`. The sufficient threshold is

    H_nu: (3/2)^d >= (2^D_nu-1)3^E_nu.

The cylinder `g>=d-1`, equivalently `x==-1 mod 2^K` inside the phase
class `x==-1 mod 2^(r+1)`, has normalized Haar mass `2^(-(d-1))>0`.
Removing the zero phase, if necessary to define g, changes no measure.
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

This obstruction is also not a finite-band survivor. At the corner cell
`K>75`, the first positive integer in the late-crossing residue class is
`2^K-1>2^75`. Its occupancy in the examined positive bands below `2^75`
is zero. Such finite facts, and uniform H on the other occupied cylinders,
must be proved from their exact domains. Neither positive nor zero Haar
mass supplies the required finite occupancy.

## Executable checks and remaining use

The companion [phase checks](evidence/main.py) replay the exact rational
phase and its periodic word, strict alpha bound, rational moment constants,
and finite endpoint accounting. They do not turn the probability proof
into a finite census. Run from the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/evidence/main.py
```

The useful finite next step remains a complete congruence construction with
exact endpoints, proper-prefix bounds, and an explicit residual. The
conditional Haar decay bound can inform that question; it cannot discharge it.


[[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|L723 carries the conditional moment upper bound]],
while [[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_index|L724 carries the direct rational-phase and threshold obstructions without an L620 premise]].
Both are author tier 0. The [combined result](combined_result.md) relates
them to the exact finite products and the remaining coverage obligation.
