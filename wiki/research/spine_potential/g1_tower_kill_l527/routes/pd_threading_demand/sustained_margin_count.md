---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/sustained_margin_count
title: The sustained-margin count and its missing discrepancy estimate
desc: |
  A family-count replacement for carry truncation. Global finiteness
  of sustained margin passages would give an explicit logarithmic
  interval-count coefficient, with an ineffective additive constant.
  Grammar entropy makes the random-residue main term decay, but the
  exact Fourier identity and its elementary second-moment bound do
  not exclude a positive integer representative.
tags: []
sources: []
created: 2026-10-21T05:24:12Z
updated: 2026-10-21T05:24:12Z
---

# The sustained-margin count and its missing discrepancy estimate

***

This attempts the family-count branch of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|threading
proof map]], after positive carry truncation has failed. Its candidate
input below is **unproved**. The conditional implication and the exact
counting calculation are author-recorded arguments by Plasma AI.
They move no whole-H1 exclusion to proved status.

## What a global finiteness supplier would imply

Fix `V>0` and `eta=5/8`. A sustained passage starts at a whole-future
pd anchor `r_0` and ends at a later pd anchor `r_N`, with all `N`
intervening pd intervals having clearance at least `V`. Its source has
value `y=2^d m-1`, with `m` odd. Use the merged-window notation
`P=tau+d'`, `R=d+O` and the actual terminal bank `m'`.

The candidate input F(V) is:

> Only finitely many tuples `(d,m,w,d',m')` of such actual positive
> sustained passages satisfy `m^8 m'^5 <= 2^(3P)`.

This is a restriction on actual whole-future pd histories, not on
unlinked unit equations or arbitrary finite cylinders. It is stronger
than the target needed on one H1 orbit. No proof of F(V) is supplied.

Suppose F(V) holds, and let `C_V` be the largest window length `tau`
among those tuples, or zero if there is none. Let `b=bit_length(m)`.
The elementary clock `T(x)+1<=(3/2)(x+1)` gives
`m'<=m 3^(d+tau)/2^P`. Consequently the margin holds whenever

    tau >= 221b+135d.                                    (1)

Indeed `3^17<2^27`, so
`13 log2(m)+5 log2(3)(d+tau)<8tau<=8P` under (1).
Raising the preceding bank bound to the fifth power gives
`m^8 m'^5<2^(3P)`.
Thus every sustained passage has `tau<=C_V` or `tau<221b+135d`.
Its elapsed anchor-to-anchor time `L=d+tau` obeys

    L <= 221 log2(y+1)+221+C_V.                           (2)

The depth of each of its `N` source anchors is at least `V/5` by
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577(E)'s
record-margin cap]], and their runs are disjoint inside the passage.
Hence `NV/5<=L`, and

    N <= (1105/V) log2(y+1)+(1105+5C_V)/V.                 (3)

This supplies a logarithmic count coefficient, even though F(V) is
only a qualitative finiteness statement. It supplies no effective
value of `C_V`. Conversely a count inequality alone need not give
global finiteness of the margin tuples, so the statements are not
being identified as equivalent.

If F(V) were proved for one fixed `V`, (3) would contradict H1.
TENDING supplies a pd anchor after which **every** pd clearance is
at least that `V`; L577(F) supplies infinitely many subsequent pd
anchors. Fixing its actual value `y` then contradicts (3) as `N`
tends to infinity. A merely unbounded clearance subsequence does not
supply the antecedent of (3). The H2 pulse control therefore does
not enter this composition.

This conditional contradiction uses the held cap of L577 and the
elementary clock directly. It imports no provisional financing
estimate from L578 or L580. In particular, it is not an established
payment to add to L579(vi).

## The attempted arithmetic count

The grammar calculation on the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|sketch
page]] suggests `V=5120`. Since `10/V=1/512` and
`-(1-p)log2(1-p)<2p` for `0<p<1`, its entropy upper bound gives

    h_bar=3/5+H(1/512) < 3/5+11/512=1591/2560 < 5/8.     (4)

At merged precision `P`, a passage has at most `3P/8` source-bank
bits. For each candidate parity window and source depth, the window
identity puts that bank in one class modulo `q=2^P`. The source
depth is also bounded by `P/eta`, since positivity and the margin
give `3^R m<2^P m'<=2^(P/eta)`.

Overcount by every finite window admitting a sustained pd-interval
partition with the required record inequalities, without insisting
on an actual infinite future. Pair each window with its following
odd run. At most `3/5` of the `P` letters are free, and the number
of parts is at most `10P/V+O(1)`. Including the source-depth choices,
this gives at most

    poly_V(P) 2^(h_bar P)                                (5)

residue descriptions. Exact endpoint parity may remove further
classes; it is safe to retain them for an upper count. Let `A_P`
be the set of the resulting distinct residues and let
`I_P={1,...,B_P}`, where `B_P=floor(2^(3P/8))`.
Proving `A_P` disjoint from `I_P` at all sufficiently large `P`
would prove F(V). It is a sufficient finite-word strengthening,
not an equivalence with the whole-future statement F(V).

If these residues were uniform, the expected number in the interval
would be `|A_P|B_P/q`, bounded by
`poly_V(P)2^(-9P/2560)` using (4)-(5). There is no uniformity theorem
here. To test whether ordinary orthogonality supplies one, take the
unnormalized Fourier transforms of `1_(A_P)` and `1_(I_P)` on
`Z/qZ`. The exact identity and Cauchy-Schwarz give

    |A_P intersect I_P| = |A_P|B_P/q + error,
    |error| <= sqrt(|A_P| B_P (1-|A_P|/q)(1-B_P/q)).        (6)

The second line follows by removing the zero frequency in Parseval.
Even with (5), its upper bound can grow as
`poly_V(P)2^((h_bar+3/8)P/2)`. It does not approach zero, and in
particular does not make the exact integer count less than one.
The decaying uniform-model main term is therefore insufficient.

The missing arithmetic is a discrepancy estimate for these specific
word-conditioned residues, with the least positive representative
controlled. A cardinality bound, unconditioned equidistribution, or
the exact congruence defining the residues supplies no such estimate.
No new recurrence or ordering estimate is proved by (6).

## The attempted two-window repair

A distinct attempted supplier splits the word, hoping to obtain
cancellation from its moving multiplier. The small source-bank range
removes the independent suffix variable before this supplies an
estimate. This is an exact screen of that proposed factorization,
not a general obstruction to bilinear methods.

Use `z=x+1`. For a word `u` of length `ell`, with `o(u)` odd
letters, define its nonnegative carry `C_u` by

    2^ell z_ell = 3^o(u) z_0 + C_u.

An odd letter multiplies the current carry by three, and an even
letter at position `ell` adds `2^ell`. Thus for a following word `v`
of length `s`,

    C_(uv) = 3^o(v) C_u + 2^ell C_v.                       (7)

At the source's first-even exit, `z_0=3^d m`. For each fixed `d,u`,
prefix integrality requires

    m = r_u + 2^ell k,
    r_u = [-3^(-d-o(u)) C_u]_(2^ell),
    z_ell = c_u + 3^(d+o(u)) k,
    c_u = (3^(d+o(u)) r_u+C_u)/2^ell,                     (8)

where `[ ]_(2^ell)` denotes the least nonnegative residue. All
inversions are of odd numbers. The suffix then requires exactly

    3^o(v) (c_u+3^(d+o(u)) k)+C_v = 0 mod 2^s.           (9)

The parity-cylinder induction also shows that an integral realization
of (8) follows the prescribed prefix: divisibility of the last
numerator modulo each earlier power of two forces the corresponding
earlier step parity. The same applies to the suffix condition.

For the merged passage, append the following `d'` odd letters to
the `tau`-letter window, making a word of length `P=tau+d'`.
This adds an invertible power of three to its integrality condition.
The margin gives `1<=m<=B_P=floor(2^(3P/8))`. If
`ell=floor(3P/8)+1`, then `B_P<2^ell`; (8) forces `k=0` for any
admissible bank. There is at most one such bank for each `d,u`,
and its suffix is its deterministic continuation from `c_u`.
A balanced split, or several shorter splits, reaches the same
boundary once the accumulated prefix exceeds the source-bank bits.
Formula (7) alone supplies neither independence nor cancellation
for these surviving representatives.

Nor does adding a second whole-future record predicate produce an
independent tail constraint. Write `B_t=3a_t-2t`. If `r<s` and `s`
is pd, then

    r is pd iff B_r >= max_(r<=t<=s) B_t.                 (10)

The reverse implication follows because `B_t<=B_s<=B_r` for
`t>=s`; the forward implication is immediate. Repeatedly applying
(10) leaves the terminal whole-future flag and finite record
inequalities between the proposed times. This statement does not
identify consecutive canonical anchors or remove the interior-run
test `5a>=Q` from an actual sustained passage.

The proposed repair therefore stops at the same rare positive
representative as (6). A conditional carry estimate could still
control it, but would be additional arithmetic, not a consequence
of the split or independent conditioning. Neither (7)-(10) uses
TENDING or supplies a payment. Retry this angle only with such an
estimate or a non-averaging invariant that controls the surviving
bank; no such input is established here.

## Disposition and timing

This replacement reaches the exact counting obligation and fails to
prove it. The elementary second-moment estimate (6) is rejected as
its supplier; this is not a theorem that stronger Fourier arguments
cannot work. The bare two-window repair also supplies no cancellation
after the small-bank restriction fixes the suffix. F(V) remains an
unproved sufficient premise, and naming
it does not reduce the hardest integer-selection link to an easier
one. No concrete sharper discrepancy estimate is currently held.

Even the seed floor suggested by (2), conditional on F(V), does not
on its own pass the door's timing test: its slope in elapsed time is
`1/221`, below the worst-case clock slope `log2(3)-1`. No binding
time before `n*(K)` follows from that comparison. The conditional
H1 contradiction above instead fixes one actual source and uses
unbounded `N`; neither route is available until F(V) is proved.
The four mandatory schedules and finite positive completions are
not excluded by any proved inequality on this page.
