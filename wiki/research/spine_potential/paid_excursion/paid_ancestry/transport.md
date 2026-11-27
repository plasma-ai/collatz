---
name: research/spine_potential/paid_excursion/paid_ancestry/transport
desc: "Native side-parent constructions, original prefix-copy cost, and precise inheritance failures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/paid_ancestry/transport

***

Let A=1 and B=110 in the original native-three coordinate. Actual side
parents arise from the identities

    F_ABA(x)=F_111100(2x+1),
    F_AABB(x)=F_111110010(2x+1).

[[theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier/_index|L9021 proves native admission and the unconditional inheritance obstruction]].
The input n_r=12*9^r-5 has at least r+1 ancestors, obtained from
12*8^r-5 by B^r, and admits ABA. The side parent 2n_r+1 is divisible
by three and has exactly one ancestor including itself. Thus no fixed
positive fraction of input ancestry is always inherited. The repeated
B^r prefix is paid, so this does not refute the conditional mixed
supplier in the [[research/spine_potential/paid_excursion/paid_ancestry/_index|sketch]].

## Longer words and actual bounded closures

The exact primitive catalogue through 14 odd steps contains 14764
words; just four intersect the backward A/B language. That observation
does not extend to all words. At odd budget 32 the complete symbolic
intersection has 1290 words, with new examples first appearing at
24 odd steps. The explicit witness in
[[theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow/_index|L9023]]
has W=AABBBBAABAAAABABA and a single primitive alternative V of length
38, with F_W(x)=F_V(128x+219). Both native paths end at 181449523271
from their specified positive inputs.

These are backward endpoint-cylinder intersections, not positive
forward avoidance theorems. At the same budget the distinct paired
language {AB,BA} has 18 compatible words and GE={BAB,ABB} has three.
No all-length classification follows from those finite counts.

Define A^(K)(z) by allowing at most K odd steps **per primitive edge**
and then closing under every such parent. It counts distinct vertices
and is a lower bound on full A(z), never an upper bound. On the same
4094-bit source used in the payment tests, the exact K=32 construction
gives:

| Time | Displayed N | A^(32) | Direct side parents along the path | Maximum old letters copied by one local gadget |
| ---: | ---: | ---: | ---: | ---: |
| 256 | 128 | 181 | 38 | 1 |
| 512 | 256 | 356 | 74 | 1 |

No local gadget in these tests copies the whole preceding prefix.
The full R_W and O_W exceed these bounded counts; including A^(32)
therefore leaves the two large displayed payment ratios unchanged.
This is a failure of the tested finite constructor at C=1, not an
all-C refutation of full ancestry or of the mixed supplier.

The inverse enumeration is complete at its stated budget. Working
backwards, record the coefficient P/Q of the current suffix. Until
the first expansion it has P<=Q. With h remaining odd steps, no
extension can expand if Q*2^h>=P*3^h; discard that branch. Otherwise
try the even inverse and the native odd inverse when its input is
2 modulo 3. Stop at the first expansion: all shorter suffixes were
contracting, so the resulting word is primitive. Every primitive
word is reached this way. The fixed budget and integer debt test
bound the search without floating logarithms. Closing these parents
terminates because every primitive parent is a smaller positive
integer. A node cap is an error, not a certificate of completeness.

## Why copying needs its own source payment

[[theory/spine_potential/paid_excursion/L9022_whole_prefix_copy_price/_index|L9022 proves the full-carry copy identity]].
For an actual live prefix U of length t from m, data (P,Q,B), and
J(x)=a x+c, a distinct whole-prefix copy must satisfy

    m'-m=(a-1)(m+B/P)+c/(P/Q),
    2^t | m'-m,       P | (a-1)B+Qc,
    2^t <= |a-1|(m+t/3)+|c|.

A fixed finite affine bank cannot supply such copies at arbitrarily
large live t on one original. When 2^t>m, M distinct new sources
ending at a common descendant z force z>=m+M2^t. The large-source
tests above precede that threshold, so they verify admissions only.
The exact control m'=m+2^t gives endpoint translation 3^o and retains
all initial cost. Native negative and five-multiplier checks show that
this copying restriction itself is not a Collatz termination argument.

Relabeling the old prefix avoids that theorem's hypothesis, but a
fixed output catalogue can still fail. For J(x)=128x+219, J(-1)=91
and the complete primitive tree at 91 has six vertices and depth four.
L9023 lifts that finite positive tree by CRT. For K>=6 and r>=K+8,
there are native gadget inputs x of depth at least r whose side parent
has A^(K)=6 and D^(K)=4. Deeper image ancestry must escape through
an edge with more than r-8 odd steps. Full image ancestry is unbounded
by this result. These inputs have paid unary repeats, preserving the
weak-payment escape for the mixed supplier.

The failed recursive explanation was that the existence of a native
side parent automatically multiplies ancestry. It fails at actual
integer leaves. A continuation must impose and use a precise
weak-payment condition, or pay a construction outside these fixed
transport rules. The existence of longer primitives alone does not
provide the quantitative count.
