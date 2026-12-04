---
name: theory/models_computation/L12541_recentered_comparison_failures/_proof
desc: "Recentering rotated or padded comparisons need not preserve path-constant admissibility on a positive source."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/models_computation/L12541_recentered_comparison_failures/_proof

***

[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 supplies exact membership]]; [[theory/models_computation/L12539_minimal_periodic_comparison_witnesses/_index|L12539 supplies both successful comparison seeds]].

Suppose a comparison agrees with the actual source for s>=1 binary steps,
with N=2^s q and odd |q|<D. Let b be their common first bit. Rotate both
binary streams one place. With the comparison denominator d fixed,

    rho'=(3^b rho+bD)/2,
    r'=(3^b r+b d)/2,
    N'=3^b N/2.

Thus the rotated comparison has agreement s-1 and raw odd numerator 3^b q.
For b=0 it stays small. For b=1 it stays small without alteration only if
3|q|<D. Otherwise let qhat be the unique odd representative of 3q modulo
D in (-D,D), and put

    h=(3q-qhat)/(2D),
    rhat=r'+2^s h.                                       (P7)

The recentered rhat is the unique constant at these n,k,s-1 that could
give the desired strict residual. It satisfies every numerator congruence.
It need not be a path constant.

For the n=33 certificate on w=(1,1,1,2,3), the first actual odd rotation
changes (rho,q,s)=(227,-3,3) to (347,-9,2). Its rotated comparison remains
valid, with r=136214855101. The next actual odd rotation has

    rho'=527, raw q=-27, qhat=-1, s'=1, h=-1,
    r'=206873857747,
    rhat=206873857743.

Here rhat is divisible by three. Every nonempty positive-weight binary
path constant obeys

    r_u = 2^(last one position) modulo 3,                 (P8)

so it cannot be divisible by three. This is an exact failure of the
recentered-rotation repair on an actual positive source and an actual
successful certificate, with all original numerators retained. The binary
decoder independently rejects the same constant. Checking the complete
reduced catalogue at n=33, across *all* k and mismatch depths, gives just
(rotation,k,s,q)=(0,20,3,-3) and (1,20,2,-9). The other three odd rotations
have no comparison at that length. Changing only the mismatch depth or
weight at the failed rotation therefore does not repair this instance at
fixed length.

The exact conclusion is loss of a particular transport rule. The desired
supplier only needs one rotation; it is not refuted by this loss. Nor does
the counterexample rule out changing the comparison length and weight.

## Full-period recentering and an infinite rejected class

Appending a source period without recentering multiplies the normalized
residual by 3^K. To repair that growth, fix a successful seed (n,k,s,q) and
try all parameters

    n_t=n+tA, k_t=k+tK,
    q_t=the odd representative of 3^(Kt)q modulo 2D
        in (-D,D),
    r_t=((2^n_t-3^k_t)rho-2^s q_t)/D.                    (P9)

The same nonzero residue persists because gcd(D,3)=1. The constants obey
the exact whole-source recurrence

    r_(t+1)=3^K r_t+2^n_t rho+2^(s+1) h_t,
    h_t=(3^K q_t-q_(t+1))/(2D).                         (P10)

The first two terms are the actual appended-word constant. The last term
is the integer correction needed for the strict band. Membership after
that correction remains a separate condition.

For the two retained D=13 seeds, the q cycles are respectively

    -3,-1,-9,-3,...       and       7,11,-5,7,... .

This follows from 3^5=9 modulo 26 and 9^3=1 modulo 26. In both cases A=8
keeps the parity of n_t fixed, and
2^n_t rho=1 modulo 3 while 2^s=2 modulo 3. Thus

    r_t=1-2q_t modulo 3,

and every t=1 modulo 3 has r_t=0 modulo 3. Equation (P8) rejects that
entire infinite congruence class. In particular, the claim that a valid seed
can always be padded and recentered even once is false. The exact decoder
was also run on t=0,...,24 for both seeds: only t=0 succeeds. This finite
result says nothing about all later t=0 or 2 modulo 3. Existence of a later
successful padding in those classes is left open, rather than inferred
false from the cutoff.

This was a structured test of the proposed source-dependent recurrence,
not a search advertised as a universal length bound. It supplies no strict
candidate on the ordinary branch, where the strict q representative never
exists in the first place.
