---
name: research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law
desc: |
  Open lead (literature): Korobov's (1972) bounds for exponential
  functions at prime-power moduli q = p^alpha, restated by
  Shparlinski (2014) -- here q = 3^n with 2 a primitive root --
  force equidistribution of windowed segments of L561's
  inverse-cube orbit once the window length passes an explicit
  power of the order, so above the crossover a floor on a window
  of M consecutive exponents is at most about q^{3/2+o(1)}/M; a
  floor that grows more slowly than that is not excluded by this
  cap.  Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-11-25T18:57:34Z
---

# research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/_index|..]]

***

**Status: open.**

**The observation.** S. V. Konyagin and I. E. Shparlinski, *Character Sums
with Exponential Functions and their Applications*, Cambridge Tracts in
Mathematics 136, Cambridge University Press, 1999 (not held), is the standard
source for bounds on character and exponential sums
\(\sum_{k\in W}\chi(a g^k)\), \(\sum_{k\in W}e_q(a g^k)\) over windows \(W\)
of consecutive exponents, but its core chapters work at prime moduli, and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's
prime-power conductor frontier]] records no statement in it at a fixed
prime-power modulus.  The regime this lead needs — \(p\) fixed, the exponent
\(\alpha\) growing — is Korobov's (1972), carded on the shelf as recorded
under "What it rests on".  This claim's modulus family sits in that regime:
\(q=3^n\) with \(g=2\) a primitive root, so
the exponential function \(2^k\) has the maximal order \(2\cdot3^{n-1}\), and
L561's orbit rides it directly — in discrete-log-base-2 coordinates
\(M_n(k)=\operatorname{rep}_{3^n}(2^{-(3k+1)})\), so a window of \(L\)
consecutive \(k\) is a length-\(L\), stride-3 arithmetic progression of
exponents.  Korobov's bounds go nontrivial once the window length passes an
explicit power of the modulus, and a nontrivial windowed bound forces
equidistribution of the value multiset \(\{M_n(k):k\in W\}\) across the
available residues — which
[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/_index|the
full-fiber lead]] pins as exactly the classes \(4,5\bmod9\) below the
conductor, before asking for precisely a positional statement for this orbit.
Above the crossover length, display (2) below caps the windowed minimum: the
count of hits in a residue window \([1,N]\) is positive once \(MN/q\) exceeds
the error \(q^{1/2+o(1)}\), so a floor on a window of \(M\) consecutive
exponents is at most about \(q^{3/2+o(1)}/M\).  The cap bounds the size of a
floor, not its growth, and it grows with \(q\) on every proper window: a
conductor-growing floor on a window longer than the crossover that grows more
slowly than \(q^{3/2+o(1)}/M\) is not excluded by this cap.  That is a
positional visitation law for the long-window side, cited as literature:
tier-0 context, and nothing here re-proves or grades Korobov's bounds.

**Where it points.** On the kernel branch — where the F1 weld of
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] makes
\(M_n(k)\) the same object as F1's end-class minimand, so proper-segment
floors for this orbit are the kernel face of the windowed coset-minimum
genre — the zone split of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|L568's
window-zone localization]] gains what it lacks from above: past an explicit
window length, a cap of about \(q^{3/2+o(1)}/M\) on the size of the missing
repulsion object on a window of \(M\) exponents, which leaves a floor growing
more slowly than the cap open on long windows as well as short ones.  That
complements
[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|L564]], whose
monotone least representatives and census certificates are floors from below
at bounded depth, with a cap from above at long windows.  The consumer is
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset-minimum center gate]], where one repulsion increment would advance
three programs together only through an inventory theorem that is not
proved — navigation only: the gate's conductors are the S-units
\(|2^A-3^K|\), this lead's are the 3-powers, and no weld of the two families
is asserted, matching L548's own fence.

**What it rests on.** L561 clauses (a)-(b) — the order of \(8\), and with it
the full order of \(2\), modulo every 3-power, and the mod-9 localization —
on the corpus side; Korobov's prime-power bounds on the literature side.
The tract is not on the shelf, but those bounds are:
[[../library/number_theory_exponential_sums|the exponential-sums shelf]]
records
[[../library/shparlinski_2014_exponential_functions_prime_power/_index|Shparlinski
(2014)]], which restates (page 225) Korobov's 1972 bounds, carded at
[[../library/korobov_1972_sbornik/_index|Korobov (1972)]], at
\(q=p^\alpha\) for fixed \(p\) and \(g\): for \(M\le\tau\) and \(N<q\) the
number of \(m\) in a length-\(M\) exponent window with \(ag^m\) in a
length-\(N\) residue window is \(MN/q+O(q^{1/2+o(1)})\) (display (2)),
nontrivial once \(\min\{M,N\}>q^{1/2+\varepsilon}\), and display (3) reaches
\(M\le\tau^{2/3}\) with a weaker saving.  The shelf's other cards (the
Bourgain-Konyagin-Shparlinski coset estimates, Kowalski's account of BGK) run
modulo \(p\) prime.

**Fence.**
[[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|L545]]'s
pricing clause, an open row quoted with no proof in this tree, records the
Fourier, moment, and completion detours as closed away from pointwise
minima, and this lead does not reopen them: character-sum
equidistribution buys only a cap on the long-window side — it bounds how large
the repulsion object can be there, never that it exists — and the short-window
clause is untouched.  Making the crossover explicit is the
L545 fence rendered quantitative at power-of-three conductors, not an evasion
of it.  Nothing here proves or implies anything about Collatz divergence, and
the literature carries no standing in this tree.

**What would upgrade it.** Recompute Korobov's exponents at \(q=3^n\) —
prime-power reduction at maximal order, starting from display (2)
at \(p=3\), \(g=8\), \(a=2^{-1}\), which already gives a windowed count
for this orbit past window length \(q^{1/2+\varepsilon}\) with constants not
made explicit — and state the crossover window
length explicitly against the wall-relevant window scale, the scope-fence
seam window-zone localization names as its load-bearing unknown.  Crossover
below that scale: the cap then prices any segment-based approach at the
windows that matter — a needed floor above about \(q^{3/2+o(1)}/M\) is
excluded, a smaller one is not — the upper side, on long windows, of the
two-sided bound the full-fiber lead asks for.  Crossover above it: the
lead is inert on the windows that matter — an outcome worth recording in its
own right, as the L545 pricing made explicit at these conductors.
