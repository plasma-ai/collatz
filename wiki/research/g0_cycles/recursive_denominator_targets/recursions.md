---
name: research/g0_cycles/recursive_denominator_targets/recursions
desc: "Coverage of complete binary languages and the remaining short-run mixture."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/recursions

***

Let S_n=11 2^n. These literal same-total targets transfer one complete
ordinary source and decrease primitive rank after source-root reduction.
They are conditional descents: the target may leave its source language.

| Source language | Complete numerator identity | Result |
| --- | --- | --- |
| n>=2 | 16N_t=21N+29D | [[theory/g0_cycles/L9036_long_double_one_recursions/_index|L9036]] |
| n=1 or n>=4 | 48N_t=97N+41D | [[theory/g0_cycles/L9036_long_double_one_recursions/_index|L9036]] |
| n=1 or n>=3, grouped as S_1^a S_n | 24N_t=37N+5D | [[theory/g0_cycles/L9038_grouped_double_one_recursions/_index|L9038]] |
| n in {1,2,3}, grouped before S_3 | 12N_t=31N-61D | [[theory/g0_cycles/L9038_grouped_double_one_recursions/_index|L9038]] |
| all n, fixed one-run length r | 12(3^r-2^r)N_t=(9*3^r-8*2^r)N-(3*3^r-2*2^r)D | [[theory/g0_cycles/L9037_fixed_one_run_admission/_index|L9037, with admission]] |

The first four denominators are units modulo full D. The last has a
substantive odd factor and requires q|x-1 at the whole-source boundary.
Every exact rational gcd factor is stated on its card; unit denominators
alone do not prove equality.

A globally least ordinary countercycle whose maximal one-runs all have
length two must contain S_1,S_2 and some S_n with n>=4. Its number
of twos must be divisible by four and its boundary states must avoid one
modulo five, or L9037 descends it. This restricts a globally least source;
it is not a stand-alone exclusion of that language. Varying one-run lengths
and arbitrary nonbinary sources remain distinct gaps.

A contracting subfamily on S_2,S_3 is 1122->1131 and 11222->11132.
The four literal pairs (N,D)=(73,-17),(89,-17),(283,13),(259,13)
give 144N_t=139N-157D, extended by concatenation. It saves one block
per generator and x_t=(139x-157)/144<x for ordinary x>=3. Its domain
is already covered by L9036, but contraction may help a size argument.

The [limitations](limitations.md) retain full rational sources defeating
scalar dictionaries and deletion size. The [signed-tail mechanism](signed_tails.md)
repairs the mixed-run dictionary source while preserving exact gcd and
original rank. Its uniform ordinary existence remains open.

A distinct finite interface uses macro words A=12,B=113. Among all
primitive macro necklaces through 14 macros, restricting to D>0 and
11|D leaves 260 necklaces, six cells and seven full-gcd classes.
Direct enumeration supplies an exact-gcd target with at most two blocks
and smaller primitive rank for each. The evidence recomputes these
words and targets; this interface is neither binary coverage nor an
unbounded supplier premise.
