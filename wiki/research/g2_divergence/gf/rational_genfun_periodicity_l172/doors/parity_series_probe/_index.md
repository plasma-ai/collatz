---
name: research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/parity_series_probe
desc: |
  Dormant door: Probe D -- the parity-series divergence probe
  pi_n(z) = sum (a_k mod 2) z^k, with the unconditional iff chain
  "no divergent orbits <=> every pi_n rational <=> no pi_n natural
  boundary" (Szego plus L172's Steps 1-6 and dichotomy of fates);
  case-split-free by construction and never attacked.
tags: []
sources: []
status: dormant
created: 2026-07-24T15:00:00Z
updated: 2026-10-07T22:33:36Z
---

# research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/parity_series_probe

[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/_index|..]]

***

**Status: dormant.** The generating-function lane's cheapest
untouched formal surface, recorded at author grade: no recorded
attack has addressed the boundary topology of the parity series
directly.

**The object (Probe D, the parity-series divergence probe).**
Attach to each n the series pi_n(z) = sum_k (a_k mod 2) z^k over
the orbit's parity word. Its coefficients are {0, 1}, so its
radius is exactly 1 whenever infinitely many a_k are odd (otherwise
pi_n is a polynomial, hence rational), and Szego's dichotomy for
{0,1}-series (rational or natural boundary on the unit circle)
applies on the nose. Composed with L172's proof -- Steps 1-3 run
on pi_n (a rational {0,1}-series has an eventually periodic
coefficient word), Steps 4-6 (an eventually periodic parity word
forces an eventually periodic orbit) and the dichotomy of fates
(an orbit not eventually periodic diverges) -- none of which uses
the growth of a_k, the chain is unconditional and case-split-free: no
divergent orbits <=> every pi_n is rational <=> no pi_n has a
natural boundary.

**Why it is not the F_n family.** Unlike the orbit
generating-function family, Probe D needs no E/D1/D2 radius
split — the D2 stratum's integrality wall never enters — and
sign-blindness is correct behavior here (divergence-freeness is
the sign-symmetric half). pi_n is the corpus's 2-adic separator
object, the parity vector, re-housed as boundary topology; the
natural meeting point with the parity-word machinery of the wall
corridor rows.

**What is missing.** Any handle on the boundary behavior of
specific pi_n. The first increment is formal: state and prove
the iff chain as a row (the Szego leg plus L172's Steps 1-6 and
dichotomy of fates — elementary given the machinery here), the
first boundary-topology row of the divergence half.

**What would change this door.** That mint, or any theorem
controlling natural-boundary formation for parity series of
Collatz orbits.
