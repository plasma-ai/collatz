---
name: research/wall/adelic/anti_collision_place_two_l220/doors/counting_from_pairwise_data
desc: |
  Walled door: use the anti-collision law to COUNT — a
  second-moment/exponential-sum proof that no admissible word's
  residue lands in the integrality window. The wall is Parseval:
  injectivity pins the residue distribution's second moment at the
  random-injection value, so pairwise 2-adic data determines that
  second moment and nothing finer — a plus-or-minus-one count
  difference needs per-frequency phase information no 2-adic law
  supplies; the measured (24, 15) census sits on the geometric null.
tags: []
sources: []
status: walled
created: 2026-07-23T22:50:00Z
updated: 2026-10-07T22:36:15Z
---

# research/wall/adelic/anti_collision_place_two_l220/doors/counting_from_pairwise_data

[[research/wall/adelic/anti_collision_place_two_l220/doors/_index|..]]

***

**The approach.** The reduced cycle-exclusion problem at a wedge
cell asks whether the word-computable residue r(V) = -d C(V) 3^{-k}
mod 2^A avoids a window of relative measure about 2^{-(A - 100)}
over the admissible-word family (about 2^{11280} words at the m = 92
corner). Theorem AC delivers the complete pairwise 2-adic structure
of the residues — no collisions, prefix-tree geometry. The door is:
feed that exact knowledge into a counting argument — an
exponential-sum or second-moment bound — and prove the window count
is zero.

**The wall (the Parseval identity).** A Fourier proof of emptiness
needs the count #{V : r(V) in window} to come out below 1 after the
error term sum_{xi != 0} |Ihat(xi)| |S(xi)| / 2^A, with S(xi) =
sum_V e(xi r(V)/2^A). But injectivity — the whole yield of the
anti-collision law — forces, by Parseval,

    sum_{xi mod 2^A} |S(xi)|^2 = 2^A N   (N = number of words),

so the root-mean-square of |S| over frequencies is EXACTLY sqrt(N)
— about 2^5640 at the corner stratum — while the L-infinity
argument needs the typical |S(xi)| down at O(1). The exact law is
thus provably neutral for counting: pairwise 2-adic data (all the
valuations v2(C(V) - C(W))) determines exactly the second moment of
the residue distribution, fixes it at the random-injection value,
and cannot distinguish a count of 0 from a count of 1 — a
one-element difference is invisible at any moment scale reachable
from pairwise data, and the per-frequency phase information that
would decide it is exactly what no 2-adic law supplies (the
depth-blindness proposition on
[[research/wall/adelic/halo_law_l219/doors/halo_depth_exclusion/_index|L219's
walled door]]).

**The measured instance (exhaustive census at (24, 15)).** Over the
stratum (A, k) = (24, 15) — Delta = 2,428,309, all C(24,15) =
1,307,504 words — against the window [1, 4095], the distance
functional ell_max(V) tracks the geometric null N 2^{-(t+1)} in the
depth t = ell_max - 12 at the depths L220's evidence checks (t = 1:
327,708 observed vs null 326,876; t = 12: 173 vs 160; records
extend to t = 21), and the bijection cross-check "number of words
whose full-period residue mod 2^24 lies in the window = number of
window integers whose 24-letter word has 15 ones" returns 330 = 330
— the circularity of halo-depth exclusion exhibited numerically:
at full depth the count IS the set being decided. Stratified by
the number m of one-runs
(the wedge-relevant word statistic), the deep-approach probability
P(ell_max >= 13 | m) sits at the 0.5 null throughout the bulk —
within [0.4889, 0.5055] for every stratum 4 <= m <= 9 — and the
extreme strata deviate on BOTH sides: m <= 3 low (0.0000 at m = 1,
0.3556 at m = 2, 0.4595 at m = 3) and the maximal stratum m = 10
high (0.5594). Exact strata counts (words per m: 10, 630, 10,920,
76,440, 252,252, 420,420, 360,360, 154,440, 30,030, 2,002) are
reproduced by L220's evidence leg. The m-structure gives no leverage
on the distance functional; the small-m dip is the cycle-word halo
geometry of the near-constant words, not an exploitable bias.

**What survives the wall.** Counting is not dead — PAIRWISE-DATA counting is. An
argument consuming higher-order correlations, per-frequency phase structure, or
non-halo input (the odd part of C(V) modulo the wild primes of Delta, or the
admissibility dynamics) is untouched by this wall; the exact statement of what
such an argument must deliver and consume is the open
[[research/wall/adelic/deep_agreement_rigidity_l221/doors/wild_places_obstruction/_index|wild-places
frontier door]] on [[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]].
