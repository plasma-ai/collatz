---
name: theory/models_computation/sparse_transport/L5158_later_endpoint_shadow
title: "L5158: later-endpoint predecessor split and shadow threshold"
desc: "The complete last-odd predecessor split at a denominator-four endpoint gives an integer-shadow barrier up to r odd letters, with an explicit fractional boundary."
tags: []
sources: []
id: L5158
statement: "For x=(r,v) in D let H=2^r v-1, R=(3^r v-1)/2 and Z=(3^(r+1)v-1)/4. The positive odd sources of a last odd step followed by b even steps ending at Z are exactly p_b=(2^(b+1)Z-1)/3 with b>=0 even. For even b>=4 put c_b=(2^(b-1)+1)/3, so p_b=2^(b-1)3^r v-c_b. If a literal shortcut word of length a with q<=r odd letters sends a positive integer y to p_b, then z=2^(a+b-1)3^(r-q)v-y is a positive integer whose 3x-1 shortcut path follows the same letters to c_b. With d=a-q, (4/3)^q<=2^d c_b, z<=2^d c_b and y>H. Thus any smaller ancestor through this branch requires q>r; its suffix with exactly r odd letters necessarily satisfies (4/3)^r<=2^(number of even suffix letters)c_b. The branches b=0,2 are excepted. At r=3,v=1,b=6 the word 11101000 sends y=2695 to p_b=853 with q=r+1 and the corresponding complement is 107/3, so integer-shadow continuation beyond q=r is not asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T19:39:22Z
---

# L5158: later-endpoint predecessor split and shadow threshold

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5158_later_endpoint_shadow/_proof|_proof]]: Complete inverse padding classes and complementary positive 3x-1 paths, with the precise odd-count cutoff.

***

Here D consists of pairs r>=2, gcd(v,6)=1 and 3^r v=3 mod 4;
the shortcut map is T(n)=(3n+1)/2 for odd n and n/2 for even n.
The [proof](_proof.md) is author-recorded, tier 0, and self-contained.

The theorem supplies exact pruning before a head exceeds r odd letters.
It does not exclude heads paying a growing even-letter budget, and it
does not discard the two exceptional predecessor branches.

## Roadmap

The split, integer bounds and fractional boundary are proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|guarded inverse construction]]
represents the fractional crossing exactly at any fixed finite odd budget.
Global production and a residual-energy estimate remain open; no bound on
the needed odd excess or later endpoint is supplied.

## Verification

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The finite test replays 3948 integer shadows and the explicit fractional
boundary, with all predecessor padding choices in its stated finite range.
