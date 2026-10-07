---
name: research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points
desc: |
  Door (open): effectivity at the g = 1 base points. L80(ii) is
  silent at coprime window pairs, and by L80(iii) every window pair
  below k = q1 at the real floors IS one -- the band's primitive-part
  machinery starts only at k = 2 q0. The named tools (two-log linear
  forms for the margin, superlinear GPF bounds with unextracted
  thresholds) do not close it; what is missing is an effective
  primitive-mass statement for D(1) = 2^n - 3^k itself.
tags: []
sources: []
status: open
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:36:21Z
---

# research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points

[[research/g0_cycles/primitive_part_effectivity_l80/doors/_index|..]]

***

**Status: open.**

**The gap.**
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(ii)'s
primitive-part bound]] applies only for g >= 2: a coprime window
pair (n, k) is the g = 1 base point of its
own direction, where the theorem asserts nothing about the size or
structure of the prime content of D(1) = 2^n - 3^k beyond
trivialities (every prime of D(1) has apparition rank 1 on that
ray, so ray-primitivity is vacuous there). By
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(iii)'s exact
window census]] this is not a corner case but the whole low window:
at the real floors every
window pair below k = q1 is a base point, and since a pair with
g >= 2 has k = g khat >= 2 q0, the band's primitive-part
effectivity first bites at k = 2 q0, roughly 1.44*10^11. An effective lower bound on the "new prime" content of
D(1) at coprime window pairs -- any statement forcing a definite
share of ln D(1) into primes in prescribed classes, or a
superpolynomial-in-k largest-prime-factor bound with extracted
constants -- would extend the band's coverage template below q1
and is the natural strengthening target of this claim.

**Source reading.** [[../library/laurent_2008_two_logs_interpolation_ii/corollary_2|Laurent's original Corollary 2 and Table 1 constants]]
records the source hypotheses and general bound. That statement-only reading
checks neither the specialization and its logarithm comparisons nor the
uniformity, beta0 and primitive-part assertions below; the source proof remains
unchecked.

**What the known tools give, and where each stops.** Two-log
linear-forms bounds give the margin side: Laurent's explicit
two-logarithm theorem (Acta Arith. 133 (2008), Corollary 2 with
its published constant table) instantiates literally at
Lambda = k ln 3 - n ln 2 with (b1, alpha1, b2, alpha2) =
(n, 2, k, 3), D = 1 and the least admissible scales log A1 = 1,
log A2 = log 3 (so b' = n/log 3 + k, and the entry 1 of the
printed maximum is dominated by m >= 10), giving
log |Lambda| >= -C2(m) (max{log(n/log 3 + k) + 19/50, m})^2 log 3
with C2(10) = 252/10 down to C2(30) = 179/10 -- an effective,
uniform-in-(n, k) lower bound on the window margin. Through
D(1) = 3^k (e^(-Lambda) - 1) this bounds D(1) from below by
3^k exp(-O(log^2(n + k))) on every window ray at once: it
certifies that the closeness parameter beta0 of L80(ii) tends to
1 uniformly along the window, which sharpens theta(g) for every
g >= 2 without per-ray computation. But it says nothing about how
D(1)'s mass distributes over primes -- it bounds the size of
D(1), not its primitive content. On L80's own proof path this
input is not consumed: the certified-sandwich computation of (iii)
pins beta0 exactly on the first window direction, Baker-free.
On the GPF side, the literature's primitive-part statements
(Stewart's cyclotomic GPF theorem and its Lucas-sequence
specializations at the pair (3, 2)) give
P(3^m - 2^m) superlinear in m -- but with effectively-computable
yet unextracted thresholds, and for the SINGLE sequence indexed by
m, not the jointly-indexed window values 2^n - 3^k; the
one-per-direction structure of
[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79's window
ladder]] means each base point is its own sequence instance, so no fixed-pair
specialization covers the ladder. Extracting constants there, or
replacing the single-index input by a genuinely two-index bound,
are the two known routes through this door; both live in territory
represented by the
[[../library/laurent_2008_two_logs_interpolation_ii/_index|linear-forms shelf's
held Laurent card]] and the
[[../library/stewart_2013_divisors_lucas_lehmer/_index|S-unit shelf's held Stewart
card]], but deliberately kept off the band's proof paths.

**Consumption shape.** Any effective base-point input plugs
directly into L80(iv)'s template: it would bound hits_p(K) for
small p at the g = 1 pairs, replacing the current regime
restriction K >= 2 q0 on the nontrivial reading. Like everything
in this band, such an input is sign-aware only at instantiation
-- the mirror ladder carries the same margins by the same
two-log bound -- so it excludes nothing alone; the rho-sign
burden of
[[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77's valuation
balance]] transfers to whatever consumes it.
