---
name: theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence
desc: |
  Exact checks for the claim on the exceptional starts in logarithmic
  density: the constants in ball arithmetic, the record lemma and the
  offset identity on real orbits, the zero count below 2^40 read from
  the retained census, and the exit, height and spacing inequalities on
  pairs of successive pd run starts. The clauses are asymptotic and
  cannot be tested.
tags: []
sources: []
created: 2026-12-01T11:19:56Z
updated: 2026-12-01T11:19:56Z
---

# theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence

[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|..]]

[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers and
fractions. With `--quick` the records and the count are checked below
`2^12`, and the exits below `2^11` and on `2^k - 1` for `k <= 80`.

1. **The constants.** `kappa`, `s_c = 0.010178158505...`, the margin
   `1/46 > s_c`, `32 (2 - log2 3) - 1 = 12.2812...`, the inequality
   `1.001^3 - 1 < (2 - log2 3)/16` of section 6, the value 1 of the
   bound of clause (e) at `u_0 = s_c`, the slope of clause (e) at a
   given saving, the constant `2^12 (2 L - 1)/3 = 86016` of section 3,
   and the sum of `(e + 1)/2^e` over `e > K`.
2. **The spacing of exits.** The constants 15, 9, 16 and 25 of
   section 5 follow from `beta = log2(3/2)` and `w = 2/3`.
3. **Records.** On every odd start below `2^14`, every strict record
   of `P_j = j - A G_j` passes every suffix test, by the definition;
   and the suffix score is `1 + P_(j-1) - P_i`.
4. **Offsets.** `2^(s_i) S^i(x) = 3^i x + F_i` on real orbits, with the
   offset of section 4, and the exact number of starts of one bit
   length with a given word of exponents.
5. **The count.** No odd start below `2^14` has `32 b` odd terms
   before a repeat. The census retained by the
   [[research/g1_tower/power_saving_count_l13523/_index|research page of the count]]
   covers every odd start below `2^40` and has no counted start at a
   horizon of 16 or more; below `2^30`, at the slope `9/4`, it has
   4259, 106, 23 and 1 counted starts at the horizons 8, 10, 11 and 12,
   the last being 63,728,127. These are the figures of the reading
   recorded on the card, found again by another program.
6. **Exits.** On real orbits, each pair of successive pd run starts
   with `3d' > 2G` satisfies the exit inequality at the slope `23/10`,
   the bound on the height of the second start, and the two spacing
   bounds.

**What the run cannot show.** Every clause of the claim is asymptotic.
The constant D of L13522 is `2^(2^(2^163))`, so no computation reaches
the range where clauses (a) and (c) say anything. Tao's two
propositions are not tested. Check 5 reads the census by path and does
not recompute it; the research page's own evidence does that.
