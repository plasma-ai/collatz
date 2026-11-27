---
name: theory/models_computation/weak_proper_interpretations/L5319_weighted_encoder_obstruction
desc: "Positive weighted triangular word encoders cannot be repaired by a continuous positive homogeneous readout."
tags: []
sources: []
id: L5319
statement: |
  Let F=a((1,0),(1,1)) and T=b((1,1),(0,1)) with a,b>0, and let the initial state (x,y) have x,y>0. For every continuous readout R on R^2 that is positive away from zero and positively homogeneous of degree q>0, the binary value R(A_w(x,y)) cannot both be uniformly proper and weak along all positive integer shortcut Collatz steps.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5319_weighted_encoder_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

Binary words omit the actual leading 1, with f for a zero bit and t for a
one bit. State vectors are columns and A_w=A_(last)...A_(first), so letters
act in reading order, with A_f=F and A_t=T. The shortcut map is
C(n)=n/2 for even n and C(n)=(3n+1)/2 for odd n.

## Proof

On f^k the state is a^k(x,kx+y). If a<1 it tends to zero; continuity
and positive-degree homogeneity make its readout tend to zero. Thus
properness requires a>=1.

For k>=1, the actual one-step family

    2^(k+1)-1 -> 3*2^k-1

has binary words t^k and ft^k. Their states are

    b^k(x+ky,y),
    a b^k(x+k(x+y),x+y).

Divide both arguments of R by the common positive scalar b^k k. By
continuity, homogeneity and positivity at (1,0), the ratio of target
value to source value tends to

    [a(x+y)/y]^q > 1.

Weakness requires that ratio at most one for every k, a contradiction.
Evenness is unnecessary because the states and scaling factors are
positive. This is a direct unipotent calculation; it does not apply a
simple-eigenvalue theorem where its hypotheses fail.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
