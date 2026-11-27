---
name: theory/models_computation/L5820_packet_shadow_reset/_proof
desc: Exact affine guards and a decreasing inverse-tail counter give packet and delayed-stem certificates with one unchanged original threshold.
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:00:00Z
---

# theory/models_computation/L5820_packet_shadow_reset/_proof

***

This is an author-recorded proof of
[[theory/models_computation/L5820_packet_shadow_reset/_index|the guarded
packet reset]]. Lower-case o, u, p denote the forward branches
(3x+1)/2, 3x/4, (x-2)/4. Upper-case P, U, V denote the inverse
branches in the statement. Words are read chronologically.

## The reset and its guards

Write x=953+1024t, t>=0. The forward word opoupu gives

    953+1024t -> 1430+1536t -> 357+384t -> 536+576t
             -> 402+432t -> 100+108t -> 75+81t.

The successive source residues are odd, 2 mod 4, odd, 0 mod 4,
2 mod 4, 0 mod 4. Thus these are the literal S steps. Conversely,
these six branch guards specify precisely x=953 mod 1024, by
successively solving the congruences; their total binary denominator
is 1024 and their odd numerator coefficient is 81.

From the last vertex, PVPVU gives

    75+81t -> 302+324t -> 201+216t -> 806+864t
          -> 537+576t -> 716+768t.

The two V sources are 2 mod 3; the U source is divisible by 3.
The endpoint equals H(x)=(3x+5)/4. Every inverse edge is a literal
integer preimage, proving S^6(x)=S^5(H(x)). The first inverse P
does not retrace the last forward u edge: their preimages of a
nonnegative common vertex are respectively 2 and 0 mod 4.

The affine extension sends the reference center -3 to -1:

    H(x)+1=3(x+3)/4.

Only the guarded identity above is asserted on integers. Applying
the affine formulas to a rational reference center by itself would
not certify any orbit relation.

## A growing tail pays the original packet

For j=0,...,r the literal packet identity is

    S^(2j)(q*8^r-3)=q*9^j*8^(r-j)-3.

For j<r the current value is 5 mod 8, so the next two letters are
ou and send x to (9x+3)/8. This proves the identity by induction.
In particular the packet ends at X=q*9^r-3.

Assume X=953 mod 1024 and write q=4*3^k*u as in the statement.
The reset reaches

    H(X)=3^(2r+k+1)*u-1=3^K*u-1.

For j=0,...,K, successive inverse V steps give

    V^j(H(X))=2^j*3^(K-j)*u-1.

Before each step j<K the source is 2 mod 3, so the guard holds.
All endpoints are nonnegative integers. At j=K the endpoint is
m=2^K*u-1. The recursion has the explicit natural-number measure
K-j, which decreases on every tail letter. The original threshold
n is retained throughout, including while all intermediate states
can be larger than n.

For the final comparison,

    (m+1)/(n+3)=2^(-r-1)*(2/3)^k <= 1/4.

Since n>=29, this gives 0<=m<n. Concatenating the 2r packet steps,
the six reset steps and the inverse word proves the claimed common
future. A finite counter for the packet, a six-step counter and the
tail counter give a well-founded derivation of this production.
They do not supply a measure on all possible grammar choices.

For q=60 one has k=1,u=5. Direct arithmetic gives
9^20=33 mod 256 and 60*9^20=956 mod 1024. The elementary identity

    v2(9^h-1)=3+v2(h), h>=1,

follows by repeated squaring after the odd-exponent case. Hence 9
has order 32 modulo 256. The guard for q=60 is exactly r=20 mod 32.
The endpoint is m=5*2^(2r+2)-1=20*4^r-1.

## Delayed stems with the same original comparison

Also impose q*8^r=210 mod 243. Then k=1. Write n=9v;
the congruence gives v=23 mod 27. Since r>=1 and q=4 mod 8,
also v=5 mod 8. Put a=(64v-5)/9, which is a positive integer.
Its literal forward stem is

    a -> (32v-1)/3 -> 16v -> 12v -> 9v=n.

The first two sources are odd and the next two are divisible by 4.
Furthermore a=3 mod 8 and a=1 mod 3, which proves the stated
three valuations. The same packet and reset certificate now starts
from the unchanged index a. Its endpoint satisfies

    a-m = (q*4^r*(64*2^r-27)-156)/81 > 0,

using r>=1 and q>=4. Positivity and integrality therefore hold for
the actual smaller endpoint, not just its affine coefficient.

For each fixed r, the reset guard is
q=956*(9^r)^(-1) mod 1024; it forces q=4 mod 8. The stem guard is
q=210*(8^r)^(-1) mod 243. The moduli are coprime, so the Chinese
remainder theorem gives a positive progression of simultaneous q.
This existence constructs guarded families; it does not change a
preassigned q to force an uncovered original integer into the family.

## Scope and controls

The literal coefficients and guards are essential. For the native
3x-1 return map, the index 6 has image 9; for the native 5x+1 return
map it has image 16. Both differ from S(6)=1. The plus inverse
relation U,V at 6 gives the co-orbit relation between original
positive integers 20 and 17. In 3x-1 these belong respectively to
the basins of 5 and 17; in 5x+1 they belong respectively to the
basins of 13 and 17. Their complete finite trajectories certify
the distinctions. No unknown native trajectory is labeled.

The proof uses the exact positive integers n and a, and real smaller
endpoints. The parameterized inverse tail is legal at every index
in its stated guards. It does not establish that every index reaches
one of those guards, nor does a finite census supply that assertion.
