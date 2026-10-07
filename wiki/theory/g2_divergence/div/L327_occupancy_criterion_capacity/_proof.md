---
name: theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof
desc: |
  Proof of L327: the partial-floor criterion from the dyadic
  bracket, the capacity count (two coprime-3 odds per six
  consecutive integers, plus the mod-3 lemma), and the structural
  localization -- fixed-modulus sieves leave Theta(2^j) of every
  block admissible, so constant density caps can never reach
  summability.
tags: []
sources: []
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T21:08:59Z
---

# theory/g2_divergence/div/L327_occupancy_criterion_capacity/_proof

***

Conventions are those of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]:
odd points x_0, x_1, ... in Syracuse form, blocks B_j = [2^j,
2^{j+1}), occupancy V_j = #{p : x_p in B_j}. From L325 we import the
dyadic bracket of clause (c),
sum_j V_j 2^{-(j+1)} < sum_p 1/x_p <= sum_j V_j 2^{-j} (valid for
pairwise distinct odd values), and the mod-3 lemma of clause (b).

## (a) Partial-floor criterion

Suppose V_j <= 2^j a_j for all j >= j0 and sum_j a_j < infinity. By
the upper half of the dyadic bracket,

sum_p 1/x_p <= sum_j V_j 2^{-j}
= sum_{j<j0} V_j 2^{-j} + sum_{j>=j0} V_j 2^{-j}
<= sum_{j<j0} V_j 2^{-j} + sum_{j>=j0} a_j < infinity,

the first group being a finite sum of finite terms (every V_j is
finite: B_j holds finitely many integers and values are distinct).
So the reciprocal-sum floor holds on that orbit. Any future occupancy
bound of summable-density shape V_j <= 2^j a_j slots in verbatim. QED
(a)

## (b) Capacity

Among any six consecutive integers exactly two are odd and coprime to
3 (the classes 1 and 5 mod 6). B_j contains 2^j consecutive integers,
hence at most 2 ceil(2^j / 6) <= 2^j/3 + 2 odd integers coprime to 3.
On a positive orbit with pairwise distinct odd values, V_j counts
distinct odd integers in B_j; by the mod-3 lemma at most one odd
point of the entire orbit -- necessarily the first -- is divisible by
3. Hence every block satisfies V_j <= (2^j/3 + 2) + 1 = 2^j/3 + 3,
and every block not containing the first odd point satisfies
V_j <= 2^j/3 + 2. QED (b)

## (c) Exact residual and structural localization

**The floor as an occupancy statement.** By L325(c), for a divergent
orbit (pairwise distinct values) sum_p 1/x_p < infinity iff
sum_j V_j 2^{-j} < infinity ((1) <=> (5)). Quantifying over all
divergent positive orbits: the DIV floor ("every divergent orbit has
finite reciprocal sum") is exactly the statement "no divergent
positive T-orbit has sum_j V_j/2^j = infinity". A DIV-face
realization -- a divergent orbit defeating the floor -- must
therefore combine non-summable occupancy with the capacity of (b).
Note what this does NOT require: occupancy near capacity. Summing
V_j/2^j <= 1/3 + 3 * 2^{-j} says only that each term is bounded;
non-summability is compatible with V_j far below capacity everywhere,
e.g. V_j ~ 2^j/j on average (terms ~ 1/j, harmonic divergence), or
V_j >= c 2^j only on an infinite sparse set of scales j (terms >= c
infinitely often). The enemy needs mass, not density.

**Localization.** Consider any argument that bounds V_j using only
the value multiset through a congruence sieve: fix a modulus q >= 1
and a set S of residues mod q such that every sufficiently large odd
point is forced into S (the mod-3 lemma is the instance q = 3,
S = {1, 2}); drop from S every residue whose class holds no odd
integer. The odd integers congruent to a fixed residue r in S form
one class mod 2q (mod q when q is even), so B_j holds at least
floor(2^j / (2q)) >= 2^j/(2q) - 1 of them, and the admissible count
in B_j is at least |S| (2^j/(2q) - 1): a nonempty allowed set leaves
Theta(2^j) admissible odd integers in EVERY block. The best
per-block occupancy bound any such sieve can yield is therefore
V_j <= c 2^j + O(1) with the CONSTANT c > 0 the density of odd
integers in the allowed classes (|S|/(2q) for odd q, |S|/q for
even q; 1/3 at the mod-3 instance, as in (b)) --
and a constant-density cap is compatible with
sum_j V_j 2^{-j} = infinity (the terms are merely bounded by c;
the enemy profiles above live under any fixed c). Hence
packing/sieve arguments at any modulus, used as the sole closing
mechanism, cannot prove the floor: they sharpen the constant c
(prices, extremal minima -- the content of
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]],
which remains fully consumable for constants), while the floor needs
a_j = V_j/2^j summable, i.e. per-block density DECAYING in j. A
closing mechanism must therefore read orbit structure beyond the
value multiset and couple occupancy across scales. QED (c)

## Remark (what "couple across scales" means concretely)

The lane's later machinery is exactly such coupling: the run
reformulation
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]
(the run-mass identity) converts occupancy into per-block run counts
times dwell masses, and the pinning laws (the dwell rigidity
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] and
its circle-pinning sibling
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]])
bound the
cross-scale interaction of runs through residue classes whose moduli
GROW with dwell -- precisely the shape (c) demands and no fixed
modulus provides.
