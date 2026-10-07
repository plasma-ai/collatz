---
name: theory/wall/wallb/d1/L293_manufacture_funnel/_proof
desc: |
  Proof of L293 (the manufacture funnel): Lemma AS by summing
  RL-defer over the inter-pd gap partition plus an injection at the
  odd anchor; AS0 by parity arithmetic; R2F by AS(iv) on the
  segment plus the arithmetic dichotomy of the correction term,
  with the naive-join refutation by the M2 identity's sign; AS-c by
  substitution; R1F by the RL1 entry-depth identity; R1F-d by a
  two-line counting argument; FN by assembling the trichotomy's
  three roads through the translations.
tags: []
sources: []
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T20:09:34Z
---

# theory/wall/wallb/d1/L293_manufacture_funnel/_proof

[[theory/wall/wallb/d1/L293_manufacture_funnel/_index|..]]

***

Setting as on the claim page: q = 3, T the 2-branch map,
v(x) = v_2(x+1), D3 the certified forward sup, pd iff D3 = 3v,
Phi(x) = x^24 2^{5 D3(x)}. Consumed inputs: RL-defer(b) — for a
pd-free stretch of length g followed by its first pd time p,
3 v(x_p) >= 2g — and RL1 — an interior maximal 1-run of the parity
word of full length rho is entered at germ depth exactly rho — both
L265's terrain, unconditional on any orbit; OL0/OL1 (L241); the dip
ledger and DL2 event machinery (L291, L266); the trichotomy TR/TR-c
(L292); the M2 identity 24 R_A1 = log2 Phi (L304's terrain,
re-derived below where consumed).

## Lemma AS (arrival-mass storage)

Fix pd times a < b, and let a = p_0 < p_1 < ... < p_r = b be the pd
times in [a, b], so r counts pd times in (a, b] and n = b - a.

**(i) Defer sum.** The stretch strictly between p_i and p_{i+1} is
pd-free of length g_i = p_{i+1} - p_i - 1, and p_{i+1} is the first
pd time after it, so RL-defer(b) gives 3 v(x_{p_{i+1}}) >= 2 g_i.
Summing over i = 0, ..., r-1: 3 SigV >= 2 Sig g_i = 2(n - r), since
the r gaps partition the n steps of (a, b] minus the r pd times.

**(ii) Count floor.** An odd point x has x + 1 even, so v(x) >= 1;
summing over the r_odd odd pd times in (a, b] gives SigV >= r_odd.

**(iii) Density floor.** Add (i) to twice (ii):
5 SigV >= 2(n - r) + 2 r_odd = 2n - 2 r_even. The floor is realized
tight in vivo (min slack 0 on the battery).

**(iv) Mass storage.** Assume a odd. Map each odd pd time p in
(a, b] to the odd step p of [a, b) if p < b, and to the odd step a
if p = b. The map is injective — a is not in (a, b], so the
exceptional image collides with nothing — and lands in the odd steps
of [a, b), so r_odd <= O. Then
n - r = (n - O) + (O - r_odd) - r_even >= (n - O) - r_even, and
multiplying (i) by 12 chains into
36 SigV >= 24(n - r) >= 24(n - O) - 24 r_even = mu_int - 24 r_even
>= mu - 24 r_even, the last step because mu_int - mu = 24 O (L3 - 1)
>= 0 by L3 > 1 (integer certificate: 3 > 2). For an even anchor the
same map needs the image step a excluded (a is even), which costs
exactly one unit: r_odd <= O + 1 and the chain holds with an
additional -24. QED.

## Lemma AS0 (even-pd degeneracy)

Let x be even and pd. Then D3(x) = 3 v(x) = 3 v_2(x+1) = 0 since
x + 1 is odd. RL-defer(b) applied to the gap g preceding x (as first
pd after a pd-free stretch) reads 3 * 0 >= 2g, forcing g = 0. A
window consisting of an adjacent even-pd chain has n = r and
SigV = 0, so the r_even terms of AS cannot be dropped from the
general statement; the degeneracy is realized on the battery (148
even pd times, all on convergent coast-down zones, every one with
v = 0, D3 = 0, zero preceding gap). QED.

## Theorem R2F (mass road: arrival storage or coast)

A dip segment's endpoints are pd (the anchor by definition; the
argmin by the M3 strengthening, L304's terrain, re-derived on the
dip machinery of L291), so AS(iv) applies to (a, b*] when the anchor
is odd: 36 SigV >= mu_int - 24 r_even >= mu - 24 r_even, i.e.
SigV >= (mu - 24 r_even)/36. Now take dip segments with mu_i
unbounded and split on the corrected masses
c_i := mu_i - 24 r_even,i. If sup c_i = infinity, the escalating
subsequence forces SigV_i >= c_i / 36 unbounded: interior arrival
mass is stored, in few deep arrivals or many shallow ones — both
germ(-1) manufacture. If sup c_i = C < infinity, then
24 r_even,i >= mu_i - C -> infinity, and by AS0 every even pd time
is a D3 = 0 coast point: the segments carry unboundedly many coast
points. The split is necessary: mu -> infinity alone does not force
storage, because the coast-zone family 2^j y (D3(y) small) realizes
r_even ~ j with zero storage — kept armed in the evidence at
j = 8, 16, 32.

**Refutation of the naive cascade join.** A dip segment has
Phi(x_{b*}) < Phi(x_a) by construction, and 24 R_A1 = log2 Phi
identically (both sides are 24 log2 x + 5 D3), so Delta R_A1 < 0
across every dip segment: dip segments are DESCENT windows in the
dichotomy of L242, never ledger-funded windows. Hence "the mass road
implies the depth-growth-horn hypothesis" is false by the objects
themselves; the storage inequality above is the exact join, and any
cascade connection is interpretive. QED.

## Corollary AS-c (capped-depth arrival frequency)

If every pd time in (a, b] has v <= C, then SigV <= C r; substitute
into AS(i): 3 C r >= 3 SigV >= 2(n - r), so r(3C + 2) >= 2n. No
parity hypothesis. QED.

## Lemma R1F (frequency-road events are arrival statements)

Type-1 events (a pd time of depth > S) are one germ(-1) arrival of
depth > S by definition. For type-2 (a factor of alpha-excess > S on
length ell): ones-in-factor is the sum, over maximal 1-runs meeting
the factor, of their in-factor overlaps. By RL1 each such run of
full length rho is entered at germ depth exactly rho >= overlap, so
the entry-depth sum over runs meeting the factor is >= ones-in-factor
> alpha ell + S. QED.

## Lemma R1F-d (deep-horn threshold)

Suppose every 1-run meeting a factor of length ell has in-factor
length <= S. Each maximal run inside the factor contributes <= S
ones and is terminated by a zero of the factor or the factor's end,
so ones <= S (zeros + 1) = S (ell - ones + 1), i.e.
(S + 1) ones <= S (ell + 1). Then
excess = ones - alpha ell <= S(ell + 1)/(S + 1) - alpha ell
= S/(S + 1) + ell (S - (S+1) alpha)/(S + 1) <= S whenever
alpha >= S/(S + 1). Contrapositive: for S <= alpha/(1 - alpha),
every excess-S factor contains a run of length > S. At
alpha = 53/100 the threshold alpha/(1 - alpha) = 53/47 lies in
(1, 2): S = 1 events are always one deep arrival, S >= 2 events may
be shallow-aggregate. At the wall alpha -> 39168/62539 the threshold
is 39168/23371 < 2 (integer check 39168 < 2 * 23371 = 46742), so
S = 1 stays forced deep for every alpha in [1/2, 39168/62539); for
alpha < 1/2 the factor (10)^k has excess k(1 - 2 alpha) > 1 for large
k with every run of length 1, so S = 1 is not forced deep there. The
aggregate mode is realized above the threshold: the 39-bit member
walking (1,1,0)^13 has every run of length 2 <= S = 4 and full-word
excess 26 - (53/100) * 39 > 4 (scaled: 100 * 26 > 53 * 39 + 400).
QED.

## R3F (packaging)

Depth-road anchors of unbounded germ(-1) depth are arrivals by
definition — the launch depth is v. The trichotomy's pigeonhole
(L292) supplies per-level witnesses, and the family
eng(t, 1) = 2^t * 3 - 1 realizes launch depth exactly t (v_2 of
2^t * 3 = t after the +1), a finite calibration grid. No new proof
burden.

## Theorem FN (the manufacture funnel)

TR-c (L292) gives at least one road on the divergent tail.

**R1 (frequency road).** The DL2 event theorem fires from every pd
anchor at dip bound B: within the explicit window
G_B(M) = m_B + floor(3M/2) + 1 either a type-1 event of depth > M
or a type-2 factor of excess > M occurs, or the anchor's settlement
depth v(x_{k'}) > M prices the window [a, k'] by itself. Each event
type scores MS > M on the stated window — type-1 and settlement
through the SigV component, type-2 through the max-factor-excess
component. Since pd anchors recur beyond every index (OL0, L241),
the windows are cofinal: (FN-i).

**R3 (depth road).** Each anchor has one finite depth, so unbounded
depth demands infinitely many distinct anchors; distinct pd times
have increasing integer indices, so the anchors are cofinal, and
each anchor is its own window with score >= v(x_a): (FN-i).

**R2 (mass road).** Unbounded mass needs infinitely many distinct
segments (each anchor carries one finite segment mass), whose
positions are cofinal as above. Split on the corrected masses c_i as
in R2F: if sup c_i = infinity, the escalating subsequence gives, for
each M, cofinally many segments with score >= c_i/36 > M — (FN-i).
If sup c_i = C < infinity, then 24 r_even,i >= mu_i - C -> infinity;
the even pds are D3 = 0 points (AS0) sitting past their segments'
escalating anchors, so cofinally many pd times s have D3(x_s) = 0 —
and each imposes 3 v(x_{s+k}) <= 2k for all k >= 0, immediately from
D3(x_s) = 0 being the forward sup of 3 v(T^k x_s) - 2k: (FN-ii).

**Coast structure.** Coast points are even: an odd point has
D3 >= 3v >= 3 > 0. They chain by AS0's zero-gap forcing. The depth a
coast chain sits atop is v_2(x) along the coast — equivalently
v_2(3x' + 1) at the odd point x' climbing into it — not
germ(-1) = v_2(x + 1): on a coast chain every point is even with
v_2(x + 1) = 0, so SigV reads zero there while v_2(x) is arbitrarily
large. The lane's storage currency provably does not read the second
tower; its conversion theory is the subsequent rounds' terrain.

No uniform window size across roads is claimed: no bound in
(alpha, D) alone localizes the violation in a fixed window (the
G4/fd-deferral impossibility, L265's terrain — the G4 witness defers
a depth-300 head across a 100-step pd-free stretch). Assembly:
TR-c + DL2 + AS/AS0/R2F + RL1. QED.
