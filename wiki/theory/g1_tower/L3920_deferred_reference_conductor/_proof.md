---
name: theory/g1_tower/L3920_deferred_reference_conductor/_proof
desc: Proof and scope of L3920.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g1_tower/L3920_deferred_reference_conductor/_proof

***

## Exact affine cut

Write the native inverse branches as O:Z->2Z/a and E:Z->2Z-c.
Applying the same branch to Z=lambda Y+rho multiplies its coefficient
and updates its reference in exactly the stated way. Induction gives

```text
lambda=2^(ell-t)*a^(s-q),
rho -> 2rho/a at O,       rho -> 2rho-c at E.
```

The actual cut coordinate is an integer. Therefore rho=Z_cut-lambda Y
has exactly the reduced denominator of lambda Y: subtracting an integer
cannot cancel a prime in a reduced denominator. Since a is the prime
three or five and is coprime to two, its two denominator exponents are
max(t-ell-v2(abs(Y)),0) and max(q-s-va(abs(Y)),0).
The second exponent never decreases along an inverse path. This proves
both the formula and permanence. If Y=0 the formula is not used:
rho is simply the actual integral coordinate. In particular the signed
fixed point at x=1 is not excluded.

A reference may be nonintegral or outside the native integer lattice;
no ordinary orbit is attributed to it. Actual inverse states must still
be positive integers in the correct native lattice with literal parities.
Thus the statement applies both before binary clearance and after an
incoming odd surplus. It does not select an inverse word.

## Shared positive integer reference

For the second clause use unshifted coordinates. The inverse maps are
E:X->2X and O:X->(2X-1)/3. If both X and p follow the same integral
path, their difference after m letters and q odds is

```text
u-p_tail=2^(L+m)*Y/3^q.
```

It is an integer, so 3^q divides Y and q<=r. A positive integer reference
stays positive under each integral inverse branch: at O the odd numerator
2p-1 is positive. Since m>=q and 0<2/3<1,

```text
u > 2^(L+m)*Y/3^q >= 2^L*(2/3)^r*Y.
```

This exceeds or equals Y when the stated threshold holds, precluding
u<n=Y-1. For L>=r, 2^L*(2/3)^r>=(4/3)^r>=1.
The threshold eventually holds whenever L tends to infinity on one
fixed source. The conclusion restricts shared integral-reference paths;
it does not restrict actual mixed heads with rational references.

## Controls and verification

For the merger from159 and27 to2308, the cut with ell=13,q=s=10
has actual state319, lambda=2 and rho=0. The next compressed inverse
block reaches425 with lambda=8/3 and rho=-2/3. The full head has
23 excess odds and denominator3^23 in rho.

The later merger from871 and531 to797 stops at ell=1,q=1<s=22;
rho=2282801609/2^31 and lambda=3^21/2^34. Binary clearance cannot
be required of every useful head.

The signed5 cycle110 with an empty original prefix has Y=4,
lambda=8/9,rho=4/9. The quinary13 cycle1110000 has Y=40,
lambda=128/125,rho=-24/25. Both return to the same actual source
in their native lattices. The seed-seven admissible zero is unchanged.
The shared [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|exact evidence]]
replays these words and checks the denominator at every inverse cut.
The general statement follows from the affine identity and unique
factorization, not from finite extrapolation.
