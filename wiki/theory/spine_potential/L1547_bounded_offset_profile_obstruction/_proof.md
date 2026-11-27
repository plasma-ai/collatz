---
name: theory/spine_potential/L1547_bounded_offset_profile_obstruction/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1547_bounded_offset_profile_obstruction/_proof

***

Fix 0<alpha<1 and M>0. No operation of the following class can cover
EVERY noncontracting positive finite input profile: at each macro anchor
it has y=alpha*x+B, |B|<=M, and its output macro has the same length and
odd count as the input macro. The output words may otherwise be chosen
arbitrarily, even with the entire finite input known.

For input11 followed by e even steps, the input deposit is5 and every
output word with the same counts has deposit at least5. Hence

    B_next >= [9B+5*(1-alpha)]/2^(e+2).                 (9)

Put b=5*(1-alpha)>0. Choose e so that delta=9M/2^(e+2)<=b/2.
After this input macro, (9) gives B>=-delta. On each subsequent110,

    B_next >= (9/8)*B+b/8.

After K such macros this forces

    B >= (9/8)^K*(b-delta)-b.

Choose K to make the last expression exceed M. To keep every INPUT
homogeneous prefix coefficient at least1, prepend J copies of110 with
(9/8)^J*9/2^(e+2)>=1. The minimum during the long even run occurs at its
end; all other macro minima increase. Every such finite literal parity
word has a positive integer realizer. This proves the stated obstruction
without assuming a hypothetical divergent orbit realizes the word.

For alpha=17/36 and M=10 one may take e=5,J=23,K=16. The124-symbol,
80-odd word (110)^23 11 00000 (110)^16 has positive source
779632606379075315767004202983751675 and endpoint
5418398089321898930865028938286982425. Every input coefficient prefix
is at least1, while the final forced offset is at least
1638275545969605595/162129586585337856>10. This decides the bounded
matching-clock extension, not whether one actual H2 source permits
an unbounded correction or a different clock.


## Controls and remaining domain obligation

The proof excludes one uniformly bounded, matching-count operation; it
does not exclude an orbit. Similar restrictions can occur for other affine
maps, so this is not a three-specific convergence mechanism. The displayed
positive ordinary integer realizes the whole finite input word. No
compactness step turns these finite words into one divergent positive
integer. A source-dependent admissible language might omit these words;
an operation with changed counts or unbounded corrections is also outside
the theorem.
