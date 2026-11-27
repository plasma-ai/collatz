---
name: theory/models_computation/L5832_binary_dense_packet_captures
desc: "Two literal reserve-crossing capture families meet every compatible binary exponent cylinder, including arbitrarily long prescribed post-packet prefixes."
tags: []
sources: []
id: L5832
statement: |
  Let S(n)=(3n+1)/2 for odd n, 3n/4 for n=0 mod4, and (n-2)/4
  for n=2 mod4. Write its forward branches o,u,p and its guarded
  inverse branches P(y)=4y+2, U(y)=4y/3 for 3|y, and
  V(y)=(2y-1)/3 for y=2 mod3; words act left to right.
  If r=13 mod162 and r>=13, n=12*8^r-3 has the guarded inverse
  certificate PVPV^6 from n to m=(2048n-843)/2187, with 0<=m<n.
  If r=33404 mod39366 and r>=33404, n=60*8^r-3 has the guarded
  certificate consisting of forward (ou)^3 and inverse
  PVPPPVVVVUUV^11, ending at m=(524288n+162831)/531441 with 0<=m<n.
  For every h>=1, each odd residue modulo 2^h contains arbitrarily
  large exponents in the first progression and each even residue
  contains arbitrarily large exponents in the second. Consequently
  each finite post-packet binary cylinder compatible with an odd
  exponent for q=12, or an even exponent for q=60, contains
  arbitrarily large captured members of n=q*8^r-3. This does not
  assert capture of every exponent or every original integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:57:28Z
updated: 2026-10-27T16:00:53Z
---

# theory/models_computation/L5832_binary_dense_packet_captures

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5832_binary_dense_packet_captures/_proof|_proof]]: Literal affine captures, exact ternary guards, and CRT intersections with every compatible binary exponent cylinder.

[[theory/models_computation/L5832_binary_dense_packet_captures/evidence/_index|evidence/]]: Exact affine and guard checks, positive-integer path replays, compatible binary cylinders, and native controls for the two capture progressions.

***

The [[theory/models_computation/L5832_binary_dense_packet_captures/_proof|proof]] composes the literal affine maps and preserves every
integer guard. Its density assertion is only in the binary topology:
each exponent has its own ternary residue, and the displayed families
leave a complement.

The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture argument]]
must therefore keep actual reserve crossings when it studies a set of
post-packet itineraries without useful uniform shadow heads. Arbitrarily
long prefixes in that set can coexist with these short captures.
This is distinct from the saturation failures in
[[theory/models_computation/L5828_reserve_crossing_packets/_index|the earlier crossing families]]:
the first certificate here is already an inverse path from the original.

## Standing and verification

Author-recorded proof, tier 0. No independent verification or universal
termination conclusion is claimed. From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5832_binary_dense_packet_captures/evidence/main.py
```

The evidence replays actual integers, reconstructs the affine identities,
checks the modular periods and binary-cylinder intersections, and keeps
the four native control basins distinct.

## Roadmap

The stated two-family and cylinder-intersection assertions are proved.
Coverage of the complementary original exponents remains part of the
open recursive capture argument.
