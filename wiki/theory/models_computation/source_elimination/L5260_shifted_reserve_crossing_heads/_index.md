---
name: theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads
desc: "Explicit progressions cross a shifted ternary reserve and attach a smaller canonical head while preserving the original packet guards."
tags: []
sources: []
id: L5260
statement: >-
  Use the shortcut map T, quotient pi,Q, rank rho and killed pushforward L defined in the proof. Fix integers ell>=3, d>=1, r>=1, e in {1,2,3}, and v0 in {3,6}. Set H=3r+e+1, K=2r+1, A0=2ell+d+2, G=3ell+H+1, K0=2^(3ell+1)+5*9^ell, u0=(v0-5)*4^(-(d+2)) mod9 and w0=(K0+3^(2ell+d)u0)*2^(-G) mod3^A0. There exists an odd a>=1 with 2^a(2^e3^K w0-5)=-1 mod3^(K+A0); for every such a, D=(5*2^a-1)/3^K is a positive integer prime to three. Choose any integer S>=max(2a+2ell+2r+10,K+A0+1). Every positive odd w congruent to (D+3^(S-K))*2^(-(a+e)) modulo 3^(S-K+1) gives C=(2^H w-1)/9^ell a positive odd integer, n=2^(3ell+1)C-5=3^d u positive with v3(n)=d and 4^(d+2)u+5=v0 mod9, and U=9^ell C=31 mod32 with v2(U+1)=H. Put R=n+1 and Z=2^e3^K w-5. Then N=2^a Z+1 has exact ternary valuation S and N=3^S v with v positive, odd and 1 mod3. The integer p=2^S v-1 is canonical, has the complete literal burst O^S E^a to the actual Z, and satisfies rho(pi(p))=p+1<21R/64<8R/9 and Qpi(p)=pi(Z)=Q^(ell+r+1)pi(n). With x=pi(n), y=pi(p), h=sum_(i=0..ell+r)L^i delta_x-delta_y satisfies delta_x-delta_y=(I-L)h and norm_1(h)<=ell+r+2=O(1+log R). Each progression has infinitely many positive odd members. This constructs guarded families; it does not assert that a specified original integer satisfies the additional progression.
status: proved
tier: 0
depends_on: [L5258, L5250]
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_proof|_proof]]: Elementary ternary lifting gives an exact incoming head whose rank pays the original source and whose quotient cochain has logarithmic cost.

***

The [proof](_proof.md) is author-recorded, tier 0. The constructed head
crosses the renewed affine reserve, reaches the actual packet exit, and
pays the original canonical rank. Its possibly long literal odd run
costs one quotient step.

**Dependency roles.**
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 supplies the exact shifted exit and its original-rank scale]].
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 supplies unequal-clock cochain accounting and the original-source moment bound]].
The proof preserves both clocks and compares the new head with n+1.

## Roadmap

The progression construction, literal merger and uniform rank bound are
proved. Selecting such a head for every specified original integer is
not proved: its free quotient is already fixed and cannot be replaced
by another member of a progression. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument retains that exact original-integer selection gap]].

## Evidence

The shared checks reconstruct the progression by exact residues, verify
the long burst by closed formulas, and retain the native controls. From
the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py
