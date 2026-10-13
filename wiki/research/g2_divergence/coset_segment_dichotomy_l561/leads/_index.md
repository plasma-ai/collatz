---
name: research/g2_divergence/coset_segment_dichotomy_l561/leads
desc: |
  The claim's lead folder: durable observations on the cube
  coset modulo 3^n -- the mod-9 localization is an equality, not an
  inclusion, so a full period's value set is completely pinned and
  conductor-free, and what stays open for proper segments is the
  order of visitation, never which values occur; and the
  long-window character-sum law at q = 3^n (cited to the
  Konyagin-Shparlinski tract, not held; Korobov 1972 is the carded
  source), the literature cap on where a proper-segment floor can
  live.  Tier-0 by construction; one directory per idea.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T22:47:23Z
---

# research/g2_divergence/coset_segment_dichotomy_l561/leads

[[research/g2_divergence/coset_segment_dichotomy_l561/_index|..]]

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law/_index|character_sum_long_window_law/]]: Open lead (literature): Korobov's (1972) bounds for exponential
functions at prime-power moduli q = p^alpha, restated by
Shparlinski (2014) -- here q = 3^n with 2 a primitive root --
force equidistribution of windowed segments of L561's
inverse-cube orbit once the window length passes an explicit
power of the order, so the windowed minimum goes small above
the crossover and L568's missing repulsion localizes to short
windows on the kernel branch.  Tier-0 context.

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
lead on exactly that ask's long-window half: character-sum bounds at
prime-power moduli -- q = 3^n with 2 a primitive root -- force
equidistribution of windowed segments above an explicit crossover length, so
no conductor-growing floor lives on a long window and the genuinely open
ground shrinks to short windows.  The lead cites these bounds to the
Konyagin-Shparlinski tract, which is not held and whose inventory L568's
prime-power frontier lead records as prime and almost-all composite moduli,
with no pointwise short-window statement at fixed prime-power conductors;
the carded source for this regime is
Korobov (1972), Theorems 4 and 5 (sums of e(a q^x/p^alpha) over x < P, and
block counts, modulo p^alpha).  What would upgrade it is recomputing the
bound's exponents at q = 3^n and stating the crossover against the
wall-relevant window scale.
