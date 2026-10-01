---
name: theory/wall/wallb/d1/L295_flat_return_ledger/_proof
title: Proof of L295 (the flat-return ledger)
desc: |
  Proof of L295 (the flat-return ledger): FR0 definitionally from
  D3's attained sup; FR1 by the two coast identities, the OL2
  ledger with 62/41 odd-factor caps, and the pigeonhole divergence
  argument; FR2 by RL1/OL0 attainment, RL-defer, the pin, and the
  run-entry cone algebra; FR3 by the run-grouping cap plus the
  integer certificates 124 < 164 and 15376 > 13448; FR-c by the
  per-pair form 62 < 82.
tags: []
sources: []
created: 2026-07-24T01:57:24Z
updated: 2026-07-24T01:57:54Z
---

# Proof of L295 (the flat-return ledger)

***

Setting as in the claim statement: q = 3; T the 2-branch map;
v(x) = v_2(x+1); D3 the certified forward sup; pd iff D3 = 3v;
coast = pd with D3 = 0; segment = window between consecutive coast
times, N steps, O odd.

## Lemma FR0 (coast = future-quiet certificate)

D3(x_s) is by definition the attained sup of the terms
3 v(x_{s+k}) - 2k over k >= 0. So D3(x_s) = 0 holds iff every term is
<= 0 — that is, iff 3 v(x_{s+k}) <= 2k for every k >= 0 — and the
k = 0 term forces v(x_s) = 0, making s a coast in the full sense (pd
with D3 = 0). Both directions are definitional; the content is the
reading: a coast is a GLOBAL certificate about the entire future,
re-issued at every coast time. QED.

## Theorem FR1 (subsidy-free segment ledger)

*(a)* R_A1 = log2 x + (5/24) D3 and D3 = 0 at a coast, so
R_A1 = log2 x exactly at both endpoints of a segment; hence
Delta R_A1 = Delta log2 x over the segment, and the checkpoint depth
change is Delta v = 0 - 0 = 0. Funding at coast anchors is raw value
growth with no depth subsidy at either end, and the depth-growth horn
of L242's dichotomy is structurally closed at coast endpoints: on
segments the dichotomy reads descend-or-density only.

*(b)* OL2's integer ledger identity (L241) over the segment gives
x_end / x_start = prod_{odd j} ((3 x_j + 1) / (2 x_j)) * 2^{-(N-O)}.
Each odd factor (3x + 1)/(2x) is monotone decreasing in x, so at
x_j >= 41 it is <= 62/41 = 124/82. Funded means the left side is
>= 1, so 2^{N-O} <= (62/41)^O, i.e. 2^N <= (124/41)^O — the displayed
integer form 41^O 2^N <= 124^O. Equivalently this is OL3(iv)'s
Delta v <= 0 leg at Delta v = 0 via the committed constant identity
L3 + log2(124/123) = log2(124/41). Taking log2: O/N >=
1/log2(124/41) = delta*_41.

*(c)* On a divergent integral orbit every value bound is exceeded
past finitely many indices: a bounded infinite integer subsequence
would repeat a value by pigeonhole, making the orbit periodic hence
bounded. So log2 x -> infinity along the coast subsequence. Its
increments are exactly the segment log-gains, and a series with
divergent partial sums has divergent positive part: infinitely many
segments have positive gain, i.e. are funded, and past the 41-tail
each obeys (b). QED.

## Theorem FR2 (pure-(III) is a bounded-alphabet walk)

Assume case (III) with storage cap D0, avoiding case (II): some M
has only finitely many pd times of depth > M. All bounds below hold
past the union of the explicit finite exception sets (the deep-pd
exceptions, the tail's last point < 41, the finitely many chains
with storage > D0).

*(a) Runs.* A 1-run of length L is entered at depth exactly L (RL1),
so D3 >= 3L at the entry, and the entry's attainment time is a pd
time of depth >= L (OL0(a)). Attainment times sit at or after their
entries, so as run entries march to infinity their attainment pd
times do too: infinitely many runs of length > M would give
infinitely many pd times of depth > M — excluded. Eventually every
run has length <= M.

*(b) pd-free gaps.* RL-defer(b): the first pd after a pd-free gap of
length g carries 3v >= 2g; its depth is eventually <= M, so
g <= floor(3M/2).

*(c) Coast exits.* CP1 pins the arrival after a coast at
v = floor(2k/3) exactly; floor(2k/3) <= M is equivalent to
2k <= 3M + 2 (exact case arithmetic), so k <= floor((3M+2)/2).

*Run-entry lemma.* The first pd p after a maximal chain is its
1-run's ENTRY. p is odd (CP2(c)). Suppose an odd point z of p's run
sits at distance i < k from the exit coast. RL1's in-run descent
gives v(z) = v(x_p) + (k - i) = floor(2k/3) + (k - i). The exit
coast's cone (FR0) caps 3 v(z) <= 2i. Writing 3 floor(2k/3) = 2k - c
with c in {0, 1, 2} by residue, the two combine to
2k - c + 3(k - i) <= 2i, i.e. 5k - c <= 5i, so i >= k - c/5 > k - 1,
forcing i >= k — contradicting i < k. So z = p: the first pd is the
run entry, and by RL1 the run's length equals its entry depth
floor(2k/3). Without this step CP1 + RL1 + CP2(c) pin the run only
in the case where the first pd is the entry — the cone computation is
what covers the general case.

*(d) Chain exits.* CP2(b): exit depth = ceil(D3(y)/2) <= ceil(D0/2)
at the odd parts covered by the storage cap.

Depths, runs, pd-gaps, and coast-exit data are all uniformly bounded
while log2 x -> infinity. QED.

## Theorem FR3 (the density corridor)

*Run cap.* Segments begin and end at coasts, which are even points,
so every 1-run is interior to the window and is preceded in-window by
at least one even step. Group each run with one preceding even step:
with M_seg the maximal run length, each group has at most M_seg odd
steps among at most M_seg + 1 steps, and leftover steps are even.
Summing, O(M_seg + 1) <= M_seg N — density cap M_seg/(M_seg + 1).

*The corridor.* FR1(b) floors a funded segment's density at
delta*_41; FR2(a) caps M_seg at M eventually on a pure-(III) tail.
So eventually every funded segment's density lies in
[1/log2(124/41), M/(M+1)], and the boundary arithmetic is
integer-certified:

- M = 1: 124 < 164 = 4 * 41 gives (124/41)^O < 2^{2O} <= 2^N whenever
  2O <= N, so 41^O 2^N > 124^O — isolated-1 words can never fund a
  segment. The corridor is EMPTY: pure-(III) with M = 1 is
  IMPOSSIBLE.
- M = 2: 124^2 = 15376 > 13448 = 8 * 41^2 — density 2/3 clears the
  floor, the corridor is NONEMPTY.
- M >= 2: nonempty by monotonicity (the cap M/(M+1) >= 2/3 while the
  floor stays < 2/3 by the M = 2 certificate).

The kill lands exactly at M = 1 and nowhere else. QED.

## Corollary FR-c

If runs were <= 1 eventually, every odd step on late windows is
isolated, so O <= ceil(N/2); with points >= 41 each (odd, even) pair
contributes a factor <= (62/41)(1/2) = 62/82 < 1, so
Delta log2 x -> -infinity — the same certificate 124 < 164 in
per-pair form 62 < 82 — contradicting divergence. So a divergent tail
with points >= 41 carries runs of length >= 2, equivalently (RL1)
germ(-1) arrivals of depth >= 2, cofinally. Elementary; recorded for
the ledger's completeness. QED.

## The wall statement

FR1-FR3 close the corridor at M = 1 only; at every M >= 2 it is
nonempty. Every committed wall of this lane — the windowed density
dichotomies, run caps, gap floors, arrival pins, storage anatomy,
per-anchor event demands — reads windowed or per-anchor data, and
bounded-alphabet high-density words satisfy every such read. The
residual object is FR0's global statement: a pure-(III) divergent
tail must re-certify the entire-future cap 3 v(x_{s+k}) <= 2k (all
k >= 0) at cofinally many anchors while its value diverges — the
NESTED QUIET CONE. A re-certification is not a windowed demand; no
committed wall reads it. Naming it is this claim's verdict; pricing
one re-certification is the next round of the chain (L296).
