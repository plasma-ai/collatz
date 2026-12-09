---
name: research/g2_divergence/coset_segment_dichotomy_l561/leads
desc: |
  Lead folder on cube coset mod 3^n: mod-9 localization is an equality,
  not an inclusion, so a full period's value set is pinned and
  conductor-free, leaving visitation order (not occurring values) open on
  proper segments; and long-window character-sum law at q = 3^n
  (Konyagin-Shparlinski tract, unheld; Korobov 1972 carded), capping
  long-window floor size, not growth. Tier-0 by construction; one
  directory per idea.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-12-09T05:58:09Z
---

# research/g2_divergence/coset_segment_dichotomy_l561/leads

[[research/g2_divergence/coset_segment_dichotomy_l561/_index|..]]

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law/_index|character_sum_long_window_law/]]: Open lead (literature): Korobov's (1972) exponential-function bounds at
prime-power moduli q = p^alpha, restated by Shparlinski (2014) -- here q
= 3^n with 2 primitive root -- force equidistribution of L561's
inverse-cube orbit once window length exceeds an explicit power of the
order, capping a floor on M consecutive exponents at ~q^{3/2+o(1)}/M
above the crossover; slower-growing floors are not excluded. Tier-0
context.

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/_index|coset_is_full_mod9_fiber/]]: Open lead: L561's mod-9 localization is an equality, not an
inclusion -- the coset 2^{-1}<8> is exactly the residues 4 and 5
modulo 9 below 3^n, by inclusion plus a cardinality count against
clause (a).  A full period's value set is therefore conductor-free,
clause (d)'s obstruction becomes quantitative, and the open
proper-segment question relocates from which values occur to where
the orbit visits them.  The executed probe below prices that
question.

***

Two leads stand on this claim, both open.  The first reads L561's clause (b)
as an equality rather than an inclusion: the coset is not merely contained in
the residues congruent to 4 or 5 modulo 9, it is exactly the set of all of
them below the conductor.  A counting step against clause (a) closes the gap.
The consequence is that a complete period's value set is fully determined and
independent of the conductor, so clause (d)'s obstruction is quantitative --
any proposed growing floor fails on a growing set of positions, not at one
witness -- and the open proper-segment question is relocated: it is a question
about where the orbit of multiplication by the inverse cube visits the small
values, never about which values are available.  What would sharpen it to a
route is a positional statement for that orbit.  The second is a literature
lead on the upper-bound side of that ask, on long windows: character-sum
bounds at prime-power moduli -- q = 3^n with 2 a primitive root -- force
equidistribution of windowed segments above an explicit crossover length, so
a floor on a window of M consecutive exponents there is at most about
q^{3/2+o(1)}/M.  That cap bounds a floor's size, not its growth: a floor that
grows more slowly is not excluded by this cap, so the cap does not confine
the open ground to short windows.  The lead cites these bounds to the
Konyagin-Shparlinski tract, which is not held and whose inventory L568's
prime-power frontier lead records as prime and almost-all composite moduli,
with no pointwise short-window statement at fixed prime-power conductors;
the carded source for this regime is
Korobov (1972), Theorems 4 and 5 (sums of e(a q^x/p^alpha) over x < P, and
block counts, modulo p^alpha).  What would upgrade it is recomputing the
bound's exponents at q = 3^n and stating the crossover against the
wall-relevant window scale.
