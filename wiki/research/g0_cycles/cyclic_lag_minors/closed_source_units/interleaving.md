---
name: research/g0_cycles/cyclic_lag_minors/closed_source_units/interleaving
desc: "Full parity-order cofactor controls, all eighteen short nonbalanced words and the native offset-5077565 source, with wider-source failures."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-10-28T00:58:36Z
---

# research/g0_cycles/cyclic_lag_minors/closed_source_units/interleaving

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
novelty claim or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.


[[theory/g0_cycles/L2970_interleaving_gap_cofactor_index/_index|L2970 proves the full gap-kernel and index identities]].
Its notation C,delta,h,alpha,beta,pi,epsilon is used below. A binary
word records the successive actual shortcut parities. A balanced word
is a cyclic rotation of floor((i+1)k/p)-floor(ik/p). Every finite
comparison reconstructs the complete actual source and both seams.

## Selected gap cofactors and their controls

The first selected cofactor test asks whether an actual adjacent rank
gap has subunit norm after normalization to forcing one. From L2970's formula (8.3),
its normalized value is h_l/alpha, and for the positive multiplier-three
case its norm is core_6(h_l)/alpha. Equivalently, it asks for
core_6(J_l)<D, with the full delta retained. The raw source expression
is z_(l+1)-z_l, of degree one; offset normalization is not ordinary
integrality and its factor c must be put back.

The complete primitive binary necklace domain with length p<=16,
odd count k satisfying 2k>p and 3^k<2^p was independently reconstructed: 2573 necklaces, ten
cases with 2M<6m+c, and exactly eighteen nonbalanced cases with width M/m
below four. The retained inputs specify all eighteen full words. The exact evidence reconstructs their complete
native integer orbits, sorted parities, successor rank permutations,
gap matrices, every maximal cofactor, its gcd, and alpha,beta,t.
Every one of the eighteen has a strict normalized adjacent-gap test.

The specified native source was reconstructed from

    c=5077565,
    word=110110110110101101011011010.

Every transition and closing row checks. Its minimum and maximum are
528284879 and 1722977578. The gap construction gives

    delta=1, alpha=5077565, beta=528284879, t=1,
    least normalized adjacent-gap norm=2083/5077565.

Its raw ordinary gaps still have integer two/three norms at least one.
This preserves the literal native forcing; it does not exclude this
ordinary offset cycle.

**Failure on the wider inherited controls.** Expanding the three
306-odd-state sources into their complete 485-state shortcut cycles
gives the following exact first tests (decimals are display only):

| source | least adjacent-gap norm | strict adjacent gaps |
| --- | ---: | ---: |
| first 306 | 22.49385555 | 0 |
| modified 306 | 23.25551301 | 0 |
| third 306 | 0.28178724 | 2 |
| B_165+2 source | 22.49393690 | 0 |

The direct mixed-lag repair selects three consecutive actual sorted
ranks and columns (1,x_(t+a),x_(t+b)) or
(1,x_(t+a),x_(t+b)^2), for every distinct a,b in {0,1,2,3}.
Both actual cyclic seams are retained. Degrees are two and three,
with literal q^2 and q^3 clearing. The first, second and edited
controls have no strict triangle in either family. On the third,
six degree-two triangles are strict, best norm about 0.23362665;
none of the degree-three triangles is strict. No universal
interleaving obstruction follows from these tests.

The positive 3x-1 controls give alpha=-1 and beta=5,17. The negative
3x+1 controls give alpha=1 and beta=-10,-136. The native 5x+1
controls give alpha=1 and beta=13,17. Thus any proposed strict
conclusion must use multiplier three, positive forcing and positive
labels together; positivity of the gap kernel alone is insufficient.

## Remaining interleaving obstruction

The retained interface is (C,delta,h,alpha,beta,pi,epsilon),
constructed from actual order and the full cycle, with L2970's formulas (8.2)--(8.4)
and all eighteen short controls plus the specified native source.
The first quantitative cofactor selection and its direct mixed-lag
repair have been tested; their failure on the wide controls is retained.
They do not justify raising a width or floor threshold, and no such
change was made.

The remaining full-target obligation is a source-conditioned
interleaving/unit-cofactor selection whose nonzero and paid bound
exclude alpha=1,beta>1, or force beta above a justified same-source
upper height. The index formula by itself is not that obstruction.
The source bridge and unit-minor identities of L2968 and L2969 remain
available; their existence and four original strict finite witnesses
are not a uniform selection theorem. The uniform interleaving obstruction and L526 remain open.
