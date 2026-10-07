---
name: theory/wall/wallb/d1/L294_coast_pin/_proof
title: Proof of L294 (the coast pin)
desc: |
  Proof of L294 (the coast pin): CP0 by RL-defer(b) below and the
  iterated W2 recursion above; CP1 by the width-3 window containing
  exactly one multiple of 3, per residue of k mod 3; CP2 by
  splitting D3's defining sup at the halving prefix; CP3 by
  chaining CP2(c), CP1, and floor monotonicity, with the mirror by
  two-case (parity) evaluation; CP4 by finiteness of chains plus the
  limsup dichotomy on odd-part storage.
tags: []
sources: []
created: 2026-07-24T01:51:18Z
updated: 2026-10-07T20:13:46Z
---

# Proof of L294 (the coast pin)

***

Setting as in the claim statement: q = 3; T the 2-branch map;
v(x) = v_2(x+1); D3 the certified forward sup with the W2 recursion
D3(x) = max(3 v(x), D3(Tx) - 2); pd iff D3 = 3v; coast = pd with
D3 = 0. RL-defer(b) (L265; unconditional, any orbit): the first pd
time after a pd-free stretch of length g carries 3v >= 2g.

## Lemma CP0 (pd cone)

Fix any orbit, any time s, any k >= 1, and let p = s + k be the first
pd time after s.

*Floor.* The k - 1 points strictly between s and p are pd-free, so
RL-defer(b) at g = k - 1 gives 3 v(x_p) >= 2(k - 1).

*Cap.* The W2 recursion gives D3(x_{t+1}) <= D3(x_t) + 2 pointwise;
iterating, D3(x_{s+k}) <= D3(x_s) + 2k. Since 3v <= D3 always (the
k = 0 term of the defining sup), 3 v(x_p) <= D3(x_s) + 2k. QED.

The window [2(k-1), D3(x_s) + 2k] has width D3(x_s) + 2. A window of
width < 3 contains at most one multiple of 3; width < 3 happens
exactly at D3(x_s) = 0. The coast is the rigidity locus.

## Theorem CP1 (the pin)

Let s be a coast time and p = s + k the first pd time after s. CP0 at
D3(x_s) = 0 places 3 v(x_p) in {2k - 2, 2k - 1, 2k}. Among any three
consecutive integers exactly one is divisible by 3, and since v(x_p)
is an integer, 3 v(x_p) must be that one; solving each residue case
of k mod 3 gives 3 v(x_p) = 2k at k == 0, 2k - 2 at k == 1, 2k - 1 at
k == 2 — in all three cases v(x_p) = floor(2k/3). QED.

At k = 1 this reads v(x_p) = 0: the arrival is an even pd point,
itself a coast. This is the zero-gap degeneracy of L293's Lemma AS0
re-derived in the forward direction, and it is why coasts chain.

## Lemma CP2 (chain anatomy)

*The identity.* For odd y and i >= 0, split D3(2^i y)'s defining sup
at the halving prefix. For t < i the orbit point is 2^{i-t} y — even,
v = 0 — so the term is 3*0 - 2t <= 0. For t >= i the point is T^{t-i}
applied to y, so the terms are exactly the terms of D3(y) shifted by
-2i. Hence D3(2^i y) = max(0, D3(y) - 2i), an equality.

For odd y, D3(y) >= 3 v(y) >= 3, so i0(y) = ceil(D3(y)/2) >= 2, and
the identity gives: 2^i y is pd with D3 = 0 (coast) iff i >= i0,
while for 1 <= i < i0 it has D3 = D3(y) - 2i > 0 = 3v — even, fd,
not pd.

*(a) Chains are run prefixes.* On a maximal halving run
2^m y -> ... -> y the coast points are exactly {2^i y : i0 <= i <= m}
by the criterion above — present iff m >= i0, and adjacent, hence one
chain. Maximality at the bottom: 2^{i0 - 1} y is fd, not coast.
Maximality at the top: the run entry's predecessor is either odd or
the orbit start, and odd points are never coast (D3 >= 3).

*(b) Exit depth.* The chain's last member is 2^{i0} y, so the exit
depth is v_2 = i0(y) = ceil(D3(y)/2) exactly — a function of the odd
part alone. The entry depth m does not appear: entering deeper (a
zone 2^j y, j large) lengthens the chain and changes nothing at the
exit. In particular D3(2^j y) = 0 for every j >= i0 — the
zero-storage engineered zones are an instance of the identity, not a
separate phenomenon.

*(c) Exit parity.* The i0 - 1 points after the exit coast are
2^{i0 - 1} y, ..., 2y — even and non-pd by the criterion. So the
first pd after a maximal chain sits at distance k >= i0 >= 2 and by
CP1 carries v = floor(2k/3) >= floor(4/3) = 1: it is odd. No coast
chain is followed first by another coast; chains are separated by odd
arrivals. QED.

## Theorem CP3 (second-currency conversion)

Let c be the last coast of a maximal chain, y its odd part,
m = v_2(x_c) = i0(y) the exit depth, p the first pd after c at
distance k. By CP2(c), k >= m. By CP1, v(x_p) = floor(2k/3), and by
floor monotonicity floor(2k/3) >= floor(2m/3). Finally 2m =
2 ceil(D3(y)/2) >= D3(y) gives floor(2m/3) >= floor(D3(y)/3). The
chain's convertible second-currency depth returns as a first-currency
arrival at rate 2/3 of the exit depth, hence at least 1/3 of the odd
part's stored charge.

*Mirror identity.* Suppose y is itself pd, D3(y) = 3 v(y). The fd
stretch below the exit coast ends at y, which is pd, so p = y and
k = m = ceil(3 v(y)/2). The pin returns
v(x_p) = floor(2 ceil(3a/2)/3) with a = v(y); splitting by the
parity of a (a even: ceil(3a/2) = 3a/2; a odd: ceil(3a/2) =
(3a + 1)/2, so 2 ceil(3a/2)/3 = a + 1/3) gives floor(2 ceil(3a/2)/3)
= a exactly. The prompt-exit coast stores nothing and loses nothing:
it mirrors the arrival its own odd part had already scheduled. If y
is not pd the first pd lies strictly past y, k > m, and the
conversion is a strict one-sided floor: every point from y to
x_{p-1} is fd, where the W2 recursion reads D3(x) = D3(Tx) - 2, so
3 v(x_p) = D3(y) + 2(k - m) >= D3(y) + 2 >= 2m + 1 (as
2m <= D3(y) + 1), giving v(x_p) >= floor(2m/3) + 1 — deferral
manufactures more, at RL-defer's rate; no exactness is claimed. QED.

## Theorem CP4 (the funnel sharpened)

Assume Theorem FN's hypotheses (L293: divergent T-orbit, tail past
its last point < 41, rational alpha below the wall constant). FN
gives FN-i — case (I) — or FN-ii: cofinally many coast times.

Under FN-ii, every coast lies in a maximal chain, and every chain is
finite (it is contained in one halving run, whose length is bounded
by the entry v_2). So the chain odd parts y_1, y_2, ... march
cofinally with the orbit.

If limsup_i D3(y_i) = infinity: for every M, infinitely many chains
have D3(y_i) > 3M + 2, and CP3 manufactures past each a pd arrival of
depth >= floor(D3(y_i)/3) > M. These manufactured first-pd times are
strictly increasing across chains — a later chain's coasts are
themselves pd times, so each chain's first-pd precedes the next chain
— hence arrivals of depth > M occur at arbitrarily late times:
cofinally many, case (II). On singleton windows the manufacture score
reads MS_alpha([p, p]) = v(x_p) > M; the per-road window forms of
FN-i are not claimed for these arrivals.

Otherwise limsup_i D3(y_i) < infinity: some D0 bounds D3(y_i) for all
but finitely many chains, which is case (III). QED.

*Reading.* The squeeze does not merely constrain the coast horn — it
rigidifies it. Deep coasting is self-defeating: deep chains mirror
deep arrivals, which is exactly what the score horn reads. The
residual coast face is bounded-storage coasting; what (III) does NOT
bound is the chain entry depth m — deep zones over flat odd parts
remain legal. Pricing what a flat-return walk must pay is the next
round of the chain (L295).
