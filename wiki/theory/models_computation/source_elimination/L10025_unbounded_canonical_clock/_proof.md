---
name: theory/models_computation/source_elimination/L10025_unbounded_canonical_clock/_proof
desc: "Canonical normalization is unbounded even on one fixed paid binary guard."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10025_unbounded_canonical_clock/_proof

***

The actual entrance, native clock and binary meeting guard are those of
[[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021's adjacent donor]].
All normalization letters are included here. Put

    N0=181549864782, DN=188286357654=2*3^23,
    h_j+1=(2^(N_j+36)+17*2^30-8*3^23)/3^24.

For j!=jprime, the lifting identity for powers of 4 gives

    v3(2^(N_j)-2^(N_jprime))
      =v3(4^(3^23*abs(j-jprime))-1)
      =24+v3(j-jprime).

Subtract the two displayed h expressions. Division by 3^24 proves
the isometry in the statement. Consequently j -> h_j+1 is well-defined
and injective on residues modulo 3^m, hence bijective. Let a_m be the
unique residue whose image is zero. The Chinese remainder theorem
combines j=a_m modulo 3^m with j=68 modulo 2^27. A nonnegative
representative is an ordinary positive original with r>=m.

For each fixed j the positive integer h_j+1 has finite valuation. The
construction does not produce a fixed original of infinite valuation
or choose new bits for a previously fixed original.

The canonical head reaches h in r O letters. Its entrance from h to
3^(A-1)-10 has A+23 O letters; the terminal word on the binary guard
has 17 O letters. Thus the donor's total is A+40+r. The source's
terminal word has 16 O letters, so the full excess is 24+r. The
clocks are N+67+r and N+67, as stated.

The exact replay includes j=68 with r=0, j=268435524 with r=3 and
j=5004844859460 with r=10, all meeting at terminal clock 31. The
last example has canonical excess 34, refuting a purported uniform
cap of 24 for this entrance. Ten binary/ternary lifts are also replayed.

This does not rule out a different donor of lower excess for those
same originals. The CRT argument concerns distinct finite positive
integers, not an infinite survivor. Both the price and the extra O
normalization use the 3x+1 map; no global payment conclusion for either
control map is used or obtained.
