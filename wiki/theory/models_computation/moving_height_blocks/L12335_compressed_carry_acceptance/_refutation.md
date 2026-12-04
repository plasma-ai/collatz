---
name: theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance/_refutation
desc: |
  Exact author argument with its native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance/_refutation

***

The unsigned language for this instance is

    C_(5,3)={9*2^i+3*2^j+2^k:0<=i<j<k<5}
           ={19,23,29,31,37,38,46,49,58,76}.

It contains 58 and omits 59. The native core A_h uses exactly the four
count, power and homogeneous-height guards on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]].

## A collision with actual source count and guards

Use the shortcut map n -> (3n+1)/2 for odd n and n -> n/2 for even n.
At h=9 retain the actual first bit 1, the actual total count k=7, and
propose the terminal word 111, of length and count ell=d=3, carry C_s=19.
The missing middle has M=5,e=3. At mesh 2^-4 for C/2^5, the required
middle carries 58 and 59 have the same bucket 29.

| Original x | Candidate z after h bits | Required middle carry | Actual z | Actual suffix |
| ---: | ---: | ---: | ---: | --- |
| 737 | 3158 | 58 | 3158 | 111 |
| 895 | 3833 | 59 | 3827 | 100 |

The first carry is realized by positions 1,3,4. The second is absent
from C_(5,3). Both candidates satisfy the terminal congruence, and the
terminal interval isolates each. Their proposed first raw endpoints are
1579 and 2875, respectively. Both satisfy y>=2^9 z/3^7, so the compressed
states (C_s mod27, bucket, survival bit) are both (19,29,true).
Their actual raw first blocks have (y,t,A,H) equal to (1579,7,10,10)
and (5741,8,10,12). Both originals satisfy the unchanged native core
guards defined in [[research/moving_height_block_potential/source_carry_phase/source_norms|the source-cost construction]].
The two sources even exercise different first-word families, k=t and
k=t-1. The collision therefore does not come from giving a source a
false total count or dropping its actual core admission.

Keeping x externally and recomputing the exact required carry repairs
acceptance. That transition uses more information than the proposed
compressed state. Admitting both candidates instead is an upper cover,
whose excess requires payment. The older x=97 test gives the same
distinction: the false endpoint 124 requires carry 6, absent from
C_(3,2)={5,7,10}, whereas the actual endpoint is 125.


The shared construction checker replays every value from the two integer
originals; the interval/recognition machinery is
[[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156]].
**Verification record.** Exact author refutation, without independent review.
