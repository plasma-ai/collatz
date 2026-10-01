---
name: library/mazur_2026_natural_density_log_time/theorem_1_1
title: "Theorem 1.1: natural-density logarithmic-time theorem"
desc: |
  With C_Syr = 501501/(5000 log 2) < 145 and C_Coll = 1509503/(5000 log 2)
  < 436: for every f tending to infinity along the odds, odd-relative density
  one of odd N have a Syracuse iterate below f(N) within C_Syr log N steps;
  for every f tending to infinity, density one of positive N have a raw
  Collatz iterate below f(N) within C_Coll log N steps. Claims checked; proof
  read, not verified; descent below a growing threshold, not convergence to 1.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-09-09T23:13:06Z
---

# Theorem 1.1: natural-density logarithmic-time theorem

[[library/mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

Conventions (pages 1 and 3–5 of the version 2 paper). Col(n) = n/2 for even n
and Col(n) = 3n + 1 for odd n (display (1)); for odd n,
Syr(n) = (3n + 1)/2^{ν_2(3n+1)} (display (2)), one Syracuse step being the
odd step with every immediately following halving. log is the natural
logarithm. N = {0, 1, 2, ...}. A set A ⊆ N has natural density dens(A) when
D_X(A) = #(A ∩ [0, X))/X converges as X → ∞ (display (7)), and a property P
of odd integers holds on a set of "relative natural density one among the odd
integers" when dens{N ∈ N : N odd and P(N)} = 1/2 (display (8)).

**Theorem 1.1** (Natural-density logarithmic-time theorem; page 3). Set

    C_Syr = 501501/(5000 log 2),    C_Coll = 1509503/(5000 log 2).    (3)

Then the following statements hold.

(i) If f : N → R tends to +∞ along the odd integers, then the odd inputs N
for which there is an m ∈ N satisfying

    m ≤ C_Syr log N,    Syr^m(N) < f(N)

have relative natural density one among the odd integers.

(ii) If f : N → R tends to +∞, then the positive integers N for which there
is an m ∈ N satisfying

    m ≤ C_Coll log N,    Col^m(N) < f(N)

have natural density one.

Moreover, C_Syr < 145 and C_Coll < 436.

The paper adds (page 3): the hypothesis in part (i) is deliberately weaker,
growth being required only along odd arguments, while part (ii) uses growth
along all natural numbers; the conclusion is strict, < f(N), not merely
≤ f(N). The abstract (page 1) says that only the clock is uniform and that
the density-one set may depend on f; the introduction (page 2) writes the
quantifier order as ∃C ∀f, not ∀f ∃C_f. Section 6 (page 15) records the
closed forms: the elementary estimate 0.693 < log 2 gives the two integer
bounds; the exact coefficients are approximately 144.7026 and 435.5505; with
the budget written against log_2 N the coefficients become
501501/5000 = 100.3002 and 1509503/5000 = 301.9006.

## Proof and use

**Read status: claims checked; proof read, not verified.** The statement, its
conventions and the remarks above were read clause by clause on the page
images of the held copy (pages 1–3, 4–5 and 15). The proof rests on
[[library/mazur_2026_natural_density_log_time/theorem_1_2|Theorem 1.2]]:
part (i) is Section 5 (page 14), which fixes any d in (0, 5/143), chooses a
target K with C_d (log K)^{-d} < η/2, discards the finitely many odd N below
the point where f exceeds K, and notes that K depends on f and the tolerance
while the clock C_Syr was fixed before f was quantified; part (ii) is
Section 6 (page 15), which writes N = 2^a M with M odd, applies part (i) on
each fiber to M ↦ f(2^a M), and converts k Syracuse steps stripping W powers
of two into the exact raw time j = a + k + W with the telescoped bound
W ≤ 2k + log M/log 2, whence C_Coll = 3 C_Syr + 1/log 2, the fibers summing
to density 1 − 2^{-A-1} → 1. These passages were read on the page images and
are not independently verified; the transport theorem they rest on was not
checked.

Use and cautions. This is descent below a threshold that tends to infinity,
not arrival at 1: the paper (pages 4 and 17) says the exceptional set may be
infinite and that the Collatz conjecture is not proved. Part (i) is a
statement about odd starts under the Syracuse map, counted odd-to-odd; part
(ii) is a statement about all positive starts under the raw map, counting
every halving; the two must not be merged into one claim about all positive
starts. The paper's Col is the corpus's ordinary map C; the corpus's T is the
shortcut map (3n + 1)/2, so a T-clock would differ from both clocks here. The
constants are explicit, but the density conclusion is a limit with no rate
and no finite range; the rate lives in Theorem 1.2 and its prefactor C_d is
existential. Against [[library/tao_2019_almost_all_orbits/_index|Tao's theorem]],
which the paper cites for the first-passage architecture, the gains are
natural in place of logarithmic density and one explicit clock for every
threshold; the paper (page 2) lists Terras, Everett, Möller, Heppner,
Allouche, Korec and Inselmann for earlier natural-density descent and says
neither natural density nor a logarithmic clock alone is new. The formal
counterparts are `ND16LogTimeStatement ndSyracuseLogTimeConstant` for (i)
and `ND13LogTimeStatement ndCollatzLogTimeConstant` for (ii), conjuncts of
the package theorem recorded on the
[[library/mazur_2026_natural_density_log_time/formalization|formalization page]];
no corpus claim adapts this theorem.
