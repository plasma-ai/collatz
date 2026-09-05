---
name: research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/mt2_holonomic_upgrade
desc: |
  Dormant upgrade door: strengthen L172's biconditional from
  rational to holonomic -- "F_n holonomic implies n eventually
  periodic" -- via a holonomic Skolem-Mahler-Lech theorem. That
  theorem is Rubel's problem, open in the literature; the partial
  result is Bell-Burris-Yeats (arXiv:1105.6078). Fence: no outcome
  touches the D2 exclusion hole. Parked until the literature moves.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/mt2_holonomic_upgrade

[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/_index|..]]

***

**The target.** L172 proves the biconditional at the rational grade:
the orbit generating function F_n is rational iff n is eventually
periodic. The upgrade target replaces "rational" by "holonomic"
(D-finite): if F_n satisfies any linear ODE with polynomial
coefficients, then n is eventually periodic. Since rational functions
are holonomic, this strictly widens the analytic classes of F_n that
L172's kernel excludes for non-periodic orbits -- a divergent or
non-periodic orbit's generating function would be certified
non-holonomic outright, not merely irrational.

**The missing engine.** L172's front half runs on the
Skolem-Mahler-Lech theorem's territory: rational coefficient
sequences with infinitely many equal-spaced agreements force
periodicity. The holonomic analogue -- does the zero set (or an
agreement set) of a holonomic sequence decompose into a finite set
plus finitely many arithmetic progressions? -- is Rubel's problem,
open in the literature. The strongest partial result on record is
Bell-Burris-Yeats (arXiv:1105.6078), which settles a subclass; it
does not cover the coefficient sequences a_k that Collatz orbits
produce, and no argument on this page's tree closes that gap.

**Fence: what this door cannot reach.** The upgrade, even granted in
full, does not touch the D2 exclusion hole recorded in L172's
standing. D2 orbits (divergent, with limsup a_k^(1/k) strictly
between 1 and sqrt(3/2)) put the Pringsheim singularity of F_n
strictly inside the unit circle, where neither Polya-Carlson nor any
holonomic rigidity statement buys integrality leverage: the
obstruction is the radius, not the analytic grade. A holonomic
upgrade sharpens what non-periodicity costs F_n; it does not convert
that cost into a divergence kill.

**Why dormant, not open.** The gate is an open problem owned by the
external literature, with no in-corpus attack surface: nothing in
this tree bears on Rubel's problem, and no computation here advances
it. The door wakes if the literature moves -- a holonomic SML
covering the relevant coefficient class -- at which point the upgrade
is a short exercise against L172's Steps 1-3.
