---
name: dubickas_2006_fractional_parts_lacunary
title: "Dubickas (2006): On the fractional parts of lacunary sequences"
desc: |
  Avoidance for lacunary real frequencies with a chosen multiplier and a fixed shift.
tags: []
sources: []
license: unstated
created: 2026-09-05T00:00:00Z
updated: 2026-10-26T11:30:19Z
---

# Dubickas (2006): On the fractional parts of lacunary sequences

[[_index|..]]

[[dubickas_2006_fractional_parts_lacunary/theorem_1|theorem_1]]: A shifted fractional-part bound for lacunary sequences of positive real numbers.

***

Artūras Dubickas, *On the fractional parts of lacunary sequences*, Mathematica
Scandinavica **99** (2006), 136–146,
[publisher record and DOI](https://doi.org/10.7146/math.scand.a-15004).
The inspected source is the eleven-page journal PDF, with printed pagination
136–146 and receipt date July 20, 2005. It is a published edition, not an
identified arXiv version.
The copy read was
`dubickas_2006_fractional_parts_lacunary.pdf`
(103,976 bytes). The copy's URL and retrieval date were not recorded. No notice
is printed, and the journal's article page states no
copyright or license term, nor does the Crossref record
(https://journals.msp.org/mscand/article/view/693, read 2026-10-02); the term
is unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Read status: claims checked for Theorem 1, p. 136**, together with the
positive-real-frequency and fractional-part conventions on that page. The
proof is not verified. Applications and corollaries are not retained as
separately checked results.

The extracted [[dubickas_2006_fractional_parts_lacunary/theorem_1|Theorem 1]]
allows any fixed additive shift and constructs a positive multiplier for
which every fractional part stays in the initial interval
[0, min(r, 1 − 2(3r+6)^{−2})], fixed by the growth parameter r. Unlike
the [[peres_schlag_2010_lacunary_sequences/_index|Peres–Schlag]]
integer-frequency statement, its frequencies may be positive real numbers.
This makes it relevant when a Collatz reformulation produces rational or
real exponential scales rather than a sequence of integer frequencies.

The theorem is also a caution against turning rapid growth into automatic
modular mixing. A uniform multiplicative gap can support avoidance for all
time once a real multiplier is available to choose. That supplies a test
for proposed distribution arguments, but it does not exhibit a divergent
Collatz trajectory.

The unresolved interface is the passage from the existential real multiplier
to arithmetic data forced by one positive integer origin. It is also necessary
to show that the particular scale sequence has a uniform gap; variable
valuation increments do not supply that hypothesis merely by occurring in
powers of two and three. A successful adaptation would need both conditions
and a precise implication from fractional-part avoidance to the orbit
property under study.

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|paired-path source comparison]]
tests Theorem 1 at t_n=(243/128)^n and r=128/115. Its resulting bound
is 563513/576738 and its multiplier is existential, so it cannot be
identified with the shadow of one prescribed positive integer. Theorem 1
on page 136 and the nested-interval argument for Theorem 4 were read
for this application; no full Theorem 1 proof audit
is asserted.
