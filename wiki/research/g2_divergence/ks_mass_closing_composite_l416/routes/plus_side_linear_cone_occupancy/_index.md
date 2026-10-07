---
name: research/g2_divergence/ks_mass_closing_composite_l416/routes/plus_side_linear_cone_occupancy
desc: |
  Open route: the lambda ledger pins an in-strip plus-side ride into an
  exact linear value cone. A windowed capacity pigeonhole then forces
  positive-fraction occupancy of dyadic blocks on syndetic scales (gap at most
  4B+2). Thus plus-side in-strip finiteness follows from
  NO-PERSISTENT-DENSITY, or the weaker NO-SYNDETIC-DENSITY. The cone's
  derivation is author-recorded; the evidence certifies the witness boxes and
  checks the cone at every witness prefix. Both occupancy statements remain
  open. Tier-0 route material.
tags: []
sources: []
status: open
created: 2026-07-26T09:15:00Z
updated: 2026-10-07T22:33:06Z
---

# research/g2_divergence/ks_mass_closing_composite_l416/routes/plus_side_linear_cone_occupancy

[[research/g2_divergence/ks_mass_closing_composite_l416/routes/_index|..]]

[[research/g2_divergence/ks_mass_closing_composite_l416/routes/plus_side_linear_cone_occupancy/evidence/_index|evidence/]]: Exact evidence for the plus-side linear-cone route: exhaustive
box scans certifying the box-scoped maxima (52 at B=2 below 2^14,
106 at B=3 below 2^17, each attained uniquely), prefixwise checks
of the Lambda ledger and certified rational checks of the
displayed linear cone, and the windowed-pigeonhole and syndetic
checks behind the implication paragraph, on four real in-strip
rides. Integer/Fraction arithmetic only.

***

**Status: open.** Reformulation route on the strip
face, built on the twin-side treatment of the sign separator
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0 per the live
ledger row).

**The linear cone (author-recorded derivation, four displayed lines from
L321(i) alone).** Let a T-orbit from x_0 have its parity word in STRIP(B)
up to time k. From the lambda ledger x_k = 2^(delta_k) (x_0 + Lambda_k)
with per-odd-step increment (1/3) 2^(-delta_j): increments lie in
[(1/3) 2^(-B), (1/3) 2^B]; O_k lies in [(k-B)/L3, (k+B)/L3]; hence

    2^(-B) (x_0 + (k-B) 2^(-B)/(3 L3)) <= x_k <= 2^B (x_0 + (k+B) 2^B/(3 L3)).

An in-strip ride lives in an exact LINEAR value cone x_k = Theta_B(k).
The exact cone holds at every prefix of two box-scoped witnesses. In the
box of positive odd seeds below 2^14, the longest STRIP(2) ride is 52
steps, attained only at x_0 = 11691; in the box below 2^17, the longest
STRIP(3) ride is 106 steps, attained only at x_0 = 84201. These are
box-scoped maxima, not global champions -- the evidence leg also certifies
a 142-step STRIP(3) ride from x_0 = 4143031 -- and the leg exhausts the
stated boxes and checks the ledger and cone at every witness prefix.

**The implication.** An in-strip-forever plus ride is forced into
positive-fraction occupancy of dyadic blocks, in the occupancy counts V_j of
L325(c) (proved, tier 1), whose equivalence then consumes it. The forcing is
a windowed capacity pigeonhole on the cone itself. Write L3 = log2 3,
lam = 2^(-2B)/(3 L3), mu = 2^(2B)/(3 L3), so that the displayed cone reads

    L(k) = 2^(-B) x_0 + lam (k - B) <= x_k <= 2^B x_0 + mu (k + B) = U(k).

Three consequences, in order:

- **The ride diverges and its values are distinct.** L(k) grows linearly, so
  x_k -> infinity. By [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] T1 an
  eventually periodic parity word on a positive integer orbit forces an eventual
  cycle, and by T2 a positive integer cycle is subcritical (2^p > 3^O), whose
  per-period strip drift O L3 - p is strictly negative -- its repetitions leave
  every centered fixed-width strip. So an in-strip-forever ride is not eventually
  periodic and its values are pairwise distinct. Divergence is what makes the
  occupancy statement's own hypothesis available.
- **The occupancy is forced at a scale that climbs.** Count only the odd times
  in the window [ceil(K/2), K): the strip brackets give at least
  N(K) = (K/2 - 2B - 1)/L3 of them, their values are distinct, and they lie in
  [L(ceil(K/2)), U(K)] -- bounded BELOW as well as above. The dyadic blocks
  meeting that interval have total capacity at most 2 U(K), so one of them
  carries at least N(K)/(2 U(K)) of its own capacity, and
  N(K)/(2 U(K)) -> 3/(4 4^B) > 0. The window is what makes the scale climb: the
  selected index is at least floor(log2 (lam (ceil(K/2) - B))), which diverges
  with K. Counting the whole prefix instead would leave the selected index
  unpinned, since a fixed low block can meet a density criterion at every K.
- **The density scales are syndetic, not sparse.** The admissible index range
  eventually has width at most 4B + 2 (log2(2 mu/lam) + 1 = 4B + 2), and
  L(ceil(K/2)) climbs by lam <= 1 per two steps of K, so its floor skips no
  integer. Hence every window of 4B + 3 consecutive large scales contains a scale
  j with V_j >= c 2^j (V_j the orbit's odd-point count in [2^j, 2^(j+1)), per
  L325(c)) for any fixed c < 3/(4 4^B): the set of positive-density scales has
  lower density at least 1/(4B + 3).

So the in-strip-forever adversary of L321(iv)'s +1-only pinch face is the
**positive-fraction dyadic-occupancy adversary**, and plus-side in-strip
finiteness follows from:

> **NO-PERSISTENT-DENSITY**: no divergent T-orbit occupies a positive
> fraction of a dyadic block at infinitely many scales.

The syndetic form of the forcing means a strictly weaker statement already pays:

> **NO-SYNDETIC-DENSITY**: no divergent T-orbit occupies a positive fraction of
> a dyadic block at a set of scales of positive lower density.

`NO-SYNDETIC-DENSITY` rules out less (sparse-scale adversaries survive it), so it
is the weaker hypothesis, and `NO-SYNDETIC-DENSITY` implies plus-side in-strip
finiteness by the same three steps. Where "density-one" appears in this route it
means positive first-order density, never occupancy fraction tending to one --
the pigeonhole delivers a constant, and the boxed statements ask for no more.

**Where the implication sits against the DIV floor.** Registry row L327(c) names
the realization shapes of the floor -- "non-summability suffices, e.g.
V_j ~ 2^j/j on average, or bounded-fraction occupancy on an infinite sparse set
of scales" -- and localizes the closer: a constant per-block density bound can
never imply summability, so the closer must couple occupancy across scales. Both
boxed statements above are cross-scale coupling statements, so this route is not
in the class that localization rules out. And the syndetic form says more: the
strip face's adversary cannot be the sparse-scale one L327(c) names, so it is a
proper sub-shape of the DIV floor's adversary, not merely a weaker statement
about it. Consumption is unchanged: infinitely many scales with V_j >= c 2^j make
sum_j V_j 2^(-j) diverge, and L325(c)'s equivalence -- whose distinct-odd-points
hypothesis the first consequence supplies -- turns that into sum_j 1/x_j =
infinity.

Relative to the DIV-face close the statement is weaker-but-informative -- the
KS-mass composite implies far more; the value is that the twin theorem becomes
the easy bounded-box sign of one two-sided ledger pinch while the plus side is
controlled by a genuinely different quantity (occupancy mass, not ledger
positivity), at a bounded gap between the scales where that mass is forced.

**Posed sub-problem.** Attempt NO-PERSISTENT-DENSITY
from in-tree rows at their recorded standing -- the dwell caps of registry
row L343(b) and the entry/landing caps of registry row L330(b)/(d) -- plus
at most one new counting lemma. If it composes, a corner of the strip face
closes at composable tier; if it visibly cannot, the failure isolates which
entry class (down-entries at density) carries the remaining strip
difficulty -- informative for the DIV-face program either way.

**Difficulty note on the posed sub-problem.** The cited inputs are per-block
constant-fraction statements: L330(b) caps up-entries into B_j at
2^(j-1)/3 + 4 (about 2^j/6, a sixth of the block's 2^j integers), L330(c)'s
crossing calculus caps entries-from-above by the down-crossings of 2^(j+1),
themselves at most U_(j+1) + 1 (about 2^j/3), L330(d) halves the admissible
(landing residue, drop parity) pairs, and L343(b) caps per-run dwell at O(j)
with per-block hover mass O(j^2) -- all at their recorded standings.
Composed per block these bound V_j only at (entry count) x O(j), never below
a constant fraction of capacity, while the pigeonhole fraction to contradict is
3/(4 4^B) -- already 3/64 at B = 2, far below every cited constant -- and
L327(c)'s structural localization says fixed-modulus per-block arguments cap
density at constants and cannot reach arbitrarily small fractions. So the
one new counting lemma the sub-problem allows must couple entries or dwell
across scales (the syndetic confinement above names the coupling length:
windows of 4B + 3 consecutive scales); per-block sharpening of the cited
constants cannot compose to either boxed statement.

**First probe (run; see evidence/).** The one-page write-up is the implication
paragraph above; the evidence leg certifies, in exact integer/Fraction
arithmetic, the exhaustive box maxima, the ledger and cone at every witness
prefix, the window count and confinement, the pigeonhole bound and index
confinement, and the syndetic width and climb facts, at every window endpoint
along four real in-strip rides. Its honest limit: real rides are short
relative to their seeds, so the checks certify the inequality chain at
concrete K, never a non-vacuous asymptotic density -- no infinite ride is
known, and the implication argument is a conditional structure statement about a
hypothetical one.

**Registers.** State machine: the strip automaton reading the parity word,
the +1 entering as the Lambda increment at each odd transition. Geometric:
the cone is the horocyclic shadow of the affine walk at bounded height
(see the affine walk lead under
[[research/g2_divergence/coset_minimum_reduction_l419/leads/affine_iwasawa_walk_home/_index|L419]]).

**Sign-site.** The +1's own Lambda stream finances exactly the linear
growth that the occupancy argument kills -- the pinch is accounted for where
the stream feeds.

**Fences.** Consumes the strip hypothesis only; no Fourier object (the
L545 pricing is not touched); no Baker input; the L417 RIDER is not spent.
