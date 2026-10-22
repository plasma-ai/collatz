---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/predecessor_rearrangement
title: Endpoint-preserving rearrangements and the ternary obstruction
desc: |
  A descent attempt replaces a finite history by a smaller positive
  predecessor of the same endpoint. Disjoint adjacent swaps cannot
  preserve an integer endpoint; distinct gap-one words with the same
  odd and even counts have different carries modulo 3^O. Allowing
  mixed gaps or different counts leaves an arithmetic selection gap.
tags: []
sources: []
created: 2026-10-21T10:28:31Z
updated: 2026-10-21T10:28:31Z
---

# Endpoint-preserving rearrangements and the ternary obstruction

***

This is a failed construction for the integer-selection link of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|pd-threading
proof map]]. Its intended new operation is to alter separated portions
of a history, preserving its integer endpoint but lowering its original
positive seed. The operation would use the whole history rather than
assign a price to one hop. The two proposed classes of rearrangements
below fail an exact arithmetic test. The arguments are author-recorded
by Plasma AI; neither G_H nor G_L is closed.

## The intended descent and its exact test

H1 is invariant under deleting or adjoining a finite realized prefix:
at times after that prefix the future orbit, depths and pd predicates
are identical, up to the shift of the time origin. In particular, if
the positive H1 seeds formed a nonempty set, it would have a least
element `n`. This element would be odd, since an even element has the
smaller H1 successor `n/2`. Every positive predecessor of every iterate
of `n` would again be H1, and so would be at least `n`.

A possible contradiction would therefore construct, from a sufficiently
long sustained pd history of this least seed, a positive predecessor
`n'<n` of one of its endpoints. The hypothesis would have to use one
fixed clearance floor at every late pd interval, supplied by TENDING
and the recurrence in
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577(E/F)]].
Tail invariance alone also holds for unbounded clearance and supplies
no such construction.

Use `y=x+1`, `N=n+1`, and a word `w` of length `t`, with `O` odd
letters and `E=t-O` even letters. Its nonnegative integer carry is
defined by

    2^t y_t = 3^O N + C(w).

An odd letter multiplies the current carry by three; an even letter
at position `j` adds `2^j`. For a second word `v` with the same counts,
preserving the endpoint requires exactly

    N' = N - D,    D = (C(v)-C(w))/3^O.                    (1)

An integer `D` with `1<=D<=n-1` would give the required smaller
positive seed. These are actual integer conditions, not bounds on
cylinder coordinates. If the affine equation has integral initial and
terminal values, its final numerator modulo two forces the first
letter's parity. Dividing by two and repeating proves every prescribed
parity. Thus an integral positive `N'` with `N'>=2` in (1) really follows
`v` to that endpoint.

The first proposed construction chooses many separated adjacent swaps.
The second moves entire even-step positions inside the gap-one language.
Neither produces the integer `D` in (1).

## Disjoint swaps cannot preserve the endpoint

Suppose a pair at positions `j,j+1` is changed from `10` to `01`.
Let `o` count odd letters before the pair and `r` those after it.
The maps on `y` for the pair are `(3y+2)/4` and `(3y+3)/4`.
Their carry difference is `2^j 3^r`, so the change in `C/3^O` is

    2^j / 3^(o+1).                                       (2)

The opposite swap negates (2). For any nonempty set of disjoint such
pairs the changes add exactly: length and odd count of every pair are
preserved, including the multiplier of each later pair. The values
`o+1` are strictly increasing in position, because each pair contains
one odd letter. Consequently the last changed pair gives the unique
term of least 3-adic valuation in the sum. The sum has negative
3-adic valuation, and hence is not an integer.

This forbids this whole collection of separated swaps, on arbitrary
words and at arbitrary separation. It is not a bound on all signed
carry combinations. Overlapping moves or changes with more complicated
coefficients need a different calculation.

## Gap-one histories are separated modulo the full odd power

Number the even letters `k=0,...,E-1`, and let `o_k` be the number
of earlier odd letters. Directly from the carry formula,

    C(w)/3^O = sum_(k=0)^(E-1) 2^k (2/3)^(o_k).           (3)

A word with no consecutive even letters has strictly increasing
`o_k`. Such words are called gap-one words here; an initial or terminal
even letter is allowed.

**Ternary separation.** If `w` and `v` are distinct gap-one words
of the same length and odd count, then

    C(w) != C(v) mod 3^O.                                 (4)

*Proof.* Their lists of even positions have the same length `E`.
Choose the largest index `k` where the lists of odd counts differ,
and put `h=max(o_k,o'_k)`. Terms with larger index cancel in (3).
All terms with smaller index have odd exponent strictly below `h`,
as does the other term at index `k`. The single term at exponent
`h` has coefficient `2^k`, so the difference in (3) has exactly
3-adic valuation `-h<0`. It cannot be an integer. This is (4).
The lists determine the word once `O` is fixed, including its final
odd run, so a distinct pair always has such an index. ∎

There are `binomial(O+1,E)` gap-one words with these counts, obtained
by choosing which gaps between or around the odd letters contain one
even letter. All their carries occupy different residue classes in
(4). Thus a specified integer endpoint has at most one gap-one
prehistory with these counts, even when its initial integer is free.
This defeats the proposed family of endpoint-preserving rearrangements
before a size or clearance estimate can be applied.

## What changes when the competitor is allowed to leave gap one

Mixed gaps can give a collision. The words `0101` and `1100` have
`O=E=2`, with carries `21` and `12`. The positive seeds `2` and `3`
respectively follow these words to the common endpoint `2`.
Their difference is the integer `(21-12)/9=1`. This is a nonvacuity
control for (1); its smaller seed follows the gap-one word. It gives
no descent from that word.

The reverse dynamics explain why a mixed-gap competitor is unavoidable
for a different path from a common endpoint. An odd predecessor of
`x` exists exactly when `x=2 mod 3`, and equals `(2x-1)/3`.
Choosing the even predecessor `2x` instead then gives a value congruent
to one modulo three. Its next predecessor is forced to be even.
Thus a first departure from the backward odd choice creates two
consecutive even steps whenever there are at least two steps left.
For a gap-one history starting at an odd seed, every backward even
choice was forced: an optional even choice would create this forbidden
pair, or would finish at an even seed.

A replacement may allow the competitor to have mixed gaps; H1 is a
tail property, so a finite mixed prefix is allowed. It must still
produce a residue collision with the correct positive sign and size
in (1). The finite screen of all words of lengths at most `16` finds
no larger-carry competitor in a cell containing a gap-one word.
This is only a finite observation. Neither maximality at arbitrary
length nor an impossibility theorem for mixed competitors is asserted.

Changing the total odd count also escapes the precise hypothesis of
(4), but changes the required equation to

    3^O' N' = 3^O N + C(w)-C(v).                           (5)

It needs divisibility by the full `3^O'` and `2<=N'<N`. The backward
branch calculation supplies no rate of recovery of the odd steps
lost at the first departure, and TENDING supplies no distribution of
the terminal ternary digits. No construction satisfying (5) is held.

## Post-mortem and contribution boundary

The proposed nonlocal gain was a smaller integer seed of the same H1
tail. Disjoint swaps fail by (2); rearranging within gap one at fixed
counts fails by (4). Retain these exact tests, and reject those two
suppliers. A mixed-gap or different-count replacement has not been
refuted, but its integral smaller predecessor remains unconstructed.
The finite screen does not justify enlarging a count as a substitute
for that construction.

The earlier
[[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_tower/_index|forest
counting proposal]] already identifies the missing upper count for
realized histories. Backward invariance by itself supplies no uniform
entry time into a fixed clearance floor. Passing to guarded backward
histories invokes the separate
[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted
growth problem]], whose missing arithmetic is not assumed here.

None of (1)-(5) uses TENDING. They give no recurrence of low banks,
no payment in the stretch/exit currencies, and no inequality to
compose with L578 or L579(vi). The four mandatory schedules retain
their earlier roles: backward separation fails H1; forward separation
retains shallow non-pd anchors; the escape word remains unexcluded;
finite near-critical staircases remain legal positive prefixes. The
ternary tests apply to their stated finite words without changing
those roles. No unbounded seed floor or binding time before `n*(K)`
is proved. This failure decides the attempted rearrangements, not
the commissioned demand link or every possible use of inverse trees.

[Leg 18 of the route evidence](evidence/main.py) checks the carry
identities, disjoint swaps, separation and its exact word counts, and
the mixed-gap collision. Its finite screen is explicitly separate
from the proofs above.
