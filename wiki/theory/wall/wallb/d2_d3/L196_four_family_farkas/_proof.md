---
name: theory/wall/wallb/d2_d3/L196_four_family_farkas/_proof
title: Proof of L196
desc: |
  Proof of L196: the four families and their forced rows, the
  equality refutations, the Farkas closure symbolic in c over (0, 1),
  uniformity in n0, the exact U_PRIMARY scope with the D_{x+2}
  counter-instantiation, and the which-wall reading.
tags: []
sources: []
created: 2026-07-24T02:32:33Z
updated: 2026-10-07T22:43:23Z
---

# Proof of L196

***

Setting as in the claim: q = 3, T the shortcut map, R the MARF
potential over (m, U_PRIMARY), s1 the schedule k(x) = floor(c log2 x)
with rational c = p/q' in (0, 1). Suppose (R, delta > 0, n0) were a
growing-window certificate: R(T^{k(x)}(x)) - R(x) <= -delta for every
x >= n0. We derive a contradiction from four families, each producing
an exact linear constraint on (alpha, B1, B0) that the certificate
must satisfy. Throughout, Delta R denotes the scheduled-window
increment R(x_{k0}) - R(x_0) with k0 = k(x_0), and every response
below is derived symbolically in t and machine-asserted on committed
grids with members reaching 2^196-2^216; affineness in t is certified
along explicit floor-period subsequences (t running through an
arithmetic progression on which floor(c log2 x_0) advances by a fixed
integer per step), all non-{x, x+1} reads of U_PRIMARY are pinned
constant along each family, and gamma differences are 0 or a fixed
constant per family — so each family's constraint is forced by
letting t grow.

## The four forced rows

**ANCHOR: x_0 = 2^t - 1.** The parity word of the scheduled window is
1^k0 (k0 = floor(ct) < t - 1 for large t, so the window stays inside
the climb). Each step multiplies by 3/2 up to the exact remainder:
2^k0 x_{k0} = 3^k0 x_0 + cp with cp > 0, so o = k0 and
log2 x_{k0} = k0(L3 - 1) + log2 x_0 + corr, where
corr = log2(1 + cp/(3^k0 x_0)) in (0, 2cp/(3^k0 x_0)] exactly. The
x + 1 read drops from depth t to depth 0's successor structure:
D_{x+1} = -k0. All other reads pinned, gamma difference constant.
Hence Delta R = alpha k0 (L3 - 1) - k0 B1 + alpha corr + const. For
Delta R <= -delta at all scheduled t we need the coefficient of k0
nonpositive and, at the margin, strictly: B1 > alpha(L3 - 1) — with
the boundary case B1 = alpha(L3 - 1) separately refuted, since there
Delta R = alpha corr + const with corr -> 0 as members grow (cp is
bounded relative to 3^o x_0 along the family), so Delta R -> const
and cannot stay <= -delta unless the constant is negative; the
committed grids assert the bound 2cp/(3^o x_0) decreasing along the
family, and the constant is 0 for the committed profiles. Row:
B1 > alpha(L3 - 1). (1)

**JUMP_X1: x_0 = 2(2^t - 1).** One even step, then the climb: word
0 1^(k0 - 1). The x + 1 read enters at depth 0 (x_0 + 1 = 2^{t+1} - 1
is odd) and exits at the anchor's exit depth: D_{x+1} = t - k0 + 1,
which GROWS like (1 - c)t. The size term contributes
~ alpha(k0 - 1)(L3 - 1) ~ alpha c t (L3 - 1). Dividing the forced
inequality Delta R <= -delta by t and letting t grow along the
floor-period subsequence: c alpha(L3 - 1) + (1 - c) B1 <= 0. (2)

**DESC: x_0 = 2^t.** Word 0^k0, every step exact halving, cp = 0
EXACTLY: Delta R = -k0(alpha + B0) with no correction term (both
endpoint residues and all other reads pinned; D_x = -k0 since
x_0 = 2^t has depth t and x_{k0} = 2^{t-k0}). Delta R <= -delta at
growing k0 forces alpha + B0 >= 0, and equality is refuted exactly:
at alpha + B0 = 0, Delta R = 0 > -delta at every member. Row:
alpha + B0 > 0. (3)

**JUMP_X: x_0 = 2z with 3z = 2^(t+1) wt - 1.** Word 01 0^(k0 - 2):
one halving to the odd z, one odd step to (3z + 1)/2 = 2^t wt, then
k0 - 2 halvings. The x read (i.e. nu2 of the point itself) enters at
depth 1 and exits at depth t - k0 + 1: D_x = t - k0 + 1, growing like
(1 - c)t, while the single odd step contributes only O(1) to o, so
the size term is ~ -alpha c t (each halving loses one bit; the net
log2-size change along the window is ~ -(k0 - 1) + L3 - 1 ~ -ct). All
other reads pinned 0. Dividing by t and passing to the limit:
-c alpha + (1 - c) B0 <= 0. (4)

## Farkas closure, symbolic in c

All four rows hold simultaneously for the assumed certificate, and
the weights below are positive for every c in (0, 1), so the
combination is legitimate for the entire range at once.

Combine (1) and (2) with weights (1 - c) and 1: from (1),
(1 - c) B1 > (1 - c) alpha(L3 - 1); substituting into (2) cancels B1
and gives c alpha(L3 - 1) + (1 - c) alpha(L3 - 1) < 0 when the
substituted inequality is strict at the margin, and in exact form
alpha(L3 - 1) <= 0. Since L3 > 1 by the enclosure
84/53 < L3 < 485/306 (re-proved from 2^84 < 3^53 and 3^306 < 2^485
at every run), alpha <= 0.

Combine (3) and (4) with weights (1 - c) and 1: (3) gives
(1 - c) alpha + (1 - c) B0 > 0, and (4) gives
(1 - c) B0 <= c alpha; substituting cancels B0 and yields
(1 - c) alpha + c alpha > 0, i.e. alpha > 0 strict.

alpha <= 0 and alpha > 0 is a contradiction. The machine leg asserts
the closure over exact symbolic L3-pairs at c in
{1/3, 1/2, 2/3, 3/4, 9/10}; the algebra above is one line and symbolic
in c, so the finite grid is illustration, not the carrier of
uniformity.

**Uniformity in n0.** Each family is indexed by t with members above
every threshold (2^t - 1, 2(2^t - 1), 2^t, and 2z ~ 2^{t+1} wt / 3
all grow without bound), so the four rows are forced for every n0:
no tail restriction rescues the certificate.

This proves the claim: no growing-window certificate exists for s1
with any rational c in (0, 1) over (m, U_PRIMARY). QED.

## Why the scope is exactly U_PRIMARY

The derivation of rows (2) and (4) uses that every U_PRIMARY read
other than the named one is PINNED CONSTANT along the family. That is
a property of the five reads {x, x+1, x-1, x+3, 3x+1} against these
specific families. It fails for wider templates: over
U' = U_PRIMARY + {x+2}, the j = 1 jump-x1 family has
x_0 + 2 = 2^(t+1)(2w + 1), so the x + 2 read enters at depth t + 1
and D_{x+2} = -(t + 1) grows (machine-checked: -163, -167, -171,
-175 at t = 162..174). The combination of (1) and (2) then yields
only alpha(L3 - 1) <= beta_{x+2}, which a certificate can satisfy
with beta_{x+2} > 0 free — the four rows no longer close. This is
precisely the family-tuned-observable failure whose correction L167's
standing records (window-length-tuned forms u = c(x + 2^K)).
Re-basing the jump family at j = 2 restores a constant
D_{x+2} = -1 read (machine-checked at c = 1/2, t = 162..174); if
every j >= 2 does so, any finite U spoils only finitely many
j, so the unrestricted-U form is plausibly recoverable by family
re-basing — but that recovery is not proved here, and the claim
does not assert it.

## Which wall the candidate hit

The kill being escaped is L167's fixed-K no-decrease certificate.
At rate c < 1 the depth budget (L199) leaves a start of n bits with
~n(1 - c) pinnable bits beyond its scheduled window, so the jump
families above are class-realizable at schedule scale — the same
recession directions that close L167's fixed-K cone remain available,
in direction (growth-rate) form. Growing the window more slowly than
the scale does not starve the kill's geometry; it only dilutes the
constraints by the visible factors of c, and the diluted system still
closes. A candidate wanting to survive this door must either reach
the horizon c = 1 exactly (where the budget is zero — the separate
story of the horizon rows) or read something other than the start's
size.
