---
name: theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_proof
desc: "Proof and exact witness of L9015."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_proof

***

## 1. The unchanged positive original

Take m=2^3988*407-1 and u=4084. Its source decomposition is
a=3988,b=0,d=407, with gcd(407,6)=1. For 0<=v<=3988, direct induction gives

    x_v+1 = 2^(3988-v) 3^v 407.

All first 3988 steps are odd; the next state is 3^3988*407-1. Full integer
replay from m, without changing that original, gives 4065 odd inputs before
u. Every nonzero prefix coefficient is greater than one. The endpoint is
aligned, u=4*1021. Thus this is an admitted L8995 endpoint.

Its ratio to the C=1 right side is

    R = [3^77/2^96] / (408*4085)^(41/40),
    R^40 = 3^3080 / [2^3840 (408*4085)^41].

Exact integer comparisons give

    28.977338 < R < 28.977339.

The strict lower comparison can equivalently be checked after raising the
rational 28.977338 to the fortieth power. The full source has 3997 bits;
the endpoint and the largest state in this prefix have 6356 bits. The
96-letter post-run parity word and the exact endpoint are in
`assets/cofactor_witnesses.json` in the shared evidence; its checker regenerates them from m.

Therefore any universal constant in L8995 must be at least this exact R.
C=1 and C=28.977 fail; C=28.98 passes this particular endpoint. No finite
lower bound on C refutes the existence of a larger uniform C.

Three further unchanged originals replayed exactly give these brackets:

    (a,d,u)              lower R       upper R
    (3989,407,4084)       6.439408      6.439409
    (1498,671,1620)       3.193696      3.193697
    (1484,1519,1652)      1.322488      1.322489.

All four have b=0, have fully live prefixes, and are aligned. At all four
endpoints, lambda_u*2^600 < m+1. Thus the constant-one linear-source price,
clock-one linear price, and clock-free source exponent one all pass there.
The present witnesses single out the calibrated cofactor charge.

The eleven retained exact finite optima are the specified
rational optima, with the same peak times. All their aligned live times in
the recorded horizons pass the C=1 L8995 price. The eight retained excursion
sources pass through their live portions of the recorded 2000-step check.
The retained smooth source m=2^18309-1, post-run time 47 with 39 post-run odd
inputs, also passes at its original aligned endpoint 18356. Its full initial
admission follows from the displayed forced-odd identity; the 47-step tail
is replayed exactly. These old endpoints are not replaced by the new witness.

For a general source 2^a 3^b d-1, the same identity cancels the first a
odd steps and leaves the post-run source 3^(a+b)d-1. This is an algebraic
factorization of the original coefficient, not free admission at a new
source. When comparing different a,b at fixed a+b and fixed post-run time,
the aligned-time requirement a+s=0 mod 4 must still be imposed. No
unqualified cross-b maximization is needed for the four b=0 witnesses.

## Exact certificate

The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|evidence entry point]]
constructs m with arbitrary-precision integers, replays all 4084 native
steps, checks every prefix coefficient, compares the post-run word and
endpoint against the retained witness, and makes the fortieth-power
comparisons by cross multiplication. This finite certificate establishes
the displayed source and ratio; no search completeness is asserted.
