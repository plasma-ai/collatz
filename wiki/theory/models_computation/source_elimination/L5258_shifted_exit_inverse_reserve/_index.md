---
name: theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve
desc: "A shifted packet exit has no smaller actual-root ancestor before its renewed ternary reserve is crossed."
tags: []
sources: []
id: L5258
statement: >-
  Use the shortcut map T and the odd-integer quotient pi, Q and canonical rank rho defined in the proof. Let ell>=3 and let n be a positive multiple of three with n+5=2^(3ell+1)C, C a positive odd integer, and U=9^ell C=31 mod32. Put H=v2(U+1), w=(U+1)/2^H, r=floor((H-2)/3), e=H-1-3r, K=2r+1, c=(8/9)^ell and R=n+1. Then r>=1, e is in {1,2,3}, w is a positive odd integer prime to three, and the literal word (OOE)^ell OE(OOE)^r reaches Z=2^e3^K w-5, with R=4c*2^(3r+e)w-2c-4, Q^(ell+r+1)pi(n)=pi(Z), rho(pi(n))=R and rho(pi(Z))=Z+1. For every positive integer m and every literal T path from m to this actual Z containing k<=K odd steps, with no restriction on its total length, m>=3*2^(3r+e)w-4(8/9)^r-2^(r+1)>R. The conclusion concerns the actual integer Z; its pi fiber has one member when e=1, but other members are not covered when e=2 or 3.
status: proved
tier: 0
depends_on: [L5252, L5253]
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_proof|_proof]]: The negative control potential and an exact carry sum bound every inverse clock through a shifted ternary reserve.

***

The [proof](_proof.md) is author-recorded, tier 0. The inverse-clock bound
uses the affine power of three retained at the exit, even though both Z
and Z+1 are prime to three. It is uniform in the total number of inverse
letters and stops at the stated odd-letter budget.

**Dependency roles.**
[[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 supplies the literal packet calculation]],
used here under explicit guards on the original positive integer.
The corrected potential on the negative control cycle in
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253 bounds every integral inverse clock]]
through the renewed affine reserve.

## Roadmap

The stated actual-root bound is proved. It does not exclude an additional
odd inverse after the reserve, or replace an actual-root argument by a
bound over every member of a larger quotient fiber. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument records the remaining selection problem for each original integer]].

## Evidence

The shared arithmetic checks distinguish finite examples from this uniform
proof and retain the native control cycles. From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py
