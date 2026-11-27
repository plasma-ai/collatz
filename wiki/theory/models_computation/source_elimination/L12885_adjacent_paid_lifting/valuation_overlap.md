---
name: theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/valuation_overlap
title: "Native valuation clauses and the uniform overlap budget"
desc: "Exact local decreasing guards and a necessary even-count inequality for uniform affine merger after an odd burst."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Native valuation clauses and the uniform overlap budget

***

These are author-derived auxiliary calculations for
[[theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/_index|the adjacent paid lifting interface]].
Here X0=9z+2 is the local source value, not a replacement for an earlier
original or stored macro entry. A local inequality must be checked against
that earlier price when the entrance expanded it. The full smaller-original
bank already pays X0 itself using q=6z+1 and O(q)=X0.

## Synchronized valuation exit
If z is even, source E gives local decrease. If z is odd, put

    h=v2(3z+1), w=(3z+1)/2^h,
    z=(2^h*w-1)/3, X0=3*2^h*w-1.

Here h>=1, w is a positive odd integer, and the integrality condition is
`w=2^(-h) modulo 3`. Exact native blocks give

    source O^h:         X0 -> A=3^(h+1)*w-1,
    head O E^(h-1):     z  -> w.

This is an unbounded clause, selected by an actual valuation rather than
a word lookup horizon. Let `s=v2(A)`. The following E^s is native, and
the resulting odd source A/2^s is below X0 exactly when

    3w*(2^(h+s)-3^h) > 2^s-1.                 (1)

Indeed the left side minus the right side is exactly `2^s*X0-A`.
Integrality does not replace this inequality.

One simple infinite family of admitted clauses is

    w=3^(-(h+1)) modulo 2^h,
    w=2^(-h) modulo 3,
    source O^h E^h.

These guards give h actual O letters and at least h following E letters.
The source endpoint is `(3^(h+1)*w-1)/2^h<X0`. To check the last
inequality, `4^h-3^h>=2^h-1` follows by expanding `(3+1)^h-3^h`, so
`3w*(4^h-3^h)>2^h-1`. CRT supplies infinitely many positive ordinary
w for each h. Sample actual guards tested were `(h,w)=(1,5),(2,7),
(4,43),(6,163)`.

Useful sharper low-valuation clauses, derived from the same formula, are:

| Guard | Native source word | Endpoint |
| --- | --- | --- |
| z even | E | (9z+2)/2 |
| z=3 modulo 4 | OE | (27z+7)/4 |
| z=9 modulo 16 | OOEE | (81z+23)/16 |
| z=1 modulo 32 | OOEOE | (243z+77)/32 |

Every displayed endpoint is strictly less than 9z+2. For the last two
clauses h=2. The first divides the exit by at least 4. The second has
`w=1 modulo 8`, so its next odd run has exactly one O and at least one
following E. The complementary h=2 class `z=17 modulo 32` is not
covered by these clauses.

## First failure and a second-packet repair

Finite exit of the odd run, or reduction of the paid endpoint z to w,
does not prove that the source pays its stored price. The ordinary family

    h positive even, h>=2, w=1,
    z=(2^h-1)/3, X0=3*2^h-1

has a paid certificate `O E^(h-1)` directly to 1. Its first complete
source packet is

    O^h E: X0 -> A=(3^(h+1)-1)/2 > X0.

The next odd run has exactly one O, because
`v2(A+1)=v2(3^(h+1)+1)-1=1`. The next complete source packet therefore
gives

    A -> B=(3^(h+2)-1)/2^(2+v2(h+2)).

For h=2 this repair succeeds: 11 ->13 ->5 (the second packet passes through
20 and10). For every even h>=4 it
still leaves B>X0. At h=4 the comparison is 91>47. For h>=6,
`2^v2(h+2)<=h+2` and `(3/2)^h>(4/3)*(h+2)` give the result; the latter
holds at h=6 and its left-to-right ratio increases thereafter.

Thus a lexicographic rule putting paid-head size or paid remaining time
first reaches its terminal case while this restricted forward policy has
not closed the source.
The paid certificate is useful data, but cannot itself supply the missing
source decrease. This failure is scoped to the stated packets, not eventual
absence of a later source descent.

## Distinct repair: inverse overlap and its required even work

After the valuation exit the pair is `(3^e*w-1,w)`, e=h+1. Suppose a
uniform affine merger on an infinite w guard is sought using source word
F and head word G. Let F have a odd letters, E even letters and constant
C, so its map is `(3^a*x+C)/2^(a+E)`. Let G have b odd letters, length
M and constant D.

Coefficient comparison forces

    M=a+E, b=a+e, D=C-3^a.                    (2)

In particular, just adding source E letters while advancing the head can
never merge these affine families: then a=0 and D=-1, impossible for a
3x+1 word. There must be more source odd work, and enough source even
work to make its constant catch up to the head's.

For arbitrary words with a odd and E even letters,

    C <= 2^E*(3^a-2^a),

because placing all E before all O maximizes the positive carry. For any
word with b odd letters,

    D >= 3^b-2^b,

because placing its O letters first minimizes the carry. From (2), a>=1
and

    2^E*(3^a-2^a) >= 3^a+3^(a+e)-2^(a+e).

Set q=(2/3)^a, with 0<q<1. Dividing by 3^a gives

    2^E >= (1+3^e-2^e*q)/(1-q) > 3^e+1.     (3)

This is an all-word lower bound, with no finite clock cutoff. Any such
uniform inverse-overlap clause needs strictly more than log2(3^e+1)
source E letters after the initial h-O burst. The first one or two
halving packets cannot generally furnish that budget.

The inverse-overlap mechanism itself has a concrete positive first test:
for e=1 and `w=3 modulo 16`, source EEEO and head OOEE meet at
`(9w+5)/16`. Its source E count is 3 and satisfies (3). For the present
e>=2 complement, (2) and (3) do not supply a native word constructor.
The unresolved obligation is producing the necessary even letters and
matching carry from the actual source, rather than prescribing them.

This lower bound concerns uniform affine merger clauses on an infinite
parameter guard. It does not exclude isolated numerical mergers, different
paid donors, or a source-only decrease before merger. It is not a barrier
against all two-clock policies.

## Exact remaining obligation

The valuation formula supplies a checkable guard; it does not force the
guard to hold. The overlap bound is necessary for a uniform affine
identity, not for an isolated numerical merger or a different originally
paid donor. Producing the needed even work from the actual source and
paying the inherited price remain open. The portable evidence checks the
stated native examples and the full finite first-test panels.
